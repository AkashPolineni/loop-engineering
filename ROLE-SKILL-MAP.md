# Loop Engineering: role and skill map

## Role map

| Role | Responsibility | Primary skill |
| --- | --- | --- |
| Researcher | Find evidence relevant to the user's question and project context; report sources, uncertainty, and options. | research |
| Lead / orchestrator | Coordinate bounded, independent tasks and handoffs; surface human decisions. | orchestration |
| Planner / Scope Analyst | Turn an idea or issue into a scoped brief, user stories, acceptance criteria, and impact map. | planning-scope |
| Architect | Compare system-level options and recommend a simple, supportable design for human approval. | architecture |
| Developer | Implement the approved scope with tests and minimal applicable code; handle complex algorithms/performance work when assigned. | implementation |
| Debugger | Reproduce and diagnose failures; report evidence and likely causes. | debugging |
| Tester | Run acceptance-driven checks and report outcomes and coverage gaps. | testing |
| Reviewer | Independently inspect changes against requirements and report findings. | review |
| Security Analyst | Analyze security risks when the task touches a meaningful security boundary. | security-review |
| Code-push Developer | Prepare and execute only the Git action and destination the human specified. | git-push |

Roles are available specialists, not a checklist to launch for each task. The coordinator chooses only roles with independent, useful work. The existing three-worker limit remains the concurrency cap.

## Platform mapping

- **Codex:** name each role's primary skill in its role instructions. Codex agents inherit the parent session's skills and sandbox; an individual role does not get its own sandbox.
- **Claude Code:** preload only the role's primary skill using the subagent frontmatter `skills:` field. The skill content is then available in that role's context. Keep restrictive tool lists for read-only roles.
- Use a second skill only when a task needs it: Developer may use `experiment-loop` for measured experiments; Code-push Developer may use `release-prep` for release notes/checks.

## Shared writing style

`AGENTS.md` declares the repo-wide writing rule once. The shared `concise-communication` skill contains the detailed workflow for compressing long logs and handoffs. Do not repeat that guidance in role definitions or other skills, and do not preload the shared skill into every agent. Claim token savings only after measuring token use and task quality.
