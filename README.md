# Loop Engineering

A human-led workflow for scoping, building, testing, and reviewing changes with AI agents.

## Start here

Open the target project at its repository root and follow the
[Codex setup guide](README-CODEX.md) or [Claude Code setup guide](README-CLAUDE.md).

<a name="integration-test-prompt"></a>
<a name="end-to-end-pilot-check"></a>
<a name="pilot-prompt"></a>
<a name="results-and-closeout"></a>

## Run the tests

Start with the integration test, then pass its report to the end-to-end pilot.
Both prompts and the results are in the [testing guide](TESTING.md).

## Where to change files

Use the [file map](MAINTAINERS.md#where-to-change-files) to find where to edit
project rules, agent definitions, skills, or handoffs. For example, shared Codex
agent definitions go in the project's `.codex/agents/` folder.
