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

## How to use it

### 1. Set up once

You need macOS or Linux with:

- Git and Python 3
- [Codex](README-CODEX.md) or [Claude Code](README-CLAUDE.md), installed and signed in
- [GitHub CLI](https://cli.github.com/) (`gh auth login`), only if you want the loop to open pull requests

```sh
cd ~
git clone https://github.com/AkashPolineni/loop-engineering.git
```

### 2. Try something tiny first

Keep each product in its own folder, outside `loop-engineering`:

```sh
mkdir ~/falling-blocks && cd ~/falling-blocks
python3 ~/loop-engineering/scripts/build.py "a browser game where you dodge falling blocks with the arrow keys. It is done when I can play a round, lose, see my score and restart." --agent codex
```

Run it in **your own terminal**, not inside a Codex or Claude chat. The loop needs your answers, and an agent can't give them for you.

If you cloned `loop-engineering` somewhere else, change the path. To use a project you already have, run the command inside it after committing your changes.

### 3. Choose your options

| You want | Add |
| --- | --- |
| To use a full brief instead of one sentence | `--brief brief.md` |
| To rule something out | `--limit "no paid API"` |
| Claude Code instead of Codex | `--agent claude` |
| A Notion page or Linear tickets | `--use notion` or `--use linear` |
| To continue a build that stopped | `--resume` |
| To drop an unfinished build and start again | `--new` with your idea or brief |

`--limit` and `--use` can be repeated. For example:

```sh
python3 ~/loop-engineering/scripts/build.py --brief brief.md --limit "no paid API" --use notion
```

End your idea or brief with **"It is done when ..."** so there is a clear finish line.

### 4. What you do while it runs

| The loop | You |
| --- | --- |
| **Shows a plan.** Each requirement quotes your words and says how it will be proven. A second agent looks for gaps. | Ask, "If all of this passes, do I have what I wanted?" Read the commands too, because they run on your computer. Type `yes`, or say what to change. |
| **Checks plugins.** Building doesn't start until each planned plugin works. | Type `yes` to run the connect commands, or `skip` to build without it. |
| **Builds a feature.** One agent writes tests, which must fail first and are then locked. Another builds, the program runs the checks, and a third reviews. | Wait. |
| **Asks you to try it.** | Use it yourself. Type `yes`, or say what you saw and what you expected: "The tank keeps sliding after I let go; it should stop." |
| **Gets stuck** after three fixes for one error, or eight for a feature. | Say what to try next, or press Enter to stop. |
| **Finishes.** It checks the whole product, writes a walkthrough, and offers a pull request. | Read the walkthrough, then see step 5. |

### 5. When it finishes

1. Read `docs/WALKTHROUGH.md`. It has an architecture diagram, the build stages, known limits, and interview questions to practise.
2. Type `yes` if you want a pull request. If the project isn't on GitHub, the loop creates a private repo first.
3. Review the pull request and **merge it yourself**. The loop never merges.
4. Deploy it yourself. The loop doesn't do this yet.

### If something goes wrong

| Problem | What to do |
| --- | --- |
| You hit a usage limit or closed the terminal | Run the same script with only `--resume`, from the product's folder |
| "Commit or stash your changes first" | Commit your own edits, then run it again |
| "Your approval is needed" | You're running it through an agent. Use your own terminal |
| A plugin won't connect | Type `skip`, or press Enter to stop, fix it and `--resume` |
| You want to see what each agent was told | Look in `.git/loop-build/agents` in the product's folder |

### Plugins

- **Notion:** a project page with the architecture diagram, main parts, build stages and limits.
- **Linear:** one ticket per feature: in progress, in review, then done only after you approve. This adds about three short agent sessions per feature.
- **Others**, such as Context7 or Playwright, are available to the agents that build, test and review.

Each feature uses at least three agent sessions, so start with a small version if you're close to your usage limit.

Prefer to work in a normal chat? Use the [Claude Code loop gate](README-CLAUDE.md#loop-gate).

## Pick a team for your product

This applies to normal chats. The build runner always uses its own planner, auditor, tester, developer, debugger and reviewer.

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
