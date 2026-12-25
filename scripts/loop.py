#!/usr/bin/env python3
"""Loop gate: keeps Claude Code working until agreed checks and review pass.

Commands (run from anywhere in the repo):
  start   lock the agreed checks and begin a task
  status  show the current task
  cancel  end the current task without passing it

Called by .claude/settings.json, not by hand:
  hook-stop      runs when the main session tries to finish
  hook-reviewer  records the reviewer subagent's verdict

With no active task, both hooks do nothing. One task per repository at a time.
State and logs live in <git common dir>/loop, so they are never committed.
"""
import argparse
import hashlib
import json
import os
import re
import signal
import subprocess
import sys
import time
from pathlib import Path

FIXES_PER_FAILURE = 3
FIXES_PER_FEATURE = 8
MINUTES = 30
CHECK_SECONDS = 600  # total for all checks; keep below the hook timeout in settings.json
OUTPUT_CHARS = 4000

STATUS_LINE = re.compile(
    r"^[\s>*_#-]*status[\s*_`]*:[\s*_`]*"
    r"(ready|changes[_ ]required|blocked|needs[_ ]human[_ ]decision)\b",
    re.I | re.M,
)


def git(cwd, *args):
    return subprocess.run(
        ["git", "-C", str(cwd), *args], capture_output=True, check=True
    ).stdout


def state_dir(cwd):
    common = git(cwd, "rev-parse", "--git-common-dir").decode().strip()
    return (Path(cwd) / common).resolve() / "loop"


def load(folder):
    path = folder / "task.json"
    return json.loads(path.read_text()) if path.exists() else None


def save(folder, task):
    folder.mkdir(parents=True, exist_ok=True)
    tmp = folder / "task.json.tmp"
    tmp.write_text(json.dumps(task, indent=2))
    tmp.replace(folder / "task.json")


def log(folder, event, **details):
    folder.mkdir(parents=True, exist_ok=True)
    row = {"time": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "event": event, **details}
    with open(folder / "log.jsonl", "a") as f:
        f.write(json.dumps(row) + "\n")


def file_hash(path):
    if path.is_symlink():
        return "link:" + os.readlink(path)
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else "missing"


def repo_files(work, *paths):
    out = git(work, "ls-files", "-co", "--exclude-standard", "-z", "--", *paths)
    names = {os.fsdecode(p) for p in out.split(b"\0") if p}
    return sorted(n for n in names if "__pycache__" not in n and not n.endswith(".DS_Store"))


def fingerprint(work):
    """Hash of every non-ignored file: changes whenever the code changes."""
    digest = hashlib.sha256()
    for name in repo_files(work):
        digest.update(f"{name}\0{file_hash(Path(work) / name)}\0".encode("utf-8", "replace"))
    return digest.hexdigest()


def protected_hashes(work, paths):
    if not paths:
        return {}
    return {name: file_hash(Path(work) / name) for name in repo_files(work, *paths)}


def same_error_key(name, output):
    """Identify a failure by its text, ignoring timings, addresses and temp paths."""
    text = re.sub(r"\x1b\[[0-9;]*m", "", output)
    text = re.sub(r"0x[0-9a-fA-F]+", "ADDR", text)
    text = re.sub(r"\d{4}-\d\d-\d\d[T ]\d\d:\d\d:\d\d\S*", "TIME", text)
    text = re.sub(r"\b\d+(\.\d+)?\s?(ms|s|sec|secs|seconds?)\b", "TIME", text)
    text = re.sub(r"(/private)?(/tmp|/var/folders)/\S+", "TMP", text)
    return hashlib.sha256(f"{name}\0{text}".encode()).hexdigest()[:16]


def run_check(command, work, seconds):
    proc = subprocess.Popen(
        command, shell=True, cwd=work, stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True,
    )
    try:
        out, _ = proc.communicate(timeout=max(1, seconds))
        return proc.returncode, out.decode("utf-8", "replace")
    except subprocess.TimeoutExpired:
        os.killpg(proc.pid, signal.SIGKILL)
        out, _ = proc.communicate()
        return -1, out.decode("utf-8", "replace") + "\nCheck timed out."


def find_failure(task):
    """Return (name, output) for the first failing check, or None."""
    now = protected_hashes(task["work"], task["protect"])
    before = task["protected"]
    changed = sorted(n for n in now.keys() | before.keys() if now.get(n) != before.get(n))
    if changed:
        return "protected files", (
            "These files were locked when the task started and have changed:\n"
            + "\n".join(changed)
            + "\nRestore them. If they really must change, ask the human."
        )
    deadline = time.time() + CHECK_SECONDS
    for command in task["checks"]:
        code, output = run_check(command, task["work"], deadline - time.time())
        if code != 0:
            return command, f"exit code {code}\n{output}"
    return None


def allow(message=None):
    if message:
        print(json.dumps({"systemMessage": message}))


def block(reason):
    print(json.dumps({"decision": "block", "reason": reason}))


def give_up(folder, task, why):
    """End the task, but ask for one final report."""
    task["state"] = "stopped"
    task["stop_reason"] = why
    save(folder, task)
    log(folder, "stopped", reason=why, failures=task["failures"])
    block(
        f"Loop gate: stop fixing. {why}\n"
        "Do not edit any more files. Report to the human now: what passes, what still "
        "fails with the exact error, what each try changed, the most likely cause, and "
        f"two or three options. Evidence: {folder}/log.jsonl and {folder}/last_failure.log"
    )


def record_failure(folder, task, code, name, output):
    key = same_error_key(name, output)
    no_edit = task["last_key"] == key and task["last_code"] == code
    code = fingerprint(task["work"])  # again, because checks may write files
    task["seen"][key] = task["seen"].get(key, 0) + 1
    task["failures"] += 1
    task["last_key"], task["last_code"] = key, code
    fixes, total = task["seen"][key] - 1, task["failures"] - 1
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "last_failure.log").write_text(f"{name}\n{output}")
    log(folder, "failed", check=name, key=key, fixes_for_this_error=fixes, fixes_total=total)

    if no_edit:
        return give_up(folder, task, f"`{name}` fails with the same error and no file changed since the last try.")
    if fixes >= FIXES_PER_FAILURE:
        return give_up(folder, task, f"`{name}` still fails with the same error after {fixes} fixes.")
    if total >= FIXES_PER_FEATURE:
        return give_up(folder, task, f"The feature has used all {total} fixes.")

    if fixes == 0:
        step = "Read the error, find the cause, and make one focused fix."
    elif fixes == 1:
        step = ("The last fix did not change this error. Have the `debugger` subagent find a "
                "different cause, with evidence, before you edit anything.")
    else:
        step = "Last try for this error. Use the debugger's evidence and take a different approach."
    save(folder, task)
    block(
        f"Loop gate: `{name}` failed. Fixes used: {fixes}/{FIXES_PER_FAILURE} for this error, "
        f"{total}/{FIXES_PER_FEATURE} for the feature.\n{step}\n"
        "Do not weaken checks. If you need the human, end your reply with "
        "`Status: blocked` or `Status: needs human decision`.\n\n"
        f"Output (end):\n{output[-OUTPUT_CHARS:]}"
    )


def hook_stop(data, folder, task):
    busy = {"subagent", "teammate", "workflow"}
    finished = {"completed", "failed", "killed", "stopped", "cancelled"}
    for item in data.get("background_tasks") or []:
        if item.get("type") in busy and item.get("status") not in finished:
            return allow()  # a worker is still running; its result resumes the session

    verdicts = STATUS_LINE.findall(data.get("last_assistant_message") or "")
    if verdicts and verdicts[-1].lower().replace("_", " ") in ("blocked", "needs human decision"):
        log(folder, "waiting_for_human", status=verdicts[-1])
        return allow("Loop gate: paused for your decision. The task is still active.")

    code = fingerprint(task["work"])
    # Nothing was edited since the task started or since the last check: this is
    # an ordinary conversation turn, not an attempt to finish.
    if code == task["last_code"] and not data.get("stop_hook_active"):
        return allow()

    if time.time() - task["started"] > task["minutes"] * 60:
        return give_up(folder, task, f"The {task['minutes']}-minute limit has passed.")

    failure = find_failure(task)
    if failure:
        return record_failure(folder, task, code, *failure)

    review = task["review"] or {}
    if review.get("code") == code:
        if review["status"] == "ready":
            task["state"] = "done"
            save(folder, task)
            fixes = max(0, task["failures"] - 1)
            log(folder, "done", failures=task["failures"])
            return allow(f"Loop gate: done. Checks pass and the reviewer returned ready. Failed rounds after the first: {fixes}.")
        return record_failure(folder, task, code, "review", review["findings"])
    if task["review_asked"] == code:
        return record_failure(folder, task, code, "review", "The reviewer subagent has not returned a verdict on the current code.")
    task["review_asked"] = task["last_code"] = fingerprint(task["work"])
    task["last_key"] = None
    save(folder, task)
    log(folder, "review_requested")
    block(
        "Loop gate: checks pass. Now have the `reviewer` subagent review the change in "
        f"{task['work']} against the acceptance criteria. Its report must start with "
        "`Status: ready` or `Status: changes_required`. Any later edit needs a new review."
    )


def handback_text(path):
    """Newer Claude Code versions put the report in a SubagentHandback call."""
    text = ""
    try:
        for line in open(path, encoding="utf-8", errors="replace"):
            if "SubagentHandback" not in line:
                continue
            content = (json.loads(line).get("message") or {}).get("content")
            for part in content if isinstance(content, list) else []:
                if part.get("type") == "tool_use" and part.get("name") == "SubagentHandback":
                    text = str((part.get("input") or {}).get("message") or "")
    except (OSError, ValueError, TypeError, AttributeError):
        pass
    return text


def hook_reviewer(data, folder, task):
    report = data.get("last_assistant_message") or ""
    match = STATUS_LINE.search(report)
    if not match:
        report = handback_text(data.get("agent_transcript_path") or "")
        match = STATUS_LINE.search(report)
    if not match:
        if not data.get("stop_hook_active"):
            block("Start your report with `Status: ready` or `Status: changes_required`.")
        return
    status = match.group(1).lower().replace(" ", "_")
    if status not in ("ready", "changes_required"):
        return
    task["review"] = {"status": status, "code": fingerprint(task["work"]), "findings": report[-OUTPUT_CHARS:]}
    save(folder, task)
    log(folder, "reviewed", status=status)


def run_hook(handler):
    try:
        data = json.load(sys.stdin)
        root = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or "."
        folder = state_dir(root)
        task = load(folder)
        if task and task["state"] == "active":
            handler(data, folder, task)
    except Exception as error:  # a broken gate must not trap the session
        allow(f"Loop gate: error, so checks were NOT enforced this time: {error!r}")


def start(args):
    folder = state_dir(".")
    current = load(folder)
    if current and current["state"] == "active":
        sys.exit(f"A task is already active: {current['goal']}. Finish or cancel it first.")
    work = Path(git(args.dir, "rev-parse", "--show-toplevel").decode().strip())
    if state_dir(work) != folder:
        sys.exit("--dir must be a worktree of this repository.")
    protected = protected_hashes(work, args.protect)
    for path in args.protect:
        if not repo_files(work, path):
            sys.exit(f"--protect matches no files: {path}")
    save(folder, {
        "state": "active", "goal": args.goal, "work": str(work), "checks": args.check,
        "protect": args.protect, "protected": protected, "minutes": args.minutes,
        "started": time.time(), "failures": 0, "seen": {}, "last_key": None,
        "last_code": fingerprint(work), "review": None, "review_asked": None,
    })
    log(folder, "started", goal=args.goal, work=str(work), checks=args.check, protect=args.protect)
    print(f"Loop started in {work}\nChecks: {args.check}\nLocked files: {len(protected)}")


def status(_):
    folder = state_dir(".")
    task = load(folder)
    if not task:
        return print("No task.")
    print(f"{task['state']}: {task['goal']}\nworktree: {task['work']}\nchecks: {task['checks']}")
    print(f"failed rounds: {task['failures']}\nlog: {folder}/log.jsonl")
    if task.get("stop_reason"):
        print(f"stop reason: {task['stop_reason']}")


def cancel(_):
    folder = state_dir(".")
    task = load(folder)
    if not task or task["state"] != "active":
        sys.exit("No active task.")
    task["state"] = "cancelled"
    save(folder, task)
    log(folder, "cancelled")
    print("Loop cancelled.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("start")
    p.add_argument("--goal", required=True)
    p.add_argument("--check", action="append", required=True, help="shell command that must exit 0; repeatable")
    p.add_argument("--protect", action="append", default=[], help="file or folder the agent must not change; repeatable")
    p.add_argument("--dir", default=".", help="the task's worktree")
    p.add_argument("--minutes", type=float, default=MINUTES)
    p.set_defaults(run=start)
    sub.add_parser("status").set_defaults(run=status)
    sub.add_parser("cancel").set_defaults(run=cancel)
    sub.add_parser("hook-stop").set_defaults(run=lambda _: run_hook(hook_stop))
    sub.add_parser("hook-reviewer").set_defaults(run=lambda _: run_hook(hook_reviewer))
    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
