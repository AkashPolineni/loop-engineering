# Testing Loop Engineering

Start with the integration test and pass its report to the pilot. Use the full checklists to validate a setup. For routine work, check the integrations and behaviors the task depends on.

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
