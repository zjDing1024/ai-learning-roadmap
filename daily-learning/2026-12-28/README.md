# AI Engineer Daily Report | 2026-12-28（马来西亚时间）

主题：从真实公开论文的表格核验走到本地交付回执，区分「数值正确」和「引用正确」。

在出版商 16 页 PDF 中独立核对 Lin 等人的 [表 2，第 11 页](https://doi.org/10.1371/journal.pone.0325307.t002)（BIDMC，ECG+PPG RQI-PCA，MAE 3.29、RMSE 6.44）和 [表 1，第 10 页](https://doi.org/10.1371/journal.pone.0325307.t001)（CapnoBase，EFM，MAE 同为 3.29、RMSE 6.56）。注意两表的 MAE/RMSE 列顺序不同。误差单位为次/分钟，数字是论文已报告结果，不是重跑实验。论文 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；只保留手工核验的独立事实，不附原页或数据。

开放项目研究：[Docling](https://github.com/docling-project/docling)（[MIT](https://github.com/docling-project/docling/blob/main/LICENSE)）文档模型将表格单元坐标与页级溯源分开。原创实现中，查询精确绑定数据集、方法、信号、指标、版本和表定位，没有复用源码或调用 Docling。

[RAG 仓库](https://github.com/zjDing1024/production-rag-system)新增 `python -B examples/review_paper_delivery.py`、两项测试和 CI。正确候选用实际 Agent 结果入队，修订 1、1 条队列记录、1 次模拟写入，回执 1；相同数字替换成错误表定位、仅保留错误数据集/方法两组，都零入队、零写入。仅标准库、零模型调用。回执绑定实际已存响应，不代替出处审核。

可面试展示同值错引如何被拦截，及证据审核与交付职责分离。已验证工程行为不代表个人已能独立实现。本次未做自由问句、通用 PDF 解析、真实网络投递或临床验证。下一步优先验证手工入库后的数据质量边界，尝试用一个独立可核对的多行来源检验指标与单位，而非继续翻新同值案例。
