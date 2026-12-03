# Loop Engineering handoff

Updated: 2026-12-03

## Repository

- Repo: [AkashPolineni/loop-engineering](https://github.com/AkashPolineni/loop-engineering)
- Visibility: private. The account you switch to needs repository access before cloning.
- Clone:
  ```sh
  git clone https://github.com/AkashPolineni/loop-engineering.git
  cd loop-engineering
  ```
- Start a fresh Codex or Claude Code session from the cloned directory so project instructions, roles, and skills load.

## Current contents

- Separate onboarding: `README-CODEX.md` and `README-CLAUDE.md`.
- Shared project guidance: `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
- Seven Codex custom roles in `.codex/agents/`: researcher, lead_orchestrator, developer, debugger, tester, reviewer, code_push_developer.
- Seven Claude Code subagents in `.claude/agents/` with the same role lineup.
- Six workflow skills mirrored under `.agents/skills/` and `.claude/skills/`.
- Main `README.md` contains the team workflow, permission notes, external workflow references, and an **Agent setup check** prompt.
- Codex concurrency is set to three spawned agents at a time, excluding the coordinating session. This is a concurrency cap, not the number of configured roles.

## Permission behavior to remember

Codex subagents inherit their parent session's sandbox and approval settings. A role TOML cannot make one Codex agent read-only by setting `sandbox_mode`; setting the parent session to read-only applies to all its delegated agents. Researcher/reviewer instructions are behavioral guidance in a write-enabled Codex session, not independent security controls.

Claude Code subagents have role-specific tool allowlists. Researcher, lead_orchestrator, and reviewer omit file-write tools. Debugger/tester use Bash, which can still have side effects. Code-push developer needs Git access and must only use the remote, branch, and action the human specifies.

Do not force-push, merge, or deploy without explicit human approval. Do not store credentials or account tokens in this repo.

## Next action

1. Sign into the GitHub account that should use the repo and ensure it has access to the private repository.
2. Clone the repo and open it in Codex or run `claude` inside the cloned directory.
3. Run the **Agent setup check** prompt from `README.md` in a fresh session.
4. Confirm which roles and skills load. Record any missing role or delegation failure; do not assume the setup check passed if an agent could not be invoked.
5. If the next account does not have GitHub access, request access from the repository owner before attempting clone.

## Current scope and decisions

- Workflow aim: support a human-led research-to-end-product loop for up to six semester-break projects and a university research project.
- The human owner makes scope, priority, tradeoff, risk-acceptance, and release decisions.
- Existing Git repositories should be inventoried and reviewed before cleanup; do not delete or archive them during inventory.
- Project-specific inventory, candidate projects, and university research selection are not yet recorded in this repo.
