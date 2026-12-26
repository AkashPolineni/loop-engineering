# Codex setup

Codex uses the same roles, skills and handoff rules as Claude Code. **To have the loop enforced, use the [build runner](README.md#how-to-use-it).** In a normal Codex chat, retry limits and review are only instructions.

## Set up your project

1. Add these to the root of your project, merging with anything already there: `AGENTS.md`, `HANDOFFS.md`, `.codex/` and `.agents/`.
2. Open that project in Codex and trust it when asked.
3. Start a fresh session so Codex finds the new files.

In the ChatGPT desktop app, choose **Codex** and make your project the primary folder. Agent files in a secondary folder are not picked up, and a regular ChatGPT Project chat is not a Codex session. Cloud tasks only see files committed to the repository.

Personal settings belong in `~/.codex/` and `~/.agents/skills/`. Keep team setup in the project so it travels with the repo.

## Use it

> Use the orchestration skill to build [your idea]. Propose the scope, checks and roles first, and wait for my approval.

Let your main chat coordinate and ask it to start each role by name. The [team guide](README.md#pick-a-team-for-your-product) shows which roles to use, and [Changing Loop Engineering](MAINTAINERS.md#roles-and-skills) lists what each one does.

`.codex/config.toml` allows three spawned agents at once, plus your main chat.

## Permissions

Codex agents inherit the main session's sandbox and approval settings; a role file can't set its own. If the session can write, so can the `reviewer`. Use a read-only session when all the delegated work must be read-only.

Name the remote, branch and action before asking for a push. Agents must not force-push, merge or deploy without your approval.

Official docs: [custom agents](https://developers.openai.com/codex/multi-agent), [skills](https://developers.openai.com/codex/skills), [config](https://developers.openai.com/codex/config-reference).
