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
- `.codex/agents/<role>.toml`: focused project-scoped agent role definitions.
- `.agents/skills/<skill-name>/SKILL.md`: reusable workflow instructions. Skills can be shared across roles; they are not one file per agent.
- `.codex/config.toml`: optional project-level Codex settings, such as agent concurrency.
- `README.md`: onboarding, workflow, setup, and contribution guide.

Keep files concise. Put detailed references or scripts alongside the skill that needs them. Review external skill material before adapting it.

## Setup on another computer

1. Get access to this private GitHub repository, install Git, and clone it:

   ```sh
   git clone https://github.com/AkashPolineni/loop-engineering.git
   cd loop-engineering
   ```

2. Open this folder as the project in Codex. Codex reads the repo-level `AGENTS.md` automatically. Keep user-specific authentication, model choices, and machine paths in each person's own Codex settings; do not commit credentials.
3. Put shared project skills under `.agents/skills/<skill-name>/SKILL.md`. Each skill needs YAML `name` and `description` front matter. Add `references/`, `scripts/`, or `assets/` only when that workflow needs them.
4. Put project-scoped custom agent definitions in `.codex/agents/<agent-name>.toml`. Keep each role focused and state its write/read limits, expected handoff, and when it must ask the human.
5. If the project needs a project-level concurrency setting, add it to `.codex/config.toml`. Keep personal settings in `~/.codex/config.toml`; avoid copying one person's absolute paths or account configuration to teammates.
6. Start a new Codex session after setup, confirm the roles and skills are discoverable, and test on a small task before relying on the workflow.

Typical project layout:

```text
loop-engineering/
├── README.md
├── AGENTS.md
├── .codex/
│   ├── config.toml
│   └── agents/
│       ├── researcher.toml
│       ├── developer.toml
│       └── reviewer.toml
└── .agents/
    └── skills/
        ├── research/SKILL.md
        ├── implementation/SKILL.md
        ├── review/SKILL.md
        └── release-prep/SKILL.md
```

`AGENTS.md`, agent TOML definitions, and skills serve different purposes: repository-wide rules, named roles, and reusable workflows. A skill is shared by workflows that need it; agents do not need one separate `SKILL.md` each. Codex also has built-in `default`, `worker`, and `explorer` agents; custom roles can be added only where they improve a repeatable workflow.

## External workflow references

- **Caveman:** [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman). The project includes a Caveman skill and optional tools for reducing verbose agent output and tool output. Review the upstream `SKILL.md` and license before adapting it. Start with concise, plain-language replies while preserving exact code, commands, errors, and important meaning. Measure total input/output tokens and task quality against a simple “be concise” instruction; do not assume a token-saving percentage.
- **Karpathy autoresearch:** [karpathy/autoresearch](https://github.com/karpathy/autoresearch). Its `program.md` defines an agent's research instructions; the loop edits a bounded file, runs a fixed-budget experiment, measures a metric, and keeps or discards the change. This repository is for model-training research, not a general development lifecycle. Adapt the bounded change → repeatable check → evidence → keep/revert pattern to our projects; do not copy its training code or make autonomous changes to our shared judgment rules.

These are references to inspect, not dependencies. The Loop Engineering project must retain human scope decisions, feedback, risk acceptance, and release approval.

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
3. Draft the base `AGENTS.md`, project-scoped agent TOML files, and focused skills.
4. Use Antigravity to research the workflow and university research opportunity; save sources and recommendations.
5. Run the workflow on the pilot, capture human feedback, and revise the kit.

## Contributing

Propose changes with the reason, evidence, affected projects, and expected benefit. Keep changes small and reviewable. Human owner approval is required for changes that alter project priorities, shared judgment rules, or release behavior.