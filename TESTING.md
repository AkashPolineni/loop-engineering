# Testing Loop Engineering

## Automated tests

```sh
python3 -m unittest discover -s tests
python3 scripts/sync_skills.py --check
```

These use simulated hook input and stand-in agents in temporary Git repos. They do not start a real agent, so use the trials below as well.

## Try the build runner

In an empty folder, run `python3 ../loop-engineering/scripts/build.py "a browser game where you dodge falling blocks"`. Check that the plan quotes your words, you were asked to approve it, and each feature waited for you. Then type a complaint after the first feature and check that it gets fixed.

## Try the loop

Use a small project with a test command that already passes. In a fresh Claude Code session at its root, paste:

```text
Run a small trial of the loop.

1. Tell me which loop roles, skills and hooks this session has actually loaded. Don't guess from files.
2. Propose one small feature, its acceptance criteria, the check command, and the files to lock. Wait for my approval.
3. Start the loop gate, then build it.
4. When it ends, show me `python3 scripts/loop.py status`, the loop log, and what the reviewer found.
Don't commit, push or change anything outside this project.
```

Then confirm each of these yourself:

- [ ] Claude asked you to approve the start command.
- [ ] A failing check sent Claude back to work instead of finishing.
- [ ] The reviewer ran before the task was marked done.
- [ ] You opened the result and it does what you asked.
- [ ] With no active task, Claude finishes normally.

To see a failure handled, ask for a feature whose locked test can't pass, and check that Claude stops with a report.

Test an [integration](README-PLUGINS.md) only when your task needs it: ask for one real read, such as "list my Linear teams". Being signed in is not proof that it works.
