"""Runs scripts/loop.py as Claude Code would, against real temporary Git repos."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOOP = ROOT / "scripts" / "loop.py"
CHECK = "python3 check.py"


class LoopGate(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name) / "repo with space"
        self.repo.mkdir()
        self.git("init", "-q")
        self.write("app.txt", "start")
        # Fails with the first line of app.txt unless it says "good".
        self.write("check.py", "import sys\nt = open('app.txt').read().splitlines()[0]\nprint('got', t)\nsys.exit(t != 'good')\n")
        self.git("add", "-A")
        self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "init")

    def git(self, *args, cwd=None):
        subprocess.run(["git", *args], cwd=cwd or self.repo, check=True, capture_output=True)

    def write(self, name, text, base=None):
        (Path(base or self.repo) / name).write_text(text)

    def cli(self, *args):
        return subprocess.run([sys.executable, str(LOOP), *args], cwd=self.repo, capture_output=True, text=True)

    def start(self, *extra):
        result = self.cli("start", "--goal", "g", "--check", CHECK, *extra)
        self.assertEqual(result.returncode, 0, result.stderr)

    def hook(self, name, **data):
        env = {**os.environ, "CLAUDE_PROJECT_DIR": str(self.repo)}
        result = subprocess.run([sys.executable, str(LOOP), name], input=json.dumps(data), cwd="/", env=env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout) if result.stdout.strip() else {}

    def stop(self, active=True, **data):
        return self.hook("hook-stop", stop_hook_active=active, **data)

    def review(self, status, **data):
        return self.hook("hook-reviewer", agent_type="reviewer", last_assistant_message=f"**Status:** `{status}`\nnotes", **data)

    def assertBlocks(self, result, text):
        self.assertEqual(result.get("decision"), "block", result)
        self.assertIn(text, result["reason"])

    def assertAllows(self, result):
        self.assertNotIn("decision", result)

    def state(self):
        return json.loads((self.repo / ".git/loop/task.json").read_text())["state"]

    def test_no_task_does_nothing(self):
        self.write("app.txt", "bad")
        self.assertEqual(self.stop(), {})
        self.assertEqual(self.review("ready"), {})

    def test_success_needs_checks_then_review(self):
        self.start()
        self.write("app.txt", "good")
        self.assertBlocks(self.stop(active=False), "reviewer")
        self.review("ready")
        self.assertIn("done", self.stop()["systemMessage"])
        self.assertEqual(self.state(), "done")
        self.assertEqual(self.stop(), {})

    def test_same_error_gets_three_fixes(self):
        self.start()
        reasons = []
        for n in range(4):
            self.write("app.txt", f"bad\nattempt {n}")
            reasons.append(self.stop())
        self.assertBlocks(reasons[0], "0/3")
        self.assertBlocks(reasons[1], "debugger")
        self.assertBlocks(reasons[2], "Last try")
        self.assertBlocks(reasons[3], "after 3 fixes")
        self.assertEqual(self.state(), "stopped")
        self.assertAllows(self.stop())

    def test_different_errors_get_eight_fixes(self):
        self.start()
        for n in range(8):
            self.write("app.txt", f"bad{n}")
            self.assertBlocks(self.stop(), f"{n}/8")
        self.write("app.txt", "bad8")
        self.assertBlocks(self.stop(), "all 8 fixes")

    def test_stops_early_when_nothing_changed(self):
        self.start()
        self.write("app.txt", "bad")
        self.assertBlocks(self.stop(), "0/3")
        self.assertBlocks(self.stop(), "no file changed")
        self.assertEqual(self.state(), "stopped")

    def test_files_written_by_checks_are_not_edits(self):
        self.write("check.py", "import time\nopen('report.txt','w').write(str(time.time_ns()))\nraise SystemExit('bad')\n")
        self.start()
        self.write("app.txt", "bad")
        self.stop()
        self.assertAllows(self.stop(active=False))
        self.assertBlocks(self.stop(), "no file changed")

    def test_plain_conversation_is_not_blocked(self):
        self.start()
        self.assertAllows(self.stop(active=False))
        self.write("app.txt", "bad")
        self.stop(active=False)
        self.assertAllows(self.stop(active=False))

    def test_waits_for_running_subagent_but_not_dev_server(self):
        self.start()
        self.write("app.txt", "bad")
        self.assertAllows(self.stop(background_tasks=[{"type": "subagent", "status": "running"}]))
        self.assertBlocks(self.stop(background_tasks=[{"type": "shell", "status": "running"}]), "0/3")

    def test_agent_can_ask_the_human(self):
        self.start()
        self.write("app.txt", "bad")
        self.assertAllows(self.stop(last_assistant_message="Which one?\n\nStatus: needs human decision"))
        self.assertEqual(self.state(), "active")
        self.assertBlocks(self.stop(last_assistant_message="It was blocked earlier, now done."), "0/3")

    def test_edit_after_review_needs_new_review(self):
        self.start()
        self.write("app.txt", "good")
        self.stop()
        self.review("ready")
        self.write("app.txt", "good\nmore")
        self.assertBlocks(self.stop(), "reviewer")

    def test_review_changes_required(self):
        self.start()
        self.write("app.txt", "good")
        self.stop()
        self.review("changes_required")
        self.assertBlocks(self.stop(), "notes")

    def test_skipping_review_is_caught(self):
        self.start()
        self.write("app.txt", "good")
        self.stop()
        self.assertBlocks(self.stop(), "has not returned a verdict")
        self.review("ready")
        self.assertIn("done", self.stop()["systemMessage"])

    def test_review_without_status_is_sent_back_once(self):
        self.start()
        self.assertBlocks(self.hook("hook-reviewer", last_assistant_message="fine"), "Status")
        self.assertAllows(self.hook("hook-reviewer", last_assistant_message="fine", stop_hook_active=True))

    def test_review_from_handback_call(self):
        self.start()
        self.write("app.txt", "good")
        self.stop()
        row = {"message": {"content": [{"type": "tool_use", "name": "SubagentHandback", "input": {"message": "Status: ready"}}]}}
        path = self.repo.parent / "agent.jsonl"
        path.write_text(json.dumps(row) + "\n")
        self.hook("hook-reviewer", last_assistant_message="", agent_transcript_path=str(path))
        self.assertIn("done", self.stop()["systemMessage"])

    def test_locked_file_change_fails(self):
        self.start("--protect", "check.py")
        self.write("check.py", "")
        self.assertBlocks(self.stop(), "check.py")

    def test_python_cache_in_locked_folder_is_ignored(self):
        (self.repo / "acceptance/__pycache__").mkdir(parents=True)
        self.write("acceptance/a.txt", "a")
        self.start("--protect", "acceptance")
        self.write("acceptance/__pycache__/x.pyc", "x")
        self.write("app.txt", "good")
        self.assertBlocks(self.stop(), "reviewer")

    def test_new_file_in_locked_folder_fails(self):
        (self.repo / "acceptance").mkdir()
        self.write("acceptance/a.txt", "a")
        self.start("--protect", "acceptance")
        self.write("acceptance/b.txt", "b")
        self.assertBlocks(self.stop(), "acceptance/b.txt")

    def test_unknown_protected_path_is_refused(self):
        self.assertNotEqual(self.cli("start", "--goal", "g", "--check", CHECK, "--protect", "nope").returncode, 0)

    def test_time_limit(self):
        self.start("--minutes", "0")
        self.write("app.txt", "bad")
        self.assertBlocks(self.stop(), "limit has passed")

    def test_checks_run_in_the_task_worktree(self):
        tree = self.repo.parent / "tree"
        self.git("worktree", "add", "-q", str(tree))
        self.start("--dir", str(tree))
        self.write("app.txt", "bad", base=tree)
        self.assertBlocks(self.stop(), "got bad")
        self.write("app.txt", "good", base=tree)
        self.assertBlocks(self.stop(), "reviewer")

    def test_second_start_refused_and_cancel(self):
        self.start()
        self.assertNotEqual(self.cli("start", "--goal", "g", "--check", CHECK).returncode, 0)
        self.assertEqual(self.cli("cancel").returncode, 0)
        self.write("app.txt", "bad")
        self.assertEqual(self.stop(), {})

    def test_broken_state_warns_and_allows(self):
        self.start()
        (self.repo / ".git/loop/task.json").write_text("{")
        self.assertIn("NOT enforced", self.stop()["systemMessage"])

    def test_settings_call_this_script(self):
        hooks = json.loads((ROOT / ".claude/settings.json").read_text())["hooks"]
        env = {**os.environ, "CLAUDE_PROJECT_DIR": str(ROOT)}
        for event in ("Stop", "SubagentStop"):
            command = hooks[event][0]["hooks"][0]["command"]
            result = subprocess.run(command, shell=True, input="{}", env=env, capture_output=True, text=True)
            self.assertEqual((result.returncode, result.stderr), (0, ""))


if __name__ == "__main__":
    unittest.main()
