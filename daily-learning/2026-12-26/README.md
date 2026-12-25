# AI Engineer Daily Report | 2026-12-26（马来西亚时间）

主题：收件端已经写入，发送端却没收到确认；重试是否会重复产生效果？

研究 [Debezium Outbox Event Router](https://github.com/debezium/debezium/blob/main/documentation/modules/ROOT/pages/transformations/outbox-event-router.adoc)（[Apache-2.0](https://github.com/debezium/debezium/blob/main/LICENSE.txt)）和 [Stripe 接收端幂等契约](https://docs.stripe.com/api/idempotent_requests)。事件标识用于识别重复，和有序交付是不同问题。未复用上游代码、未连接服务。

[独立 RAG 项目](https://github.com/zjDing1024/production-rag-system)新增原创 SQLite outbox、收件端持久化去重、两进程真退出复跑、五项自动测试、交付验收说明和 CI。发送端在一个事务保存发布意图和队列，接收端另用一个数据库保存可见写入和原回执。沿用现有证据 Agent 的修订 2 输出，未改其放行规则。运行 `python -B examples/review_outbox.py` 可复验，无模型或外部服务。

注入点：收件端已经提交，发送子进程在保存确认之前退出。首次中断后，两组均 1 次尝试、1 次接收端写入、发送端无回执。另起进程按同一键重试：开启去重，2 次尝试、1 次可见写入、返回原回执 1；关闭去重，2 次尝试、2 次可见写入、返回新回执 2。入队失败时意图与队列都回滚；同键异内容被拒绝；已确认后不再发送。

求职价值：可展示“确认丢失”和“请求未送达”的区别，以及为何发送端事务不能替代接收端去重。工程已核验，不代表本人已独立实现。边界：单发送者、本地追加式接收端，不证明网络恰好一次，不测试同一资源当前版指针的顺序保护。下一步验证接收端无法去重或查询时保留未知结果的策略，并检查旧修订晚到是否覆盖新值。
