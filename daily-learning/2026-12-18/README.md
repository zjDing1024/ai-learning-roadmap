# AI Engineer Daily Report | 2026-12-18（马来西亚时间）

## 主题：没有查到冲突，不等于查完后确认没有冲突

研究 [Qdrant 的过滤分页](https://api.qdrant.tech/api-reference/points/scroll-points)（[Apache-2.0](https://github.com/qdrant/qdrant/blob/master/LICENSE)）。向量搜索取相关片段，分页枚举检查声明范围，两者回答的是不同问题。续页游标不是跨请求快照一致性的证明。参考协议设计，未运行 Qdrant、未复制源码。

## 工程实践

在 production-rag-system 的 `experiments/snapshot-scope-v1` 新增 SQLite RENAME 回放、范围收据与回归测试。实际 SQLite 3.55.0 运行四种外键与旧行为开关，只有两者分别 OFF/ON 时外键还指向旧名。见 [SQLite 官方 RENAME 说明](https://www.sqlite.org/lang_altertable.html#alter_table_rename)（[公有领域](https://www.sqlite.org/copyright.html)）。

10 次 BM25 的 top-2、答案和引用完全一致。分页收据得到 2 个已核对且一致、1 个同作用域冲突、7 个未知。截断、重复游标、缺 ID、错快照或未复核均不能放行。一致仅限受信任清单声明的快照。已有静态 ClaimIndex 可以识别可信库内冲突；即使扫描完成，缺人工核验仍返回未知。新增 6 项回归；本地工作流共 382 项通过。无模型调用，未改服务默认行为。

## 求职价值与明日计划

可在 RAG/Agent 面试用固定输入说明“排序能找到什么”和“扫描实际覆盖什么”的差异。已核验的是回放程序及测试，不是本人独立实现能力，也不是线上准确率。下一步用本地持久化快照替换合成分页，模拟版本切换并测试受限只读 Agent 如何带着未知收据停止，而非继续生成。

[固定版本实验与复跑说明](https://github.com/zjDing1024/production-rag-system/blob/eb5cb1d3ff67d2804fd01562c75294ba314c5683/experiments/snapshot-scope-v1/README.md)。
