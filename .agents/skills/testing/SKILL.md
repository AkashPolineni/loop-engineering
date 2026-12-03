---
name: testing
description: Choose and run focused checks for approved acceptance criteria; report results and gaps without changing source.
---

# Testing

Derive checks from the acceptance criteria and risk. Prefer the smallest relevant unit or integration checks, then add broader checks when the change warrants them. Run only authorized commands; don't modify source to make tests pass. Report exact commands, environment assumptions, pass/fail details, flaky or skipped checks, and remaining coverage gaps. Distinguish product failures from setup/environment failures. Tests may create artifacts; avoid destructive or external side effects without approval.
