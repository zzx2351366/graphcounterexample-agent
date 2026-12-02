<!--
{
  "name": "spectral_counterexample",
  "handler": "spectral_counterexample",
  "description": "Search and verify counterexamples to the Wagner inequality lambda_1 + mu >= sqrt(n-1) + 1 for connected graphs. Computes largest adjacency eigenvalue and exact matching number with the standard library only.",
  "parameters": {
    "type": "object",
    "properties": {
      "action": {"type": "string", "enum": ["evaluate", "reproduce_wagner", "search"], "description": "evaluate: check an explicit edge list; reproduce_wagner: reproduce the known n=19 counterexample; search: search a graph family for counterexamples."},
      "n": {"type": "integer", "minimum": 3, "description": "Number of vertices."},
      "edges": {"type": "array", "items": {"type": "array", "items": {"type": "integer"}, "minItems": 2, "maxItems": 2}, "description": "Edge list for action=evaluate, e.g. [[0,1],[0,2]]."},
      "family": {"type": "string", "enum": ["broom", "double_star", "shared_double_star", "tree", "random"], "description": "Graph family for action=search."},
      "trials": {"type": "integer", "minimum": 1, "description": "Number of candidates for action=search."},
      "seed": {"type": "integer", "description": "Random seed for reproducibility."},
      "constant": {"type": "number", "description": "Shift c in the tested inequality lambda_1 + mu >= sqrt(n-1) + c."},
      "top_k": {"type": "integer", "minimum": 1, "description": "Number of best candidates to return."}
    },
    "required": ["action"]
  }
}
-->

# Tool: spectral_counterexample

## Usage Hint
- Use `reproduce_wagner` first to establish the known baseline: n = 19, lambda_1 = sqrt(10), mu = 2, gap approximately -0.0804.
- Use `search` with `family="shared_double_star"` to vary the balanced double-star structure around the known counterexample.
- Use `evaluate` to independently verify any explicitly proposed graph.
- Vary `constant` to probe refined inequalities of the form lambda_1 + mu >= sqrt(n-1) + c.

## Behavior
- Computes the largest adjacency eigenvalue by power iteration and the exact matching number by bitmask dynamic programming.
- Returns structured JSON with lambda_1, mu, right-hand side, signed gap, and a counterexample flag.
- The negative gap means the tested inequality fails for that graph.
