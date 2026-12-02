# 迭代结果记录

本文件由 `experiments/run_iterations.py` 自动生成，对应 `logs/iteration_log.jsonl`。
待检验不等式：`lambda_1 + mu >= sqrt(n-1) + c`。负的 gap 表示反例。

| 轮次 | 假设 | 动作 | 参数 | 最优 gap | 反例 |
|---|---|---|---|---|---|
| 1 | Reproduce the known n=19 counterexample before searching anything new. | reproduce_wagner | `{"constant": 1.0}` | -0.080363027 | 是 |
| 2 | The balanced double-star family should not violate the inequality for n<19. | search | `{"n": 17, "family": "shared_double_star", "trials": 20, "seed": 11, "constant": 1.0}` | 0.0 | 否 |
| 3 | The same family should violate the inequality at n=19. | search | `{"n": 19, "family": "shared_double_star", "trials": 20, "seed": 23, "constant": 1.0}` | -0.080363027 | 是 |
| 4 | A broom (star with a path) reaches equality at best but does not violate the bound. | search | `{"n": 19, "family": "broom", "trials": 50, "seed": 37, "constant": 1.0}` | 0.0 | 否 |
| 5 | A refined bound lambda_1+mu >= sqrt(n-1)+0.95 is also violated at n=19. | evaluate | `{"n": 19, "constant": 0.95}` | -0.030363027 | 是 |
| 6 | Random trees on 19 vertices will not produce a violation in a small sample. | search | `{"n": 19, "family": "tree", "trials": 60, "seed": 51, "constant": 1.0}` | 4.0311417314 | 否 |

## 关键结果

- 第 1 轮发现反例：{"n": 19, "edges": [[0, 2], [0, 3], [0, 4], [0, 5], [0, 6], [0, 7], [0, 8], [0, 9], [0, 10], [1, 2], [1, 11], [1, 12], [1, 13], [1, 14], [1, 15], [1, 16], [1, 17], [1, 18]], "edge_count": 18, "lambda_1": 3.1622776602, "mu": 2, "rhs": 5.2426406871, "gap": -0.080363027, "is_counterexample": true, "constant": 1.0}
- 第 3 轮发现反例：{"n": 19, "edges": [[0, 2], [0, 3], [0, 4], [0, 5], [0, 6], [0, 7], [0, 8], [0, 9], [0, 10], [1, 2], [1, 11], [1, 12], [1, 13], [1, 14], [1, 15], [1, 16], [1, 17], [1, 18]], "edge_count": 18, "lambda_1": 3.1622776602, "mu": 2, "rhs": 5.2426406871, "gap": -0.080363027, "is_counterexample": true, "constant": 1.0, "trial": 0, "seed": 23}
- 第 5 轮发现反例：{"n": 19, "edges": [[0, 2], [0, 3], [0, 4], [0, 5], [0, 6], [0, 7], [0, 8], [0, 9], [0, 10], [1, 2], [1, 11], [1, 12], [1, 13], [1, 14], [1, 15], [1, 16], [1, 17], [1, 18]], "edge_count": 18, "lambda_1": 3.1622776602, "mu": 2, "rhs": 5.1926406871, "gap": -0.030363027, "is_counterexample": true, "constant": 0.95}
