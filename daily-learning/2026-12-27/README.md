# AI Engineer Daily Report | 2026-12-27（马来西亚时间）

主题：发送前中断，与对方已写入但确认丢失，从发送端看来可能完全一样。

研究 [urllib3 的连接与读取重试规则](https://urllib3.readthedocs.io/en/stable/reference/urllib3.util.html#urllib3.util.Retry)（[MIT](https://github.com/urllib3/urllib3/blob/main/LICENSE.txt)）与 [RFC 9110 §9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)。重试依赖确定的未应用证据或接收端幂等契约，不依赖超时的名字。仅为设计参考，未复用代码，也不是 HTTP 验收。

[RAG 项目](https://github.com/zjDing1024/production-rag-system)增加持久化重试契约、不明结果状态、`examples/review_unknown_delivery.py`、三项测试和 CI。原 Agent 放行逻辑保留；此前可去重重试及盲重试对照仍通过。运行 `python -B examples/review_unknown_delivery.py`，无需模型或服务。

两个实际进程退出点：预留发送尝试后、尚未调用接收端；接收端提交后、尚未记录回执。两组发件数据库经历相同状态（1 次预留、无回执、无可重试契约），测试观察端看到分别 0 与 1 次可见写入。两个新进程先后恢复，只看发件库，均保持 unknown、无新调用。首次正常投递仍可写入确认；未持久化契约的旧待确认记录不会因更改配置而自动重试。

求职价值：解释为什么同样的超时信号既不能证明失败，也不能授权重试。已验证代码行为，不代表本人已能独立改写或讲清。边界：没有实际网络、人工对账或多发送端；停止重试不会解决漏送。下一步把现有机制整理成一条可审核的真实文档核验流程，单独报告需要人工复核的地方。
