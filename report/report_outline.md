# PDF 报告大纲（results/report.pdf）

## 1. 问题背景
- Wagner 猜想 Conjecture 2.1 的准确表述与来源（arXiv:2104.14516）
- λ₁、μ 的定义；已知反例的历史（Stevanović n=600，Wagner n=19）

## 2. 研究问题与方法
- 本项目三个问题：基线复现、边界搜索、不等式修正
- gap 的定义与反例判定标准
- λ₁ 幂迭代、μ 位掩码 DP 的算法说明与复杂度

## 3. 智能体架构与二次开发
- Moonshine 四层架构简述
- 新增工具 `spectral_counterexample` 的三个 action
- 新增技能 `spectral-counterexample-search` 的工作流
- 代码改动清单（见 CHANGELOG.md）

## 4. 实验设置
- 运行环境：Python 3.13，无第三方依赖
- 图族参数：broom / double_star / shared_double_star / tree / random
- 随机种子与试验次数：见 results/iteration_summary.md

## 5. 迭代过程（核心章节）
- 逐轮表格：轮次、假设、参数、最优 gap、是否反例
- 失败轮次分析：第 2、4、6 轮为什么没有反例
- 成功轮次：第 1、3、5 轮的反例细节

## 6. 结论
- 反例的显式边表、λ₁ = √10、μ = 2、gap = −0.080363027
- 修正下界 c = 0.95 仍被推翻；目前无法给出更优的下界
- 局限：只搜索了有限图族与有限 n，未证明 n ≤ 18 全部成立

## 7. 附录
- 关键提示词
- research_log.jsonl 片段
- 复现命令
