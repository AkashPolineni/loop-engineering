# Codex setup

## Clone and open

```sh
git clone https://github.com/AkashPolineni/loop-engineering.git
cd loop-engineering
```

Open the folder as a project in Codex and trust it when prompted. Start a fresh session after cloning or changing agent files. Codex discovers repo guidance in `AGENTS.md`, project roles in `.codex/agents/`, and skills in `.agents/skills/`.

## Seven roles

Ask Codex to delegate a bounded task to the named role. Role files define responsibilities and boundaries. Every result that moves between stages should use the required fields and role-specific evidence in [HANDOFFS.md](HANDOFFS.md).

- `researcher`: inspect repos and sources; return evidence, gaps, and options.
- `lead_orchestrator`: turn the human-approved goal into tasks, ownership, dependencies, and checkpoints.
- `developer`: implement one approved task.
- `debugger`: reproduce and diagnose a failure; return evidence and likely cause.
- `tester`: run agreed checks and report commands, results, and gaps.
- `reviewer`: independently inspect a diff and report evidence-backed findings.
- `code_push_developer`: prepare branch/commit and push only to the destination the human directed.

Example: “Have `researcher` inspect the payment flow read-only. Then have `lead_orchestrator` propose bounded tasks; wait for my scope decision before implementation.” The coordinator remains responsible for synthesis. Roles are reusable agent definitions; they are not separate programs or accounts.

## Concurrency and permissions

`.codex/config.toml` allows up to three spawned workers at once, excluding the coordinating session: four sessions total when all three worker slots are used. Seven configured roles does not mean seven run concurrently.

Codex subagents inherit the parent session's sandbox and approval settings. A custom role TOML cannot set its own `sandbox_mode` or approval policy. Therefore:

- Choose a **read-only** parent permission mode when all delegated work must be read-only.
- Choose a write-enabled parent mode for implementation, test commands, or Git operations.
- In a mixed workflow, role instructions still guide researcher/reviewer behavior, but they are not per-agent security enforcement. Do not treat the reviewer role as technically read-only under a write-enabled parent session.

The code-push developer may stage, commit, or make a normal push only when the human explicitly directs the action and names the remote and branch. Never force-push; merge and deployment are handled by the human.

## Skills

Codex discovers reusable skills under `.agents/skills/<name>/SKILL.md`. Skills cover concise communication, research, implementation, bounded experiments, review, and release preparation. Ask for a skill by name or let Codex select one from its description; skills may be used by multiple roles.

## Files

- `AGENTS.md`: project-wide rules shared by Codex work.
- `HANDOFFS.md`: shared stage handoffs and required evidence.
- `.codex/agents/*.toml`: one role per file.
- `.codex/config.toml`: worker concurrency setting.
- `.agents/skills/*/SKILL.md`: reusable workflows.

Official docs: [custom agents and inheritance](https://developers.openai.com/codex/multi-agent), [skills](https://developers.openai.com/codex/skills), [config reference](https://developers.openai.com/codex/config-reference).
