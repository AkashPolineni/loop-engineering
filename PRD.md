# Loop Engineering Requirements Workflow Draft

Revision: 0.1 · Updated: 2026-12-10 · Status: Draft for human review

## Purpose

Define how Loop Engineering turns any human idea, feature request, research question, or discovered opportunity into explicit requirements and bounded work. The workflow must preserve the human's intent while supporting changing ideas, experiments, focused agent assignments, and evidence-based decisions.

This PRD defines the Loop Engineering requirements workflow across projects. The orchestration skills and handoff contract carry the agreed execution rules into agent assignments.

## Users and outcomes

The human owner supplies intent, requirements and priorities, resolves product tradeoffs, and accepts or rejects results. The orchestrator maintains the current product picture, coordinates work and identifies decisions. Assigned agents use focused requirements to produce bounded, verifiable outputs.

The desired outcome is traceability from the original idea to agreed requirements, feature work, checks, and the human's decision. An agent should know what it is trying to achieve, what it may change, how the result will be evaluated, and when to stop.

## Confirmed needs

- Work with new ideas supplied through a prompt invoking the Loop Engineering flow.
- Keep a shared product picture available to the orchestrator and relevant context available to each agent.
- Support features discovered during development without assuming the original feature list is complete.
- Use the same feature lifecycle for ordinary and experimental work, with additional evaluation fields for experiments.
- Keep requirements revisable while avoiding conflicting agent instructions.
- Keep the end-to-end pilot on hold while the human adds requirements.

The detailed requirements and acceptance criteria below are proposed behavior for review. They are not an approval to change shared workflow policy.

## Scope

Cover request intake, requirements capture, feature records, experiment definition, task preparation, evidence collection, requirement changes and project continuity. Reuse the existing role responsibilities, handoff format, Git and Notion rules, and permission boundaries.

Do not require every task to use every role or a full document set. Do not require Figma for projects that do not need a visual design. Do not infer implementation, deployment, Git push, or external communication permission from an idea prompt.

Implementing this workflow in skill or role instructions, choosing any new storage convention, and executing the pilot are separate follow-up work.

## Proposed requirements

| ID | Requirement | Acceptance criteria |
| --- | --- | --- |
| LOOP-01 | Interpret the incoming request | Identify the intended outcome, relevant project, requested action, known constraints and whether the request is discovery, planning, implementation, review or an experiment. Preserve existing authorization. |
| LOOP-02 | Confirm the scope before execution | Restate the scope, requirements, constraints and acceptance criteria from the prompt and applicable PRD or requirements document. Ask focused questions when missing information affects scope, correctness or a consequential decision. Wait for the human to confirm before execution. |
| LOOP-03 | Maintain a shared product PRD | Create or update one logical product PRD for the project containing purpose, users, current scope, shared constraints, stable requirement IDs, acceptance criteria, feature links, open decisions and revision history. A small task may use an equivalent concise record. |
| LOOP-04 | Scope features consistently | Give each feature an ID, problem, expected behavior, boundaries, dependencies, requirement references, acceptance criteria, status and outcome. Keep requirements attached to the feature rather than the agent assigned to it. |
| LOOP-05 | Prepare bounded assignments | Reference the PRD revision and relevant requirement and feature IDs. Include applicable handoff fields: objective, evidence, constraints, owner, branch, dedicated worktree, owned files, expected output, budget and next checkpoint. Omit irrelevant fields. |
| LOOP-06 | Support experimental features | Before execution, agree on a hypothesis, baseline, reproduction procedure, one scoped change, metric, success threshold, evaluation conditions, budget, stop condition and recovery approach. Unknown values remain unresolved until agreed. |
| LOOP-07 | Queue discoveries during work | Queue new ideas and experimental features with their rationale and expected impact. Continue the current feature within its confirmed scope. If new information blocks or invalidates the current work, pause the affected work and ask the human how to proceed. |
| LOOP-08 | Handle requirement changes explicitly | Preserve requirement IDs, identify affected features and active assignments, record the approved change and reconcile their revision and criteria. Avoid silent changes to the evaluation target. |
| LOOP-09 | Evaluate results against agreed criteria | Link checks and observed outcomes to criteria. Close ordinary features once the agreed criteria pass and required review is complete. Evaluate experimental benefit against the agreed baseline and threshold. |
| LOOP-10 | Close the decision loop | For experiments, present evidence and a reasoned recommendation to the human for a keep, revise, defer or drop decision. Record the decision and rationale. Route review corrections to the same implementation owner within the approved scope. |
| LOOP-11 | Preserve project continuity | Use Git for code and check evidence, a dedicated Notion project page for concise verified state, and messages or the tracker for task packets. Link records rather than duplicate competing histories. Report stale or conflicting state. |
| LOOP-12 | Apply effort limits and stop conditions | Use defaults for routine work. Agree on a specific budget for experiments, unusually large work or work with meaningful cost. Stop when the agreed criteria and required review are complete, the effort limit is reached, the same blocker persists after three tries, or a human decision is needed. |

## Proposed flow

1. **Receive the idea.** Resolve the project and requested outcome from the prompt and available context.
2. **Inspect context.** Read applicable repository rules and relevant project state. Reconcile evidence before relying on stale summaries.
3. **Capture requirements.** Draft the shared product context and the next feature record. Expose assumptions and consequential unknowns.
4. **Confirm the bounded scope.** Use existing human approval where it already applies. Resolve missing product decisions before dependent work begins.
5. **Assign work.** Give the selected owner the relevant context, criteria and existing handoff packet. Use additional roles only when needed.
6. **Build or experiment.** Execute the agreed work and relevant verification within its boundaries and budget.
7. **Review evidence.** Check the result against feature criteria and affected product-level behavior. Route corrections through the existing review workflow.
8. **Decide and update.** Close verified ordinary features after required review. For experiments, present the evidence and recommendation for a human decision. Summarize verified state and identify the next bounded action.

The next feature is chosen from the latest approved direction and evidence. The initial PRD is a starting point, not an exhaustive prediction of the final product.

## Required project records

### Shared product PRD

- Project and revision; current approval status.
- Problem, intended users and desired outcomes.
- Current scope, exclusions and priorities.
- Requirements with stable IDs and measurable acceptance criteria.
- Shared definitions, interfaces and quality constraints.
- Feature index and dependencies.
- Assumptions, unanswered questions and human decisions.
- Product-level verification expectations.
- Approved revision history and links to supporting evidence.

### Feature record

- Feature ID and referenced product PRD revision.
- Triggering problem or opportunity and relevant requirement IDs.
- Intended behavior, boundaries, dependencies and affected areas.
- Acceptance criteria and verification approach.
- Status, assignment links, evidence and outcome.
- Human decisions and any resulting product requirement changes.

Experimental features add the LOOP-06 fields. A feature can begin as an experiment and become an adopted capability without losing its history or receiving an unrelated second specification.

### Agent assignment and return

Use the existing handoff contract rather than embedding runtime logs in the PRD. Assignments contain only relevant project context. Returns retain the established statuses: ready, changes_required, blocked, or needs human decision, with checks, evidence, risks and next action.

An agent can return ready while required review is pending. A reviewed experiment can finish its run and still await a human adoption decision.

## Illustrative scenario

A human invokes Loop with an idea for a new tool. Loop identifies the outcome and open decisions, drafts the product context and one bounded feature, and prepares work under the existing approval rules. During development, an agent discovers an alternative approach. It records the idea and scope impact; it does not quietly replace the approved implementation. If the human approves an experiment, the team agrees on the baseline, measurement and budget, runs it, and records the result. Adoption updates the relevant requirements and assignments; rejection preserves the evidence without committing the idea to product scope.

## Verification plan for later approval

The end-to-end pilot remains on hold. These are proposed test scenarios, not checks already run:

| Scenario | Expected evidence |
| --- | --- |
| New idea with adequate context | A concise product record and bounded feature reflect the human's stated intent. |
| Ambiguous target or critical requirement | The ambiguity is explicit; dependent work waits for a decision. |
| Small request within approved scope | The workflow reuses context and produces a focused assignment without unnecessary roles or documents. |
| New idea discovered during implementation | The idea is captured with impact and routed for a scope decision. |
| Experimental feature | Baseline, metric, threshold, budget and stop conditions exist before execution. |
| Requirement changes mid-task | Affected assignments identify and follow the reconciled revision. |
| Feature passes tests but experiment misses its goal | Results distinguish correctness from benefit; adoption is not claimed. |
| Review requires corrections | Findings return to the existing owner and scope. |
| Routine task reaches a stop condition | Loop stops, records checks and remaining work, and escalates only if a decision is needed. |
| Session resumes with conflicting project state | The mismatch is reported and resolved before relying on disputed state. |
| Human stops the pilot | No pilot actions execute until explicitly resumed. |

Measure omissions, requirement conflicts, unnecessary clarification, rework, evidence completeness, elapsed time and token use during the later pilot. Thresholds and budgets must be agreed before testing; this draft claims no measured efficiency improvement.

Revisit automated GitHub gates only if the pilot reveals a concrete enforcement gap that a GitHub control could address. Record the observed failure and proposed control for the human to review.

## Accepted invocation and storage decisions

Invoking Loop begins intake and a scope proposal. Before execution, Loop restates the scope, requirements, constraints and acceptance criteria it will follow. Execution starts after the human confirms these and accepts the applicable PRD or requirements document and workflow. That approval carries forward within the confirmed boundaries.

Versioned product PRDs and feature records belong in the respective project's Git repository. Git remains authoritative for code and check evidence. Notion contains a concise project status summary and links to the authoritative records rather than duplicate requirement documents.

### Linear for execution tracking

Use Linear for execution tracking: work items, owners, priorities, dependencies, blockers, review handoffs and links to evidence. Link each feature issue to the Git feature record, relevant requirement IDs and approved PRD revision. Use sub-issues for independently checkable assignments where needed. Use a Linear project for a bounded delivery outcome rather than requiring one project per repository or agent.

Keep full requirements in Git; Linear may summarize task-specific acceptance criteria with a source revision. If requirements change, reconcile affected issues before dependent work continues. Completed execution does not itself establish human acceptance, merge or release. Notion summarizes the overall verified state and links to Linear and Git.

Linear remains the task tracker. The mapping above describes the proposed setup.

## Accepted budget and stop rules

Routine work uses a 30-minute elapsed-time limit per task and allows up to three fix-and-recheck tries for the same failure, within that time limit. Track token usage when the runtime reports it. Set a task-specific token cap when token spend matters. Apply the routine defaults without a separate budget question. For experiments, unusually large work or work with meaningful cost, agree on the relevant time, token and retry limits during scoping.

Stop when the agreed checks and required review are complete, the effort limit is reached, the same blocker persists after three tries, or a human decision is needed. Report what was verified, what remains and any decision needed. Scope expansion, changes to the agreed metric, and external release actions follow the existing approval rules. The pilot remains on hold until the human resumes it.

## Open decisions

1. Which repository paths should hold the reusable template and each project's PRDs and feature records?
2. Which intake fields are essential for each task type, and which can be omitted for small tasks?
3. Which file or skill should implement automatic intake when the human invokes Loop?
4. What resource budget and success thresholds should the eventual pilot use?
5. What additional requirements does the human want before workflow implementation?

## Decision history

| Date | Decision or instruction | Effect |
| --- | --- | --- |
| 2026-12-10 | Use shared product context with focused feature records | Basis for the proposed workflow |
| 2026-12-10 | Include experiments in the feature workflow with explicit evaluation | Experiment fields and decisions retained |
| 2026-12-10 | Hold the end-to-end pilot while requirements evolve | Documentation only |
| 2026-12-10 | Define the workflow for future ideas across projects | Keep individual product requirements in their own repositories |
| 2026-12-10 | Begin building after human acceptance of the PRD, scope and workflow | Invocation starts intake; approval carries forward within scope |
| 2026-12-10 | Keep versioned PRDs and feature records in the project repository; Notion holds status and links | Storage responsibilities agreed; exact paths remain open |
| 2026-12-10 | Reserve separate adoption approval for experiments | Ordinary features close after agreed checks and required review. Experiments include a recommendation with reasons for the human decision. |
| 2026-12-10 | Use default effort limits for routine work and explicit budgets for experiments, unusually large work or meaningful cost | Stop on completion, effort limit, a persistent blocker after the allowed retry, or a human decision. |
| 2026-12-10 | Set routine task defaults | Allow 30 minutes per task and one focused fix and recheck for the same failure. |
| 2026-12-25 | Raise the retry default from one to three | Allow up to three fix-and-recheck tries for the same failure, still within 30 minutes. Supersedes the retry count set on 2026-12-10. |
| 2026-12-25 | Enforce limits in Claude Code with a Stop hook | Three fixes per failure, eight per feature, 30 minutes. A task ends as done only after checks pass and the reviewer returns ready. Codex is not covered yet. |

## Existing workflow references

- [Repository instructions](AGENTS.md).
- [Role and skill map](ROLE-SKILL-MAP.md).
- [Handoff contract](HANDOFFS.md).
- [Orchestration](.agents/skills/orchestration/SKILL.md).
- [Bounded experiments](.agents/skills/experiment-loop/SKILL.md).
- [Review](.agents/skills/review/SKILL.md).

These references describe the current workflow. Requirements introduced by this draft remain proposals until accepted and implemented in the relevant instructions.
