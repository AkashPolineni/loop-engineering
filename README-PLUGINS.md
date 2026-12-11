# Plugins and integrations

Use this guide to reproduce the Loop Engineering integration setup, then run the [integration test prompt](README.md#integration-test-prompt) and pass its report to the [end-to-end pilot prompt](README.md#pilot-prompt). Installation is separate from a functional pass. A teammate must authorize their own accounts and have access to the target data.

This repository supplies workflow instructions, roles, and skills. It does not install integrations or carry account credentials. A plugin can bundle skills and connected apps; an MCP server exposes tools to a compatible client. Hermes is a separate agent application, not a required Codex plugin.

## What we keep and why

These are the integrations selected for the bounded pilot. They are not all required for every project. Use the subset that serves the approved task; the full integration pilot checks each row and reports missing access honestly.

| Integration | Purpose in the loop | When needed | Functional check |
| --- | --- | --- | --- |
| GitHub | Read source and review evidence; publish only when authorized | GitHub-hosted projects | Read the target repository's README through the connector/MCP, not just local Git |
| Notion | One canonical project-state record | Shared project continuity | Read the exact state page and compare its claims with Git |
| Google Drive | Discover project documents | Requirements or evidence stored in Drive | Search project terms; distinguish no matches from denied access |
| Context7 | Retrieve current framework/library documentation | Work using a library or framework | Resolve the chosen library, then retrieve relevant documentation |
| Screenrove | Inspect real UI references before UI work | UI research and design | Search for two relevant screens, retrieve their images, and inspect them |
| Playwright MCP | Exercise the local app in a real browser | Browser-based acceptance criteria | Render the app, add a task, toggle completion, inspect errors, capture screenshots |
| Linear | Read team and project context | Work tracked in Linear | List teams and projects; an empty project list can be valid |
| Sentry | Inspect runtime errors and project context | Projects with Sentry telemetry | List organizations, obtain the region URL, then list projects in that region |
| Figma | Read an existing design reference | A human supplies an accessible file/frame URL | Read that file/node; identity lookup alone is insufficient |
| Hermes | Optional separate agent runtime | A task explicitly calls for Hermes | Check installation and setup; treat model execution as a separate, approved test |

Screenrove is the selected UI-reference source for this pilot. Do not substitute Mobbin in this prompt. Other available plugins are outside this guide's selected stack; their presence is not a requirement to install or test them.

## Choose the setup route

### ChatGPT / supported Codex task view

1. Open the plugin directory, search for the provider, and review the plugin's apps and requirements.
2. Install it if offered, then complete Connect and the provider's authorization flow. Select the account that can access this project's data.
3. In a supported Codex task view, open Sources → Use plugins and select the installed plugin. Labels and availability vary by surface and workspace.
4. Start a fresh task/session when needed to load tools. Ask for the functional check in the table above.

No terminal command is required for this route. An installed plugin can still lack an authorized app connection. Workspace restrictions, provider permissions, and tool availability still apply. See [Plugins in ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) and [connecting app accounts](https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt).

Use the native GitHub, Notion, Google Drive, Linear, Sentry, or Figma plugin where available. For Google Drive, use this supported connection flow; this guide does not invent a Google-hosted MCP endpoint or an npm installer. If a provider is absent from the directory, report the capability as unavailable or use its documented MCP route below where supported.

### Local Codex CLI: manual MCP route

Use this route only when the needed integration is not already supplied by a plugin. Do not register duplicate servers. Run setup yourself or explicitly authorize the agent to do it; the pilot prompt does not grant installation or authentication changes.

Prerequisites: a working Codex CLI, network access, and a browser for OAuth. Playwright's local server also needs Node.js/npm and browser binaries compatible with its selected version. Follow the [Codex MCP guide](https://developers.openai.com/codex/mcp/) for your client version.

Inspect existing registration first:

```sh
codex mcp list
codex mcp --help
```

The following are independent setup commands, not a script to run blindly. Execute only missing integrations. The HTTP entries combine Codex's documented registration syntax with the provider's official endpoint. OAuth login requires your browser attention.

```sh
# Notion — authorize the workspace containing the canonical page.
codex mcp add notion --url https://mcp.notion.com/mcp
codex mcp login notion

# Context7 — manual OAuth endpoint; plugin users do not need this duplicate entry.
codex mcp add context7 --url https://mcp.context7.com/mcp/oauth
codex mcp login context7

# Screenrove — no account or API key required by this server.
codex mcp add screenrove --url https://screenrove.com/mcp

# Linear — authorize the intended workspace.
codex mcp add linear --url https://mcp.linear.app/mcp
codex mcp login linear

# Sentry — authorize the intended organization.
codex mcp add sentry --url https://mcp.sentry.dev/mcp
codex mcp login sentry

# Figma — connection alone does not supply a target file URL.
codex mcp add figma --url https://mcp.figma.com/mcp
codex mcp login figma

# Playwright MCP — first launch can download the package/browser dependencies.
codex mcp add playwright -- npx -y @playwright/mcp@latest
```

`@latest` follows upstream releases. For a reproducible team environment, choose and record an approved version after testing; do not infer a version from this guide. If browser binaries are missing, follow the server's returned installation instructions and request installation approval. A standalone Playwright script is not a substitute for checking the configured Playwright MCP.

For GitHub, prefer the connected plugin when available. For a manual server, follow [GitHub's remote MCP setup](https://github.com/github/github-mcp-server/blob/main/docs/remote-server.md), including its client-specific authentication instructions. The official base endpoint is `https://api.githubcopilot.com/mcp/`. Do not assume a generic OAuth login works for every client or put a personal access token in a command, chat, or committed configuration.

After setup, run `codex mcp list`, start a new Codex session, and request real tool reads. Listing a server or completing OAuth only establishes configuration/authentication, not a functional pass. CLI configuration does not automatically install a hosted ChatGPT plugin or configure a separate cloud executor. Keep credentials in supported private stores; do not copy personal configuration into this repository.

For Claude Code, use each provider's client-specific instructions linked below. Do not paste `codex mcp` commands into Claude Code. Both prompts are shared; setup commands depend on the client.

## Hermes: installation versus readiness

Hermes is optional for the local task-tracker demo. Use the [official installation guide](https://hermesagent.com/docs/getting-started/installation) for the current platform. On macOS/Linux/WSL2, the guide provides a source installer at `https://hermesagent.com/install.sh`; desktop packages and native Windows have separate instructions. Review the installer before running it, and request approval for installation. No Hermes installation is triggered by this repository.

For an existing installation, these checks do not request an agent task:

```sh
command -v hermes
hermes --version
hermes status
```

Record the version and whether a provider is connected. A stopped gateway is not a failure for local CLI use. Do not start gateways, schedulers, or jobs for this pilot. A launcher may need access to its installation locks even for status commands; report sandbox denial separately from a broken installation, and request the narrow approval needed for a retry.

If a provider is missing, stop before setup. The human chooses the account/provider and authorizes configuration. After that approval, the human can run `hermes model` to select a provider/model or `hermes setup` for the setup wizard. Enter secrets only in the provider's supported secure flow. See the [Hermes CLI reference](https://hermesagent.com/docs/reference/cli-commands).

A live model check requires separate authorization specifying the provider/model and a small usage limit. Until that succeeds, report **installation/setup checked; model execution untested or blocked**. Do not call a configured model name proof of a working provider. This guide does not authorize a paid request or prescribe a provider.

## Inputs for one complete pilot

Fill these into the prompt in [README.md](README.md#end-to-end-pilot-check):

- Target repository URL and local repository root.
- Canonical Notion project-state page URL. For this setup repository, use [Loop Engineering — Project State](https://app.notion.com/p/42eaba6f04be81759fe8f909442fba0e); other applications need their own page.
- Project keywords for Drive discovery.
- Small demo/task, chosen framework, acceptance criteria, and allowed dependencies.
- Figma file/frame URL if testing Figma; do not invent one or create an external file just to obtain a pass.
- Whether Hermes is installation-only or explicitly approved for configuration/model execution.

One prompt coordinates the checks; it cannot grant missing access or replace browser sign-in. Clearly flag required human actions. Continue independent read-only checks while a connection is unavailable. Pause before dependent implementation or installations.

## Evidence and troubleshooting

Use a separate status per integration and acceptance criterion:

- **PASS:** the requested operation ran successfully with evidence. An authorized empty list/search may pass the read operation while establishing that no relevant content was found.
- **FAIL:** an executed check contradicted its expected result. Include the operation, error, and any successful correction.
- **BLOCKED:** missing tools, permission, credentials, network, or another prerequisite prevented the check. State what is needed.
- **SKIPPED:** explicitly conditional or unnecessary check, with a reason; for example, no Figma URL supplied.

Scope the verdict: a PASS for Hermes installation is not a PASS for model execution; a PASS for Drive search does not prove a relevant document exists. Handle pagination before claiming a complete list. Do not turn HTTP 401/403, a timeout, or an invalid query into “no matches.” Correct a malformed query once before judging access. Use Sentry's returned region URL rather than guessing a US endpoint.

Save screenshots, console/network evidence, commands, and review notes in the approved artifact location. Browser MCP file-access roots can differ from shell permissions: save inside the allowed output directory, then copy to the approved artifact directory if necessary. Preserve existing browser tabs; close only pilot tabs, stop only processes you started, and verify the listener is gone. Report leftover artifacts and cleanup instructions; do not delete unrelated files.

The December 8, 2026 local pilot verified reads for GitHub, Notion, Drive, Context7, Screenrove, Linear, and Sentry, plus a build and Playwright interactions for the sample tracker. Drive found no Loop-named documents; Linear and Sentry project lists were empty. Figma file reading was skipped because no URL was supplied; a later identity lookup verified authentication only. Hermes version/status worked but showed no connected provider; model execution was not tested. Review was a self-review, not an independent role invocation. These are historical results, not guarantees for a teammate or a new session. Local screenshots and raw reports were not published with this guide.

## Official setup references

Setup links and examples were reviewed on December 9, 2026. Recheck upstream documentation if a client version or authorization flow changes.

- [Codex MCP configuration](https://developers.openai.com/codex/mcp/)
- [GitHub remote MCP](https://github.com/github/github-mcp-server/blob/main/docs/remote-server.md)
- [Notion MCP setup](https://developers.notion.com/guides/mcp/get-started-with-mcp)
- [Google/other app account connection](https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt)
- [Context7 for Codex](https://context7.com/docs/clients/codex)
- [Screenrove setup](https://screenrove.com/agents)
- [Playwright MCP setup and requirements](https://github.com/microsoft/playwright-mcp)
- [Linear MCP setup](https://linear.app/docs/mcp)
- [Sentry MCP setup](https://mcp.sentry.dev/)
- [Figma MCP setup](https://developers.figma.com/docs/figma-mcp-server/)
- [Hermes installation](https://hermesagent.com/docs/getting-started/installation) and [CLI commands](https://hermesagent.com/docs/reference/cli-commands)
