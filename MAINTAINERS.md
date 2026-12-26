# Maintaining Loop Engineering

Find the source files for a change in the [file map](#where-to-change-files).

## Team roles

| Agent | Owns | Does not own |
| --- | --- | --- |
| Researcher | Evidence, source-backed findings, gaps, and options | Product decisions or implementation |
| Lead / orchestrator | Scope breakdown, task assignment, dependencies, handoffs, human decision points | Unapproved product choices or code edits |
| Planner / Scope Analyst | Specifications, acceptance criteria, and code impact | Architecture decisions or implementation |
| Architect | System-level options and technical recommendations | Product priorities or unapproved implementation |
| Developer | One approved implementation task | Expanding scope or release approval |
| Security Analyst | Security risks and mitigations | Declaring a system secure from a limited review |
| Debugger | Reproduction, root cause analysis, diagnostic evidence | Fixes unless reassigned to developer |
| Tester | Planned checks, test evidence, and coverage gaps | Changing implementation to make checks pass |
| Reviewer | Independent read-only critique and findings | Fixing the reviewed change |
| Code-push developer | Prepare branch, stage, commit, and push the approved change | Pushing to an unspecified destination or overriding human approval |

There are ten role definitions per platform. The number of configured roles is different from the concurrency limit: Codex is set for at most three spawned workers at once, plus the coordinating session. Use only roles needed for the task. Run dependent work serially and assign one owner to each write scope.

## Team loop

1. **Human scopes** the user problem, constraints, and acceptance criteria.
2. **Researcher** gathers repo and external evidence, separating facts from assumptions.
3. **Lead / orchestrator** proposes small tasks, owners, dependencies, and risks; the human approves scope.
4. **Developer** implements one bounded task.
5. **Debugger and tester** diagnose behavior and run the agreed checks.
6. **Reviewer** independently inspects the change and evidence.
7. **Code-push developer** prepares the branch/commit/push handoff when requested; the human confirms destination and release actions.
8. **Human gives feedback**; shared rules change only after human confirmation.

## Permissions and human judgment

Role instructions describe responsibilities. Platform permissions govern actual actions.

- **Codex:** custom agents inherit the parent session's sandbox and approval mode. Putting `sandbox_mode = "read-only"` in an agent TOML does not isolate that agent. Use a read-only parent session when all delegated work should be read-only; use a write-enabled parent session for coding, testing, or push work, and treat read-only role instructions as behavioral guidance rather than a security boundary.
- **Claude Code:** subagent tool allowlists can omit Edit/Write for researcher, lead, and reviewer. Debugger/tester need shell commands to investigate or run checks, and reviewer needs them to read diffs; shell can also modify files, so follow session permissions and keep tasks bounded. Code-push role uses Git commands and should require human direction for remote/branch and push.
- Human owner decides priorities, requirements, tradeoffs, acceptable risk, and whether work is good enough. Pause when scope changes, evidence conflicts, or a material choice is unresolved. Feedback on one task is not automatically a permanent policy change.

## Repository map

```text
AGENTS.md                         Shared repo rules (Codex)
CLAUDE.md                         Shared repo rules (Claude Code)
README-CODEX.md                   Codex setup and usage
README-CLAUDE.md                  Claude Code setup and usage
README-PLUGINS.md                 Integration purposes, setup, checks, and troubleshooting
PRD.md                            Loop Engineering requirements and pilot follow-ups
.codex/config.toml                Codex worker limit
.codex/agents/*.toml              Ten Codex role definitions
.agents/skills/*/SKILL.md         Codex reusable workflows
.claude/agents/*.md               Ten Claude Code role definitions
.claude/skills/*/SKILL.md         Claude Code reusable workflows
.claude/settings.json             Claude Code hooks that run the loop gate
scripts/loop.py                   Loop gate: checks, retry limits, review gate
```

Skills describe reusable workflows that roles can invoke; they are not one private skill file per agent. The same authored skills are mirrored in both platform folders. Edit `.agents/skills/`, then run `python3 scripts/sync_skills.py` to update `.claude/skills/`. CI fails if they differ.

## Where to change files

Edit the source files in your local clone. The paths below are repo-relative; use the matching file for the change, rather than editing a generated or cached copy.

| Change | Edit these files |
| --- | --- |
| Shared project rules | `AGENTS.md` for Codex and `CLAUDE.md` for Claude Code. Keep shared workflow guidance aligned. |
| A role’s responsibility or boundaries | `.codex/agents/<role>.toml` and `.claude/agents/<role>.md`. Update the matching role on both platforms. |
| Role-to-skill mapping | `ROLE-SKILL-MAP.md` and the relevant role files. Keep the skill name and path valid on each platform. |
| A reusable skill workflow | `.agents/skills/<skill>/SKILL.md`, then run `python3 scripts/sync_skills.py`. Do not edit `.claude/skills/` by hand. |
| Workflow requirements | [PRD.md](PRD.md). |
| Handoff format and rules | [HANDOFFS.md](HANDOFFS.md). |
| Codex worker limit | `.codex/config.toml`. |
| Platform setup steps | `README-CODEX.md` for Codex, `README-CLAUDE.md` for Claude Code; update this README when the shared overview or repo map changes. |
| Plugin/MCP/Hermes setup and functional checks | `README-PLUGINS.md`; keep the prompts in `TESTING.md` linked and aligned. |

### Project files vs. personal Codex files

For a team workflow, keep shared setup inside the target project repository and commit it. A teammate gets those files by cloning or updating that repo. Files in a user's home directory are personal to that Codex installation/home and are not shared just by cloning this repo.

| Scope | Codex settings | Custom agents | Instructions | Skills |
| --- | --- | --- | --- | --- |
| Project (shared with this repo) | `.codex/config.toml` | `.codex/agents/<role>.toml` | `AGENTS.md` at the repo root | `.agents/skills/<skill>/SKILL.md` |
| Personal (one Codex home) | `~/.codex/config.toml` | `~/.codex/agents/<role>.toml` | `~/.codex/AGENTS.md` | `~/.agents/skills/<skill>/SKILL.md` |

`~` means the current user's home directory. If `CODEX_HOME` is set, Codex uses that location instead of the default `~/.codex` for Codex-home files. Use the project paths for this team's shared roles, settings, and skills; don't put shared setup only in a personal folder. Codex custom agent definitions are TOML. `AGENTS.md` contains instructions; it is not an agent definition. Project config is loaded only when the project is trusted. See the [Codex config](https://developers.openai.com/codex/config-reference), [custom agent](https://developers.openai.com/codex/multi-agent), [instruction](https://developers.openai.com/codex/agents-md), and [skill](https://developers.openai.com/codex/skills) docs.

### Run this setup on the right project

- To check the setup repo itself, clone it, open the `loop-engineering` folder in Codex (or launch Codex from that folder), trust it when prompted, and start a fresh session.
- **ChatGPT desktop app:** open the ChatGPT dropdown and select **Codex** (not a regular ChatGPT chat). Create or open a local Codex project and add the cloned application repo folder as its primary folder. Trust the project if prompted, then start a new Codex chat.
- For this pilot, choose **Local** so you can inspect state and approve the proposed task before any worktree or file changes. After you approve the task, have Codex create/use that task's dedicated worktree. Use the app's **Worktree** environment for a task when the scope is already approved and you want Codex to create its isolated checkout at chat start.
- The project files must be inside the primary application repo. Attaching the Loop Engineering repo as a secondary folder gives it as reference material, but Codex does not automatically discover its agent/config files from a secondary folder. Merge/copy the shared files into the application repo root first.
- A regular ChatGPT Project is different from a Codex project: for coding against local files, switch to **Codex** in the desktop app. For **Cloud**, make sure the target GitHub repo contains the shared setup files; local files in your computer's `~/.codex` are not part of the remote cloud environment.
- To use the workflow on an application, add or merge the shared files into the **root of that application's repo**: `AGENTS.md`, `HANDOFFS.md`, `.codex/`, and `.agents/`; `ROLE-SKILL-MAP.md` is optional. Preserve and merge any files the application repo already has.
- If the team also uses Claude Code, bring over the matching `CLAUDE.md`, `.claude/`, and `scripts/loop.py` files too. These are separate Claude Code files.
- Then open the application repo itself in Codex or launch Codex from its root. Run the [integration test](TESTING.md#integration-test-prompt), then the [pilot](TESTING.md#pilot-prompt) there with one small task. The pilot pauses for approval before creating a worktree or editing files.
- Don't nest the application repo inside `loop-engineering` and expect its agent setup to load automatically. The setup must be at the root of the repo Codex is working in, or installed in that user's Codex-home locations.

### Make a change and share it

1. Clone the repo and make one focused branch/worktree for the change.
2. Edit the listed source file. For skills, run `python3 scripts/sync_skills.py`; for roles, update both platform copies. Update the role-to-skill map if the mapping changed.
3. Review `git diff` to confirm only the intended files changed. Keep secrets, tokens, and personal machine paths out.
4. Start a fresh Codex or Claude Code session so it discovers the updated agent and skill files. Run the [integration test](TESTING.md#integration-test-prompt) and [end-to-end pilot](TESTING.md#pilot-prompt) for workflow changes.
5. Commit and push through the team’s approved Git workflow. Teammates should update their clone from the shared branch and start a fresh session before using the changes.

If a file’s purpose or mapping is unclear, check `ROLE-SKILL-MAP.md` and the platform setup guide before editing. Do not change account-level permissions or credentials through this repo.

### Ready-to-use prompt for Codex

Paste this into a fresh Codex session opened in the project repository. Replace `[describe the change]` with the requested change.

```text
I’m new to this Loop Engineering repo. Please make this change: [describe the change].

First inspect README.md, README-CODEX.md, AGENTS.md, ROLE-SKILL-MAP.md, and the relevant role/skill files. Identify the exact source file or files for the requested change and briefly explain why those are the right locations.

Then make the smallest necessary edit in this repository:
- Shared rules belong in AGENTS.md and CLAUDE.md.
- Role behavior belongs in the matching .codex/agents/<role>.toml and .claude/agents/<role>.md files.
- Shared skill workflows belong in .agents/skills/<skill>/SKILL.md; then run python3 scripts/sync_skills.py to update .claude/skills/.
- Update ROLE-SKILL-MAP.md and relevant setup docs if a role-to-skill mapping or setup path changes.
- Use HANDOFFS.md for stable handoff rules and .codex/config.toml for the Codex worker limit.

Preserve unrelated content and existing user changes. If the repository is not open or accessible, tell me how to open or clone it; do not create a separate copy elsewhere. Use direct repository/file editing tools when available. Use computer/browser control only if direct file access is unavailable and the required UI is already accessible; stop and tell me if sign-in or access is needed.

Ask before making an ambiguous or broad change, changing permissions/authentication, or committing, pushing, merging, or publishing. Otherwise make the requested edit, then report the changed paths, any matching platform copies updated, and relevant validation performed. Do not claim validation you did not run.
```

## Workflow inspirations

- [Caveman](https://github.com/JuliusBrussee/caveman): concise plain-language output and less unnecessary context. Our skills are original; measure token use and task quality rather than assuming savings.
- [Karpathy's autoresearch](https://github.com/karpathy/autoresearch): bounded hypothesis → change → repeatable measurement → keep/revert. Its training-specific setup is not a general SDLC.

## Project aim

Use this workflow to prepare six semester-break projects and identify a strong next university research project. Inventory candidate repos, choose a useful outcome for each, estimate effort/dependencies/risks, and select a low-risk pilot. Keep project selection evidence-based and human-owned.

## Safe collaboration

- Give each workstream one owner; use isolated worktrees for concurrent development when useful.
- Follow each project repo's instructions and preserve unrelated work.
- Keep credentials, personal paths, and machine-specific configuration out of commits.
- Report verification commands and results accurately; do not claim checks that were not run.
- Prepare releases for review. Do not merge or deploy without explicit human approval.
- Do not delete or archive existing repositories during inventory; review proposed cleanup first.

## Official setup references

- [Codex custom agents](https://developers.openai.com/codex/multi-agent) · [Codex skills](https://developers.openai.com/codex/skills) · [Codex config](https://developers.openai.com/codex/config-reference)
- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents) · [Claude Code skills](https://code.claude.com/docs/en/skills)
