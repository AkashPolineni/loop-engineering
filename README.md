# Loop Engineering

**Turn an idea into a finished product with AI agents that keep working until your checks pass and a reviewer agrees.**

AI coding agents tend to say "done" too early, repeat the same failed fix, and drift from what you asked for. Loop Engineering adds a gate at the moment the agent tries to finish. You set the goal and the checks; the loop keeps the agent working until they pass, or stops it and brings you the evidence.

```mermaid
flowchart LR
  A[Your idea] --> B[Agree scope and checks]
  B --> C[Build]
  C --> D{Checks pass?}
  D -- no --> E[Fix, up to 3 tries per error]
  E --> D
  D -- yes --> F{Reviewer agrees?}
  F -- no --> E
  F -- yes --> G[You approve]
  E -- limit reached --> H[Stop and report to you]
```

## What you get

| | Plain coding agent | With Loop Engineering |
| --- | --- | --- |
| Who decides it's done | The agent | Your checks, then a separate reviewer |
| When a fix fails | It may retry the same idea | A debugger must find a different cause |
| When it's stuck | It may keep going | It stops at a limit and reports options |
| Scope and release | Easy to drift | You approve scope, merges and releases |

It also includes ten specialist roles, reusable skills, and optional [Notion, Linear and other integrations](README-PLUGINS.md).

## Quick start

You need Git, Python 3 and [Claude Code](README-CLAUDE.md) on macOS or Linux.

1. Clone this repo next to your project:

   ```sh
   git clone https://github.com/AkashPolineni/loop-engineering.git
   ```

2. Open Claude Code in **your project** and ask:

   > Copy `CLAUDE.md`, `AGENTS.md`, `HANDOFFS.md`, `.claude/` and `scripts/loop.py` from `../loop-engineering` into this repo. Merge with anything already here; don't overwrite it. Show me the changes.

3. Start a new session, then describe what you want:

   > Use the loop to build [your idea]. Propose the scope, checks and roles first, and wait for my approval.

You approve the scope and the start command. The loop takes it from there.

## Pick a team for your product

You don't need all ten roles every time. Start with the core three and add specialists when the product calls for them.

| Your product | Roles |
| --- | --- |
| Any task (core) | `developer`, `reviewer`, plus `debugger` when a fix fails |
| New idea with unclear scope | Add `researcher` and `planner_scope_analyst` |
| Several services, or choices that are hard to undo | Add `architect` |
| Logins, payments, health or personal data | Add `security_analyst` |
| Large or risky test plan | Add `tester` |
| Work split across several agents | Your main chat coordinates, or use `lead_orchestrator` |
| Commit and push handled by an agent | Add `code_push_developer` |

For example, an AI X-ray detection tool would use the core three plus researcher, planner, architect and security analyst. One of its checks should test the model on patients it has never seen and fail below a threshold you agree on. Passing it would not make the tool safe for clinical use; that needs clinicians and regulatory approval.

## Status

The loop gate has automated tests on simulated input and works in Claude Code only. In [Codex](README-CODEX.md), the same roles and limits are written instructions, not enforced. There are no benchmark results yet, so there is no measured claim that it beats a single agent. See [how to try it](TESTING.md).

## More

[Claude Code setup and loop gate](README-CLAUDE.md) · [Codex setup](README-CODEX.md) · [Integrations](README-PLUGINS.md) · [Testing](TESTING.md) · [Requirements](PRD.md) · [Changing this repo](MAINTAINERS.md) · [MIT licence](LICENSE)
