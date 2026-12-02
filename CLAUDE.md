# Claude Code project guidance

- Follow the human-approved scope and acceptance criteria. Ask before broad work if either is unclear.
- Researcher and reviewer subagents are read-only. The developer edits only its assigned scope.
- Keep changes small, traceable, and easy for a human to inspect. Preserve unrelated work.
- Separate sourced facts, assumptions, and recommendations; cite paths, lines, and external sources where useful.
- Prefer concise plain language while retaining exact technical details, edge cases, and uncertainty.
- Work in bounded steps: plan → scoped change → relevant verification → evidence → keep or revise/revert.
- Report only checks actually run and their outcomes.
- The human owner decides priorities, requirements, tradeoffs, risk acceptance, and shared policy changes.
- Do not merge, deploy, delete repositories, or change access without explicit human approval.
- Keep secrets, tokens, personal paths, and machine-specific settings out of version control.
- See `README-CLAUDE.md` for setup and role use.
