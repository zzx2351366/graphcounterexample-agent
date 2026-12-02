# 二次开发改动清单

基于 Moonshine 上游提交 `bb0e4aa025fdcc5297fff1025ab4876f120ed615`。

- 新增 `moonshine/tools/graph_counterexample.py`
  - `largest_eigenvalue`：幂迭代求邻接矩阵最大特征值
  - `maximum_matching_size`：位掩码 DP 求精确最大匹配
  - `shared_double_star_graph`：Wagner 反例图族
  - `verify_wagner_19`：复现 n = 19、λ₁ = √10、μ = 2 的反例
  - `search_counterexamples`：图族搜索，返回最优 gap 与反例
  - `spectral_counterexample`：Moonshine 原生工具 handler
  - 命令行入口：reproduce / verify / search
- 修改 `moonshine/tools/registry.py`
  - 导入并注册 `spectral_counterexample` handler
- 新增 `moonshine/assets/tools/definitions/spectral_counterexample.md`
- 新增 `moonshine/assets/skills/builtin/spectral-counterexample-search/SKILL.md`
- 新增 `experiments/run_iterations.py`、`logs/iteration_log.jsonl`、`results/iteration_summary.md`
- 新增 `workspace/problem.md`、`report/report_outline.md`、`.env.example`、`.gitignore`
