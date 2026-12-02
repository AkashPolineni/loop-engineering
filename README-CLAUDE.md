# Claude Code setup

## Clone and open

```sh
git clone https://github.com/AkashPolineni/loop-engineering.git
cd loop-engineering
claude
```

Use Claude Code in the repository directory and accept its trust prompt if shown. Start a fresh session after cloning or changing agent files. Project guidance is in `CLAUDE.md`; custom subagents are in `.claude/agents/`; skills are in `.claude/skills/`.

## Use the roles

Ask Claude Code to use a named subagent, for example: “Use the researcher subagent to inspect the data pipeline. Return evidence and open questions; do not edit files.” Claude Code can also delegate when appropriate. The main conversation coordinates work and owns synthesis.

- **researcher**: read-only investigation; returns sources, evidence, assumptions, and questions.
- **developer**: implements only the approved task; reports files changed and verification.
- **reviewer**: read-only independent review; reports findings by severity with file/line evidence.

Project skills are loaded from `.claude/skills/<name>/SKILL.md`. Invoke one by asking Claude Code to use its skill name, or allow automatic selection based on its description. Skills define workflows, not separate agents; any role can use them. Skill content is mirrored with `.agents/skills/` for Codex, so keep both copies in sync.

## First run

1. Give the coordinator a concrete task, acceptance criteria, and constraints.
2. Use research before implementation when requirements or evidence are unclear.
3. Confirm the plan as the human owner before broad or consequential changes.
4. Have one developer own each write scope; delegate review separately after edits.
5. Run the checks appropriate to the project and report actual results.
6. Review release notes and recovery steps; the human approves merge/deploy.

Keep parallel work limited to independent tasks. Avoid having multiple agents edit the same files. Credentials, personal settings, and machine-specific paths stay outside this repository.

## Files

- `CLAUDE.md`: repo-wide Claude Code guidance.
- `.claude/agents/*.md`: project subagent roles with explicit capabilities.
- `.claude/skills/*/SKILL.md`: reusable workflows shared across roles.

Official references: [Claude Code subagents](https://docs.anthropic.com/en/docs/claude-code/sub-agents), [Claude Code skills](https://docs.anthropic.com/en/docs/claude-code/skills).
