# Loop Engineering

A human-led, AI-assisted workflow for taking research through implementation, debugging, testing, review, and release. The human owner sets scope, judges tradeoffs, gives feedback, and approves consequential decisions.

## Start here

- Codex users: [README-CODEX.md](README-CODEX.md)
- Claude Code users: [README-CLAUDE.md](README-CLAUDE.md)
- Shared team rules: [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md)
- Shared handoff contract: [HANDOFFS.md](HANDOFFS.md)

Clone the repo, open it as the working project, and start a fresh session so local agent and skill files are discovered.

## Team roles

| Agent or workflow | Owns | Does not own |
| --- | --- | --- |
| Researcher | Evidence, source-backed findings, gaps, and options | Product decisions or implementation |
| Lead / orchestrator | Scope breakdown, task assignment, dependencies, handoffs, human decision points | Unapproved product choices or code edits |
| Developer | One approved implementation task | Expanding scope or release approval |
| Debugger | Reproduction, root cause analysis, diagnostic evidence | Fixes unless reassigned to developer |
| Tester | Planned checks, test evidence, and coverage gaps | Changing implementation to make checks pass |
| Reviewer | Independent read-only critique and findings | Fixing the reviewed change |
| Release preparation (workflow) | Candidate summary, checks, risks, release notes, and recovery steps; normally coordinated by lead/orchestrator | Approval to push, merge, or deploy; it is not a separate agent definition |
| Code-push developer | Stage, commit, and make a normal push only when the human specifies the remote, branch, and action | Force-push, merge, deployment, or pushing to an inferred destination |

There are seven role definitions per platform. Roles are responsibilities, not a requirement to launch seven agents. Codex is configured for at most three spawned workers plus the coordinating session: four sessions total when all worker slots are used. Use only the roles needed. Run dependent work serially and assign one owner to each write scope.

## Team loop

1. **Human scopes** the user problem, constraints, and acceptance criteria.
2. **Researcher** gathers repo and external evidence, separating facts from assumptions.
3. **Lead / orchestrator** proposes bounded tasks, owners, dependencies, and risks; the human approves scope.
4. **Developer** implements one bounded task.
5. **Debugger and tester** diagnose behavior and run the agreed checks.
6. **Reviewer** independently inspects the change and evidence, then reports findings.
7. **Human reviews** the findings and decides whether to accept the increment or request changes.
8. **Lead / orchestrator prepares** the release handoff using [HANDOFFS.md](HANDOFFS.md). The code-push developer prepares a specific branch/commit/push only when directed to the destination and action.
9. **Human directs any push** by specifying the remote, branch, and action. The human handles merge and deployment; the code-push developer never force-pushes, merges, or deploys.

At every stage, use all required fields and role-specific evidence in [HANDOFFS.md](HANDOFFS.md). The lead/orchestrator remains responsible for synthesis; specialists provide stage-specific evidence.

## Permissions and human judgment

Role instructions describe responsibilities. Platform permissions govern actual actions.

- **Codex:** custom agents inherit the parent session's sandbox and approval mode. Putting `sandbox_mode = "read-only"` in an agent TOML does not isolate that agent. Use a read-only parent session when all delegated work should be read-only; use a write-enabled parent session for coding, testing, or push work, and treat read-only role instructions as behavioral guidance rather than a security boundary.
- **Claude Code:** subagent tool allowlists can omit Edit/Write for researcher, lead, and reviewer. Debugger/tester need shell commands to investigate or run checks; shell can also modify files, so follow session permissions and keep tasks bounded. Code-push role uses Git commands and should require human direction for remote/branch and push.
- Human owner decides priorities, requirements, tradeoffs, acceptable risk, and whether work is good enough. Pause when scope changes, evidence conflicts, or a material choice is unresolved. Feedback on one task is not automatically a permanent policy change.

## Repository map

```text
AGENTS.md                         Shared repo rules (Codex)
CLAUDE.md                         Shared repo rules (Claude Code)
README-CODEX.md                   Codex setup and usage
README-CLAUDE.md                  Claude Code setup and usage
HANDOFFS.md                       Shared stage handoffs and required evidence
.codex/config.toml                Codex worker limit
.codex/agents/*.toml              Seven Codex role definitions
.agents/skills/*/SKILL.md         Codex reusable workflows
.claude/agents/*.md               Seven Claude Code role definitions
.claude/skills/*/SKILL.md         Claude Code reusable workflows
```

Skills describe reusable workflows that roles can invoke; they are not one private skill file per agent. The same authored skills are mirrored in both platform folders. Keep paired files in sync.

## Workflow inspirations

- [Caveman](https://github.com/JuliusBrussee/caveman): concise plain-language output and less unnecessary context. Our skills are original; measure token use and task quality rather than assuming savings.
- [Karpathy's autoresearch](https://github.com/karpathy/autoresearch): bounded hypothesis → change → repeatable measurement → keep/revert. Its training-specific setup is not a general SDLC.

## Project aim

Use this workflow to prepare six semester-break projects and identify a strong next university research project. Inventory candidate repos, choose a useful outcome for each, estimate effort/dependencies/risks, and select a low-risk pilot. Keep project selection evidence-based and human-owned.

## Safe collaboration

- Give each workstream one owner; use isolated worktrees for concurrent development when useful.
- Follow each project repo's instructions and preserve unrelated work.
- Keep credentials, personal paths, and machine-specific configuration out of commits.
- Report verification commands and results accurately; do not claim checks that were not run.
- Prepare releases for review. Push only when the human specifies the exact remote, branch, and action. The human handles merge and deployment; never force-push.
- Do not delete or archive existing repositories during inventory; review proposed cleanup first.

## Official setup references

- [Codex custom agents](https://developers.openai.com/codex/multi-agent) · [Codex skills](https://developers.openai.com/codex/skills) · [Codex config](https://developers.openai.com/codex/config-reference)
- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents) · [Claude Code skills](https://code.claude.com/docs/en/skills)
