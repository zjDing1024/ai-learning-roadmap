# AI Engineer Daily Report｜2026-12-04

马来西亚时间（UTC+8），计划起点为 12 月 3 日 16:00 UTC。

## 主题：同一文档索引下，检索漏掉证据，还是模型用错证据？

前一轮给了每题经预审的证据，这一轮要求两个不同领域的问题从同一个索引自然检索。对每题记录必要文段是否入库、进入检索前列、实际送进模型，再用相同题目比较自然包与人工核对过的完整证据包。后者是诊断对照，不是可部署的路由。

## 研究的开源项目与独立真值

Apache Lucene 9.12.2 的 [BM25Similarity](https://github.com/apache/lucene/blob/releases/lucene/9.12.2/lucene/core/src/java/org/apache/lucene/search/similarities/BM25Similarity.java)（[Apache 2.0](https://github.com/apache/lucene/blob/releases/lucene/9.12.2/LICENSE.txt)）把文档频率、长度归一化和词频饱和纳入打分，并用解释树拆出分数组成。这里借鉴可解释、可回放的思路，未运行 Lucene、未移植源码，也没有比较搜索引擎性能。BM25 分数只量词项匹配，不能判断文段是否支撑答案所需的逻辑前提。

两题用真实的 [CPython](https://github.com/python/cpython) 与 [SQLite](https://sqlite.org/) 实现独立运行两次；[探针、许可证及结果](../../experiments/2026-12-04-shared-index-runtime/README.md) 可核验。带初值累加后求整数平方根的总和为 **7**（去掉初值为 6）；LEFT JOIN 后 `count(*) - count(r.v)` 为 **2**（INNER 为 1，整数 0 不等于 NULL）。

## 代码、实验与结果

新增 `context_pair.py`、共享索引审计入口、冻结索引计划和模型输入、原始响应及回归测试。索引含 479 个文段（现有 Flask 文档的 471 段和 8 条经核查的原创摘要），不是按问题切换索引，也不是开放域语料。实际必要文段的排序：Python 第 1、3，SQLite 第 1、2；四段均入库、进入 Top 3、进入上下文。两题的自然包已完整，因此人工核对包和自然包的模型请求逐字相同（每包 3 段，分别 522、422 字符）。真实配对结果只用于看完整证据下的输出，不用来估计补证收益。缺证与预算超限用独立的合成测试处理，不能算实际检索漏失。

| 新题 | 实测真值 | 自然包 / 核对包的模型答案 | 引用结果 |
| --- | --- | --- | --- |
| Python 累加与整数平方根 | 7 | 2 / 2 | 两次归因都正确，数字错误 |
| SQLite 左连接与计数 | 2 | 1 / 1 | 两次都把 LEFT JOIN 与 COUNT 的引用对调，数字也错误 |

固定 Qwen3.5-0.8B Q4_0（Apache-2.0）与 llama.cpp b12359（MIT）在本地 CPU 运行四次，不重试。数字 0/4、两个引用角色均正确 2/4、完整验收 0/4；编号在包内并互异 4/4，无拒答、格式或传输错误。单位由合约约束，四次一致不证明模型能提取单位。SQLite 的错误数字恰好与 INNER 对照一致，但原始输出不足以认定模型真的按 INNER JOIN 算。

322 项本地测试通过（180 核心、142 实验，其中新增 6 项），冻结计划和原始响应可离线复跑；独立真值探针连续两次一致。没有购买算力，也未变更产品默认路径。

[RAG 提交](https://github.com/zjDing1024/production-rag-system/commit/41a81a16dbeb1606ffed348f272850ddb0172805) · [实验与回放](https://github.com/zjDing1024/production-rag-system/blob/41a81a16dbeb1606ffed348f272850ddb0172805/experiments/shared-index-paired-v1/README.md) · [原始响应](https://github.com/zjDing1024/production-rag-system/blob/41a81a16dbeb1606ffed348f272850ddb0172805/experiments/shared-index-paired-v1/recorded-live.json)。PyTorch、Transformer 与默认 RAG 入口没有改动。

## 工程价值、不足和下一步

这能展示 AI/LLM Engineer 面试中的检索评测与生成故障定位：区分入库、排序、上下文和模型输出，不用表面命中率掩盖缺证据。工程验证由助理执行，不能写成使用者个人已独立掌握。

两个技术题和有限文档只能检查流程，不能替代通用评测。下一步换到 [MuSiQue](https://aclanthology.org/2022.tacl-1.31/) 的官方两跳配对小样本，预先冻结题目、候选篇章和评分；保持正负上下文分开，先核对缺失前提是否被负例中其他文段补回，再测完整证据的检索覆盖和无支持时的误答。仓库只沉淀原创代码、样本 ID 和指标，不拷贝数据集全文。此计划尚未执行。
