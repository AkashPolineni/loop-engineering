# Codex setup

For external tools, read [plugin and MCP setup](README-PLUGINS.md). Use the [single end-to-end pilot prompt](README.md#end-to-end-pilot-check) to check integrations and build one approved local demo. Plugin installation, account authorization, and functional verification are separate steps.

## Clone and open

```sh
git clone https://github.com/AkashPolineni/loop-engineering.git
cd loop-engineering
```

Open the folder as a project in Codex and trust it when prompted. Start a fresh session after cloning or changing agent files. Codex discovers repo guidance in `AGENTS.md`, project roles in `.codex/agents/`, and skills in `.agents/skills/`.

## Where these files live

Use the project locations for shared Loop Engineering setup:

- `AGENTS.md`: shared project instructions at the **root of the project repo**.
- `.codex/config.toml`: settings for this trusted project, including its worker limit.
- `.codex/agents/<role>.toml`: one Codex custom agent definition per role.
- `.agents/skills/<skill>/SKILL.md`: reusable skills available in this project.

Personal Codex locations are different: `~/.codex/config.toml`, `~/.codex/agents/<role>.toml`, `~/.codex/AGENTS.md`, and `~/.agents/skills/<skill>/SKILL.md`. These apply to your Codex home, not the whole team. If `CODEX_HOME` is set, it replaces the default `~/.codex` location for Codex-home files. Keep team setup in the project repo so it travels with that repo.

`AGENTS.md` is Markdown instructions; custom Codex agent definitions are TOML. Claude Code uses separate files: `CLAUDE.md`, `.claude/agents/*.md`, and `.claude/skills/`. Don't put Codex custom-agent TOML files under Claude's folders.

## Use it on this repo or your application

To test the setup files in this repository:

```sh
git clone https://github.com/AkashPolineni/loop-engineering.git
cd loop-engineering
codex
```

You can also open the cloned `loop-engineering` folder in the Codex app. Trust the project if prompted, then start a fresh session.

## Run it in the ChatGPT desktop app

You do not need the terminal. Open the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown, then create or open a local project and select the repository folder. For an existing app, make that app repo the primary folder. Trust it if prompted and start a new Codex chat.

For this pilot, choose **Local** first so the prompt can inspect the setup and wait for your approval before creating a worktree or editing files. After you approve a task, have Codex work in that task's dedicated worktree. The app also has a **Worktree** environment for starting an already-approved task in an isolated checkout.

Put or merge `AGENTS.md`, `.codex/`, and `.agents/` at the root of the application repo. If you attach `loop-engineering` as a secondary folder for reference, Codex does not automatically discover its agent/config files there. A regular ChatGPT Project chat is not the same as a Codex chat for local code work. For Cloud tasks, the shared files need to be committed to the target repository and available to that cloud environment; files only in your local home directory are not shared remotely.

Once the correct repo is open in Codex, paste the [End-to-end pilot check](README.md#end-to-end-pilot-check) from the main README. Supply the canonical Notion page, project search terms, and Figma URL if available. The prompt checks GitHub, Notion, Drive, Context7, Screenrove, Linear, Sentry, Figma, Hermes, and Playwright as applicable. It reports unavailable tools/access separately and waits for approval before demo implementation or installations.


For the full development loop on your own application, make the application repo the active Codex project. Add or merge `AGENTS.md`, `.codex/`, and `.agents/` into that repo's root; preserve any existing instructions or settings. If using Claude Code too, add the matching Claude files there. Then open the application repo (or run `codex` from its root), trust it if prompted, and paste the **End-to-end pilot check** from the Loop Engineering README. Pick a small task; the pilot waits for your approval before edits. A clone of the setup repo does not automatically configure a separate application repo.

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
