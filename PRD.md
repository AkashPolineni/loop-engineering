# Loop Engineering requirements

Revision 0.2 · 2026-12-25

## Purpose

Take any idea from a prompt to a finished, checked result, while the human keeps control of scope, tradeoffs and release.

## Requirements

| ID | Requirement | Status |
| --- | --- | --- |
| LOOP-01 | Work out the intended outcome, constraints and type of request | Instructions |
| LOOP-02 | Restate scope and acceptance criteria; wait for approval before building | Instructions |
| LOOP-03 | Keep one versioned product PRD per project, or a short equivalent for small tasks | Instructions |
| LOOP-04 | Give each feature an ID, expected behaviour, boundaries and acceptance criteria | Instructions |
| LOOP-05 | Give each agent a bounded assignment using `HANDOFFS.md` | Instructions |
| LOOP-06 | Agree a baseline, metric, threshold and budget before an experiment | Instructions |
| LOOP-07 | Queue new ideas; finish the current feature first | Instructions |
| LOOP-08 | Record requirement changes; never change the target silently | Instructions; locked files are enforced in Claude Code |
| LOOP-09 | Close a feature only when checks and review pass | Enforced in Claude Code |
| LOOP-10 | Bring experiment results to the human to keep, revise, defer or drop | Instructions |
| LOOP-11 | Keep code and evidence in Git; optionally use Notion for the project page and Linear for tickets | Instructions |
| LOOP-12 | Stop at three fixes per error, eight per feature, or 30 minutes | Enforced in Claude Code |

`scripts/build.py` enforces LOOP-02, 04, 05, 08, 09, 11 and 12 in both Codex and Claude Code. The table describes normal chats.

"Instructions" means agents are told to do it, but nothing forces them to.

## Out of scope

Using every role or document on every task, and pushing, merging, deploying or messaging anyone without approval.

## Open questions

1. Where should each project keep its PRD and feature records?
2. Does the loop beat a single agent on pass rate, time and tokens? Not measured yet.

## Decisions

| Date | Decision |
| --- | --- |
| 2026-12-10 | Building starts only after the human accepts the scope |
| 2026-12-10 | PRDs and feature records live in the project's Git repository |
| 2026-12-10 | Experiments need a separate human decision before adoption |
| 2026-12-25 | Three fixes per error, eight per feature, 30 minutes per task; replaces the single retry set on 2026-12-10 |
| 2026-12-25 | A Stop hook enforces the limits and review in Claude Code |
| 2026-12-25 | Notion and Linear are optional: Notion describes the project, Linear tracks tasks and bugs |
| 2026-12-25 | Keep ten roles; choose the team for each product |
| 2026-12-26 | A program outside the agent runs the build, because agents skipped written steps in a real hackathon |
| 2026-12-26 | Planned plugins must be connected and tested before building; each build ends with a walkthrough and a pull request the human merges |
