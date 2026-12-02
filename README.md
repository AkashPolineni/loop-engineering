# Loop Engineering

Loop Engineering is a human-led, AI-assisted development workflow. A small team of focused agents helps move projects from research to a reviewed, release-ready result. The human owner sets direction, judges tradeoffs, gives feedback, and approves releases.

## What this repository is for

- Share the workflow and its setup across the team.
- Keep reusable Codex guidance, agent roles, and skills under version control.
- Track decisions and improve the workflow from reviewed feedback.
- Organize a portfolio of six semester-break projects and a university research project.

This repository starts as a planning and documentation home. It does not yet contain configured agents or skills.

## Team workflow

1. **Scope:** The human owner chooses the project, user problem, constraints, and acceptance criteria.
2. **Research:** Gather evidence, inspect the existing repository, and separate findings from assumptions.
3. **Plan:** Present options, effort, dependencies, and risks. The human owner chooses the approach.
4. **Build:** Implement a small, bounded increment with clear ownership and a reviewable handoff.
5. **Review:** An independent reviewer checks the result against the criteria and records evidence and risks.
6. **Feedback:** The human owner accepts the increment or gives corrections. The team proposes any lasting guidance updates for review.
7. **Release:** Prepare checks, notes, and rollback steps. Merge and deployment require explicit human approval.
8. **Learn:** Review the outcome and adjust project priorities or proposed workflow guidance.

## Roles

| Role | Responsibility | Human checkpoint |
| --- | --- | --- |
| Lead / coordinator | Break work into bounded tasks, manage handoffs, combine findings | Confirms scope and brings decisions to the human owner |
| Researcher | Investigate the problem, repository, constraints, and evidence | Human chooses which evidence and tradeoffs matter |
| Developer | Implement the approved increment | Human reviews product direction and feedback |
| Independent reviewer | Find defects, missing criteria, and unsupported claims | Human accepts remaining risk or requests changes |
| Release preparer | Collect checks, release notes, and recovery steps | Human explicitly approves merge or deployment |

These are responsibilities, not five agents that must always run in parallel. Begin with at most 3–4 active agents, including the coordinator, and use parallel work only for independent tasks.

## Human judgment and learning

- Agents may research, recommend, implement, and critique within the agreed scope.
- The human owner decides priorities, requirements, acceptable tradeoffs, and whether work is good enough.
- Record important decisions with context, evidence, and whether they apply only to one project or more broadly.
- Treat a new preference as a proposal until the human owner confirms it. Do not silently turn one-off feedback into a permanent rule.
- Pause for human input when the task changes scope, evidence conflicts, a material tradeoff is unresolved, or a release action is proposed.

## Codex files (planned)

- `AGENTS.md`: shared repository instructions and working agreements.
- `.codex/agents/*.toml`: focused agent role definitions, after verifying the format supported by the installed Codex version.
- `.agents/skills/<skill-name>/SKILL.md`: reusable workflow instructions. Skills describe a task or workflow and can be shared across roles; they are not one file per agent.
- `README.md`: onboarding, workflow, setup, and contribution guide.

Keep these files concise. Put detailed references or scripts alongside the skill that needs them. Review external skill material before adapting it.

## Project portfolio

The target is to prepare six projects for delivery during semester break. Before committing to dates, list the candidate repositories, choose a small useful outcome for each, and check effort, dependencies, available time, and risks. Select one low-risk project as the workflow pilot. Separately shortlist the next university research project using its selection criteria, feasibility, novelty, and available evidence.

## Setup status

- GitHub connector access was verified for the account that owns this repository.
- The Codex CLI authentication on the original workstation may need a separate refresh.
- Agent definitions, skills, project inventory, and the Antigravity research brief are not yet included.
- Do not delete or archive existing repositories during inventory; review each proposed cleanup first.

## Working agreements

- Use isolated worktrees for concurrent development when appropriate; assign one clear owner per workstream.
- Follow repository-specific instructions and preserve unrelated work.
- Use documented, repeatable checks; report commands and results accurately.
- Keep secrets out of commits, logs, and notes.
- Prepare merges and releases for review; do not merge or deploy without explicit human approval.

## Next steps

1. Add the selected team members and confirm this repository's visibility and access needs.
2. Inventory existing repositories and choose the six-project portfolio and pilot.
3. Verify Codex agent and skill formats; draft the base `AGENTS.md` and focused skills.
4. Use Antigravity to research the workflow and university research opportunity; save sources and recommendations.
5. Run the workflow on the pilot, capture human feedback, and revise the kit.

## Contributing

Propose changes with the reason, evidence, affected projects, and expected benefit. Keep changes small and reviewable. Human owner approval is required for changes that alter project priorities, shared judgment rules, or release behavior.