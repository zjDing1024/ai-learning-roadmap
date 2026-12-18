# AI Engineer Daily Report | 2026-12-19（马来西亚时间）

## 主题：ID 对齐不能证明两页来自同一版本

研究 [SQLite WAL 隔离](https://sqlite.org/isolation.html) 和[延迟事务](https://sqlite.org/lang_transaction.html#deferred_immediate_and_exclusive_transactions)（[SQLite 公有领域](https://sqlite.org/copyright.html)）。BEGIN DEFERRED 不等于读快照已经建立，第一条 SELECT 才会建立快照。原创建模，无上游代码复制。

## 工程实践

新增 [可复跑实验](https://github.com/zjDing1024/production-rag-system/blob/0799484bfb7b5fd252732e5b50d9e8efc7d12d15/experiments/sqlite-wal-scope-v1/README.md)、JSON 和 5 项回归。SQLite 3.55.0 临时文件用 WAL；独立写连接在两页之间提交第三条证据和版本号。10 个对照中，真实跨版本读和页预算耗尽均返回未知，未触发渲染桩；故意沿用旧游标版本号则能把旧版冲突误判成一致，反向修改也能制造旧版不存在的冲突。固定历史快照与重读新版各自得到对应结果；历史快照通过不能冒充最新。387 项本地工作流测试通过，0 次模型调用，不改服务默认。

## 求职价值与边界

可展示如何构造确定性的并发回归、绑定版本与查询，并让只读流程在证据未知时停止。只验证了 SQLite 与本地流程，未验证线上向量库、模型效果或交付时严格最新；本人独立复现能力未核验。下一步用非 SQL 的同名不同版本资料验证作用域判断，分开测“主动澄清”和“准确引用”。
