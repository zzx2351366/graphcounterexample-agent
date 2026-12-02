# 图论谱反例搜索智能体

基于开源智能体 [Moonshine](https://github.com/DeepMathLLM/Moonshine) 的二次开发项目，用于作业「开发一个智能体，并应用它研究基础数学/应用数学的某个未解决问题，或者提出某个新问题/新方法/新概念」。

## 研究问题

Wagner（arXiv:2104.14516, Conjecture 2.1）研究的不等式：

> 对任意 n ≥ 3 的连通图 G，λ₁(G) + μ(G) ≥ √(n−1) + 1

其中 λ₁ 为邻接矩阵最大特征值，μ 为最大匹配数。该猜想已被推翻：最小已知反例为 n = 19 的「共享邻点平衡双星图」，λ₁ = √10、μ = 2，左边 ≈ 5.162 < 右边 ≈ 5.243。

本项目让智能体：
1. 复现已知反例作为基线；
2. 在图族中搜索反例，记录每一轮的假设、参数与结果；
3. 检验修正后的不等式 λ₁ + μ ≥ √(n−1) + c（c < 1）。

## 二次开发内容

- 新增原生工具 `spectral_counterexample`（`moonshine/tools/graph_counterexample.py`）。
  - `reproduce_wagner`：复现 n = 19 反例。
  - `search`：在 broom / double_star / shared_double_star / tree / random 图族中搜索。
  - `evaluate`：独立验证任意显式边表。
  - 仅用 Python 标准库实现幂迭代求 λ₁、位掩码 DP 求精确最大匹配，无第三方依赖。
- 在 `moonshine/tools/registry.py` 注册工具 handler。
- 新增工具定义 `moonshine/assets/tools/definitions/spectral_counterexample.md`。
- 新增科研技能 `moonshine/assets/skills/builtin/spectral-counterexample-search/SKILL.md`，把「生成→计算→判定→修正」固化为工作流。
- 新增离线迭代脚本 `experiments/run_iterations.py`，无需 API key 即可产出完整运行记录。

## 目录结构

```
README.md                     本文件
.env.example                  API key 模板
workspace/problem.md          问题陈述与研究计划
experiments/run_iterations.py 离线多轮迭代
logs/iteration_log.jsonl      逐轮机器可读日志
results/iteration_summary.md  逐轮汇总表
report/report_outline.md      PDF 报告大纲
moonshine/                    Moonshine 源码（含二次开发改动）
CHANGELOG.md                  改动清单
```

## 快速开始

### 1. 无 API key：跑离线迭代

```bash
python experiments/run_iterations.py
```

输出 `logs/iteration_log.jsonl` 与 `results/iteration_summary.md`。目前 6 轮结果中，第 1、3、5 轮发现反例，第 2、4、6 轮未发现，构成失败与成功的完整迭代证据。

单独验证某个图：

```bash
python moonshine/tools/graph_counterexample.py reproduce
python moonshine/tools/graph_counterexample.py search --n 19 --family shared_double_star --trials 20
```

### 2. 有 API key：通过智能体运行

复制 `.env.example` 为 `.env`，填入 `DEEPSEEK_API_KEY`，然后按 Moonshine 文档配置 provider（模型名与 base URL 以 DeepSeek 官网为准）：

```bash
cd moonshine
python -m moonshine --home ../moonshine-home provider --help
```

配置完成后，在 research 模式下要求智能体使用 `spectral-counterexample-search` 技能；它会调用 `spectral_counterexample` 工具并把每轮结果写入研究日志。

## 已确认的结论（可独立复算）

已知反例图边表（顶点 0–18）：

```
(0,2) (0,3) (0,4) (0,5) (0,6) (0,7) (0,8) (0,9) (0,10)
(1,2) (1,11) (1,12) (1,13) (1,14) (1,15) (1,16) (1,17) (1,18)
```

- λ₁ = 3.1622776602（√10），μ = 2
- √(19−1)+1 = 5.2426406871
- gap = −0.080363027 < 0，确实为反例
- 把下界改为 √(n−1)+0.95 时，gap = −0.030363027，仍被反例推翻

## 提交 GitHub 前

- 确认 `.env` 和 `moonshine-home/config/credentials.json` 未被提交（见 `.gitignore`）。
- 把 `results/iteration_summary.md` 转成 `results/report.pdf` 后提交。
- 保留原仓库 LICENSE。
