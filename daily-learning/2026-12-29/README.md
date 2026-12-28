# AI Engineer Daily Report | 2026-12-29（马来西亚时间）

主题：同一个 SQLite 修订版中核验两个出处，再计算带单位的差值。

Lin 等人公开论文的 [表 1，第 10 页](https://doi.org/10.1371/journal.pone.0325307.t001)
（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）中，CapnoBase 的 RQI-PCA 用三项 PPG 成分时 MAE 为 2.97，用全部 ECG+PPG 成分时为 1.39 次/分钟。这两项已报告值相减为 1.58 次/分钟，不是复跑结果或新统计结论。

研究参考：[Docling 表格单元模型](https://docling-project.github.io/docling/reference/docling_document/#docling_core.types.doc.document.TableCell)（MIT）分离单元格行列和页级溯源；[Pint](https://pint.readthedocs.io/en/stable/getting/tutorial.html)（BSD-3-Clause）展示量纲不兼容时拒绝运算。仅参考设计，不引入依赖或复用源码。

[工程项目](https://github.com/zjDing1024/production-rag-system)新增 `examples/review_paper_comparison.py`、对应测试、说明与 CI 入口。Agent 在同一 WAL 修订版审核两个操作数，以整数百分位计算差值；正确案例携带两项出处入队一次，收到一个本地模拟回执。换基线、换 RMSE 列、改用百分号、操作数缺失或重复都不入队；计算后真实 WAL 写入移除候选时，旧答案不发布，重试读取修订版 2 后拒绝。三项新增测试通过，无模型或外部交付。

求职展示价值：可重复的 Agent 验收和故障定位，不只是检索结果；能区分预期拒绝和回放故障。以上是已验证的工程行为，不代表本人已能独立实现。仍依赖人工入库，不会读取任意 PDF 或自动判断自然语言蕴含，也没有真实 Agent 轨迹或外网收件。下一步可为同一任务拆出独立评分器，将无操作、旧回执、错误基线和评分器自身故障分开。
