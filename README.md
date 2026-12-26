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

You need Git, Python 3, and [Codex](README-CODEX.md) or [Claude Code](README-CLAUDE.md) signed in, on macOS or Linux.

```sh
git clone https://github.com/AkashPolineni/loop-engineering.git
mkdir my-game && cd my-game
python3 ../loop-engineering/scripts/build.py "a two-player tank game for the browser" --agent codex
```

Run it in your own terminal, not inside an agent chat. For a hackathon or client brief, pass the original text and anything you won't allow:

```sh
python3 ../loop-engineering/scripts/build.py --brief brief.md --limit "no paid API" --agent claude
```

A program runs the loop, so the agent can't skip a step:

1. **Plan.** Every requirement must quote your words and say how it will be proven. A second agent looks for anything missing.
2. **You approve** the plan and the commands it will run. If a limit breaks a requirement, you see the conflict here.
3. **For each feature:** one agent writes tests, which must fail first. They are then locked. Another agent builds, the program runs the checks, and a third agent reviews against your words.
4. **You try each feature.** Say what's wrong and it becomes the next thing to fix.
5. **Final check** of the whole product against your words.
6. **Walkthrough.** You get `docs/WALKTHROUGH.md` with an architecture diagram, the build stages from Git, known limits and practice questions.
7. **Pull request.** It asks before pushing anything. You read the pull request and merge it yourself.

### Plugins must work before the build starts

Name the ones you want with `--use`, or let the plan suggest them:

```sh
python3 ../loop-engineering/scripts/build.py --brief brief.md --use notion --use linear
```

If a plugin is missing, the build stops and shows the commands to connect it; type `yes` to run them. The runner then makes one real read to prove it works. You can type `skip`, and the skip is recorded.

- **Notion** gets a page with the architecture diagram, build stages and limits.
- **Linear** gets one ticket per feature: in progress, in review, then done only after you approve. This adds about three short agent sessions per feature.
- **Others**, such as Context7 or Playwright, are available to the agents that build, test and review.

It stops after three fixes for the same error or eight for a feature, and asks you what to do. If you hit a usage limit or close the terminal, continue with `--resume`. Work stays on its own Git branch until you say yes to pushing it.

Already have a project and want to work in chat instead? Use the [Claude Code loop gate](README-CLAUDE.md#loop-gate).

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

The build runner works with Codex and Claude Code. It has automated tests with stand-in agents, but it has not yet built a real product. Agents can still write weak tests or miss a problem in review, so try each feature yourself. It opens a pull request but does not deploy the product. In a normal chat, only Claude Code has a gate; Codex chats rely on written instructions. There are no benchmark results yet, so there is no measured claim that it beats a single agent. See [how to try it](TESTING.md).

## More

[Claude Code setup and loop gate](README-CLAUDE.md) · [Codex setup](README-CODEX.md) · [Integrations](README-PLUGINS.md) · [Testing](TESTING.md) · [Requirements](PRD.md) · [Changing this repo](MAINTAINERS.md) · [MIT licence](LICENSE)
