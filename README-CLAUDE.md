# Claude Code setup

To have a program run the whole build, follow [How to use it](README.md#how-to-use-it). This page is for working in a normal Claude Code chat.

To add the chat setup to your own project, clone this repo next to it, open Claude Code in your project, and ask:

> Copy `CLAUDE.md`, `AGENTS.md`, `HANDOFFS.md`, `.claude/` and `scripts/loop.py` from `../loop-engineering` into this repo. Merge with anything already here; don't overwrite it. Show me the changes.

Then start a new session. To try this repo itself:

```sh
git clone https://github.com/AkashPolineni/loop-engineering.git
cd loop-engineering
claude
```

Trust the folder when asked, and start a fresh session after changing agent, skill or hook files. Claude Code loads `CLAUDE.md` (which imports `AGENTS.md`), `.claude/agents/`, `.claude/skills/` and `.claude/settings.json`.

## Roles and skills

Your main chat coordinates. Ask for a role by name, for example: "Use `researcher` to inspect the payment flow; return evidence without changing files." The [team guide](README.md#pick-a-team-for-your-product) shows which roles suit which product, and [Changing Loop Engineering](MAINTAINERS.md#roles-and-skills) lists what each one does.

Each role's `tools:` line limits what it can use. Only `developer` has the file-editing tools. `debugger`, `tester`, `reviewer` and `code_push_developer` have Bash, which can also change files, so your permission prompts still matter.

## Loop gate

`.claude/settings.json` runs `scripts/loop.py` whenever Claude tries to finish. With no active task it does nothing. During a task it sends failures back until the work passes or a limit is reached.

After you agree on scope, ask Claude to start a task, or run it yourself:

```sh
python3 scripts/loop.py start --goal "Add CSV export" \
  --check "npm test" --check "npm run build" \
  --protect tests/acceptance --protect package.json
```

| When Claude tries to finish | What the gate does |
| --- | --- |
| A check fails | Returns the error for a focused fix |
| The same error comes back | Requires the debugger to find a different cause first |
| The same error survives three fixes, or the feature uses eight | Stops and asks for a report with evidence and options |
| Same error and no file changed, or 30 minutes passed | Stops early with the same report |
| Checks pass | Requires a `reviewer` verdict on the current code |
| Checks pass and the reviewer returns `ready` | Marks the task done |
| Claude ends with `Status: blocked` or `Status: needs human decision` | Pauses for you; the task stays active |

`start` options: `--dir <worktree>` when work happens in a task worktree, `--minutes <n>` for a different limit. Use `python3 scripts/loop.py status` to see progress and `cancel` to end a task. Logs are in `.git/loop/`.

Requirements and limits:

- Needs Git and Python 3 on macOS or Linux. Keep all checks under 10 minutes in total.
- One task per repository at a time.
- "Same error" means matching output, ignoring timings and temp paths. An error whose text changes counts as new, up to the feature limit.
- The time limit is checked when Claude tries to finish; it does not interrupt work in progress.
- Locking catches changes to listed files. Lock whatever defines your checks, such as `package.json`. It is a guardrail, not a security boundary: an agent with shell access could still alter the gate or its state.
- Passing checks show the code meets those checks, not that the product is right. For AI or data work, make a check that compares results with known answers and fails below your agreed threshold.
- To use it in another repo, copy `scripts/loop.py` and merge `.claude/settings.json`. Review both first; hooks run commands on your computer.

Official docs: [subagents](https://code.claude.com/docs/en/sub-agents), [skills](https://code.claude.com/docs/en/skills), [hooks](https://code.claude.com/docs/en/hooks).
