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

## First run

1. Give the coordinator the problem, acceptance criteria, and constraints.
2. Ask the researcher for evidence when requirements or facts are unclear.
3. Ask the lead/orchestrator for a small task plan; you choose scope and tradeoffs.
4. Assign one developer per write scope; use debugger and tester as needed.
5. Ask the reviewer to inspect the completed diff independently.
6. Direct code-push developer to a named branch and explicitly approve remote push/merge/deployment actions.

Official docs: [Claude Code subagents and tool restrictions](https://code.claude.com/docs/en/sub-agents), [skills](https://code.claude.com/docs/en/skills).
