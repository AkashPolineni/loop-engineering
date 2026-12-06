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

## End-to-end pilot check

Run this prompt in a fresh Codex or Claude Code session opened in the project repo, with this Loop Engineering setup available. Use a small, real task the human chooses. Plugins and external connectors are not assumed to be installed.

```text
Run one end-to-end pilot of the Loop Engineering workflow for this project. Treat it as a bounded test, not production work.

1. Discover the setup
- Read the project's AGENTS.md / CLAUDE.md and the Loop Engineering role, skill, and handoff files that are actually available.
- Report the configured roster: researcher, lead_orchestrator, planner_scope_analyst, architect, developer, debugger, tester, reviewer, security_analyst, and code_push_developer.
- For every role, report whether its agent definition exists, its mapped skill exists, whether it can be loaded/invoked in this session, and whether it was actually invoked. Do not infer runtime availability from a file alone.
- Do not run every role. Use only roles needed for this pilot and mark the others “available but not needed,” “unavailable,” or “blocked,” with a short reason.

2. Check shared state and access
- Read the current Git branch, working-tree status, and latest relevant commit. Preserve any existing user changes.
- If authorized Notion access is already available, read the relevant project-state record and compare its last verified milestone, blocker, and next action with Git. Do not try to install connectors, request credentials, or claim Notion was checked if it was inaccessible.
- Explicitly mark unavailable sources as blocked. Do not guess missing state.

3. Scope one task
- Ask the human for the small project task to use if none was supplied. Propose a bounded, reversible change and observable acceptance criteria; do not invent a change and start editing.
- Identify the needed roles and explain briefly why. Use one task, one owner, one dedicated branch/worktree, and one focused worker session. Sequence any overlapping work.
- Wait for human approval before creating a worktree or changing files.

4. Implement and judge
- After approval, have the developer make only the approved change in its task worktree.
- Run relevant checks and record exact commands and outcomes. Use the tester when an independent test pass is useful.
- Have a separate reviewer inspect the diff and evidence against the acceptance criteria. The reviewer is read-only; route any requested fix to the developer in the same task worktree, then have the reviewer recheck.
- Call the debugger, researcher, architect, or security analyst only if the task needs that specialty. Do not use code_push_developer for this pilot.
- Do not commit, push, merge, or deploy.

5. Memory and handoff
- Return a compact handoff: task/status, result and changed paths, checks/evidence, issues or risks, and next action.
- If Notion was readable and a state update is warranted, show the proposed update and wait for human approval before saving it. If write access is absent, say the memory write-back was not tested.
- Finish with a role-by-role roster showing file present, skill present, loadable, invoked, and result; then list what passed, failed, was blocked, and remains untested.

Never claim an agent ran, a connector worked, a memory update persisted, or a check passed unless you observed it. Distinguish file/config discovery from enforcement of runtime permissions.
```

This pilot pauses before creating a worktree or editing files so the human can approve the task and criteria. It does not commit or push, and it does not install or configure connectors.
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
