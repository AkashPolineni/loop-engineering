# Loop Engineering

A human-led, AI-assisted workflow for taking research through implementation, review, and release. The human owner sets scope, judges tradeoffs, gives feedback, and approves consequential decisions.

## Start here

- Codex users: [README-CODEX.md](README-CODEX.md)
- Claude Code users: [README-CLAUDE.md](README-CLAUDE.md)
- Shared team rules: [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md)

Both platform setups are included. Clone this repo, open it as the working project, and start a fresh session so local agent and skill files are discovered.

## Team loop

1. **Human scopes** the problem, user, constraints, and acceptance criteria.
2. **Researcher** gathers repository and external evidence, separating facts from assumptions.
3. **Coordinator** proposes a small plan with effort, dependencies, and risks; human chooses.
4. **Developer** owns a bounded implementation increment and reports changed files and checks.
5. **Reviewer** independently checks requirements, defects, and evidence.
6. **Human gives feedback** and accepts the increment or requests changes.
7. **Release preparer** assembles checks, notes, and recovery steps; human approves merge/deploy.
8. **Team learns** from outcomes; shared rules change only after human confirmation.

Roles describe responsibilities, not a requirement to launch an agent for every step. Start with a coordinator and only delegate independent, bounded work. The default setup caps parallel workers at three, plus the coordinator.

## Human judgment

Agents can investigate, recommend, implement, and critique inside the agreed scope. The human owner decides priorities, requirements, tradeoffs, acceptable risk, and whether work is good enough. Pause for human input when scope changes, evidence conflicts, a material choice is unresolved, or a merge/deployment is proposed. Feedback on one task is not automatically a permanent policy change.

## Repository map

```text
AGENTS.md                         Shared repo rules (Codex)
CLAUDE.md                         Shared repo rules (Claude Code)
README-CODEX.md                   Codex setup and usage
README-CLAUDE.md                  Claude Code setup and usage
.codex/config.toml                Codex worker limit
.codex/agents/*.toml              Codex role definitions
.agents/skills/*/SKILL.md         Codex reusable workflows
.claude/agents/*.md               Claude Code role definitions
.claude/skills/*/SKILL.md         Claude Code reusable workflows
```

Skills describe repeatable workflows and can be used by multiple roles; each agent does not need a private skill file. The same authored workflow skills are mirrored in both platform folders so they work after a normal clone. Keep paired files in sync.

## Workflow inspirations

- [Caveman](https://github.com/JuliusBrussee/caveman): inspiration for concise, plain-language outputs and avoiding unnecessary context. This repo's skills are original; token savings should be measured, not assumed.
- [Karpathy's autoresearch](https://github.com/karpathy/autoresearch): inspiration for a bounded hypothesis → change → repeatable measurement → keep/revert loop. Its training-specific code and metric are not a general SDLC.

## Project aim

Use this workflow to prepare six semester-break projects and identify a strong next university research project. First inventory candidate repos, select a small useful outcome for each, estimate effort/dependencies/risk, and choose one low-risk pilot. Keep project selection evidence-based and human-owned.

## Safe collaboration

- Give each workstream one clear owner; use isolated worktrees for concurrent edits when useful.
- Follow each project repo's instructions and preserve unrelated work.
- Keep credentials, personal paths, and machine-specific configuration out of commits.
- Report verification commands and results accurately; do not claim checks that were not run.
- Prepare releases for review. Do not merge or deploy without explicit human approval.
- Do not delete or archive existing repositories during inventory; review proposed cleanup first.

## Official setup references

- [Codex custom agents](https://developers.openai.com/codex/multi-agent) · [Codex skills](https://developers.openai.com/codex/skills)
- [Claude Code subagents](https://docs.anthropic.com/en/docs/claude-code/sub-agents) · [Claude Code skills](https://docs.anthropic.com/en/docs/claude-code/skills)
