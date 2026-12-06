---
name: orchestration
description: Coordinate multi-step project work when distinct roles can make useful, bounded contributions.
---

# Orchestration

Keep the user-facing coordinator responsible for scope, synthesis, and human decision points. Split work only when tasks are independent and have clear outputs; keep short or dependent steps together. Assign one owner per write scope, sequence handoffs, and delegate only the roles the task needs. Respect the repository's three-worker cap. Bring unresolved product, priority, risk, or release decisions to the human. Summarize outcomes and blockers; do not launch agents just to fill the roster.

## Project memory (Git + Notion)

### Resume a project

1. Confirm the project and its dedicated Notion state page. Read that page and the target repository's `AGENTS.md` and `HANDOFFS.md`; check the current Git branch and latest relevant commit.
2. Retrieve only linked notes needed for the task. Git is authoritative for branches, commits, diffs, and check results. If Notion is stale, unverified, or conflicts with Git, report the mismatch and ask before treating it as resolved.
3. If the project has no state page, create one at project kickoff with its repo link and the concise fields below. If Notion access is missing, ask the user; do not claim that memory was read or updated.
4. Give each worker only the relevant project context and task evidence. Workers do not all need direct Notion access; each teammate/runtime needs its own authorized connection.

### Update project state

- After a task handoff, the coordinator verifies the result against acceptance criteria and Git evidence, then updates the project's page. The coordinator is the sole writer to the shared project summary during parallel work.
- Keep the page concise: project/repo, goal or demo target and phase, last verified milestone with date and branch/commit/PR/check links, current status and blocker (or none known), next one or two actions, links to accepted decisions and evidence, and update date/owner.
- Keep task packets in the task message or current tracker. Link to Git instead of repeating diffs or task logs. Record durable decisions only after the human confirms them. Keep secrets, credentials, and raw private chat logs out of Notion.
- Never mark a change merged or released unless Git or the release evidence confirms it. A Notion update does not approve integration, merge, or deployment; the human retains those decisions.

