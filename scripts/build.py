#!/usr/bin/env python3
"""Build a product from an idea, with this program in charge instead of the agent.

  python3 loop-engineering/scripts/build.py "a two-player tank game" --agent codex
  python3 loop-engineering/scripts/build.py --brief brief.md --limit "no paid API"
  python3 loop-engineering/scripts/build.py --resume

Run it in your own terminal, inside the product's folder. It starts a fresh agent
for each step, runs the checks itself, and moves on only when they pass:

  plan -> audit against your words -> you approve -> for each feature:
  write tests -> tests must fail -> build -> checks -> review -> you try it
  -> final check of the whole product against your words
  -> walkthrough with an architecture diagram -> pull request, which you merge

Plugins in the plan must be connected and working before anything is built.

You can stop at any time and use --resume.
"""
import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plugins
from loop import FIXES_PER_FAILURE, FIXES_PER_FEATURE, file_hash, git, repo_files, run_check, same_error_key

LOOP_HOME = Path(__file__).resolve().parent.parent
AGENT_SECONDS = 45 * 60
CHECK_SECONDS = 10 * 60
IGNORE = "node_modules/\n.venv/\n__pycache__/\ndist/\nbuild/\n.DS_Store\n.env\n"


class Stop(Exception):
    """Stop cleanly; the saved state can be resumed."""


# ---------- talking to the human ----------

def say(text=""):
    print(text, flush=True)


def ask(question):
    if not sys.stdin.isatty():
        raise Stop("Your approval is needed. Run this in your own terminal, not through an agent.")
    try:
        return input(question + "\n> ").strip()
    except EOFError:
        raise Stop("No answer given.")


def is_yes(text):
    return text.lower() in ("y", "yes", "ok", "good")


# ---------- talking to agents ----------

def agent_command(agent, write, out, servers=()):
    extra = plugins.access_flags(agent, servers)
    if agent == "codex":
        return ["codex", "exec", "--sandbox", "workspace-write" if write else "read-only", "-o", str(out), *extra, "-"]
    # Claude gets no shell: this program runs setup and checks.
    if write:
        return ["claude", "-p", "--tools", "Read,Glob,Grep,Edit,Write", "--permission-mode", "acceptEdits", *extra]
    return ["claude", "-p", "--tools", "Read,Glob,Grep", *extra]


def allowed_plugins(run, role):
    """Record keepers get Notion and Linear; builders get everything else."""
    ready = run.state["plugins"]
    if role == "record keeper":
        return {n: p for n, p in ready.items() if n in plugins.RECORDS}
    if role in ("tester", "developer", "debugger", "reviewer"):
        return {n: p for n, p in ready.items() if n not in plugins.RECORDS}
    return {}


def call_agent(run, role, prompt, write=False, servers=None):
    """Run one fresh agent session and return its final message."""
    if servers is None:
        mine = allowed_plugins(run, role)
        servers = [p["server"] for p in mine.values()]
        if mine:
            prompt += "\n\nConnected plugins you may use for this step:\n" + "\n".join(f"- {n}: {p['use']}" for n, p in mine.items())
    logs = run.folder / "agents"
    logs.mkdir(parents=True, exist_ok=True)
    stem = f"{len(list(logs.glob('*.prompt.txt'))) + 1:03d}-{role.replace(' ', '-')}"
    out = logs / f"{stem}.final.txt"
    (logs / f"{stem}.prompt.txt").write_text(prompt)
    say(f"  [{time.strftime('%H:%M')}] {role} working...")
    try:
        with open(logs / f"{stem}.log.txt", "w") as err:
            done = subprocess.run(agent_command(run.state["agent"], write, out, servers), input=prompt, text=True,
                                  cwd=run.work, stdout=subprocess.PIPE, stderr=err, timeout=AGENT_SECONDS)
    except FileNotFoundError:
        raise Stop(f"`{run.state['agent']}` is not installed or not on your PATH.")
    except subprocess.TimeoutExpired:
        raise Stop(f"The {role} ran for {AGENT_SECONDS // 60} minutes without finishing.")
    if done.returncode != 0:
        tail = ((logs / f"{stem}.log.txt").read_text() + done.stdout).strip()[-600:]
        raise Stop(f"The {role} could not run (sign-in or usage limit?):\n{tail}")
    text = out.read_text() if out.exists() else done.stdout
    out.write_text(text)
    return text


def find_json(text, key):
    decoder = json.JSONDecoder()
    for match in re.finditer(r"\{", text):
        try:
            value, _ = decoder.raw_decode(text, match.start())
        except ValueError:
            continue
        if isinstance(value, dict) and key in value:
            return value
    return None


def ask_json(run, role, prompt, key, **options):
    for extra in ("", f"\n\nYour last reply had no valid JSON object with `{key}`. Reply with that JSON only."):
        value = find_json(call_agent(run, role, prompt + extra, **options), key)
        if value:
            return value
    raise Stop(f"The {role} did not return a usable answer twice.")


def skill(name):
    """Skills go into the prompt, so an agent cannot skip loading them."""
    path = LOOP_HOME / ".agents/skills" / name / "SKILL.md"
    return "\n\nHow to work:\n" + path.read_text().split("---", 2)[-1].strip() if path.exists() else ""


# ---------- the run ----------

class Run:
    def __init__(self, work, state=None):
        self.work = Path(work)
        git_dir = git(work, "rev-parse", "--git-dir").decode().strip()
        self.folder = (self.work / git_dir).resolve() / "loop-build"
        self.path = self.folder / "state.json"
        self.state = state or json.loads(self.path.read_text())
        for key, value in dict(plugins={}, tickets={}, use=[], finish=[], home=None).items():
            self.state.setdefault(key, value)  # builds started by an older version

    def save(self):
        self.folder.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.state, indent=2))
        tmp.replace(self.path)

    def source(self):
        text = "THE HUMAN'S OWN WORDS (this outranks every summary, plan or comment):\n<<<\n" + self.state["words"] + "\n>>>"
        if self.state["limits"]:
            text += "\nLimits they set:\n" + "\n".join("- " + x for x in self.state["limits"])
        if self.state["notes"]:
            text += "\nWhat they said since:\n" + "\n".join("- " + x for x in self.state["notes"])
        return text

    def commit(self, message):
        git(self.work, "add", "-A")
        if git(self.work, "status", "--porcelain"):
            done = subprocess.run(["git", "-C", str(self.work), "commit", "-qm", message], capture_output=True, text=True)
            if done.returncode:
                raise Stop("Git could not commit:\n" + (done.stderr or done.stdout))
        return git(self.work, "rev-parse", "HEAD").decode().strip()


PLAN_FORMAT = """Reply with one JSON object:
{"summary": "...",
 "assumptions": ["..."],
 "conflicts": [{"limit": "...", "requirement": "R1", "options": ["..."]}],
 "plugins": [{"name": "context7", "use": "what this build needs it for"}],
 "setup": ["command that installs dependencies"],
 "requirements": [{"id": "R1", "text": "...", "quote": "exact words copied from the human", "proof": "check or human", "how": "how it will be proven"}],
 "features": [{"id": "F1", "title": "...", "requirements": ["R1"], "checks": ["command that exits 0 only when this feature works"]}]}"""


def squash(text):
    return re.sub(r"\s+", " ", text).strip().lower()


def plan_errors(plan, words):
    errors, reqs, feats = [], plan.get("requirements") or [], plan.get("features") or []
    ids = [r.get("id") for r in reqs]
    if not reqs or not feats:
        errors.append("The plan needs requirements and features.")
    if len(set(ids)) != len(ids) or len({f.get("id") for f in feats}) != len(feats):
        errors.append("IDs must be unique.")
    covered = {r for f in feats for r in f.get("requirements") or []}
    checked = {r for f in feats if f.get("checks") for r in f.get("requirements") or []}
    for r in reqs:
        if not r.get("quote") or squash(r["quote"]) not in squash(words):
            errors.append(f"{r.get('id')}: `quote` is not the human's exact words.")
        if r.get("id") not in covered:
            errors.append(f"{r.get('id')}: no feature delivers it.")
        if r.get("proof") not in ("check", "human"):
            errors.append(f"{r.get('id')}: `proof` must be check or human.")
        elif r["proof"] == "check" and r.get("id") not in checked:
            errors.append(f"{r.get('id')}: no feature has a check for it.")
    errors += [f"Unknown requirement {x}." for x in sorted(covered - set(ids), key=str)]
    for p in plan.get("plugins") or []:
        if not isinstance(p, dict) or not str(p.get("name", "")).strip() or not p.get("use"):
            errors.append("Each plugin needs a name and a use.")
    for f in feats:
        if not isinstance(f.get("checks"), list) or not all(isinstance(c, str) and c.strip() for c in f["checks"]):
            errors.append(f"{f.get('id')}: `checks` must be a list of commands.")
    return errors


def show_plan(plan, gaps):
    say("\n=== PLAN ===\n" + str(plan.get("summary", "")))
    for c in plan.get("conflicts") or []:
        say(f"\n!! CONFLICT: \"{c.get('limit')}\" gets in the way of {c.get('requirement')}. Options: {'; '.join(c.get('options') or [])}")
    for g in gaps:
        say(f"\n!! POSSIBLY MISSING: {g}")
    say("\nRequirements")
    for r in plan["requirements"]:
        who = "you check" if r["proof"] == "human" else "automatic"
        say(f"  {r['id']}  {r['text']}\n      your words: \"{r['quote']}\"\n      proof ({who}): {r.get('how', '')}")
    say("\nFeatures, in order")
    for f in plan["features"]:
        say(f"  {f['id']}  {f['title']}  ({', '.join(f['requirements'])})")
        for c in f["checks"]:
            say(f"      runs: {c}")
    for p in plan.get("plugins") or []:
        say(f"  plugin: {p['name']}, for {p['use']}")
    for c in plan.get("setup") or []:
        say(f"  setup runs: {c}")
    for a in plan.get("assumptions") or []:
        say(f"  assumes: {a}")


def make_plan(run):
    problem = ""
    while True:
        gaps = []
        for attempt in range(3):
            plan = ask_json(run, "planner", (
                f"{run.source()}\n\nPlan this product. Do not change any files.\n"
                "- List every requirement, including what KIND of thing it must be. If they ask for an agent, a game, an app or a model, that is itself a requirement.\n"
                "- Prove behaviour, not file contents. If the product must use an AI model, one check must fail when a real run makes no model calls. If results can be right or wrong, one check must compare them with known answers.\n"
                "- If a limit makes a requirement hard or impossible, do not quietly weaken the requirement. Put it in `conflicts` with options.\n"
                "- Put a small playable or usable version first, then add features. Use `human` proof for look, feel and fun.\n"
                f"- List a plugin only if this build truly needs it. Known: {', '.join(plugins.KNOWN)}. The human asked for: {', '.join(run.state['use']) or 'none'}. They must be connected before building starts.\n"
                "- Checks and setup must finish by themselves, need no input, and never start a long-running server.\n"
                f"{PLAN_FORMAT}{problem}{skill('planning-scope')}"), "requirements")
            errors = plan_errors(plan, run.state["words"] + "\n" + "\n".join(run.state["notes"]))
            if not errors:
                audit = ask_json(run, "auditor", (
                    f"{run.source()}\n\nAnother agent wrote this plan:\n{json.dumps(plan, indent=1)}\n\n"
                    "Read the human's words from scratch. Find anything they asked for that the plan misses, weakens or replaces with something easier, "
                    "any limit that conflicts with a requirement but is not listed, and any check that could pass without the requirement being met. "
                    'Do not add ideas of your own. Reply with JSON: {"gaps": ["..."]}. Use an empty list if there are none.'), "gaps")
                gaps = [str(g) for g in audit["gaps"]]
                if not gaps:
                    break
                errors = gaps
            problem = "\n\nYour previous plan:\n" + json.dumps(plan) + "\nFix these problems:\n- " + "\n- ".join(errors)
        else:
            if plan_errors(plan, run.state["words"] + "\n" + "\n".join(run.state["notes"])):
                raise Stop("The planner could not produce a valid plan:\n- " + "\n- ".join(errors))
        show_plan(plan, gaps)
        answer = ask("\nType yes to approve this plan and its commands, or say what to change.")
        if is_yes(answer):
            run.state.update(plan=plan, phase="connect")
            return run.save()
        if answer:
            run.state["notes"].append(answer)
            run.save()
        problem = "\n\nYour previous plan:\n" + json.dumps(plan) + "\nThe human wants changes. Their latest words are above."


def connect_plugins(run):
    """Nothing is built until every planned plugin works, or the human drops it."""
    wanted = {p["name"].strip().lower(): p["use"] for p in run.state["plan"].get("plugins") or []}
    for name in run.state["use"]:
        wanted.setdefault(name, plugins.KNOWN.get(name, ("what you asked for",))[0])
    if wanted:
        say("\n=== Connect plugins ===")
    for name, use in wanted.items():
        while name not in run.state["plugins"]:
            server = plugins.connected(run.state["agent"], name, run.work)
            if server:
                test = ask_json(run, "plugin checker", (
                    f"Make one harmless read with the `{server}` plugin's own tools, such as listing or searching. Change nothing. "
                    'Reply with JSON: {"works": true or false, "evidence": "what the tool returned, or the error"}'), "works", servers=[server])
                if test["works"] is True:
                    run.state["plugins"][name] = dict(server=server, use=use)
                    run.save()
                    say(f"  {name}: connected. {test.get('evidence', '')}")
                    break
                say(f"  {name}: set up, but the test read failed. {test.get('evidence', '')}")
            commands = plugins.connect_commands(run.state["agent"], name)
            say(f"\n  {name} is not ready. The plan needs it for: {use}")
            for command in commands:
                say("    " + " ".join(command))
            how = "yes to run these now" if commands else "yes once you have connected it yourself"
            answer = ask(f"Type {how}, skip to build without {name}, or press Enter to stop.")
            if answer.lower() == "skip":
                run.state["notes"].append(f"Build without the {name} plugin.")
                run.save()
                break
            if not is_yes(answer):
                raise Stop(f"{name} is not connected.")
            for command in commands:
                subprocess.run(command, cwd=run.work)
    run.state["phase"] = "build"
    run.save()


def ticket(run, feature, status, evidence=""):
    """Linear mirrors the build. A failed update is reported but never stops the build."""
    if "linear" not in run.state["plugins"] or feature["id"] == "FINAL":
        return
    known = run.state["tickets"].get(feature["id"])
    try:
        result = ask_json(run, "record keeper", (
            f"Update Linear for the feature \"{feature['id']} {feature['title']}\" of \"{run.state['plan'].get('summary', '')}\".\n"
            + (f"Its ticket is {known}." if known else "Search for an existing ticket first. If there is none, open one with these acceptance checks: " + "; ".join(feature["checks"]))
            + f"\nMove it to the workspace's state that means: {status}. {evidence}\nTouch no other ticket. "
            'Reply with JSON: {"ticket": "ID or URL, or empty if it failed", "error": ""}'), "ticket")
    except Stop as problem:
        return say(f"  Linear was not updated: {problem}")
    if not result["ticket"]:
        return say(f"  Linear was not updated: {result.get('error', 'no reason given')}")
    run.state["tickets"][feature["id"]] = result["ticket"]
    run.save()
    say(f"  Linear: {result['ticket']} is {status}")


def run_commands(run, commands):
    """Return (command, output) for the first failure, or None."""
    for command in commands:
        code, output = run_check(command, run.work, CHECK_SECONDS)
        if code:
            return command, f"exit code {code}\n{output}"
    return None


def feature_text(run, feature):
    reqs = [r for r in run.state["plan"]["requirements"] if r["id"] in feature["requirements"]]
    return (f"{run.source()}\n\nCurrent feature: {feature['id']} {feature['title']}\nRequirements:\n"
            + "\n".join(f"- {r['id']}: {r['text']} (their words: \"{r['quote']}\"; proof: {r.get('how', '')})" for r in reqs)
            + "\nChecks this program will run:\n" + "\n".join("- " + c for c in feature["checks"])
            + "\nSetup it runs first:\n" + "\n".join("- " + c for c in run.state["plan"].get("setup") or ["none"]))


def write_tests(run, feature, cur):
    """Tests come from a separate agent, must fail first, and are then locked."""
    before = {n: file_hash(run.work / n) for n in repo_files(run.work)}
    note = ""
    for _ in range(2):
        call_agent(run, "tester", (
            f"{feature_text(run, feature)}\n\nWrite only the tests and fixtures these checks need. Do not build the feature. "
            "Test real behaviour, and make the checks fail until the feature works. Another agent will build it and cannot change your files."
            f"{note}{skill('testing')}"), write=True)
        restore_locked(run)
        run_commands(run, run.state["plan"].get("setup") or [])  # may fail before the project exists
        if run_commands(run, feature["checks"]):
            break
        note = "\n\nYour checks already pass, but the feature does not exist yet, so they prove nothing. Fix them."
    else:
        answer = ask(f"The checks for {feature['id']} pass before it is built, so they prove little. Type yes to go on anyway, or anything else to stop.")
        if not is_yes(answer):
            raise Stop(f"Weak checks for {feature['id']}.")
    lock_changes(run, feature, before)
    cur["stage"] = "build"
    run.save()


def update_tests(run, feature, cur):
    """After human feedback the old tests may be wrong, so let the tester revise them."""
    before = {n: file_hash(run.work / n) for n in repo_files(run.work)}
    call_agent(run, "tester", (
        f"{feature_text(run, feature)}\n\nThe human just said: {run.state['notes'][-1]}\n"
        "Update the tests only if this contradicts them or can be tested. Never weaken an unrelated test. Do not change the product."
        + skill("testing")), write=True)
    lock_changes(run, feature, before)
    cur["stage"] = "build"
    run.save()


def lock_changes(run, feature, before):
    manifests = {"package.json", "package-lock.json", "pyproject.toml", "requirements.txt", ".gitignore"}
    names = [n for n in repo_files(run.work) if file_hash(run.work / n) != before.get(n) and Path(n).name not in manifests]
    commit = run.commit(f"{feature['id']}: tests")
    for name in names:
        run.state["locked"][name] = dict(hash=file_hash(run.work / name), commit=commit)


def restore_locked(run):
    for name, lock in run.state["locked"].items():
        if file_hash(run.work / name) != lock["hash"]:
            git(run.work, "checkout", lock["commit"], "--", name)
            say(f"  Put back a locked test that an agent changed: {name}")


def record_failure(run, cur, name, output):
    """Count a failure. Past a limit, only the human can grant more tries."""
    key = same_error_key(name, output)
    cur["seen"][key] = cur["seen"].get(key, 0) + 1
    cur["failures"] += 1
    same, total = cur["seen"][key] - 1, cur["failures"] - 1
    cur["problem"] = f"`{name}` failed:\n{output[-6000:]}"
    cur["diagnose"] = same > 0
    run.save()
    say(f"  Failed: {name}  (this error {same}/{FIXES_PER_FAILURE} fixes, feature {total}/{FIXES_PER_FEATURE})")
    if same >= FIXES_PER_FAILURE or total >= FIXES_PER_FEATURE:
        say("\n" + output[-1500:])
        answer = ask("The loop is stuck. Say what to try next to allow more tries, or press Enter to stop here.")
        if not answer:
            raise Stop("Stopped at the fix limit.")
        run.state["notes"].append(answer)
        cur.update(seen={}, failures=0, diagnose=False, stage="retest")
        run.save()


def review(run, base, scope):
    result = ask_json(run, "reviewer", (
        f"{scope}\n\nYou did not build this. Review the actual files, and `git diff {base}` if you can run it. Do not change anything. "
        "Judge it against the human's own words, not the plan or code comments. Look for a requirement met only on paper, "
        "faked or hard-coded results, checks that prove nothing, and broken behaviour.\n"
        'Reply with JSON: {"verdict": "ready" or "changes_required", "findings": ["file:line, what is wrong, why it matters"], '
        '"requirements": {"R1": "met, not met or cannot tell, with evidence"}}' + skill("review")), "verdict")
    bad = [f"{k}: {v}" for k, v in (result.get("requirements") or {}).items() if str(v).lower().startswith("not met")]
    if result["verdict"] == "ready" and not bad:
        return None
    return "\n".join(map(str, (result.get("findings") or []) + bad)) or "The reviewer gave no reason."


def build_feature(run, feature, earlier_checks):
    cur = run.state["current"]
    if cur["stage"] == "tests":
        write_tests(run, feature, cur)
    while True:
        if cur["stage"] == "retest":
            update_tests(run, feature, cur)
        if cur["stage"] == "build":
            cause = ""
            if cur.get("diagnose"):
                cause = "\n\nDiagnosis from a debugger:\n" + call_agent(run, "debugger", (
                    f"{feature_text(run, feature)}\n\nThe last fix did not work.\n{cur['problem']}\n\n"
                    "Find the real cause, with evidence from the files. Rule out the obvious explanation first. Do not change anything." + skill("debugging")))
            call_agent(run, "developer", (
                f"{feature_text(run, feature)}\n\n"
                + (f"Fix this problem with one focused change:\n{cur['problem']}{cause}" if cur.get("problem") else "Build this feature completely. No placeholders, stubs or faked results.")
                + "\nDo not edit these locked files: " + (", ".join(run.state["locked"]) or "none")
                + ". If a requirement cannot be met within the limits, say so plainly instead of building something easier." + skill("implementation")), write=True)
            restore_locked(run)
            cur["stage"] = "check"
            run.save()
        if cur["stage"] == "check":
            say("  Running checks...")
            failure = run_commands(run, (run.state["plan"].get("setup") or []) + feature["checks"] + earlier_checks)
            if not failure:
                findings = review(run, cur["base"], feature_text(run, feature))
                failure = ("review", findings) if findings else None
            cur["stage"] = "build" if failure else "human"
            run.save()
            if failure:
                record_failure(run, cur, *failure)
                continue
        commit = run.commit(f"{feature['id']}: {feature['title']}")
        if cur.get("ticket") != "review":
            ticket(run, feature, "in review", f"Add a comment: checks and agent review pass at commit {commit[:10]}, waiting for the human.")
            cur["ticket"] = "review"
            run.save()
        answer = ask(f"\n{feature['id']} {feature['title']}: checks and review pass. Try it yourself now.\nType yes if it is right, or say what is wrong.")
        if is_yes(answer):
            return ticket(run, feature, "done", "The human tried it and approved it.")
        if answer:
            ticket(run, feature, "in progress", "Add the human's comment: " + answer)
            cur["ticket"] = "progress"
            # Your doubt is a blocker, with fresh tries to fix it.
            run.state["notes"].append(answer)
            cur.update(stage="retest", problem="The human tried it and said: " + answer, seen={}, failures=0, diagnose=False)
            run.save()


def new_current(run, stage="tests"):
    return dict(stage=stage, base=git(run.work, "rev-parse", "HEAD").decode().strip(), seen={}, failures=0, problem="", diagnose=False)


def drive(run):
    if run.state["phase"] == "plan":
        make_plan(run)
    if run.state["phase"] == "connect":
        connect_plugins(run)
    if run.state["phase"] == "finish":
        return finish(run)
    plan = run.state["plan"]
    checks = []
    for feature in plan["features"]:
        if feature["id"] not in run.state["done"]:
            say(f"\n=== {feature['id']} {feature['title']} ===")
            if not run.state["current"]:
                run.state["current"] = new_current(run)
                run.save()
                ticket(run, feature, "in progress")
            build_feature(run, feature, checks)
            run.state["done"].append(feature["id"])
            run.state["current"] = None
            run.save()
        checks += feature["checks"]
    say("\n=== Final check of the whole product ===")
    everything = dict(id="FINAL", title="Whole product", requirements=[r["id"] for r in plan["requirements"]], checks=checks)
    if not run.state["current"]:
        run.state["current"] = new_current(run, "check")
        run.state["current"]["base"] = run.state["base"]
        run.save()
    build_feature(run, everything, [])
    for r in plan["requirements"]:
        if r["proof"] == "human" and r["id"] not in run.state["confirmed"]:
            while not is_yes(answer := ask(f"{r['id']} {r['text']}\nYour words: \"{r['quote']}\". Is this true of what you just tried? yes, or what is wrong")):
                if answer:
                    run.state["notes"].append(answer)
                    run.state["current"] = new_current(run, "retest")
                    run.state["current"].update(base=run.state["base"], problem=f"{r['id']} is not met. The human said: {answer}")
                    run.save()
                    build_feature(run, everything, [])
            run.state["confirmed"].append(r["id"])
            run.save()
    run.state.update(phase="finish", current=None)
    run.save()
    finish(run)


WALKTHROUGH = "docs/WALKTHROUGH.md"


def stages(run):
    """The real build history, from Git rather than from an agent's memory."""
    log = git(run.work, "log", "--reverse", "--format=%h %s", f"{run.state['base']}..HEAD").decode().strip()
    return log or "(no commits)"


def walkthrough_errors(run):
    path = run.work / WALKTHROUGH
    if not path.is_file():
        return [f"{WALKTHROUGH} was not written."]
    text = path.read_text()
    errors = [] if "```mermaid" in text else ["There is no Mermaid architecture diagram."]
    for name in sorted(set(re.findall(r"`([\w.-]+(?:/[\w.-]+)+\.\w+)(?::\d+)?`", text))):
        if not (run.work / name).exists():
            errors.append(f"It mentions `{name}`, which does not exist.")
    return errors


def write_walkthrough(run):
    run.commit("Save work before the walkthrough")
    problem = ""
    for _ in range(2):
        call_agent(run, "explainer", (
            f"{run.source()}\n\nThe product is built. Write {WALKTHROUGH} so the human can explain it to someone else without help. Read the real files first. Plain language.\n"
            "1. What it does and who it is for.\n2. Architecture: one ```mermaid flowchart of the real parts and how data moves between them, then one line per part with its file path in backticks from the project root.\n"
            "3. One normal case and one failure case, traced through the actual functions.\n4. Build stages: a table made only from the Git history below.\n"
            "5. Main decisions and what was given up.\n6. Known limits. Do not hide any.\n7. Ten questions an interviewer might ask, without answers, so the human can practise.\n"
            f"Change no other file.\n\nGit history:\n{stages(run)}{problem}"), write=True)
        path = run.work / WALKTHROUGH
        text = path.read_text() if path.is_file() else None
        git(run.work, "reset", "-q", "--hard")  # keep only the walkthrough; all else is committed
        git(run.work, "clean", "-fdq")
        if text is not None:
            path.parent.mkdir(exist_ok=True)
            path.write_text(text)
        errors = walkthrough_errors(run)
        if not errors:
            break
        problem = "\n\nFix these problems in your last version:\n- " + "\n- ".join(errors)
    else:
        if not (run.work / WALKTHROUGH).is_file():
            raise Stop("The walkthrough was not written.")
        say("  The walkthrough still has problems, so read it with care:\n  - " + "\n  - ".join(errors))
    run.commit("Add walkthrough")


def publish_notion(run):
    if "notion" not in run.state["plugins"]:
        return
    result = ask_json(run, "record keeper", (
        f"Put this project in Notion. Product: {run.state['plan'].get('summary', '')}\n"
        f"Search for its existing project page. If there is one, update only its Architecture and Build stages sections. If not, create one private page.\n"
        f"Read {WALKTHROUGH} and include: what the product is and who it is for, the architecture diagram as a Mermaid code block, the parts, the build stages table, and known limits. "
        "Do not add task lists, secrets or anything that is not in that file.\n"
        'Reply with JSON: {"page": "URL, or empty if it failed", "error": ""}'), "page")
    if not result["page"]:
        raise Stop(f"Notion was not updated: {result.get('error', 'no reason given')}")
    say(f"  Notion page: {result['page']}")


def open_pull_request(run):
    """Push only after a yes. Merging is always left to the human."""
    branch, home = run.state["branch"], run.state["home"]
    def sh(*command):
        done = subprocess.run(command, cwd=run.work, capture_output=True, text=True)
        if done.returncode:
            raise Stop(f"`{' '.join(command[:3])}` failed:\n{(done.stderr or done.stdout).strip()[-600:]}")
        return done.stdout.strip()
    if not home:
        return say(f"  Your work is on the local branch {branch}.")
    if not git(run.work, "remote").split():
        name = re.sub(r"[^A-Za-z0-9._-]+", "-", run.work.name)
        if not is_yes(ask(f"This project is not on GitHub. Type yes to create a private repo called {name} and open a pull request, or press Enter to keep it on your computer.")):
            return say(f"  Kept locally. To accept the work yourself: git switch {home} && git merge {branch}")
        sh("gh", "repo", "create", name, "--private", "--source", ".", "--remote", "origin")
    elif not is_yes(ask(f"Type yes to push {branch} to {sh('git', 'remote', 'get-url', 'origin')} and open a pull request, or press Enter to keep it on your computer.")):
        return say("  Kept locally. Nothing was pushed.")
    if not sh("git", "ls-remote", "--heads", "origin", home):
        sh("git", "push", "origin", home)
    sh("git", "push", "-u", "origin", branch)
    body = f"Built with Loop Engineering. See {WALKTHROUGH} for the architecture and limits.\n\nBuild stages:\n```\n{stages(run)}\n```"
    url = sh("gh", "pr", "create", "--base", home, "--head", branch, "--title", run.state["plan"].get("summary", "Loop build")[:70], "--body", body)
    say(f"  Pull request: {url}\n  It is not merged. Read it, then merge it yourself.")


def finish(run):
    say("\n=== Finish ===")
    for name, step in (("walkthrough", write_walkthrough), ("notion", publish_notion), ("pull request", open_pull_request)):
        if name not in run.state["finish"]:
            step(run)
            run.state["finish"].append(name)
            run.save()
    run.state["phase"] = "done"
    run.save()
    say(f"\nDONE. Read {WALKTHROUGH}, then explain the product out loud without it.\nPrompts and replies: {run.folder}/agents")


def begin(args):
    work = Path.cwd()
    inside = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    if inside.returncode:
        if any(p.name != ".DS_Store" and p.resolve() != Path(args.brief or "").resolve() for p in work.iterdir()):
            raise Stop("This folder has files but no Git history. Run `git init`, commit them, then try again.")
        subprocess.run(["git", "init", "-q", "-b", "main"], check=True)
    else:
        work = Path(inside.stdout.strip())
    if work == LOOP_HOME:
        raise Stop("Run this inside your product's folder, not inside loop-engineering.")
    words = "\n".join(x for x in (args.idea, Path(args.brief).read_text() if args.brief else "") if x)
    if not words.strip():
        raise Stop("Describe the product, or pass --brief.")
    if not inside.returncode and git(work, "status", "--porcelain"):
        raise Stop("Commit or stash your changes first, so the loop's work stays separate.")
    if not (work / ".gitignore").exists():
        (work / ".gitignore").write_text(IGNORE)
    branch = "loop/build-" + time.strftime("%Y%m%d-%H%M%S")
    state = dict(phase="plan", agent=args.agent, words=words, limits=args.limit, notes=[], plan=None, done=[], locked={},
                 confirmed=[], current=None, branch=branch, base=None,
                 use=[n.strip().lower() for n in args.use])
    run = Run(work, state)
    if run.path.exists() and json.loads(run.path.read_text())["phase"] != "done" and not args.new:
        raise Stop("An unfinished build exists here. Use --resume, or --new to start over.")
    state["base"] = run.commit("Start loop build")
    state["home"] = git(work, "branch", "--show-current").decode().strip() or None
    subprocess.run(["git", "-C", str(work), "switch", "-qc", branch], check=True)
    run.save()
    return run


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("idea", nargs="?", default="")
    p.add_argument("--brief", help="file with the full brief, such as a hackathon problem statement")
    p.add_argument("--limit", action="append", default=[], help="something you will not allow, such as a budget; repeatable")
    p.add_argument("--use", action="append", default=[], help="plugin this build must use, such as notion or linear; repeatable")
    p.add_argument("--agent", choices=["codex", "claude"], default="codex")
    p.add_argument("--resume", action="store_true")
    p.add_argument("--new", action="store_true", help="start over instead of resuming")
    args = p.parse_args()
    try:
        if args.resume:
            work = Path(git(".", "rev-parse", "--show-toplevel").decode().strip())
            run = Run(work)
            branch = git(work, "branch", "--show-current").decode().strip()
            if branch != run.state["branch"]:
                raise Stop(f"Switch to {run.state['branch']} first.")
        else:
            run = begin(args)
        drive(run)
    except Stop as stop:
        sys.exit(f"\nSTOPPED: {stop}\nIf a build had started, continue with --resume.")
    except KeyboardInterrupt:
        sys.exit("\nStopped. Continue with --resume.")
    except (OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"\nSTOPPED: {error}")


if __name__ == "__main__":
    main()
