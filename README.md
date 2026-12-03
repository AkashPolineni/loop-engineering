# Loop Engineering

A human-led, AI-assisted workflow for taking research through implementation, debugging, testing, review, and release. The human owner sets scope, judges tradeoffs, gives feedback, and approves consequential decisions.

## Start here

- Codex users: [README-CODEX.md](README-CODEX.md)
- Claude Code users: [README-CLAUDE.md](README-CLAUDE.md)
- Shared team rules: [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md)

Clone the repo, open it as the working project, and start a fresh session so local agent and skill files are discovered.

## Team roles

| Agent | Owns | Does not own |
| --- | --- | --- |
| Researcher | Evidence, source-backed findings, gaps, and options | Product decisions or implementation |
| Lead / orchestrator | Scope breakdown, task assignment, dependencies, handoffs, human decision points | Unapproved product choices or code edits |
| Planner / Scope Analyst | Specifications, acceptance criteria, and code impact | Architecture decisions or implementation |
| Architect | System-level options and technical recommendations | Product priorities or unapproved implementation |
| Developer | One approved implementation task | Expanding scope or release approval |
| Security Analyst | Security risks and mitigations | Declaring a system secure from a limited review |
| Debugger | Reproduction, root cause analysis, diagnostic evidence | Fixes unless reassigned to developer |
| Tester | Planned checks, test evidence, and coverage gaps | Changing implementation to make checks pass |
| Reviewer | Independent read-only critique and findings | Fixing the reviewed change |
| Code-push developer | Prepare branch, stage, commit, and push the approved change | Pushing to an unspecified destination or overriding human approval |

There are ten role definitions per platform. The number of configured roles is different from the concurrency limit: Codex is set for at most three spawned workers at once, plus the coordinating session. Use only roles needed for the task. Run dependent work serially and assign one owner to each write scope.

## Team loop

1. **Human scopes** the user problem, constraints, and acceptance criteria.
2. **Researcher** gathers repo and external evidence, separating facts from assumptions.
3. **Lead / orchestrator** proposes small tasks, owners, dependencies, and risks; the human approves scope.
4. **Developer** implements one bounded task.
5. **Debugger and tester** diagnose behavior and run the agreed checks.
6. **Reviewer** independently inspects the change and evidence.
7. **Code-push developer** prepares the branch/commit/push handoff when requested; the human confirms destination and release actions.
8. **Human gives feedback**; shared rules change only after human confirmation.

## Permissions and human judgment

Role instructions describe responsibilities. Platform permissions govern actual actions.

- **Codex:** custom agents inherit the parent session's sandbox and approval mode. Putting `sandbox_mode = "read-only"` in an agent TOML does not isolate that agent. Use a read-only parent session when all delegated work should be read-only; use a write-enabled parent session for coding, testing, or push work, and treat read-only role instructions as behavioral guidance rather than a security boundary.
- **Claude Code:** subagent tool allowlists can omit Edit/Write for researcher, lead, and reviewer. Debugger/tester need shell commands to investigate or run checks; shell can also modify files, so follow session permissions and keep tasks bounded. Code-push role uses Git commands and should require human direction for remote/branch and push.
- Human owner decides priorities, requirements, tradeoffs, acceptable risk, and whether work is good enough. Pause when scope changes, evidence conflicts, or a material choice is unresolved. Feedback on one task is not automatically a permanent policy change.

## Agent setup check

Run this prompt in a fresh Codex or Claude Code session opened in the cloned repository. It checks role discovery, delegation, instruction alignment, and approval boundaries without changing project files.

```text
Check that this repository’s Loop Engineering agent setup is working.

Use the lead_orchestrator role to coordinate this check. Ask the researcher to inspect the role and skill files and report the configured roles, their responsibilities, and any setup gaps. Ask the reviewer to independently check whether the roles and shared instructions agree, especially around permissions and human approval.

Do not edit, create, stage, commit, or push files. Do not run shell commands or tests. Do not delegate to developer, debugger, tester, or code_push_developer.

Return:
1. Which named agents and skills you could actually load or invoke.
2. The researcher’s findings.
3. The reviewer’s findings.
4. Any mismatch between the README, shared instructions, and agent definitions.
5. A pass/fail verdict for role discovery, delegation, and human approval boundaries.

If a role cannot be loaded or invoked, say so explicitly. Do not pretend the check passed.
```

A successful result confirms that roles and skills are discovered and that delegation returns evidence. It does not verify runtime sandbox enforcement; Codex subagents inherit the parent session’s permissions, and shell access can have side effects.

## Repository map

```text
AGENTS.md                         Shared repo rules (Codex)
CLAUDE.md                         Shared repo rules (Claude Code)
README-CODEX.md                   Codex setup and usage
README-CLAUDE.md                  Claude Code setup and usage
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
- Prepare releases for review. Do not merge or deploy without explicit human approval.
- Do not delete or archive existing repositories during inventory; review proposed cleanup first.

## Official setup references

- [Codex custom agents](https://developers.openai.com/codex/multi-agent) · [Codex skills](https://developers.openai.com/codex/skills) · [Codex config](https://developers.openai.com/codex/config-reference)
- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents) · [Claude Code skills](https://code.claude.com/docs/en/skills)
