# Codex setup

## Clone and open

```sh
git clone https://github.com/AkashPolineni/loop-engineering.git
cd loop-engineering
```

Open this folder in Codex and trust it when Codex asks. Start a fresh session after cloning or changing agent files. The repo includes `AGENTS.md`, `.codex/config.toml`, role TOMLs, and `.agents/skills/`.

## Use the roles

Ask Codex to delegate a bounded task to `researcher`, `developer`, or `reviewer`. For example: “Have the researcher inspect the data pipeline and return evidence plus open questions. Do not edit files.” The coordinator remains responsible for task scope, handoffs, and summarizing results. Roles are available to Codex's multi-agent orchestration; they do not run as separate programs or require separate API keys.

- **researcher**: read-only investigation; returns sources, evidence, assumptions, and questions.
- **developer**: implements only the approved task; reports files changed and verification.
- **reviewer**: read-only independent review; reports findings by severity with file/line evidence.

Codex discovers repository skills under `.agents/skills/<name>/SKILL.md`. Ask for a skill by name or let Codex select one from its description. Skills cover concise communication, research, implementation, experiment loops, review, and release preparation. They can be used by any role; they are not private agent personalities.

## First run

1. Give the coordinator a concrete task, acceptance criteria, and constraints.
2. Use research before implementation when requirements or evidence are unclear.
3. Confirm the plan as the human owner before broad or consequential changes.
4. Have one developer own each write scope; delegate review separately after edits.
5. Run the checks appropriate to the project and report actual results.
6. Review release notes and recovery steps; the human approves merge/deploy.

Parallel worker limit is three, excluding the coordinator. Keep work serial when tasks depend on each other or edit the same files. Personal model selection and credentials belong in personal Codex settings, not this repository.

## Files

- `AGENTS.md`: repo-wide working rules.
- `.codex/agents/*.toml`: reusable role definitions.
- `.codex/config.toml`: project worker limit.
- `.agents/skills/*/SKILL.md`: task workflows shared across roles.

Official references: [Codex agents](https://developers.openai.com/codex/multi-agent), [Codex skills](https://developers.openai.com/codex/skills).
