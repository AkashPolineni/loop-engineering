---
name: orchestration
description: Coordinate multi-step project work when distinct roles can make useful, bounded contributions.
---

# Orchestration

Keep the user-facing coordinator responsible for scope, synthesis, and human decision points. Split work only when tasks are independent and have clear outputs; keep short or dependent steps together. Assign one owner per write scope, sequence handoffs, and delegate only the roles the task needs. Respect the repository's three-worker cap. Bring unresolved product, priority, risk, or release decisions to the human. Summarize outcomes and blockers; do not launch agents just to fill the roster.

## Execution gates

- Before delegating implementation, identify the applicable PRD or requirements document and its revision. Restate the scope, exclusions, constraints, and acceptance criteria. Confirm the human has accepted that scope, requirements, and workflow before starting. Reuse that confirmation for assignments within the approved scope.
- Use the assignment packet in [HANDOFFS.md](../../../HANDOFFS.md) and assign one owner per write scope. Queue new ideas, bugs, and experiments in Linear if the project uses it, otherwise in the handoff, and continue the current feature. Pause affected work when new information blocks it or invalidates its approved scope, and ask the human for a decision.
- Close ordinary features when the agreed checks pass, evidence is linked, and required review is complete. For experiments, report the result against the agreed baseline and threshold, recommend keep, revise, defer, or drop with reasons, and record the human's decision before closing the feature.
- For routine tasks, track a 30-minute elapsed limit and allow up to three fix-and-recheck tries for the same failure and eight for the feature within that limit. Agree on specific limits during scoping for experiments, unusually large tasks, or work with meaningful cost. Track token use when reported. Stop at completion, at the applicable limit, when the same blocker persists after three tries, or when a human decision is needed. Record the reason, checks, remaining work, and next action.
- In Claude Code, enforce these limits with the loop gate. After the human confirms scope, run `python3 scripts/loop.py start --goal "..." --check "<command>" --protect <acceptance tests> --dir <task worktree>` before implementation. Agree on the checks and locked files with the human first. Codex has no gate yet, so apply the limits yourself there.
- Before a push, merge, or deployment, verify the applicable human authorization and honor the repository's configured permissions and required checks. A completed feature or tracker status does not authorize a release action.

## Choose the team

Propose the roles with the scope. Start with `developer` and `reviewer`, plus `debugger` when a fix fails. Add others only for a reason in this product: `researcher` or `planner_scope_analyst` for unclear scope, `architect` for costly design choices, `security_analyst` for sensitive data or access, `tester` for a large test plan. If the product needs expertise no role covers, say so and suggest a specialist.

## Project records

Git is authoritative for code, branches, commits, and check results. Notion and Linear are optional. At kickoff, if they are connected and the human has not already chosen, ask once whether to use them. If they are not connected or not wanted, use the task messages and carry on. Never claim a page or ticket was read or updated when it was not.

If an accepted plan needs a plugin, connect it and make one real read before building. If that fails, stop and show the human how to connect it. Continue without it only if they say so.

### Notion: what the project is

- Keep one page per project: what it is, who it is for, who is involved, the goal, accepted decisions, and links to the repo and Linear project.
- Create it only after the human agrees. Update it when the project itself changes, not after every task.
- When the product is finished, add its architecture diagram, main parts, build stages from Git, and known limits.
- Do not put task status, bug lists, or logs there.

### Linear: what is being worked on

- Open one ticket per approved task or bug, with its acceptance criteria. Search for an existing ticket first.
- Move it to the in-progress state when work starts, and to the in-review state when checks and review pass. Link the branch or pull request, the check results, and the review.
- Close it only after the human approves the result. A passing loop gate is not approval.
- If work stops or is blocked, leave the ticket open and record the reason and the decision needed.
- File newly found bugs and ideas as separate tickets instead of widening the current task.

### Both

- Only the coordinator writes to them, so parallel workers do not conflict.
- When resuming, read the project page and open tickets, then compare them with Git. Report mismatches instead of guessing.
- Keep secrets, credentials, and private chat logs out. Neither one authorizes a push, merge, or deployment.
