# Claude Code setup

Read [plugin and integration setup](README-PLUGINS.md) for the selected tools and provider-specific Claude Code setup references. Then run the [integration test prompt](TESTING.md#integration-test-prompt) and pass its report to the [end-to-end pilot prompt](TESTING.md#pilot-prompt). Supply the target repo, canonical Notion page, search terms, and an optional Figma URL. Use Claude-specific setup commands; `codex mcp` configures Codex only. Missing tools/access must be reported, not assumed to work.

## Clone and open

```sh
git clone https://github.com/AkashPolineni/loop-engineering.git
cd loop-engineering
claude
```

Open Claude Code in this repository and trust it when prompted. Start a fresh session after cloning or changing agent files. Claude Code loads `CLAUDE.md`, subagents from `.claude/agents/`, and skills from `.claude/skills/`.

## Ten roles

Ask Claude Code to use a named subagent, for example: “Use `researcher` to inspect the payment flow; return evidence and open questions without changing files.” The main conversation coordinates work and synthesizes results.

- `researcher`: sources and repo evidence; only read/search and web research tools.
- `lead_orchestrator`: plans tasks and delegates to the named specialists; no file edits.
- `planner_scope_analyst`: writes scoped specifications and impact maps; read-only tools.
- `architect`: evaluates system-level options; read-only tools.
- `developer`: implements one human-approved task.
- `debugger`: reproduces and diagnoses; does not implement the fix.
- `tester`: runs agreed checks and records outcomes.
- `reviewer`: independent review; Bash is for read-only inspection such as `git diff`.
- `security_analyst`: assesses security risks; read-only tools.
- `code_push_developer`: prepares branch/commit and uses Git only for the destination/action the human directed.

Subagent tool allowlists restrict access to named Claude tools. Researcher, lead, and reviewer omit file-write tools. Debugger/tester have Bash to reproduce or run checks, and reviewer has it to read diffs; shell commands can have side effects, so their permissions still matter. Code-push has Git command access. The main session's actual permission policy still applies.

## Skills

Project skills load from `.claude/skills/<name>/SKILL.md`. Ask Claude Code to use a skill by name or allow it to select based on the description. Skills define reusable workflows. Each Claude subagent preloads its primary skill through `skills:` in frontmatter. Matching copies are in `.agents/skills/` for Codex; edit the `.agents/skills/` copy, then run `python3 scripts/sync_skills.py`. See `ROLE-SKILL-MAP.md`.

The shared concise-communication skill is available when a task needs to compress long logs or handoffs; it is not loaded into every role.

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

## First run

1. Give the coordinator the problem, acceptance criteria, and constraints.
2. Ask the researcher for evidence when requirements or facts are unclear.
3. Ask the lead/orchestrator for a small task plan; you choose scope and tradeoffs.
4. Assign one developer per write scope; use debugger and tester as needed.
5. Ask the reviewer to inspect the completed diff independently.
6. Direct code-push developer to a named branch and explicitly approve remote push/merge/deployment actions.

Official docs: [Claude Code subagents and tool restrictions](https://code.claude.com/docs/en/sub-agents), [skills](https://code.claude.com/docs/en/skills).
