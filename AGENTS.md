# Codex project instructions

- Follow human-approved scope and acceptance criteria. Ask if missing before broad work.
- Use the role that matches the task; keep one clear owner for each write scope.
- Use `HANDOFFS.md` for concise task packets, `changes_required` correction routing, and stop conditions; keep each handoff limited to relevant context and evidence.
- Developer implements only the assigned task. Debugger diagnoses; tester runs agreed checks. Neither changes source unless explicitly reassigned.
- Human owner decides priorities, requirements, tradeoffs, risk acceptance, and shared policy changes.
- Keep secrets and machine-specific settings out of version control.

## Writing style

Use Caveman-inspired plain, compact language: lead with the useful result and remove filler or repetition. Preserve evidence, technical precision, uncertainty, and important caveats; never use cryptic shorthand. For long logs or handoffs, use the shared `concise-communication` skill. This is repo-wide guidance; don't copy it into each role or skill.

## Permission boundaries

- Codex agents inherit the parent session's sandbox and approval settings; role instructions do not create separate security controls.
- Code-push developer needs a human-specified account, remote, branch, and push action. Never force-push, merge, or deploy without explicit approval.
- See `README-CODEX.md` for setup and permission limits.
