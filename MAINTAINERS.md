# Changing Loop Engineering

## Where to change files

| Change | Edit |
| --- | --- |
| Shared project rules | `AGENTS.md`; `CLAUDE.md` imports it |
| A role | `.claude/agents/<role>.md` **and** `.codex/agents/<role>.toml` |
| A skill | `.agents/skills/<skill>/SKILL.md`, then run `python3 scripts/sync_skills.py`. Never edit `.claude/skills/` by hand |
| Loop limits and gate | `scripts/loop.py`, with tests in `tests/test_loop.py` |
| Build runner | `scripts/build.py` and `scripts/plugins.py`, with tests in `tests/test_build.py` |
| Hooks and approval prompts | `.claude/settings.json` |
| Handoff format | `HANDOFFS.md` |
| Codex worker limit | `.codex/config.toml` |
| Requirements and decisions | `PRD.md` |
| Integrations | `README-PLUGINS.md` |

If you change a limit, update `scripts/loop.py`, the `orchestration` skill, `HANDOFFS.md`, `PRD.md` and `README-CLAUDE.md` together.

## Roles and skills

| Role | Does | Skill |
| --- | --- | --- |
| `researcher` | Finds evidence and options | `research` |
| `lead_orchestrator` | Splits and coordinates work | `orchestration` |
| `planner_scope_analyst` | Turns an idea into scope and acceptance criteria | `planning-scope` |
| `architect` | Compares system designs | `architecture` |
| `developer` | Builds one approved task | `implementation`; `experiment-loop` for measured experiments |
| `debugger` | Finds the cause of a failure | `debugging` |
| `tester` | Runs agreed checks | `testing` |
| `reviewer` | Reviews the change independently | `review` |
| `security_analyst` | Assesses security risks | `security-review` |
| `code_push_developer` | Commits and pushes where you say | `git-push`; `release-prep` for releases |

Any role can use `concise-communication` for long logs or handoffs. Each Claude agent lists its skills under `skills:`; each Codex agent names its skill in its instructions.

A product may need a specialist that isn't here, such as a model evaluator. Add it to that product's repo rather than this one unless most projects would use it.

## Make a change

1. Create a branch and make the smallest change.
2. Run `python3 scripts/sync_skills.py --check` and `python3 -m unittest discover -s tests`.
3. For workflow changes, run the [trial](TESTING.md#try-the-loop) in a fresh session.
4. Open a pull request. A person reviews and merges it.

Keep secrets, personal paths and private links out of the repo. Report only checks you actually ran.

## Inspirations

[Caveman](https://github.com/JuliusBrussee/caveman) for concise output, and [Karpathy's autoresearch](https://github.com/karpathy/autoresearch) for the bounded change, measure, keep-or-revert loop.
