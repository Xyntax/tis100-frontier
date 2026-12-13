# Scoring

Each puzzle has a Pareto frontier. Lower cycles, nodes and instructions are better. A solution stays on the frontier when no eligible competitor matches or beats it on every metric. For example, 100/4/20 and 100/8/10 can coexist. A program can qualify without holding any individual record.

## Categories

The [pinned simulator](../simulator.sha) must parse the save in strict mode and pass every fixed test. It scores cycles on those tests. Each random test gets up to five times the fixed score, capped at 150,000 cycles.

| Category | Random tests passed | Can displace |
|---|---|---|
| Normal | All | Any category |
| Cheat (/c) | Above 5% but below 100% | /c and /h |
| Hardcoded (/h) | At most 5% | /h |

The simulator assigns the category. Achievement flags have no effect. An equal score wins across categories in the order shown. Within a category, the first accepted score wins. A verified save may fill an identical score-only entry. The verified program carries its own credits and the original score remains in history.

We run seeds 0 through 999, [reported counterexamples](../regressions.json) and 5,000 fresh consecutive seeds together. Image Test Patterns 1 and 2 use fixed tests only. Exposure Mask Viewer skips invalid seeds. Receipts give the actual counts. A sample cannot prove correctness on every input.

## Reading the tables

The [summary](../README.md) shows normal records. The [cheat](../c.md) and [hardcoded](../h.md) summaries use the same rules. For each column, take all programs tied at the minimum. Show the winner for each remaining metric and the winner for their product, removing duplicates. For a product tie, use the earlier entry. Puzzle pages list the entire frontier.

## Challenges

Open an issue with the entry ID, puzzle and evidence. Include the failing seed when available. Maintainers review exceptional cases and can add a regression seed or disqualify an entry. Recomputing the frontier can restore previously displaced solutions.
