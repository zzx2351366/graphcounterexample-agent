---
name: spectral-counterexample-search
description: Search for counterexamples to the Wagner inequality lambda_1 + mu >= sqrt(n-1) + 1 and record every iteration for a reproducible research report.
compatibility: Works in Agent Skills-compatible research runtimes.
allowed-tools: spectral_counterexample record_research_artifact record_failed_path store_conclusion query_memory
metadata:
  title: Spectral Counterexample Search
  category: builtin
  tags: graph-theory,counterexamples,spectral,iteration
  skill-standard: agentskills.io/v1
---

# Spectral counterexample search

## Usage Hint
- Use this skill when the active research problem concerns the inequality lambda_1(G) + mu(G) >= sqrt(n-1) + 1 for connected graphs, or a refined version with a shifted constant.
- Always establish the known n = 19 baseline before proposing new results.

## Summary
- Turn the research problem into a measurable search loop: generate a candidate graph, compute lambda_1 and mu, check the signed gap, and refine the hypothesis.
- Preserve failed candidates explicitly; they are part of the required iteration evidence.

## Execution Steps
1. State the exact inequality being tested, including the value of the shift c.
2. Call `spectral_counterexample` with `action="reproduce_wagner"` and record the baseline gap (about -0.0804).
3. Call `spectral_counterexample` with `action="search"`, choosing a graph family and a fixed seed.
4. Inspect the best candidates. If the gap is negative, verify the explicit edge list with `action="evaluate"`.
5. If no counterexample appears, change one parameter at a time (family, n, seed, c) and record why.
6. Record every round with `record_research_artifact`; record unsuccessful hypotheses with `record_failed_path`.
7. Only store a conclusion after the counterexample has been independently re-verified.

## Tool Calls
- `spectral_counterexample`: compute and search; the only source of numeric evidence in this skill.
- `query_memory`: recover earlier rounds and avoid repeating identical parameter choices.
- `record_research_artifact`: store each round's configuration and result.
- `record_failed_path`: store hypotheses that were refuted by the search.
- `store_conclusion`: store a verified finding only.

## Output Contract
- Report the tested inequality, the graph family, parameters, best signed gap, and whether it is a counterexample.
- Include the explicit vertex count, edge list, lambda_1, and mu for every claimed counterexample.
- Clearly separate verified results from inconclusive searches.

## Notes
- lambda_1 comes from power iteration and mu from exact bitmask dynamic programming; both are deterministic for a fixed graph.
- A zero gap is not a counterexample because the conjecture uses a non-strict inequality.
