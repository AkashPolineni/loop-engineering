# Codex project instructions

- Follow human-approved scope and acceptance criteria. Ask if missing before broad work.
- Use the role that matches the task; keep one clear owner for each write scope.
- Use `HANDOFFS.md` for concise task packets, `changes_required` correction routing, and stop conditions; keep each handoff limited to relevant context and evidence.
- For project continuity, follow the `orchestration` skill: Git is authoritative for code and checks. If the human uses them, Notion describes the project and Linear tracks its tasks and bugs; neither is required. The coordinator maintains both and flags anything that conflicts with Git.
- The coordinator creates or selects one branch, dedicated worktree, and focused implementation session for each independent coding task or deliverable (feature, experiment, bug fix). Include the branch, worktree path, owner, and owned files in the assignment. Keep one task per worktree; follow-up commits and requested fixes stay on that task's branch and worktree.
- Never have concurrent writers share a worktree; sequence tasks with overlapping files or decisions. Reviewers inspect the task diff without editing; route fixes to the same owner and worktree. After integration, run relevant checks on the integrated result and remove the finished worktree.
- Developer implements only the assigned task. Debugger diagnoses; tester runs agreed checks. Neither changes source unless explicitly reassigned.
- Human owner decides priorities, requirements, tradeoffs, risk acceptance, and shared policy changes.
- Keep secrets and machine-specific settings out of version control.

## Writing style

Use Caveman-inspired plain, compact language: lead with the useful result and remove filler or repetition. Preserve evidence, technical precision, uncertainty, and important caveats; never use cryptic shorthand. For long logs or handoffs, use the shared `concise-communication` skill. This is repo-wide guidance; don't copy it into each role or skill.

## Permission boundaries

- Codex agents inherit the parent session's sandbox and approval settings; role instructions do not create separate security controls.
- Code-push developer needs a human-specified account, remote, branch, and push action. Never force-push, merge, or deploy without explicit approval.
- See `README-CODEX.md` for setup and permission limits.
