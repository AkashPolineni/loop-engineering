# Handoff format

Use this short format whenever work moves between research, planning, implementation, verification, review, or release preparation. Keep details proportional to the task.

## Every handoff

- **Status:** ready, blocked, or needs a human decision.
- **Scope:** task and acceptance criteria addressed.
- **Evidence:** relevant paths, lines, source URLs, or artifacts.
- **Checks:** exact commands and outcomes; say which checks were not run.
- **Open items:** risks, unknowns, or decisions still needed.

## Role-specific details

- **Researcher:** separate verified facts, assumptions, unknowns, and options. Link sources and recommend a next step without choosing priorities for the human.
- **Lead / orchestrator:** list bounded tasks, one owner per write scope, dependencies, checkpoints, and the human decisions needed before work proceeds.
- **Developer:** summarize the change, list files changed, report verification, and flag remaining risks.
- **Debugger / tester:** include reproduction steps or test scope, relevant environment, commands and results, and coverage gaps. Do not edit implementation unless explicitly reassigned.
- **Reviewer:** put actionable findings first, ordered by severity, with file and line evidence. If there are no findings, say so and list meaningful review or test gaps.
- **Release preparation:** summarize the candidate change and criteria status; list checks, compatibility or operational risks, release notes, and a practical recovery step. State the exact human approval still needed.

A handoff is evidence for the next step, not approval to expand scope, merge, deploy, or perform a push that was not explicitly directed.
