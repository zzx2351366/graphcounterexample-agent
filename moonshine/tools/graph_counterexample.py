"""Spectral counterexample search for the Wagner inequality.

Research problem
----------------
Conjecture 2.1 in Adam Z. Wagner, "Constructions in combinatorics via neural
networks" (arXiv:2104.14516): for every connected graph G on n >= 3 vertices,

    lambda_1(G) + mu(G) >= sqrt(n - 1) + 1

where lambda_1 is the largest adjacency eigenvalue and mu is the matching
number.  The conjecture is false: Wagner found a counterexample on n = 19
vertices with lambda_1 = sqrt(10), mu = 2.

This module provides dependency-free tools to search for further / smaller
counterexamples and to probe refined inequalities with a shifted constant c:

    lambda_1 + mu >= sqrt(n - 1) + c

All computations use only the Python standard library so the experiment is
reproducible on a machine without numpy or networkx.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import sys
from functools import lru_cache
from typing import Dict, Iterable, List, Sequence, Tuple

Edge = Tuple[int, int]


# ---------------------------------------------------------------------------
# Basic graph primitives
# ---------------------------------------------------------------------------

def normalize_edges(n: int, edges: Iterable[Sequence[int]]) -> List[Edge]:
    """Validate and normalize an edge list into sorted (u, v) pairs with u < v."""
    out = []
    seen = set()
    for item in edges:
        if len(item) != 2:
            raise ValueError("each edge must contain exactly two vertices")
        u, v = int(item[0]), int(item[1])
        if u == v or not (0 <= u < n) or not (0 <= v < n):
            raise ValueError("invalid edge: %r for n=%d" % ((u, v), n))
        u, v = (u, v) if u < v else (v, u)
        if (u, v) not in seen:
            seen.add((u, v))
            out.append((u, v))
    return sorted(out)


def adjacency_matrix(n: int, edges: Sequence[Edge]) -> List[List[int]]:
    matrix = [[0] * n for _ in range(n)]
    for u, v in edges:
        matrix[u][v] = 1
        matrix[v][u] = 1
    return matrix


def is_connected(n: int, edges: Sequence[Edge]) -> bool:
    if n <= 1:
        return True
    neighbors: List[List[int]] = [[] for _ in range(n)]
    for u, v in edges:
        neighbors[u].append(v)
        neighbors[v].append(u)
    seen = [False] * n
    stack = [0]
    seen[0] = True
    count = 1
    while stack:
        for w in neighbors[stack.pop()]:
            if not seen[w]:
                seen[w] = True
                count += 1
                stack.append(w)
    return count == n


def largest_eigenvalue(n: int, edges: Sequence[Edge], iterations: int = 2000,
                       tolerance: float = 1e-12) -> float:
    """Largest adjacency eigenvalue via power iteration.

    For a connected graph the adjacency matrix is nonnegative and irreducible,
    so the all-ones starting vector has a nonzero component along the Perron
    eigenvector and the iteration converges to lambda_1.
    """
    matrix = adjacency_matrix(n, edges)
    vector = [1.0] * n
    eigenvalue = 0.0
    for _ in range(iterations):
        product = [sum(matrix[i][j] * vector[j] for j in range(n)) for i in range(n)]
        norm = math.sqrt(sum(value * value for value in product))
        if norm == 0.0:
            return 0.0
        updated = [value / norm for value in product]
        eigenvalue = sum(updated[i] * product[i] for i in range(n))
        delta = max(abs(updated[i] - vector[i]) for i in range(n))
        vector = updated
        if delta < tolerance:
            break
    return eigenvalue


def maximum_matching_size(n: int, edges: Sequence[Edge]) -> int:
    """Exact maximum matching size via bitmask DP (practical for n <= 22)."""
    neighbor_mask = [0] * n
    for u, v in edges:
        neighbor_mask[u] |= 1 << v
        neighbor_mask[v] |= 1 << u

    @lru_cache(maxsize=None)
    def solve(mask: int) -> int:
        if mask == 0:
            return 0
        lowest = mask & -mask
        v = lowest.bit_length() - 1
        best = solve(mask ^ lowest)
        candidates = neighbor_mask[v] & mask
        while candidates:
            bit = candidates & -candidates
            candidates ^= bit
            best = max(best, 1 + solve(mask ^ lowest ^ bit))
        return best

    result = solve((1 << n) - 1)
    solve.cache_clear()
    return result


# ---------------------------------------------------------------------------
# The inequality under study
# ---------------------------------------------------------------------------

def evaluate_graph(n: int, edges: Sequence[Edge], constant: float = 1.0) -> Dict[str, object]:
    """Evaluate one connected graph against the shifted Wagner inequality."""
    normalized = normalize_edges(n, edges)
    if not is_connected(n, normalized):
        raise ValueError("graph must be connected")
    lam = largest_eigenvalue(n, normalized)
    mu = maximum_matching_size(n, normalized)
    rhs = math.sqrt(n - 1) + constant
    gap = lam + mu - rhs
    return {
        "n": n,
        "edges": normalized,
        "edge_count": len(normalized),
        "lambda_1": round(lam, 10),
        "mu": mu,
        "rhs": round(rhs, 10),
        "gap": round(gap, 10),
        "is_counterexample": gap < 0,
        "constant": constant,
    }


def shared_double_star_graph(side: int, seed: int = 0) -> List[Edge]:
    """Wagner's balanced double star with a shared neighbour.

    Two centers (0, 1) both adjacent to one shared vertex (2), each center
    additionally adjacent to `side` private leaves.  Order n = 2*side + 3.
    For side = 8 we get n = 19, lambda_1 = sqrt(10), mu = 2 and hence a
    counterexample to lambda_1 + mu >= sqrt(n-1) + 1.
    """
    edges: List[Edge] = [(0, 2), (1, 2)]
    for i in range(3, 3 + side):
        edges.append((0, i))
    for i in range(3 + side, 3 + 2 * side):
        edges.append((1, i))
    return edges


def verify_wagner_19(constant: float = 1.0) -> Dict[str, object]:
    """Reproduce the n = 19 counterexample from Wagner (arXiv:2104.14516, Fig. 4)."""
    return evaluate_graph(19, shared_double_star_graph(8), constant)


# ---------------------------------------------------------------------------
# Candidate graph generators
# ---------------------------------------------------------------------------

def broom_graph(n: int, degree: int, seed: int = 0) -> List[Edge]:
    """Star with `degree` leaves, one leaf extended into a path (n = 1+d+tail)."""
    if not (2 <= degree <= n - 1):
        raise ValueError("degree must be between 2 and n-1")
    edges: List[Edge] = [(0, i) for i in range(1, degree + 1)]
    tail = n - degree - 1
    for i in range(degree, degree + tail):
        edges.append((i, i + 1))
    return edges


def double_star_graph(n: int, left: int, seed: int = 0) -> List[Edge]:
    """Two adjacent centers with `left` leaves on one side, rest on the other."""
    left = max(1, min(left, n - 3))
    right = n - 2 - left
    edges: List[Edge] = [(0, 1)]
    for i in range(2, 2 + left):
        edges.append((0, i))
    for i in range(2 + left, n):
        edges.append((1, i))
    return edges


def random_tree(n: int, seed: int) -> List[Edge]:
    """Uniform-ish random labelled tree via a random Prüfer sequence."""
    rng = random.Random(seed)
    sequence = [rng.randrange(n) for _ in range(max(0, n - 2))]
    degree = [1] * n
    for value in sequence:
        degree[value] += 1
    edges: List[Edge] = []
    import heapq
    leaves = [i for i in range(n) if degree[i] == 1]
    heapq.heapify(leaves)
    for value in sequence:
        leaf = heapq.heappop(leaves)
        edges.append((leaf, value))
        degree[leaf] -= 1
        degree[value] -= 1
        if degree[value] == 1:
            heapq.heappush(leaves, value)
    remaining = [i for i in range(n) if degree[i] == 1]
    edges.append((remaining[0], remaining[1]))
    return edges


def random_connected_graph(n: int, probability: float, seed: int) -> List[Edge]:
    rng = random.Random(seed)
    edges = [(i, i + 1) for i in range(n - 1)]
    for u in range(n):
        for v in range(u + 2, n):
            if rng.random() < probability:
                edges.append((u, v))
    return edges


def shared_double_star_graph_n(n: int, seed: int = 0) -> List[Edge]:
    side = (n - 3) // 2
    return shared_double_star_graph(side, seed)


GENERATORS = {
    "broom": broom_graph,
    "double_star": double_star_graph,
    "shared_double_star": shared_double_star_graph_n,
    "tree": random_tree,
    "random": random_connected_graph,
}


def search_counterexamples(n: int, family: str = "broom", trials: int = 100,
                           seed: int = 0, constant: float = 1.0,
                           top_k: int = 5, **generator_options) -> Dict[str, object]:
    """Search a graph family and return the strongest counterexamples found."""
    if family not in GENERATORS:
        raise ValueError("unknown family: %s" % family)
    rng = random.Random(seed)
    results: List[Dict[str, object]] = []
    counterexamples: List[Dict[str, object]] = []
    for trial in range(trials):
        if family == "broom":
            edges = broom_graph(n, rng.randint(2, n - 1), seed + trial)
        elif family == "double_star":
            edges = double_star_graph(n, rng.randint(1, n - 3), seed + trial)
        elif family == "shared_double_star":
            edges = shared_double_star_graph_n(n, seed + trial)
        elif family == "tree":
            edges = random_tree(n, seed + trial)
        else:
            probability = float(generator_options.get("probability", 0.12))
            edges = random_connected_graph(n, probability, seed + trial)
        if not is_connected(n, edges):
            continue
        record = evaluate_graph(n, edges, constant)
        record["trial"] = trial
        record["seed"] = seed + trial
        results.append(record)
        if record["is_counterexample"]:
            counterexamples.append(record)
    results.sort(key=lambda item: float(item["gap"]))
    return {
        "n": n,
        "family": family,
        "trials": trials,
        "seed": seed,
        "constant": constant,
        "evaluated": len(results),
        "counterexample_count": len(counterexamples),
        "best_gap": results[0]["gap"] if results else None,
        "top_candidates": results[:top_k],
        "first_counterexample": counterexamples[0] if counterexamples else None,
    }


# ---------------------------------------------------------------------------
# Moonshine tool handler
# ---------------------------------------------------------------------------

def spectral_counterexample(
    runtime: dict,
    action: str = "evaluate",
    n: int = 19,
    edges: object = None,
    family: str = "broom",
    trials: int = 100,
    seed: int = 0,
    constant: float = 1.0,
    top_k: int = 5,
) -> Dict[str, object]:
    """Moonshine handler exposing the spectral counterexample tools."""
    try:
        n = int(n)
        constant = float(constant)
        trials = int(trials)
        seed = int(seed)
        top_k = int(top_k)
        if action == "evaluate":
            parsed = normalize_edges(n, edges or [])
            return {"ok": True, "result": evaluate_graph(n, parsed, constant)}
        if action == "reproduce_wagner":
            return {"ok": True, "result": verify_wagner_19(constant)}
        if action == "search":
            return {"ok": True, "result": search_counterexamples(
                n, family, trials, seed, constant, top_k)}
        return {"ok": False, "error": "unknown action: %s" % action}
    except Exception as exc:  # keep tool errors structured for the model
        return {"ok": False, "error": "%s: %s" % (type(exc).__name__, exc)}


# ---------------------------------------------------------------------------
# Standalone CLI (works without Moonshine installed)
# ---------------------------------------------------------------------------

def _cli(argv: Sequence[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    reproduce = sub.add_parser("reproduce", help="reproduce Wagner's n=19 counterexample")
    reproduce.add_argument("--constant", type=float, default=1.0)

    verify = sub.add_parser("verify", help="verify an explicit edge list")
    verify.add_argument("--n", type=int, required=True)
    verify.add_argument("--edges", required=True, help="comma separated u-v pairs")
    verify.add_argument("--constant", type=float, default=1.0)

    search = sub.add_parser("search", help="search a graph family")
    search.add_argument("--n", type=int, default=19)
    search.add_argument("--family", default="broom",
                        choices=sorted(GENERATORS.keys()))
    search.add_argument("--trials", type=int, default=100)
    search.add_argument("--seed", type=int, default=0)
    search.add_argument("--constant", type=float, default=1.0)
    search.add_argument("--top-k", type=int, default=5)

    args = parser.parse_args(argv)
    if args.command == "reproduce":
        payload = {"ok": True, "result": verify_wagner_19(args.constant)}
    elif args.command == "verify":
        pairs = []
        for token in args.edges.split(","):
            token = token.strip()
            if token:
                u, v = token.split("-")
                pairs.append((int(u), int(v)))
        payload = {"ok": True, "result": evaluate_graph(args.n, pairs, args.constant)}
    else:
        payload = {"ok": True, "result": search_counterexamples(
            args.n, args.family, args.trials, args.seed, args.constant, args.top_k)}
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(_cli(sys.argv[1:]))
