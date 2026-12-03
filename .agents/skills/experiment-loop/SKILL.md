---
name: experiment-loop
description: Use for research or optimization work that can test a bounded hypothesis with a repeatable measurement.
---

# Bounded experiment loop

1. Human and team agree on hypothesis, one variable/change, metric, budget, and stop condition.
2. Record the baseline and how to reproduce it.
3. Make one scoped change; keep unrelated conditions fixed.
4. Run the same evaluation within the agreed budget; record result and relevant environment.
5. Compare against the metric and criteria. Recommend keep, revise, or revert with evidence.
6. Human decides when results are ambiguous, tradeoffs matter, or scope/metric should change. Present the outcome using every shared field in the repository's HANDOFFS.md.

Do not invent results, tune to an unapproved metric, run indefinite loops, or keep a change that fails its agreed criterion. Karpathy's autoresearch motivates the bounded measurement pattern; its training-specific setup is not assumed here.
