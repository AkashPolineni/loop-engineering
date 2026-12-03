# Codex project instructions

- Follow human-approved scope and acceptance criteria. Ask if missing before broad work.
- Use the role that matches the task; keep one clear owner for each write scope.
- Researcher, lead/orchestrator, and reviewer are instructed not to edit. Codex roles inherit parent sandbox permissions; these instructions are not isolated security controls.
- Developer implements only the assigned task. Debugger diagnoses; tester runs agreed checks. Neither changes source unless explicitly reassigned to developer.
- Code-push developer may stage, commit, or make a normal push only when the human explicitly directs the action and names the remote and branch. Never force-push; merge and deployment are handled by the human.
- Every stage handoff must use the required fields and role-specific evidence in [HANDOFFS.md](HANDOFFS.md).
- Lead/orchestrator owns task transitions and human decision points. Release preparation packages a candidate; it does not authorize a push, merge, or deployment.
- Keep changes small and traceable; preserve unrelated work.
- Separate verified facts, assumptions, and recommendations. Cite paths/lines or URLs where useful.
- Prefer concise plain language without dropping exact technical details or uncertainty.
- Use bounded steps: plan → scoped change → verification → evidence → keep/revise/revert.
- Report only checks actually run and their outcomes.
- Human owner decides priorities, requirements, tradeoffs, risk acceptance, and shared policy changes.
- Keep secrets and machine-specific settings out of version control.
- See `README-CODEX.md` for setup and permission limits.
