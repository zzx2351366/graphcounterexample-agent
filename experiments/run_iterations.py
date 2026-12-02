"""Run the offline iteration sequence and write reproducible logs.

This script does not require an API key.  It drives the same core functions
that the Moonshine tool exposes, so the logged rounds can later be repeated
through the agent with `spectral_counterexample`.

Usage:
    python experiments/run_iterations.py
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "moonshine" / "tools"
sys.path.insert(0, str(TOOLS))

from graph_counterexample import (  # noqa: E402
    evaluate_graph,
    search_counterexamples,
    shared_double_star_graph,
    verify_wagner_19,
)

LOG_PATH = ROOT / "logs" / "iteration_log.jsonl"
SUMMARY_PATH = ROOT / "results" / "iteration_summary.md"

ROUNDS = [
    {
        "round": 1,
        "hypothesis": "Reproduce the known n=19 counterexample before searching anything new.",
        "action": "reproduce_wagner",
        "params": {"constant": 1.0},
    },
    {
        "round": 2,
        "hypothesis": "The balanced double-star family should not violate the inequality for n<19.",
        "action": "search",
        "params": {"n": 17, "family": "shared_double_star", "trials": 20, "seed": 11, "constant": 1.0},
    },
    {
        "round": 3,
        "hypothesis": "The same family should violate the inequality at n=19.",
        "action": "search",
        "params": {"n": 19, "family": "shared_double_star", "trials": 20, "seed": 23, "constant": 1.0},
    },
    {
        "round": 4,
        "hypothesis": "A broom (star with a path) reaches equality at best but does not violate the bound.",
        "action": "search",
        "params": {"n": 19, "family": "broom", "trials": 50, "seed": 37, "constant": 1.0},
    },
    {
        "round": 5,
        "hypothesis": "A refined bound lambda_1+mu >= sqrt(n-1)+0.95 is also violated at n=19.",
        "action": "evaluate",
        "params": {"n": 19, "edges": shared_double_star_graph(8), "constant": 0.95},
    },
    {
        "round": 6,
        "hypothesis": "Random trees on 19 vertices will not produce a violation in a small sample.",
        "action": "search",
        "params": {"n": 19, "family": "tree", "trials": 60, "seed": 51, "constant": 1.0},
    },
]


def run_round(spec: dict) -> dict:
    params = spec["params"]
    if spec["action"] == "reproduce_wagner":
        result = verify_wagner_19(params["constant"])
    elif spec["action"] == "search":
        result = search_counterexamples(**params, top_k=3)
    elif spec["action"] == "evaluate":
        result = evaluate_graph(params["n"], params["edges"], params["constant"])
    else:
        raise ValueError(spec["action"])
    return {
        "round": spec["round"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "hypothesis": spec["hypothesis"],
        "action": spec["action"],
        "params": {k: v for k, v in params.items() if k != "edges"},
        "result": result,
    }


def main() -> int:
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    SUMMARY_PATH.parent.mkdir(parents=True, exist_ok=True)
    records = []
    for spec in ROUNDS:
        record = run_round(spec)
        records.append(record)
        print("[round %d] %s -> %s" % (
            record["round"], record["action"],
            "counterexample" if _has_counterexample(record) else "no counterexample"))

    with LOG_PATH.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")

    lines = [
        "# 迭代结果记录",
        "",
        "本文件由 `experiments/run_iterations.py` 自动生成，对应 `logs/iteration_log.jsonl`。",
        "待检验不等式：`lambda_1 + mu >= sqrt(n-1) + c`。负的 gap 表示反例。",
        "",
        "| 轮次 | 假设 | 动作 | 参数 | 最优 gap | 反例 |",
        "|---|---|---|---|---|---|",
    ]
    for record in records:
        gap = _gap(record)
        lines.append("| %d | %s | %s | `%s` | %s | %s |" % (
            record["round"], record["hypothesis"], record["action"],
            json.dumps(record["params"], ensure_ascii=False),
            gap if gap is not None else "-",
            "是" if _has_counterexample(record) else "否"))
    lines += ["", "## 关键结果", ""]
    for record in records:
        if _has_counterexample(record):
            lines.append("- 第 %d 轮发现反例：%s" % (
                record["round"], json.dumps(_counterexample(record), ensure_ascii=False)))
    SUMMARY_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("log:", LOG_PATH)
    print("summary:", SUMMARY_PATH)
    return 0


def _gap(record: dict):
    result = record["result"]
    if "best_gap" in result:
        return result["best_gap"]
    return result.get("gap")


def _has_counterexample(record: dict) -> bool:
    result = record["result"]
    if "counterexample_count" in result:
        return int(result["counterexample_count"]) > 0
    return bool(result.get("is_counterexample"))


def _counterexample(record: dict) -> dict:
    result = record["result"]
    if "first_counterexample" in result and result["first_counterexample"]:
        return result["first_counterexample"]
    return result


if __name__ == "__main__":
    sys.exit(main())
