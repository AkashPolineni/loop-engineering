---
name: orchestration
description: Coordinate multi-step project work when distinct roles can make useful, bounded contributions.
---

# Orchestration

Keep the user-facing coordinator responsible for scope, synthesis, and human decision points. Split work only when tasks are independent and have clear outputs; keep short or dependent steps together. Assign one owner per write scope, sequence handoffs, and delegate only the roles the task needs. Respect the repository's three-worker cap. Bring unresolved product, priority, risk, or release decisions to the human. Summarize outcomes and blockers; do not launch agents just to fill the roster.

## Execution gates

- Before delegating implementation, identify the applicable PRD or requirements document and its revision. Restate the scope, exclusions, constraints, and acceptance criteria. Confirm the human has accepted that scope, requirements, and workflow before starting. Reuse that confirmation for assignments within the approved scope.
- Use the assignment packet in [HANDOFFS.md](../../../HANDOFFS.md) and assign one owner per write scope. Queue new ideas and experiments in the project's Linear tracker and continue the current feature. If Linear is unavailable, capture the idea in the handoff for later entry. Pause affected work when new information blocks it or invalidates its approved scope, and ask the human for a decision.
- Close ordinary features when the agreed checks pass, evidence is linked, and required review is complete. For experiments, report the result against the agreed baseline and threshold, recommend keep, revise, defer, or drop with reasons, and record the human's decision before closing the feature.
- For routine tasks, track a 30-minute elapsed limit and allow up to three fix-and-recheck tries for the same failure and eight for the feature within that limit. Agree on specific limits during scoping for experiments, unusually large tasks, or work with meaningful cost. Track token use when reported. Stop at completion, at the applicable limit, when the same blocker persists after three tries, or when a human decision is needed. Record the reason, checks, remaining work, and next action.
- In Claude Code, enforce these limits with the loop gate. After the human confirms scope, run `python3 scripts/loop.py start --goal "..." --check "<command>" --protect <acceptance tests> --dir <task worktree>` before implementation. Agree on the checks and locked files with the human first. Codex has no gate yet, so apply the limits yourself there.
- Before a push, merge, or deployment, verify the applicable human authorization and honor the repository's configured permissions and required checks. A completed feature or tracker status does not authorize a release action.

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

