# Handoff contract

Use this format whenever work moves between research, planning, implementation, debugging, testing, review, or release preparation. Keep each field concise and proportional to the task. A handoff reports evidence and status; it does not expand scope or grant approval.

## Required fields

Every handoff includes these fields, in this order:

1. **Status:** `ready`, `blocked`, or `needs a human decision`.
2. **Scope:** the assigned task and acceptance criteria addressed; identify anything not addressed.
3. **Summary:** the result or current state.
4. **Evidence:** relevant file paths and lines, source URLs, artifacts, or observed output. Distinguish verified facts from assumptions where that matters.
5. **Checks:** exact commands or checks run and their results. Say explicitly when no checks were run.
6. **Open items:** unresolved risks, unknowns, or decisions; write `none` when there are no open items.
7. **Next step:** the next owner and action. If a human decision is needed, state the question and wait before dependent work.

## Role-specific details

- **Researcher:** separate verified facts, assumptions, unknowns, and options. Cite primary sources and recommend a next step without choosing the human's priorities.
- **Lead / orchestrator:** list bounded tasks, one owner per write scope, dependencies, checkpoints, and decisions the human must make before dependent work proceeds.
- **Developer:** summarize the implementation, list changed files, report verification, and flag remaining risks.
- **Debugger:** include reproduction steps, environment, observed errors, likely causes with confidence, and the next diagnostic step. Do not implement a fix unless reassigned.
- **Tester:** state test scope, environment, exact commands and results, and coverage gaps. Do not change implementation to make checks pass.
- **Reviewer:** put actionable findings first, ordered by severity, with file and line evidence. If there are no findings, say so and list meaningful review or test gaps.
- **Release preparation:** summarize the candidate and criteria status; list checks, compatibility or operational risks, release notes, recovery steps, and the exact human approval still needed.
- **Code-push developer:** state the human-directed remote, branch, and Git action; summarize the staged diff and commit when applicable; report the resulting commit and remote status. A handoff does not authorize a push.

## Approval boundary

Only perform work within the human-approved scope. The code-push developer may stage, commit, or make a normal push only when the human explicitly directs the action and names the remote and branch. Never force-push. The human handles merge and deployment. A handoff, plan, or release-preparation report is not approval to expand scope, push, merge, or deploy.

## Template

```text
Status:
Scope:
Summary:
Evidence:
Checks:
Open items:
Next step:
```
