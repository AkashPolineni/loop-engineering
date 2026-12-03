# Claude Code setup

## Clone and open

```sh
git clone https://github.com/AkashPolineni/loop-engineering.git
cd loop-engineering
claude
```

Open Claude Code in this repository and trust it when prompted. Start a fresh session after cloning or changing agent files. Claude Code loads `CLAUDE.md`, subagents from `.claude/agents/`, and skills from `.claude/skills/`.

## Seven roles

Ask Claude Code to use a named subagent, for example: “Use `researcher` to inspect the payment flow; return evidence and open questions without changing files.” The main conversation coordinates work and synthesizes results. Role files define responsibilities and boundaries. Every result that moves between stages should use the required fields and role-specific evidence in [HANDOFFS.md](HANDOFFS.md).

- `researcher`: sources and repo evidence; only read/search and web research tools.
- `lead_orchestrator`: plans tasks and delegates to the named specialists; no file edits.
- `developer`: implements one human-approved task.
- `debugger`: reproduces and diagnoses; does not implement the fix.
- `tester`: runs agreed checks and records outcomes.
- `reviewer`: independent review; read/search tools only.
- `code_push_developer`: prepares branch/commit and uses Git only for the destination/action the human directed.

Subagent tool allowlists restrict access to named Claude tools. Researcher, lead, and reviewer omit file-write tools. Debugger/tester have Bash to reproduce or run checks; shell commands can have side effects, so their permissions still matter. Code-push has Git command access. The main session's actual permission policy still applies.

## Skills

Project skills load from `.claude/skills/<name>/SKILL.md`. Ask Claude Code to use a skill by name or allow it to select based on the description. Skills define workflows and can be reused by any agent. Matching copies are in `.agents/skills/` for Codex; keep both folders in sync.

## First run

1. Give the coordinator the problem, acceptance criteria, and constraints.
2. Ask the researcher for evidence when requirements or facts are unclear.
3. Ask the lead/orchestrator for a small task plan; you choose scope and tradeoffs.
4. Assign one developer per write scope; use debugger and tester as needed.
5. Ask the reviewer to inspect the completed diff independently.
6. Have the lead/orchestrator assemble the release handoff using `HANDOFFS.md`; the human decides whether to direct a normal push and handles any merge or deployment.
7. Direct code-push developer only to an explicitly named remote, branch, and action. It may make a normal push only when the human directs that push; it never force-pushes, merges, or deploys. The human handles merge and deployment.

Official docs: [Claude Code subagents and tool restrictions](https://code.claude.com/docs/en/sub-agents), [skills](https://code.claude.com/docs/en/skills).
