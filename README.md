# Loop Engineering

A human-led, AI-assisted workflow for taking research through implementation, debugging, testing, review, and release. The human owner sets scope, judges tradeoffs, gives feedback, and approves consequential decisions.

## Start here

- Codex users: [README-CODEX.md](README-CODEX.md)
- Claude Code users: [README-CLAUDE.md](README-CLAUDE.md)
- Plugins, MCP servers, and Hermes: [README-PLUGINS.md](README-PLUGINS.md)
- Verify integrations first with the [integration test prompt](#integration-test-prompt), then run the [end-to-end pilot](#end-to-end-pilot-check).
- Shared team rules: [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md)

Clone the repo, open it as the working project, and start a fresh session so local agent and skill files are discovered.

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
- **Claude Code:** subagent tool allowlists can omit Edit/Write for researcher, lead, and reviewer. Debugger/tester need shell commands to investigate or run checks; shell can also modify files, so follow session permissions and keep tasks bounded. Code-push role uses Git commands and should require human direction for remote/branch and push.
- Human owner decides priorities, requirements, tradeoffs, acceptable risk, and whether work is good enough. Pause when scope changes, evidence conflicts, or a material choice is unresolved. Feedback on one task is not automatically a permanent policy change.

## Integration test prompt

Run this first in a fresh Codex or Claude Code session at the target repo root. Read [plugin setup and prerequisites](README-PLUGINS.md) and fill in the inputs. For this setup repo, use [Loop Engineering — Project State](https://app.notion.com/p/42eaba6f04be81759fe8f909442fba0e). Save the test report for the pilot.

```text
Run a read-only integration test for Loop Engineering.

Inputs:
- Target repository URL and local root: [fill in]
- Canonical Notion project-state page URL: [fill in]
- Drive project search terms: [fill in]
- Demo topic and framework for reference and docs lookups: [fill in; default: React/Vite local task tracker]
- Figma file/frame URL: [fill in, or none]

1. Discover instructions and state
- First read AGENTS.md / CLAUDE.md, README-CODEX.md or README-CLAUDE.md, README-PLUGINS.md, HANDOFFS.md, relevant role/skill files, and the canonical Notion page when accessible. Do not create a substitute state page to manufacture a pass.
- Announce terminal commands before running them. Clearly flag approval requests and browser/sign-in steps requiring my attention. Do not print secrets.
- Confirm the actual Git root, branch, working-tree status, latest relevant commit, and remote. Preserve unrelated changes. Flag Git/Notion differences and uncertain timestamps; Git is authoritative for code/checks. Do not resolve discrepancies by guessing or modifying shared state.
- Report the configured roster: researcher, lead_orchestrator, planner_scope_analyst, architect, developer, debugger, tester, reviewer, security_analyst, and code_push_developer.
- For every role, report whether its agent definition exists, its mapped skill exists, whether it can be loaded/invoked in this session, and whether it was actually invoked. Do not infer runtime availability from a file alone.

2. Verify integrations with read-only calls
- GitHub: read the target repository's README through its configured connector/MCP. A local file read or account lookup alone is insufficient.
- Notion: read the canonical project-state page. Record its link and any omitted/truncated content that limits the check.
- Google Drive: search relevant project terms; refine a broad/empty search once if useful. Distinguish no relevant matches from an access failure or malformed query.
- Context7: resolve the chosen framework/library and retrieve documentation relevant to the demo before using its APIs.
- Screenrove: search for two relevant UI references, retrieve their images, and inspect them. Cite screen links and capture dates. Prefer Screenrove; do not use Mobbin. Use original copy and branding.
- Linear: list teams and projects, following pagination where needed. Empty projects are not automatically a failure.
- Sentry: list organizations, record each returned region URL, and list projects using that region. Do not guess the region or claim physical data residency was audited.
- Figma: if a file URL is supplied, read that file/node using the Figma tools and their required session/skill workflow. If none is supplied, mark SKIPPED. Authentication/identity alone is not a file-read pass. Do not create a file just to get a URL.
- Hermes: check command presence, version, and setup status without starting jobs, configuring providers, or spending model credits. Report installation and model readiness separately. If missing or no provider is connected, record the gap and stop at that boundary.
- Use configured tools, not a substitute browser/CLI route that would hide a failing integration. If tools or authorization are unavailable, mark BLOCKED and continue independent read-only checks. Do not install/reconnect integrations without approval.

3. Report the results and stop
- Report PASS, FAIL, BLOCKED, or SKIPPED for each check, with exact operations, evidence, and limitations. PASS means the scoped operation succeeded, even if an authorized list was empty. FAIL means an executed check contradicted expectations. BLOCKED means a prerequisite prevented it. SKIPPED means a conditional check was omitted.
- Include the tested revision, session context, role roster, and gaps for the pilot. Playwright demo interactions belong in the pilot.
- End after reporting. Leave implementation, worktrees, installations, external edits, and paid actions for separate approval.
```

## End-to-end pilot check

Run the [integration test prompt](#integration-test-prompt) first. Supply its report to the pilot. The pilot validates the engineering workflow through one approved local demo and its evidence.

### Results and closeout

The expanded end-to-end pilot is on hold. The earlier [role-availability pilot](https://github.com/AkashPolineni/loop-engineering/commit/37b09ebee4658d690a604e4034b8c4a55bf8eb4c) provides partial evidence. Its results are recorded in [Project State](https://app.notion.com/p/42eaba6f04be81759fe8f909442fba0e).

| Check | Recorded result |
| --- | --- |
| Earlier role-availability pilot | The project record reports ten roles invoked sequentially, independent review with no findings, and passing `git diff --check` and `git diff --cached --check`. |
| Fresh session and automatic role loading | Unverified. The coordinator retained prior pilot history, and role invocations did not verify automatic loading of repository instructions. |
| Selected integrations, demo build, Playwright checks, review, and cleanup for the expanded pilot | Pending a complete run and its evidence report. Report each item separately, including any blocked or skipped step. |
| Workflow gates in the current revision | The [workflow PRD](PRD.md) and [handoff contract](HANDOFFS.md) define the checks. Runtime verification remains pending. Revisit GitHub gates if the pilot identifies a specific gap they can address. |

When the pilot resumes, link its dated evidence report here. Record the tested revision, per-check outcomes, and any remaining gaps before declaring the pilot complete.

### Pilot prompt

```text
Run one bounded end-to-end pilot of the Loop Engineering workflow for an approved local demo.

Inputs:
- Target repository URL and local root: [fill in]
- Integration test report: [paste or link]
- Demo/framework: [default: minimal local task tracker with React and Vite]
- Applicable PRD or requirements revision: [fill in]

1. Review the setup and test report
- Read the repository instructions, applicable setup guide, HANDOFFS.md, relevant role/skill files, and the integration test report.
- Confirm the Git root, revision, worktree status, and relevant tool access in this session. Preserve unrelated changes. Keep earlier test results distinct from operations you verify here.
- If the report is missing, ask for it before proposing implementation. If the repo, revision, authorization, or task requirements have materially changed, identify which checks need a targeted rerun. Surface any blockers that require approval to continue.
- Use only the roles needed for the pilot. Request a developer and a separate read-only reviewer when available. If independent review is unavailable, report it as BLOCKED.

2. Propose and wait
- Propose the smallest local tracker with three sample tasks (one complete), a labeled new-task form, blank-title rejection, completion toggling, and a completion count. State that data resets on reload unless persistence is explicitly approved.
- Define observable acceptance criteria: initial sample state; trimmed task creation and cleared input; empty/whitespace rejection; toggling in both directions with correct count; desktop and narrow layouts without horizontal overflow; successful production build; Playwright interactions, error inspection and screenshots; review; process cleanup.
- List dependencies/installations, exact owned files, artifact location, task owner, isolation method, and verification commands. Use a dedicated branch/worktree for a repo change; an approved scratch directory is acceptable for a standalone demo.
- Name the applicable PRD or requirements revision. Restate scope, constraints, and acceptance criteria, and wait for my confirmation before implementation, worktree creation, or new installations. Report integration gaps so I can decide whether a partial pilot is useful.
- Use the routine limit of 30 minutes per task and one focused fix and recheck for the same failure, within that limit. Agree on a separate budget if the approved task is an experiment, unusually large, or has meaningful cost.

3. Build and test after approval
- Have the assigned developer build only the approved demo in its isolated location. Do not alter external records or unrelated files.
- Install only agreed dependencies after approval and record resolved versions/lockfile. Run the appropriate production build/checks; record actual commands and exit results.
- Start a local server bound to loopback. Record only processes you start so cleanup does not affect existing services.
- Through the configured Playwright MCP, open the production preview in a separate tab/context; inspect rendering and sample state; reject blank/whitespace titles; add a padded title and verify trimming/input clearing; toggle completion on and off and verify counts.
- Check desktop and narrow viewports, console/page errors, and failed network requests. Capture screenshots and inspect them. Save evidence in the tool's allowed output directory; copy to the approved artifact location if needed. If the MCP cannot run, report BLOCKED; a standalone script does not establish its functional pass.
- Have a separate read-only reviewer inspect source/diff and evidence against every acceptance criterion. Route fixes to the same developer and location; rerun only checks justified by the changes. Label self-review explicitly if that is all that was possible.
- Record new feature ideas for later prioritization and continue the approved task. Pause affected work if new information blocks it or invalidates its scope. Report the stop reason and remaining work if the limit is reached or the blocker persists after the allowed retry.
- In all outcomes, close only pilot tabs and stop processes you started; confirm the preview listener has stopped. Preserve evidence for review and state any cleanup still needed.

4. Report evidence and limits
- Report PASS / FAIL / BLOCKED / SKIPPED separately for every pilot check and acceptance criterion, with the exact operation and supporting evidence.
- PASS means the scoped operation succeeded. An empty authorized list can pass retrieval while finding no project/document. FAIL means an executed check contradicted expectations. BLOCKED means a prerequisite prevented it. SKIPPED means a conditional check was omitted with a reason.
- Include source links, artifact paths, actual terminal commands/outcomes, dependency versions, review findings, role roster, limitations, and cleanup/rerun instructions. Distinguish historical evidence from this session's checks.
- For ordinary features, record closure after the agreed checks and required review. For an experiment, add the baseline comparison, reasoned recommendation, and human decision or its pending status.
- Show any proposed Notion state update and wait for approval before saving it; treat any write-back as a separate action.
- Never claim an agent ran, a connector worked, a memory update persisted, or a check passed without observed evidence. Do not infer runtime permission enforcement from role files.

Do not purchase anything, modify external records, change shared instructions or access, install/configure providers, start Hermes jobs, or spend model credits without explicit approval. Do not commit, push, merge, or deploy as part of this pilot. A later explicit Git authorization must name the account, remote, branch, and action.
```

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
```

Skills describe reusable workflows that roles can invoke; they are not one private skill file per agent. The same authored skills are mirrored in both platform folders. Keep paired files in sync.

## Where to change files

Edit the source files in your local clone. The paths below are repo-relative; use the matching file for the change, rather than editing a generated or cached copy.

| Change | Edit these files |
| --- | --- |
| Shared project rules | `AGENTS.md` for Codex and `CLAUDE.md` for Claude Code. Keep shared workflow guidance aligned. |
| A role’s responsibility or boundaries | `.codex/agents/<role>.toml` and `.claude/agents/<role>.md`. Update the matching role on both platforms. |
| Role-to-skill mapping | `ROLE-SKILL-MAP.md` and the relevant role files. Keep the skill name and path valid on each platform. |
| A reusable skill workflow | `.agents/skills/<skill>/SKILL.md` and its matching `.claude/skills/<skill>/SKILL.md`. Keep the authored content in sync. |
| Handoff format and rules | `HANDOFFS.md`. |
| Codex worker limit | `.codex/config.toml`. |
| Platform setup steps | `README-CODEX.md` for Codex, `README-CLAUDE.md` for Claude Code; update this README when the shared overview or repo map changes. |
| Plugin/MCP/Hermes setup and functional checks | `README-PLUGINS.md`; keep the integration test and pilot prompts in this README linked and aligned. |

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
- To use the workflow on an application, add or merge the shared files into the **root of that application's repo**: `AGENTS.md`, `.codex/`, and `.agents/`; include `HANDOFFS.md` and `ROLE-SKILL-MAP.md` if the team will use them. Preserve and merge any files the application repo already has.
- If the team also uses Claude Code, bring over the matching `CLAUDE.md`, `.claude/agents/`, and `.claude/skills/` files too. These are separate Claude Code files.
- Then open the application repo itself in Codex or launch Codex from its root. Run the [integration test](#integration-test-prompt), then the [pilot](#pilot-prompt) there with one small task. The pilot pauses for approval before creating a worktree or editing files.
- Don't nest the application repo inside `loop-engineering` and expect its agent setup to load automatically. The setup must be at the root of the repo Codex is working in, or installed in that user's Codex-home locations.

### Make a change and share it

1. Clone the repo and make one focused branch/worktree for the change.
2. Edit the listed source file. For paired role or skill files, update both platform copies and the role-to-skill map if the mapping changed.
3. Review `git diff` to confirm only the intended files changed. Keep secrets, tokens, and personal machine paths out.
4. Start a fresh Codex or Claude Code session so it discovers the updated agent and skill files. Run the [integration test](#integration-test-prompt) and [end-to-end pilot](#pilot-prompt) for workflow changes.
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
- Shared skill workflows belong in both .agents/skills/<skill>/SKILL.md and .claude/skills/<skill>/SKILL.md.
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
