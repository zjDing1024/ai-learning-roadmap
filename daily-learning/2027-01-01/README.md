# AI Engineer Daily Report | 2027-01-01（马来西亚时间）

主题：两个已验证 Agent 任务复用一个独立评测内核，保留各自的证据合同与拒答语义。

研究：[Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai)（UK AI Security Institute，MIT）及其[自定义评分](https://inspect.aisi.org.uk/custom-scorers.html)、[评分政策](https://inspect.aisi.org.uk/scoring-policy.html)；[τ-bench](https://github.com/sierra-research/tau-bench)（MIT）的真实状态验收思想。参考执行、独立目标及评分的分离，原创实现，不导入或复制这两个项目。

工程：[production-rag-system](https://github.com/zjDing1024/production-rag-system) 新增独立评测器及合同接口，把实际发送/收件状态、回执、当前流与修订的键匹配、观察失败处理及可选的新终态验证集中。Lin 的精确 breaths/min 答案、双行位置与整数百分位仍由其独立合同验证；Solar 保留 reported_score、双单元核验、当前运行和请求、指定终态及拒答原因。Lin 旧路径只有固定流/修订与受信任的前后快照，没有独立的运行终态，不和 Solar 混称。

实际验证：七个 Lin 旧场景和七个 Solar 旧场景的 CLI 结果保持不变；五项新回归分别覆盖正确 Lin 内容的错误流键、错误单位、Solar 带效果的拒答、错误发送次数/缺回执、真实拒答后观察日志缺失。后者不计分且不创建缺失数据库。Linux 全量工作流 37 条命令组 / 446 项测试通过，专项五项在加入缺回执断言后复跑通过。无模型调用。详见[共享评测说明](https://github.com/zjDing1024/production-rag-system/blob/main/docs/shared-evaluator.md)。

求职价值：能展示同一评测接口服务不同任务而不把不同单位、证据定位与拒答契约混在通用代码中；还能区分任务失败和评测故障。已验证的是助理执行的工程证据，不是本人已独立掌握。受信任顺序回放、跨库观察非原子、固定证据合同、不覆盖任意数据库损坏；不宣称盲测、生产可靠性或泛化模型能力。

下一步：转向由评测合同驱动的真实本地 Agent 任务执行与观测轨迹，优先测完整调用链及失败分类，而不继续重复两篇论文同类小实验。
