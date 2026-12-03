# Codex setup

## Clone and open

```sh
git clone https://github.com/AkashPolineni/loop-engineering.git
cd loop-engineering
```

Open the folder as a project in Codex and trust it when prompted. Start a fresh session after cloning or changing agent files. Codex discovers repo guidance in `AGENTS.md`, project roles in `.codex/agents/`, and skills in `.agents/skills/`.

## Ten roles

Ask Codex to delegate a bounded task to the named role. A role file gives its job, expected boundaries, and handoff format.

- `researcher`: inspect repos and sources; return evidence, gaps, and options.
- `lead_orchestrator`: turn the human-approved goal into tasks, ownership, dependencies, and checkpoints.
- `planner_scope_analyst`: turn an idea or issue into a scoped brief, user stories, acceptance criteria, and impact map.
- `architect`: compare system-level options and recommend a supportable design for human approval.
- `developer`: implement one approved task.
- `debugger`: reproduce and diagnose a failure; return evidence and likely cause.
- `tester`: run agreed checks and report commands, results, and gaps.
- `reviewer`: independently inspect a diff and report evidence-backed findings.
- `security_analyst`: assess concrete security risks and mitigations.
- `code_push_developer`: prepare branch/commit and push only to the destination the human directed.

Example: “Have `researcher` inspect the payment flow read-only. Then have `lead_orchestrator` propose bounded tasks; wait for my scope decision before implementation.” The coordinator remains responsible for synthesis. Roles are reusable agent definitions; they are not separate programs or accounts.

## Concurrency and permissions

`.codex/config.toml` allows up to three spawned agents at once, excluding the coordinating session. Ten configured roles does not mean ten run concurrently.

Codex subagents inherit the parent session's sandbox and approval settings. A custom role TOML cannot set its own `sandbox_mode` or approval policy. Therefore:

- Choose a **read-only** parent permission mode when all delegated work must be read-only.
- Choose a write-enabled parent mode for implementation, test commands, or Git operations.
- In a mixed workflow, role instructions still guide researcher/reviewer behavior, but they are not per-agent security enforcement. Do not treat the reviewer role as technically read-only under a write-enabled parent session.

The code-push developer must be told the approved remote/branch and action. No force push, merge, or deployment without explicit human approval.

## Skills

Codex discovers reusable skills under `.agents/skills/<name>/SKILL.md`. Each role names its primary skill in its role instructions. Skills cover research, planning/scope, architecture, implementation, debugging, testing, review, security review, Git push, and concise communication. The shared concise-communication skill is not preloaded into every role. Ask for a skill by name or let Codex select one from its description; skills may be used by multiple roles.

## Files

- `AGENTS.md`: project-wide rules shared by Codex work.
- `.codex/agents/*.toml`: one role per file.
- `.codex/config.toml`: worker concurrency setting.
- `.agents/skills/*/SKILL.md`: reusable workflows.
- `ROLE-SKILL-MAP.md`: role-to-skill mapping.

Official docs: [custom agents and inheritance](https://developers.openai.com/codex/multi-agent), [skills](https://developers.openai.com/codex/skills), [config reference](https://developers.openai.com/codex/config-reference).
