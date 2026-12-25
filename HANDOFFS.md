# Handoff contract

This file defines the shared handoff format. It is a stable reference, not a task log or shared scratchpad. Keep task handoffs in the coordinator's task message or current tracker. Durable project state belongs in one dedicated Notion page per project; Git is authoritative for code, branches, commits, diffs, and checks. Notion summarizes verified state and links to Git evidence instead of duplicating task logs or code history.

Keep packets concise. Use only fields that apply; omit empty boilerplate.

## Assignment packet

Include the information the receiving agent needs:

- Objective, acceptance criteria, and link to the confirmed scope and PRD or requirements revision. Include relevant requirement and feature IDs when present.
- Relevant context and evidence.
- Constraints and dependencies, including the applicable time, retry, and token limits. Routine work defaults to 30 minutes and up to three fix-and-recheck tries for the same failure.
- Owner, branch, dedicated worktree path, owned files, and expected output.
- Next checkpoint.

## Return packet

Include the information the next owner needs:

- **Status:** `ready`, `changes_required`, `blocked`, or `needs human decision`.
- Task and acceptance criteria addressed.
- Concise result with artifact or changed-path links.
- Exact checks and outcomes, with evidence and required review links. Say when no checks ran.
- Stop reason, remaining work, and budget usage when applicable. For experiments, include the baseline, result, recommendation and rationale, and the human decision or its pending status.
- Open risks or questions.
- Next owner and action. Stop for a human decision when needed.

## Role-specific evidence

Add only the details relevant to the assigned role:

- **Lead / orchestrator:** task owners, dependencies, checkpoints, and decisions for the human.
- **Planner / scope analyst:** scope, acceptance criteria, affected areas, assumptions, and unresolved questions.
- **Researcher:** sources, verified facts, uncertainty, options, and next step.
- **Architect:** viable options, tradeoffs, assumptions, and recommendation.
- **Developer:** changed files, checks, and remaining risks.
- **Debugger:** reproduction, environment, observed errors, likely cause with confidence, and next diagnostic.
- **Tester:** test scope, environment, exact commands and results, and coverage gaps.
- **Reviewer:** severity-ranked findings with evidence; if none, meaningful review limits and unrun checks.
- **Security analyst:** concrete risks, severity, evidence, and mitigations.
- **Code-push developer:** human-directed account, remote, branch, and action; staged diff and commit when applicable; resulting commit and remote status.
- **Release preparation:** criteria status, checks, operational risks, release notes, recovery steps, and remaining human approval.

## Runtime flow

1. The human gives the coordinator the goal and constraints. The coordinator clarifies criteria and decisions reserved for the human.
2. The coordinator splits approved work into small, independently checkable tasks with one owner per write scope. For each coding task, the coordinator creates or selects a dedicated branch and worktree before implementation, starts one focused implementation session, and includes the branch and worktree path in the assignment.
3. Parallelize only independent tasks, each in its own branch and worktree. Never have concurrent writers share a worktree; sequence tasks with overlapping files or decisions. A reviewer may inspect the task diff and worktree but must not edit. Route requested fixes to the same owner and worktree. Keep the current cap at three delegated workers plus the coordinator; use fewer when enough.
4. Each agent follows its assignment in the task's branch and worktree, checks relevant sources, and returns evidence with the result. Developers propose changes; a separate reviewer evaluates them.
5. The coordinator checks results against criteria, records handoffs in the task message or tracker, and assigns the next bounded task. Sequence dependent work.
6. An agent that is blocked, lacks evidence, finds a scope conflict, or needs a consequential choice returns `blocked` or `needs human decision` and stops at that boundary.
7. The human resolves product, risk, and release choices. A handoff never approves wider scope, merge, or deployment.
8. After human-approved integration, run relevant checks on the integrated result and remove the finished worktree when no longer needed.

The coordinator mediates transfers and passes only the relevant context and artifact links. This contract describes process; it does not grant tools or permissions. Codex agents inherit the parent session's permissions. Claude subagents use their configured tool access.

## Correction and stop conditions

- When review returns `changes_required`, include the specific findings and criteria they affect. Route them to the current owner, who fixes only those issues within scope, reports the changes and checks, and returns the work for review. Pass along only the relevant findings and context.
- Stop when acceptance criteria pass (return `ready`); an assigned time or iteration budget is exhausted; another attempt is unlikely to make meaningful progress; or a human decision is needed. At the stop, report current status, evidence, remaining gap, and next action. Do not exceed a budget or make a human decision on the human's behalf.

## Compact templates

Use the assignment packet when delegating and the return packet when handing work back. Omit fields that do not apply.

**Assignment**

- Objective / acceptance criteria:
- Confirmed scope / requirements revision / relevant IDs:
- Context / evidence:
- Constraints / dependencies / time, retry, and token limits:
- Owner / branch / worktree path / owned files:
- Expected output / next checkpoint:

**Return**

- Status:
- Task / criteria addressed:
- Owner / next owner:
- Context / evidence:
- Result / artifact or changed paths:
- Checks / outcomes / required review links:
- Stop reason / budget used / remaining work:
- Experiment result / recommendation and rationale / human decision:
- Open risks or decisions:
- Next action:

## Approval boundary

Only work within the human-approved scope. A handoff transfers context, not permission to expand scope, edit another owner's files, or make a human decision. The code-push developer may stage, commit, or make a normal push only when the human directs the account, remote, branch, and action. Never force-push. The human handles merge and deployment. A handoff, plan, or release-preparation report is not approval to push, merge, or deploy.
