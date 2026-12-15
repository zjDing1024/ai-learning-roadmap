# AI Engineer Daily Report｜2026-12-16（马来西亚时间）

## 主题：引用覆盖必要前提，不等于答案正确

研究 [Ragas v0.2.15 Faithfulness](https://docs.ragas.io/en/v0.2.15/concepts/metrics/available_metrics/faithfulness/)（[Apache-2.0](https://github.com/vibrantlabsai/ragas/blob/v0.2.15/LICENSE)）。它把答案拆成陈述，让模型对照合并后的检索上下文；本次把检查收紧到**回答实际引用了哪些已审阅证据**，同时独立检查答案。未复制上游代码。

## 工程结果

[production-rag-system 实验与复跑](https://github.com/zjDing1024/production-rag-system/blob/a0749f1c0c081415fd1473c4d489e8ee25d6dbbd/experiments/cited-premises-v1/README.md)：
新增必要前提覆盖检查、固定收据回放、7 个对照和 8 项回归测试。重新核对既有 12 条推理收据，零新推理，未修改默认服务。两个解码组各只有 1/3 条正例引用覆盖全部标注前提，且都混入未审阅引用、答案也未匹配。五条不足样本的已接受答案可在**事先知道缺证据**时拦截，这不是模型拒答，也不能用于现场推断证据不足。7 个构造对照全部符合预期，188 项主测试通过。

## 求职价值、边界与后续

可展示 RAG 后端工程里的可追溯验收：把“没检到、检到却没引用、引用都够但答错”定位到不同阶段。已验证工程行为，不代表本人独立掌握；如需自测，可解释为什么两个解码组的结构不同却没有正确率提升。不把这当作独立泛化评估。

下一步：冻结一批新文档问题，独立标注每个前提可接受的替代证据及冲突证据；先看正例误挡和错证据误放，再决定是否接入受限 Agent。PyTorch / Transformer 继续保留已验证入口，不做无指向的重复实验。
