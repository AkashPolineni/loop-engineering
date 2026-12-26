"""Runs scripts/build.py with stand-in agents, including ones that cheat."""
import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build  # noqa: E402

WORDS = "Build an agent that adds two numbers. It should feel fast. No paid API."


def plan(**changes):
    value = {
        "summary": "s", "conflicts": [], "setup": [],
        "requirements": [
            {"id": "R1", "text": "is an agent", "quote": "Build an agent", "proof": "check", "how": "run it"},
            {"id": "R2", "text": "fast", "quote": "feel fast", "proof": "human", "how": "try it"}],
        "features": [{"id": "F1", "title": "add", "requirements": ["R1", "R2"], "checks": ["python3 test_add.py"]}]}
    return {**value, **changes}


class Build(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        self.work = Path(tmp.name).resolve() / "game folder"
        self.work.mkdir()
        os.chdir(self.work)
        for key, value in {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}.items():
            os.environ[key] = value
        self.calls, self.answers = [], []
        self.plans, self.audits, self.reviews = [plan()], [[]], []
        self.code = ["good"]
        self.test_ok = True
        self.publish = ""
        self.on_build = lambda: None
        # Never let a test reach the real GitHub, Codex or Claude.
        self.bin = Path(tmp.name).resolve() / "bin"
        self.bin.mkdir()
        self.log = self.bin / "log.txt"
        for tool in ("gh", "codex", "claude"):
            self.stub(tool, "")
        old_path = os.environ["PATH"]
        self.addCleanup(os.environ.__setitem__, "PATH", old_path)
        os.environ["PATH"] = f"{self.bin}{os.pathsep}{old_path}"
        self.walkthroughs = ["```mermaid\nflowchart LR\n```\nSee `docs/WALKTHROUGH.md`"]
        self.works = [True]
        for name, fake in {"call_agent": self.agent, "ask": self.ask}.items():
            old = getattr(build, name)
            self.addCleanup(setattr, build, name, old)
            setattr(build, name, fake)

    def stub(self, tool, body):
        path = self.bin / tool
        path.write_text(f"#!{sys.executable}\nimport sys\nopen({str(self.log)!r},'a').write({tool!r}+' '+' '.join(sys.argv[1:])+'\\n')\n{body}")
        path.chmod(0o755)

    def commands(self):
        return self.log.read_text() if self.log.exists() else ""

    @staticmethod
    def take(items):
        return items.pop(0) if len(items) > 1 else items[0]

    def agent(self, run, role, prompt, write=False, servers=None):
        self.calls.append((role, prompt, write))
        if role == "plugin checker":
            return json.dumps({"works": self.take(self.works), "evidence": "read 1 page"})
        if role == "record keeper":
            return json.dumps({"ticket": "ENG-1", "page": "https://notion.test/p", "error": ""})
        if role == "explainer":
            (self.work / "docs").mkdir(exist_ok=True)
            (self.work / "docs/WALKTHROUGH.md").write_text(self.take(self.walkthroughs))
            (self.work / "add.txt").write_text("explainer changed the product")
            (self.work / "extra.txt").write_text("x")
        if role == "planner":
            return "Here:\n```json\n" + json.dumps(self.take(self.plans)) + "\n```"
        if role == "auditor":
            return json.dumps({"gaps": self.take(self.audits)})
        if role == "reviewer":
            return json.dumps(self.reviews.pop(0) if self.reviews else {"verdict": "ready", "findings": []})
        if role == "tester" and "Write only the tests" in prompt:
            (self.work / "test_add.py").write_text(
                "import os,sys\nt=open('add.txt').read() if os.path.exists('add.txt') else 'missing'\nprint(t)\nsys.exit(t!='good')\n"
                if self.test_ok else "")
        if role == "developer":
            (self.work / "add.txt").write_text(self.take(self.code))
            self.on_build()
        return "ok"

    def ask(self, question):
        self.calls.append(("human", question, False))
        if "GitHub" in question or "pull request" in question:
            return self.publish
        return self.answers.pop(0) if self.answers else "yes"

    def go(self, *args):
        old = sys.argv
        sys.argv = ["build.py", *(args or (WORDS,))]
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                build.main()
            return out.getvalue()
        except SystemExit as stop:
            return out.getvalue() + str(stop)
        finally:
            sys.argv = old

    def roles(self):
        return [c[0] for c in self.calls]

    def state(self):
        return json.loads((self.work / ".git/loop-build/state.json").read_text())

    def test_every_step_runs_in_order(self):
        self.assertIn("DONE", self.go())
        self.assertEqual(self.roles(), ["planner", "auditor", "human", "tester", "developer", "reviewer", "human",
                                        "reviewer", "human", "human", "explainer", "human"])
        self.assertEqual([r for r, _, write in self.calls if write], ["tester", "developer", "explainer"])
        self.assertEqual(self.commands(), "")
        for role, prompt, _ in self.calls:
            if role != "human":
                self.assertIn(WORDS, prompt, role)

    def test_missing_requirement_goes_back_to_the_planner(self):
        """The hackathon failure: the plan forgot that it had to be an agent."""
        script = plan(requirements=plan()["requirements"][1:],
                      features=[{"id": "F1", "title": "script", "requirements": ["R2"], "checks": ["true"]}])
        self.plans, self.audits = [script, plan()], [["They asked for an agent; this is a script"], []]
        self.assertIn("DONE", self.go())
        self.assertEqual(self.roles()[:5], ["planner", "auditor", "planner", "auditor", "human"])
        self.assertIn("this is a script", self.calls[2][1])

    def test_conflict_and_open_gaps_are_shown_to_the_human(self):
        self.plans = [plan(conflicts=[{"limit": "No paid API", "requirement": "R1", "options": ["local model"]}])]
        self.audits = [["still missing X"]]
        out = self.go()
        self.assertIn("CONFLICT: \"No paid API\"", out)
        self.assertIn("POSSIBLY MISSING: still missing X", out)

    def test_invented_quote_or_unproven_requirement_is_rejected(self):
        bad = plan()
        bad["requirements"][0]["quote"] = "build a script"
        self.assertTrue(any("exact words" in e for e in build.plan_errors(bad, WORDS)))
        bad = plan(features=[{"id": "F1", "title": "x", "requirements": ["R1", "R2"], "checks": []}])
        self.assertTrue(any("no feature has a check" in e for e in build.plan_errors(bad, WORDS)))
        self.assertEqual(build.plan_errors(plan(), WORDS), [])

    def test_plan_changes_are_replanned(self):
        self.answers = ["make it blue"]
        self.assertIn("DONE", self.go())
        self.assertIn("make it blue", [p for r, p, _ in self.calls if r == "planner"][1])

    def test_failure_is_fixed_then_diagnosed(self):
        self.code = ["bad", "bad", "good"]
        self.assertIn("DONE", self.go())
        self.assertEqual(self.roles()[4:8], ["developer", "developer", "debugger", "developer"])

    def test_stops_after_three_fixes_and_can_resume(self):
        self.code = ["bad"]
        self.answers = ["yes", ""]
        self.assertIn("fix limit", self.go())
        self.assertEqual(self.roles().count("developer"), 4)
        self.code = ["good"]
        self.assertIn("DONE", self.go("--resume"))

    def test_builder_cannot_change_locked_tests(self):
        self.code = ["bad", "good"]
        self.on_build = lambda: (self.work / "test_add.py").write_text("")
        out = self.go()
        self.assertIn("Put back a locked test", out)
        self.assertEqual(self.roles().count("developer"), 2)
        self.assertIn("sys.exit", (self.work / "test_add.py").read_text())

    def test_checks_that_prove_nothing_are_flagged(self):
        self.test_ok = False
        self.answers = ["yes", "no"]
        self.assertIn("Weak checks", self.go())
        self.assertEqual(self.roles().count("tester"), 2)
        self.assertNotIn("developer", self.roles())

    def test_reviewer_can_reject_passing_checks(self):
        self.reviews = [{"verdict": "ready", "requirements": {"R1": "not met, hard-coded"}}]
        self.assertIn("DONE", self.go())
        self.assertIn("hard-coded", [p for r, p, _ in self.calls if r == "developer"][1])

    def test_human_doubt_blocks_and_reaches_every_later_agent(self):
        self.answers = ["yes", "it is just a script"]
        self.assertIn("DONE", self.go())
        after = self.calls[self.roles().index("reviewer") + 2:]
        self.assertEqual([c[0] for c in after[:3]], ["tester", "developer", "reviewer"])
        self.assertTrue(all("it is just a script" in p for r, p, _ in after if r != "human"))

    def test_final_human_requirement_must_be_confirmed(self):
        self.answers = ["yes", "yes", "yes", "too slow"]
        self.assertIn("DONE", self.go())
        self.assertIn("too slow", [p for r, p, _ in self.calls if r == "developer"][-1])

    def test_dirty_repo_and_unfinished_build_are_refused(self):
        self.answers = ["yes", ""]
        self.code = ["bad"]
        self.go()
        (self.work / "mine.txt").write_text("x")
        self.assertIn("Commit or stash", self.go())
        (self.work / "mine.txt").unlink()
        self.git_clean()
        self.assertIn("unfinished build", self.go())

    # ---------- plugins ----------

    CONNECTED = "import json\nif 'list' in sys.argv: print('WARNING: x\\n'+json.dumps([{'name':'notion','enabled':True,'auth_status':'o_auth'},{'name':'linear','enabled':True,'auth_status':'unknown'},{'name':'context7','enabled':True,'auth_status':'unsupported'}]))\n"

    def test_missing_plugin_blocks_the_build(self):
        self.answers = ["yes", ""]
        out = self.go(WORDS, "--use", "notion")
        self.assertIn("notion is not connected", out)
        self.assertIn("codex mcp add notion --url", out)
        self.assertNotIn("tester", self.roles())

    def test_yes_runs_the_connect_commands_then_checks_again(self):
        self.stub("codex", f"import os\nflag={str(self.bin / 'added')!r}\nif 'add' in sys.argv: open(flag,'w')\nif 'list' in sys.argv: print('[{{\"name\":\"notion\",\"enabled\":true}}]' if os.path.exists(flag) else '[]')\n")
        self.assertIn("DONE", self.go(WORDS, "--use", "notion"))
        self.assertIn("codex mcp login notion", self.commands())

    def test_connected_but_broken_plugin_blocks(self):
        self.stub("codex", self.CONNECTED)
        self.works, self.answers = [False], ["yes", ""]
        self.assertIn("test read failed", self.go(WORDS, "--use", "notion"))
        self.assertNotIn("tester", self.roles())

    def test_skip_is_recorded(self):
        self.answers = ["yes", "skip"]
        self.assertIn("DONE", self.go(WORDS, "--use", "notion"))
        self.assertNotIn("record keeper", self.roles())
        self.assertIn("without the notion plugin", self.state()["notes"][0])

    def test_linear_ticket_closes_only_after_the_human_approves(self):
        self.stub("codex", self.CONNECTED)
        self.answers = ["yes", "too slow"]
        self.assertIn("DONE", self.go(WORDS, "--use", "linear"))
        states = [build.re.search(r"means: ([a-z ]+)\.", p)[1] for r, p, _ in self.calls if r == "record keeper"]
        self.assertEqual(states, ["in progress", "in review", "in progress", "in review", "done"])
        last = max(i for i, c in enumerate(self.calls) if c[0] == "record keeper")
        self.assertEqual(self.calls[last - 1][0], "human")

    def test_each_role_gets_only_its_plugins(self):
        run = type("R", (), {"state": {"plugins": {n: {"server": n, "use": "u"} for n in ("notion", "linear", "context7")}}})()
        self.assertEqual(set(build.allowed_plugins(run, "record keeper")), {"notion", "linear"})
        self.assertEqual(set(build.allowed_plugins(run, "developer")), {"context7"})
        self.assertEqual(build.allowed_plugins(run, "auditor"), {})

    def test_reading_what_is_connected(self):
        p = build.plugins
        self.assertEqual(p.parse_codex('note\n[{"name":"notion","enabled":true,"auth_status":"unknown"}]', "notion"), "notion")
        for bad in ('[{"name":"notion","enabled":true,"auth_status":"not_logged_in"}]', '[{"name":"notion","enabled":false}]', "[]", ""):
            self.assertIsNone(p.parse_codex(bad, "notion"))
        self.assertEqual(p.parse_claude("claude.ai Notion: https://x (HTTP) - \u2713 Connected", "notion"), "claude.ai Notion")
        self.assertIsNone(p.parse_claude("notion: https://x - \u2717 Failed to connect", "notion"))
        self.assertIsNone(p.parse_claude("notion: https://x - Needs authentication", "notion"))
        self.assertEqual(p.access_flags("claude", ["claude.ai Notion"]), ["--allowedTools", "mcp__claude_ai_Notion"])

    # ---------- finish ----------

    def test_walkthrough_is_checked_and_changes_nothing_else(self):
        self.walkthroughs = ["no diagram, see `src/ghost.js`", "```mermaid\nx\n```"]
        self.assertIn("DONE", self.go())
        prompt = [p for r, p, _ in self.calls if r == "explainer"][1]
        self.assertIn("src/ghost.js", prompt)
        self.assertIn("no Mermaid", prompt)
        self.assertIn("F1: add", prompt)
        self.assertEqual((self.work / "add.txt").read_text(), "good")
        self.assertFalse((self.work / "extra.txt").exists())

    def test_notion_page_comes_from_the_walkthrough(self):
        self.stub("codex", self.CONNECTED)
        self.assertIn("https://notion.test/p", self.go(WORDS, "--use", "notion"))
        prompt = [p for r, p, _ in self.calls if r == "record keeper"][-1]
        self.assertIn("architecture diagram", prompt)
        self.assertIn("build stages", prompt)

    def test_pull_request_is_opened_after_yes_and_never_merged(self):
        self.publish = "yes"
        remote = self.bin.parent / "remote.git"
        subprocess.run(["git", "init", "-q", "--bare", str(remote)], check=True)
        self.stub("gh", f"import subprocess\nif sys.argv[1]=='repo': subprocess.run(['git','remote','add','origin',{str(remote)!r}])\nelse: print('https://github.test/pull/1')\n")
        out = self.go()
        self.assertIn("https://github.test/pull/1", out)
        self.assertIn("--private", self.commands())
        self.assertNotIn("merge", self.commands().replace("merged", ""))
        heads = subprocess.run(["git", "ls-remote", "--heads", str(remote)], capture_output=True, text=True).stdout
        self.assertIn("refs/heads/main", heads)
        self.assertIn("refs/heads/loop/build-", heads)

    def test_no_answer_keeps_it_local(self):
        self.assertIn("Kept locally", self.go())
        self.assertEqual(self.commands(), "")

    def test_existing_remote_is_not_pushed_without_yes(self):
        remote = self.bin.parent / "remote.git"
        subprocess.run(["git", "init", "-q", "--bare", str(remote)], check=True)
        subprocess.run(["git", "init", "-q", "-b", "main"], check=True)
        subprocess.run(["git", "remote", "add", "origin", str(remote)], check=True)
        self.assertIn("Nothing was pushed", self.go())
        heads = subprocess.run(["git", "ls-remote", "--heads", str(remote)], capture_output=True, text=True).stdout
        self.assertEqual(heads, "")

    def git_clean(self):
        subprocess.run(["git", "checkout", "-q", "."], cwd=self.work, check=True)
        subprocess.run(["git", "clean", "-fdq"], cwd=self.work, check=True)

    def test_agent_cannot_approve_the_plan(self):
        result = subprocess.run([sys.executable, "-c", f"import sys; sys.path.insert(0, {str(ROOT / 'scripts')!r}); import build; build.ask('ok?')"],
                                input="yes\n", capture_output=True, text=True)
        self.assertIn("your own terminal", result.stderr)


class RealProcess(unittest.TestCase):
    def test_agent_process_is_started_fed_and_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            bin_dir, work = Path(tmp) / "bin", Path(tmp) / "work"
            bin_dir.mkdir(), work.mkdir()
            subprocess.run(["git", "init", "-q", str(work)], check=True)
            fake = bin_dir / "codex"
            fake.write_text(f"#!{sys.executable}\nimport sys\na=sys.argv\nopen(a[a.index('-o')+1],'w').write(a[a.index('--sandbox')+1]+'|'+sys.stdin.read())\n")
            fake.chmod(0o755)
            old = os.environ["PATH"]
            os.environ["PATH"] = f"{bin_dir}{os.pathsep}{old}"
            try:
                run = build.Run(work, {"agent": "codex"})
                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(build.call_agent(run, "reviewer", "hello"), "read-only|hello")
                    self.assertEqual(build.call_agent(run, "developer", "hi", write=True), "workspace-write|hi")
                    fake.write_text(f"#!{sys.executable}\nimport sys\nsys.exit('usage limit reached')\n")
                    with self.assertRaisesRegex(build.Stop, "usage limit reached"):
                        build.call_agent(run, "developer", "hi")
            finally:
                os.environ["PATH"] = old


if __name__ == "__main__":
    unittest.main()
