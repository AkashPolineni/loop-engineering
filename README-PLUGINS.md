# Integrations

All of these are optional. Connect only what the product needs. Without them, the loop uses Git, your task messages and `HANDOFFS.md`.

## Notion and Linear

| | Notion | Linear |
| --- | --- | --- |
| Answers | What is this project, and who is it for? | What is being worked on right now? |
| Holds | Purpose, users, people, goals, key decisions, links | Tasks and bugs, one ticket each |
| Changes | When the project itself changes | As the work moves |

Ticket flow in Linear:

1. **Open** a ticket for each approved task or bug, with its acceptance criteria.
2. **In progress** when an agent starts it.
3. **In review** when checks and the reviewer pass, with the evidence linked.
4. **Closed** only after you approve.

New bugs and ideas get their own tickets, so they don't creep into the current task. Git stays the source of truth for code and check results. The `orchestration` skill holds the full rules.

## Connect before you use

A plugin counts as ready only when it is connected **and** one real read works. The [build runner](README.md#plugins-must-work-before-the-build-starts) enforces this. In a normal chat, the `orchestration` skill tells the agent to do the same.

## Setup

In Claude Code, follow the provider's own guide. In the ChatGPT desktop app, install the plugin from its plugin directory if one is offered. In the Codex CLI, run `codex mcp list` first, then add only what's missing:

| Integration | Use it for | Codex CLI | Guide |
| --- | --- | --- | --- |
| Notion | Project page | `codex mcp add notion --url https://mcp.notion.com/mcp` | [Notion](https://developers.notion.com/guides/mcp/get-started-with-mcp) |
| Linear | Tasks and bugs | `codex mcp add linear --url https://mcp.linear.app/mcp` | [Linear](https://linear.app/docs/mcp) |
| GitHub | Pull requests and issues | See guide | [GitHub](https://github.com/github/github-mcp-server/blob/main/docs/remote-server.md) |
| Playwright | Testing in a real browser | `codex mcp add playwright -- npx -y @playwright/mcp@latest` | [Playwright](https://github.com/microsoft/playwright-mcp) |
| Context7 | Current library docs | `codex mcp add context7 --url https://mcp.context7.com/mcp/oauth` | [Context7](https://context7.com/docs/clients/codex) |
| Figma | Reading a design file | `codex mcp add figma --url https://mcp.figma.com/mcp` | [Figma](https://developers.figma.com/docs/figma-mcp-server/) |
| Screenrove | UI references | `codex mcp add screenrove --url https://screenrove.com/mcp` | [Screenrove](https://screenrove.com/agents) |
| Sentry | Runtime errors | `codex mcp add sentry --url https://mcp.sentry.dev/mcp` | [Sentry](https://mcp.sentry.dev/) |
| Google Drive | Project documents | Use the app's own connection | [Connecting apps](https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt) |

Notion, Linear, Context7, Figma and Sentry also need `codex mcp login <name>`.

Never put tokens in a chat, a command or this repo. Start a new session after connecting something, then ask for one real read to confirm it works.
