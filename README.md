# AI Learning Roadmap

## 2027-01-02：本地状态工具链

11 个正确回执、3 项失败控制、1 项观察故障未计分；449 项工作流测试通过。[日报](daily-learning/2027-01-02/README.md)。

## 2027-01-01：共享独立评测器

Lin / Solar 同一评测内核，14 个既有 CLI 场景保持结果，五项新回归；446 项本地工作流测试通过。[日报](daily-learning/2027-01-01/README.md)。

## 2026-12-31：跨文档交付与有效拒答

两篇新论文锁定验收，3 次正确交付、2 次恰当拒答、1 次失败控制、1 次未计分。[日报](daily-learning/2026-12-31/README.md)。

## 2026-12-30：独立评分当前交付

七种本地情境区分新交付、旧回执、错证据及观察失败。[日报](daily-learning/2026-12-30/README.md)。

## 2026-12-29：两项证据支撑一个差值

同一 SQLite 修订下双行核验，错误基线、指标和单位不会入队。[日报](daily-learning/2026-12-29/README.md)。

## 2026-12-28：公开论文从出处到回执

两张表都报告 3.29，只有指定数据集和方法的正确出处进入交付。[日报](daily-learning/2026-12-28/README.md)。

## 2026-12-27：结果未知时停止重发

两种中断的发送端记录相同、收件端写入不同；两次重启均零自动重发。[日报](daily-learning/2026-12-27/README.md)。

## 2026-12-26：确认丢失与接收端去重

接收端提交后退出发送进程，重启同键重试；持久去重 1 次写入，无去重 2 次。[日报](daily-learning/2026-12-26/README.md)。

## 2026-12-25：干净检出与 WAL 发布验收

三种真实 SQLite 决策，一个离线入口；定位并修复 CRLF 导致的回执假失败。[日报](daily-learning/2026-12-25/README.md)。

## 2026-12-24：论文数值迁移与临发布写入

10 个 WAL 场景，423 项本地测试；已渲染不等于已发布。[日报](daily-learning/2026-12-24/README.md)。

## 2026-12-23：SQLite WAL 与 Agent 发布整合

10 个实际数据库场景，4 个发布、6 个停止；416 项本地工作流测试通过。[日报](daily-learning/2026-12-23/README.md)。

## 2026-12-22：论文版本门集成到只读 Agent

8 个端到端固定场景通过，整套本地工作流 406 项测试通过。 [日报](daily-learning/2026-12-22/README.md)。

## 2026-12-21：图号正确，引用仍可能错版

[MuSiQue 版本对照](daily-learning/2026-12-21/README.md)：绑定正文版本和 PDF 页码。

## 2026-12-20：同名古籍的年份与出处

区分馆藏、时间角色和分歧；[当日记录](daily-learning/2026-12-20/README.md)。

## 2026-12-19：SQLite WAL 实测跨页版本切换

同一批 ID 在混读后可能出现假一致；真实版本标记让流程停止。[当日记录](daily-learning/2026-12-19/README.md)。

## 2026-12-18：检索结果与范围覆盖分开核验

固定 top-2 的 10 个对照中，分页核验分出 2 个一致、1 个冲突、7 个未知。[当日记录](daily-learning/2026-12-18/README.md)。

## 2026-12-17：引用门槛、排序外冲突与 SQL 真值

SQLite FULL JOIN 实查一行 NULL。16 个固定对照中，包内门控误放 1 次；查完整预标注目录拦住该冲突，但仍误挡 1 个预算漏证案例。[日报与复现](daily-learning/2026-12-17/README.md)。

## 2026-12-16：引用覆盖与答案正确性分开核验

复查 12 条冻结收据，两个解码组的正例各 1/3 引用覆盖全部标注前提，但答案均未匹配。7 个固定对照通过；默认不变。[当日记录](daily-learning/2026-12-16/README.md)。

## 2026-12-10：更严格的 JSON 不等于更可靠的引用

同一六份证据包完成 12 次 CPU 推理。分支结构 4/6 → 6/6，但正例答案和引用联合通过仍为 0/3，三个证据不足样本均未拒答。不改默认。 [当日日报](daily-learning/2026-12-10/README.md)。

## 2026-12-09：MuSiQue 失败回放

离线复读 8 条冻结收据，区分证据缺失、干净拒答、未评分与无引用拦截；旧请求哈希重新核对，零新推理。 [当日日报](daily-learning/2026-12-09/README.md)。

## 2026-12-08：MuSiQue：检索、CPU 生成和引用验收

在新 48 对中的 3 对上完成 8 次真实 CPU 请求。2 次干净拒答、6 次未过输出合同；同一题的两个双证据包仍缺引用。不改默认。 [当日日报](daily-learning/2026-12-08/README.md)。

## 2026-12-07：MuSiQue：第二次检索的预算对照

新 48 对中，门控增加 9 次查询，双证据仍为 13/48；八套等预算对照同分。全扩展增加 94 次查询，双证据 14/48。暂不启用门控，下一步做检索到答案与引用的串联验收。 [当日日报](daily-learning/2026-12-07/README.md)。

## 工程项目

这里记录学习路线、源码研究和实验决策。各独立仓库提供运行方式；下表的证据均链接到固定提交，可以先看结果，再决定是否复跑。

| 项目 | 最短运行路径 | 不安装即可审阅的证据 |
| --- | --- | --- |
| [PyTorch：训练到推理交付](https://github.com/zjDing1024/pytorch-from-zero) | [CPU 快速开始](https://github.com/zjDing1024/pytorch-from-zero/blob/d81080d81c2ffdf6db7e699c6903ccd5e142f538/README.md#快速开始)：`python -m pytorch_lab.wine_pipeline_cli --output runs/quickstart.json` | [端到端记录](https://github.com/zjDing1024/pytorch-from-zero/blob/d81080d81c2ffdf6db7e699c6903ccd5e142f538/results/2026-11-12-project-path.json)：36/36 验证行出结果，独立进程类别和 logits 一致；不是测试集准确率。 |
| [Transformer：机制实现与真实文本训练](https://github.com/zjDing1024/transformer-from-scratch) | [无检查点 CPU 演示](https://github.com/zjDing1024/transformer-from-scratch/blob/8599bb5e50cf50e6a612f997c90e5f4ebb8a8fb9/docs/portable-handoff.md)：`transformer-portable-generate --prompt-text '中' --count 1 --max-context 4`（安装后，固定未训练权重）；[机制演示](https://github.com/zjDing1024/transformer-from-scratch/blob/d4f0a3e425cf7d9d56bada1cdd8a15d1b522f568/README.md#快速运行)：`python examples/verify_mechanisms.py --output results/local.json`，不下载语料，不重跑训练；[固定权重 CPU 检查](https://github.com/zjDing1024/transformer-from-scratch/blob/8f538be45034eb4696c89973937ef1d16a1db178/docs/portable-cpu-check.md)；[分配归因](https://github.com/zjDing1024/transformer-from-scratch/blob/70c942b57a155529bc31931cc8cd776848d122d6/docs/operator-allocation.md)；[有界缓存推理](https://github.com/zjDing1024/transformer-from-scratch/blob/1d7a4d4f2e085c1f0abc447e3f063590f6c23c71/docs/cached-inference.md#run-and-reproduce) | [默认字节样例记录](https://github.com/zjDing1024/transformer-from-scratch/blob/8599bb5e50cf50e6a612f997c90e5f4ebb8a8fb9/results/portable-handoff-v1/report.json)与[精确 CI](https://github.com/zjDing1024/transformer-from-scratch/actions/runs/45042706330)；[KV cache 正确性](https://github.com/zjDing1024/transformer-from-scratch/blob/1d7a4d4f2e085c1f0abc447e3f063590f6c23c71/results/inference-v1/report.json)：32 个贪心字节与完整前缀一致；[同语义 CPU 基准](https://github.com/zjDing1024/transformer-from-scratch/blob/518d9fc09d64e19f37cf245e82574abb5521113f/docs/cpu-kv-benchmark.md)记录三组完整请求及内存限制。另见[SQLite 全文外部评分](https://github.com/zjDing1024/transformer-from-scratch/blob/d4f0a3e425cf7d9d56bada1cdd8a15d1b522f568/results/sqlite-transfer-v1/report.json)（[全文评分复现](https://github.com/zjDing1024/transformer-from-scratch/blob/d4f0a3e425cf7d9d56bada1cdd8a15d1b522f568/docs/sqlite-transfer.md)）；[等长历史对照](https://github.com/zjDing1024/transformer-from-scratch/blob/1f88bdb9eb83f3939611f0b37af8ab2dfa6192f2/results/sqlite-format-v1/report.json)（[对照复现](https://github.com/zjDing1024/transformer-from-scratch/blob/1f88bdb9eb83f3939611f0b37af8ab2dfa6192f2/docs/sqlite-format-control.md#reproduce-and-audit)）。 |
| [文档 RAG：检索、引用与拒答](https://github.com/zjDing1024/production-rag-system) | [双引用回放](https://github.com/zjDing1024/production-rag-system/blob/6682b025ff272ca44403363fdce6186df424f137/experiments/bash-pipefail-citations-v1/README.md)：`python -B experiments/bash-pipefail-citations-v1/audit.py --check`；[无下载复跑](https://github.com/zjDing1024/production-rag-system/blob/a5b6f1eb613e03494e26c3603626028679a98b62/experiments/sqlite-joint-premises-v1/README.md)：`python -B experiments/sqlite-joint-premises-v1/replay.py --check`；[无下载复跑](https://github.com/zjDing1024/production-rag-system/blob/df4b970298591cb7951c31423576cbc85c1d215b/experiments/go-one-citation-v1/README.md)：`python -B experiments/go-one-citation-v1/one_source.py --check`；[无下载复跑](https://github.com/zjDing1024/production-rag-system/blob/edc6b0657932360f29a126ee5b8265ada03e0a69/experiments/libcurl-typed-units-v1/README.md)：`python -B experiments/libcurl-typed-units-v1/live.py --check`；[PostgreSQL 同题两例](https://github.com/zjDing1024/production-rag-system/blob/cfff0d1ecd7800c15c533a53bcdf2e60b10009c5/experiments/postgres-agent-transfer-v1/README.md): `python -B experiments/postgres-agent-transfer-v1/replay.py --case pg17-transaction`、`python -B experiments/postgres-agent-transfer-v1/replay.py --case pg17-neighbors-only`；[只读离线工作流](https://github.com/zjDing1024/production-rag-system/blob/288c6777c2db93824092daca72d770b5ea8209a8/experiments/read-only-agent-v1/README.md)：`python -B experiments/read-only-agent-v1/replay.py --check`；[SQLite 错证据离线重放](https://github.com/zjDing1024/production-rag-system/blob/66079c90d0513845181143e6730fb69effb63dd8/experiments/sqlite-attribution-v1/README.md)：`python experiments/sqlite-attribution-v1/replay.py --check`；[Cargo 证据审计](https://github.com/zjDing1024/production-rag-system/blob/d28bce80b6bfb58e678a6a4fd78550b14d3462bc/experiments/cargo-resolver-v1/README.md)：`python experiments/cargo-resolver-v1/audit.py --check`（固定源，无模型）；[本地检索](https://github.com/zjDing1024/production-rag-system/blob/68464ade084abe7251a6af4cc17ebf28f6700466/README.md)无需模型；[作用域过滤](https://github.com/zjDing1024/production-rag-system/blob/a275881a1953e94ea7a85a6fc30b738db751f8ef/experiments/typed-scope-v1/README.md)；[索引作用域预检](https://github.com/zjDing1024/production-rag-system/blob/b27f4c1a42313362f194d532282662ba18c77079/docs/indexed-scope-pipeline.md)；[记录审计](https://github.com/zjDing1024/production-rag-system/blob/68464ade084abe7251a6af4cc17ebf28f6700466/experiments/matched-evidence-v1/README.md)复算已保存输出 | [PostgreSQL 引用迁移](https://github.com/zjDing1024/production-rag-system/blob/cfff0d1ecd7800c15c533a53bcdf2e60b10009c5/experiments/postgres-agent-transfer-v1/report.json)：2 条精确引用、3 个无匹配停止；[只读重放报告](https://github.com/zjDing1024/production-rag-system/blob/288c6777c2db93824092daca72d770b5ea8209a8/experiments/read-only-agent-v1/report.json)：3 条带引用的值、7 次停止，零模型调用；[SQLite 冻结对照](https://github.com/zjDing1024/production-rag-system/blob/66079c90d0513845181143e6730fb69effb63dd8/experiments/sqlite-attribution-v1/replay.json)：两条同值错证据被挡，正例保留，零模型调用；[Cargo 四条支持、两条不足](https://github.com/zjDing1024/production-rag-system/blob/d28bce80b6bfb58e678a6a4fd78550b14d3462bc/experiments/cargo-resolver-v1/summary.json)与[精确 CI](https://github.com/zjDing1024/production-rag-system/actions/runs/44988689500)，不是运行时评测；[同题换证据](https://github.com/zjDing1024/production-rag-system/blob/68464ade084abe7251a6af4cc17ebf28f6700466/experiments/matched-evidence-v1/REPORT.md)：分支格式全通过，8 组中仅 2 组两条件均处理正确；不启用。 |

## 2026-12-06：MuSiQue：第二轮查询的补证与回退

在新冻结的 48 组两跳题上，双证据 12/48 → 13/48，支持段总命中 50/96 → 49/96，额外搜索 94 次。两次回退发生在排序，不是字符截断。只做检索，不据此宣称答案或拒答改善。 [记录](daily-learning/2026-12-06/README.md)。

## 2026-12-05：MuSiQue 两跳证据与拒答评测

在冻结的 MuSiQue-Full 两跳 12 组上运行同一 BM25 索引。正例标注证据进入上下文 12/24，双证据同时到齐 2/12；按成员限制候选，无跨成员文段被排序或打包。另用合成检验复现官方评分不能识别带猜测的负例输出。 [当日日报](daily-learning/2026-12-05/README.md) · [官方评分器对照](experiments/2026-12-05-musique-scorer/README.md)。

## 2026-12-04：共享索引下的证据覆盖与生成验收

共享 BM25 索引 479 段；两道新题的四条必要文段均进入 Top 3 和最终上下文。两组请求完全相同，四次本地 CPU 推理的数字 0/4、引用归因 2/4、完整验收 0/4；这是两题各两次重复，不是四道独立题，未测得补证收益。 [当日日报](daily-learning/2026-12-04/README.md) · [独立真值核对](experiments/2026-12-04-shared-index-runtime/README.md)。

## 2026-12-03：三个领域的双证据 RAG 评测

三道不同领域的新题各跑一次本地 CPU 推理，数字 1/3；引用角色 2/3；完整验收 0/3；离线删证据对照误放行 0/6，同上下文错角色对照误放行 0/3。独立实现实测参考值为 4、304、144 CSS px。 [当日日报](daily-learning/2026-12-03/README.md) · [独立运行核对](experiments/2026-12-03-cross-domain-runtime/README.md)。

## 2026-12-02：Bash × GNU grep：答案与引用分开验收

同题 9 次真实 CPU 推理：数字、两条引用的归因均为 9/9；离线 7 个场景，1 个放行、6 个停止。同一份上下文中互换两条有效引用，数字仍正确，但归因验收会拒绝。 [当日日报](daily-learning/2026-12-02/README.md) · [固定版本运行核对](experiments/2026-12-02-shell-runtime/README.md)。

## 2026-12-01：CPython × SQLite：两条证据的联合验收

同一道跨库题离线复跑 6 个场景：两条前提齐全时给出结论，另外 5 个停止。已进入上下文的相邻条款仍不能替代所需前提。零模型调用。见[当日日报](daily-learning/2026-12-01/README.md)。

## 2026-11-30：Go 文档问答：单引用约束与分层验收

新增可选单来源问答入口。Go 三题实跑六次，宽松与严格解码各 3/3 通过，未观察到提升；两个删证据对照在两臂均在排名前停止。见[当日日报](daily-learning/2026-11-30/README.md)。

## 2026-11-29：libcurl 结构化单位与重复引用

libcurl 五题配对实际生成十次：文本 0/5 全通过，分字段 3/5；分字段原始数字与单位均正确，但两条因重复引用被拒。两个删证据对照均在排名前停止，未调用模型。见[当日日报](daily-learning/2026-11-29/README.md)。

## 2026-11-28：CPython 数值与引用分开验证

用 CPython asyncio 区分同为 30 秒的客户端／服务端事实。三个离线正例保住独立原文位置，两条无证据请求在排名前停止；三次模型回答选对数值及出处，但全部漏单位。见[当日日报](daily-learning/2026-11-28/README.md)。

## 2026-11-27：PostgreSQL 本机模型的证据范围对照

同一小模型实际调用七次。无范围检查时，三个缺证据用例均进入回答分支；有检查时三个均在调用前停止。正例的证据 ID 和人工数值核对通过，但严格短格式未通过。见[当日日报](daily-learning/2026-11-27/README.md)。

## 2026-11-26：PostgreSQL 默认值的跨版本引用

相同的 `0 ms` 来自不同设置。只读检索在两条正例返回精确引用，三个缺目标证据的对照均在排名前停止。见[当日日报](daily-learning/2026-11-26/README.md)。

## 2026-11-25：只读证据工作流

固定请求绑定范围，只允许在同范围内对零命中重试一次。10 个离线场景返回 3 条带引用的值、7 次明确停止，零模型调用。见[当日日报](daily-learning/2026-11-25/README.md)。

## 2026-11-24：拦住 SQLite 错证据，补录便携推理

同一个 SQLite 值可以来自不同对象或字段；夹具绑定在排名前挡住两条真实错证据命中，不损失正例。另归档此前可一键复跑、无需检查点的固定权重推理。见[完整记录](daily-learning/2026-11-24/README.md)。

## 2026-11-23：Cargo 证据审计与 UTF-8 边界

Cargo 以四条完整和两条不足证据区分根包、虚拟根与成员；Transformer 对三字节前缀验证容量及缓存一致性。见[补录日报](daily-learning/2026-11-23/README.md)。

## 2026-11-22：拦住错版本的 RAG 请求，实测预分配缓存

Express 双版本运行时确认默认值不同；RAG 版本核对拦住两条真实模型对照中的错误路径。Transformer 同输出 CPU 配对未显示预分配的中位延迟收益，保持动态默认。详见[完整日报](daily-learning/2026-11-22/README.md)。

## 2026-11-21：两组真实来源的 RAG 评测与预分配 KV 缓存

用 CPython 与 Express 分开核对真实回答是否正确、引用是否支持；Transformer 新增可选固定容量缓存，验证失败重试与张量预留开销。详见[完整日报](daily-learning/2026-11-21/README.md)。

## 2026-11-20：证据预检与算子级分配追踪

RAG 将同范围已审阅声明的预检接到 BM25 排名之前；Transformer 对 CPU 固定权重记录调用点级分配。详见[完整日报](daily-learning/2026-11-20/README.md)。

## 2026-11-19：证据版本／时间对齐，可移植缓存验收

RAG 类型化过滤在 64 条受控上下文中完成 96 次 CPU 调用，错范围被单独拦截；Transformer 用可离线重建的固定权重核对缓存和进程内存测法。见[完整日报](daily-learning/2026-11-19/README.md)。

## 2026-11-18：核对证据范围，实测缓存延迟

RAG 改善输出格式，但分支仍放行证据不足的回答；Transformer 首次进行同输出热请求的 CPU 对照，保留检查点恢复失败与无区分力的内存数据。见[完整日报](daily-learning/2026-11-18/README.md)。

## 2026-11-17：编号证据与增量推理

RAG 固定证据做协议对照，编号解决复写错误，但未交付正确、有据回答。Transformer 新增有界 CPU KV cache，对原恢复检查点逐步校验。见[完整日报](daily-learning/2026-11-17/README.md)。

## 2026-11-16：证据门验收与等长上下文对照

RAG 新门在真实评测中把有候选题全部拦为协议错误，并未验证正确拒答；Transformer 对源对齐目标使用相同长度历史，保留小模型输给 bigram 的对照结果。[完整日报](daily-learning/2026-11-16/README.md)。

## 2026-11-15：本地 RAG 端到端原型与外部文档检验

RAG 已跑通检索到本地模型，但有效格式不等于证据支持；SQLite 外部评分重用同一组模型状态，显式位置收益变小。[完整日报](daily-learning/2026-11-15/README.md)。

## 2026-11-14：冻结双语证据评测与位置编码对照

RAG 在同语料下测试 24 道冻结题：可答命中 8/8、缺失返回 0/8、相关但不足仍返回 8/8。不能把词汇覆盖当证据充分。小型 Transformer 完成 3 种子配对训练和新文档留出；本地生成也已真实运行，但严格合同 0/3。见[完整日报](daily-learning/2026-11-14/README.md)。

## 2026-11-13：真实文本训练与检索服务

- [Transformer](https://github.com/zjDing1024/transformer-from-scratch)已接入真实Flask文档byte语言模型：99,968参数、600步、文档分离评估与train-only bigram对照；测试byte PPL为11.236，但生成仍不连贯，不是可用LLM。
- [RAG检索基础](https://github.com/zjDing1024/production-rag-system)新增HTTP调用、透明中文词典和覆盖门；同开发集命中18/18、不可答返回0/4不构成泛化或拒答能力，仍无生成器。

[11月13日完整日报](daily-learning/2026-11-13/README.md)列出协议、实际测试、局限和精确提交CI。历史日期内容保留当时范围。

## 2026-11-12：加速路线第一步

- **PyTorch 主路径已发布**：[训练→验证→导出→预测](https://github.com/zjDing1024/pytorch-from-zero/blob/d81080d81c2ffdf6db7e699c6903ccd5e142f538/docs/project-path.md)，本地2205项测试通过，精确CI状态见当日报告。
- **[Transformer 核心已公开](https://github.com/zjDing1024/transformer-from-scratch)**：attention、位置编码、归一化、残差与encoder；52项CPU测试，不等于论文完整复现。
- **[RAG 检索基础已公开](https://github.com/zjDing1024/production-rag-system)**：许可明确语料、切分、BM25与22题开发评测；34项测试，尚无LLM回答。

[11月12日完整记录](daily-learning/2026-11-12/README.md)记录三个项目的已发布版本、精确提交CI与尚未完成范围。三条线并行推进，不再让单一小模型细节占据全部进度；2～3天可运行、4～7天增强项目说服力是目标而非完成声明。

## 历史学习与工程记录

[工程项目](#工程项目) · [最新工程与验证记录](daily-learning/2026-12-05/README.md) · [实验索引](experiments/README.md)

## 2026-11-10 最新进展：批量推理与端到端成本

新增保留原始行序号的逐项错误、一次向量化forward与常驻模型接口，分别测量内存各阶段和新进程JSON文件到文件成本。按真实执行日补充，不伪造11月9日日报。见[日报](daily-learning/2026-11-10/README.md)与[原理笔记](notes/深度学习笔记/2026-11-10-batch-inference.md)。

## 2026-11-08 最新进展：可重载推理产物

将固定mlp16／constant／epoch20／seed42绑定训练集标准化、特征顺序和类别映射。真实文件与新进程往返验证预测一致，并拒绝畸形输入；SHA-256仅保证完整性，不证明来源。见[日报](daily-learning/2026-11-08/README.md)。

## 2026-11-07 最新进展：训练／验证曲线与终点选择

固定20轮完成12条轨迹，完整保留16个候选，验证CE选择mlp16/constant/epoch20；复用验证集不构成新鲜泛化证据。新增深复制终点回载和数据隔离测试。见[日报](daily-learning/2026-11-07/README.md)。下一步为冻结推理产物合同，不继续扫描调度参数。

## 2026-11-06 最新进展：真实训练更新时钟

完成 Wine constant／step7 的固定14更新对照，明确 lr_used／lr_next，并在第6／7／8步完整边界恢复状态。24主轨迹加36恢复后缀共588更新、12486训练访问；12配置中 constant 的短期训练CE均较低，不外推泛化。见[日报](daily-learning/2026-11-06/README.md)与[源码笔记](notes/深度学习笔记/2026-11-06-update-clock-scheduler.md)。下方历史段落保留原时点状态。

## 2026-11-05 最新进展：批次预算的 CPU 计量

沿用已完成的双预算训练，单独计量 prepared-batch 更新循环并核对最终状态。重复测量、预热及参考成本分开记录，不把短时计时当作普遍加速结论。见[日报](daily-learning/2026-11-05/README.md)与[研究笔记](notes/深度学习笔记/2026-11-05-batch-compute.md)。

## 2026-11-04 同日继续：Batch size 双预算对照

真实训练分别控制样本访问数和更新数，batch16／32的排名随预算改变。18条唯一轨迹共216更新、4878训练访问，明确尾批、共享样本顺序和动量／衰减混杂。见[增量日报](daily-learning/2026-11-04/BATCH_BUDGET.md)与[研究笔记](notes/深度学习笔记/2026-11-04-batch-budget.md)。下方历史记录保留当时状态。

## 2026-11-04 最新进展：固定参数梯度实验重建

此前未提交工作区不可用，本次按新冻结协议重新实现并运行，不能将旧结果当作恢复原件。固定Wine参数验证尾批样本加权与有限总体抽样误差；1266梯度调用、18054样本访问、零优化器更新。实际验收与发布见[当日日报](daily-learning/2026-11-04/README.md)，原理见[研究笔记](notes/深度学习笔记/2026-11-04-gradient-sampling.md)。下一步为真实训练batch size的等样本／等更新双预算对照，尚未执行。历史日期内容保留原时点语境。

## 2026-11-03 同日继续：Wine 等预算动量对照

固定两架构三种子、相同初始化／批次顺序／学习率和两轮预算，仅切换 SGD momentum=0 与 0.9。通过首步和第二步机制对照解释训练路径分岔；同名义学习率不代表同实际步幅，训练损失差不外推为泛化优势。[增量报告](daily-learning/2026-11-03/MOMENTUM_COMPARISON.md)集中记录实际结果与交付状态，[研究笔记](notes/深度学习笔记/2026-11-03-wine-momentum-comparison.md)给出官方来源、许可证和原创推导。

## 2026-11-03 当前进展：Wine 真实训练的非干扰观测

从标量诊断回到已有 Wine 训练：保留数据划分、仅训练集拟合的预处理、模型与 SGD 配置，在固定两轮前缀记录梯度和实际参数更新，核对开启观测是否改变训练。不是重复训练排行榜，也不重新选择历史模型。实际预算、结果和发布证据见[当日日报](daily-learning/2026-11-03/README.md)，原理见[源码笔记](notes/深度学习笔记/2026-11-03-wine-training-observations.md)。

## 2026-11-02 同日继续：特征缩放与条件数

保持目标与预测问题等价，改变输入尺度并观察曲率和梯度下降轨迹。比较共享学习率、按最大曲率缩放的标量学习率，以及恢复原坐标轨迹的对角学习率对照。实际结果与边界见[特征缩放增量报告](daily-learning/2026-11-02/FEATURE_CONDITIONING.md)，推导见[原创数学与源码笔记](notes/深度学习笔记/2026-11-02-feature-conditioning.md)。

## 2026-11-02 同日继续：学习率稳定性

在训练信号诊断之后，以固定二次损失的解析误差递推核对稳定、振荡收敛、临界二周期与不稳定增长。实际代码、数值和验收范围见[学习率增量报告](daily-learning/2026-11-02/LR_STABILITY.md)，[原创源码与数学笔记](notes/深度学习笔记/2026-11-02-lr-stability.md)给出曲率和边界推导。此前同日两项工作独立保留，不重复计算成果。

## 2026-11-02 同日继续：训练诊断

随机训练恢复已完成，当前转向固定批次的 loss、梯度存在性／范数与实际参数更新诊断。比较正确循环、遗漏 backward、遗漏 optimizer.step，诊断器只读取观测而不读取故障标签。实现与实际验收见[同日训练诊断增量](daily-learning/2026-11-02/TRAINING_DIAGNOSTICS.md)，原理见[源码笔记](notes/深度学习笔记/2026-11-02-training-diagnostics.md)。

后续按已完成的学习与工程验证推进，练习作为巩固材料，不再作为下一项工作的前置门槛。下方带日期条目保留当时的执行状态，最新进度以本节和对应增量报告为准。

## 2026-11-02 当前进展：随机前向与联合训练状态

本轮实施输入 Dropout + 既有 3→2 仿射训练，将模型 RNG、shuffle RNG、待用梯度、SGD 和索引进度绑定同一安全点。操作开始后中途失败，旧对象拒绝继续或保存，必须从完整旧快照恢复；不承诺任意位置内存回滚或外部副作用恰好一次。实现、实际验收和精确提交集中见[当日日报](daily-learning/2026-11-02/README.md)，方程、源码与自测见[学习笔记](notes/深度学习笔记/2026-11-02-stochastic-joint-training.md)。阶段仍为 1，学习者本人能力待独立自测。

## 2026-11-01 当前进展：集成审查完成，运行受阻

完成随机训练联合恢复的七处接口审查与一次性验收合同。云执行环境不可用，本轮没有新增运行结果或工程代码；下一步仍是输入 Dropout 与联合训练器的有界集成，未完成前不重复扩展 checkpoint 示例。见[当日日报](daily-learning/2026-11-01/README.md)和[源码审查／验收合同](notes/深度学习笔记/2026-11-01-stochastic-joint-contract.md)。

## 2026-10-31 当前进展：随机前向的 RNG 边界

本轮从联合恢复中拆出尚未验证的随机前向问题：固定 CPU float64 小网络的 Dropout 前向与反向重放，比较当前 RNG 状态、初始 seed、初始化顺序、模型模式和调用者随机状态隔离。此项不做参数更新，也未扩展昨日的 JointTrainer，不能写成随机训练恢复已完成。实际结果与精确提交见[10 月 31 日日报](daily-learning/2026-10-31/README.md)，PyTorch / Accelerate 官方源码研究见[原创学习笔记](notes/深度学习笔记/2026-10-31-dropout-rng-boundary.md)。阶段保持 1，个人独立自测仍待完成。

## 2026-10-30 当前进展：索引流与累积训练的联合恢复

本轮把打乱索引流与固定 CPU float64 仿射 SGD 训练器放进同一恢复合同，明确 fetch、backward 与进度提交边界。发出索引后若训练未完成，旧对象拒绝保存和继续，必须从先前完整联合快照恢复；不宣称内存自动回滚、任意位置 exactly-once 或断电持久性。实际结果、精确提交与 CI 统一见[10 月 30 日日报](daily-learning/2026-10-30/README.md)，原理及官方来源见[原创学习笔记](notes/深度学习笔记/2026-10-30-joint-training-recovery.md)。阶段保持 1，个人能力待独立自测。

## 2026-10-29 当前进展：可恢复的打乱批索引流

本轮把数据顺序单独建模：使用专属 CPU 随机生成器，保存当前排列、已发出索引游标及生成器状态，比较恢复后的本轮剩余批次与后续 epoch。`next_batch()` 返回时即推进游标，**已发出不等于已训练**；本项尚未接入上一日的累积训练恢复，也不覆盖 worker、预取或 DDP。`drop_last=True` 时按约定不发出尾部不足一批的索引，不能声称每轮全部样本都被使用。实际测试、实验与交付状态集中见[10 月 29 日日报](daily-learning/2026-10-29/README.md)，状态推导和官方来源见[原创学习笔记](notes/深度学习笔记/2026-10-29-shuffled-index-recovery.md)。阶段仍为 1，个人能力待独立自测。

## 2026-10-28 当前进展：累积窗口内的恢复合同

本轮承接上一日已完成的梯度累积，研究在一个微批次完成、但有效批次尚未结束时，如何保留未应用梯度与窗口进度。工程实现继续放在 `pytorch-from-zero`，不另建重复项目。[10 月 28 日日报](daily-learning/2026-10-28/README.md)集中记录实际验收与交付；[来源与状态合同笔记](notes/深度学习笔记/2026-10-28-accumulation-recovery.md)说明为什么模型、优化器状态之外还需要待用梯度、实际分母和数据游标。仍处阶段 1，个人能力待独立自测。

## 2026-10-27 当前进展：梯度累积的更新合同

本轮从已闭合的发布工作转回训练循环：研究不等长微批次与尾累积窗口的正确归一化，并以真实有效批次更新作对照。实现、测试、数值结果、精确提交与 CI 统一见[10 月 27 日日报](daily-learning/2026-10-27/README.md)；[来源与推导](notes/深度学习笔记/2026-10-27-gradient-accumulation.md)记录 Accelerate / PyTorch 官方参考及独立实现边界。仍属阶段 1，个人独立自测未被助理成果替代。

## 2026-10-26 当前进展：四批成果公开交付

本次完成已有固定输入、首步定位、saved-forward 和交付验证器的发布收尾。工程内容提交为 [c57de064e929bd388261e0514dd93015d10d8256](https://github.com/zjDing1024/pytorch-from-zero/commit/c57de064e929bd388261e0514dd93015d10d8256)，补记公开证据后的工程提交为 [3366eb96dfd3bf209e9218a39d22b4b4bca93064](https://github.com/zjDing1024/pytorch-from-zero/commit/3366eb96dfd3bf209e9218a39d22b4b4bca93064)。最终工程提交的 [CI 运行](https://github.com/zjDing1024/pytorch-from-zero/actions/runs/40323044322)核验结果：成功。该精确提交的 source 与 installed-cpu-container 两个作业均完成且全部步骤成功；四套测试、source 8 个 CLI 及实际容器 8 个 CLI 的检查范围与内容提交相同，原始日志见该运行记录。。

本次仅按实际证据记录发布、链接绑定与远端验证；10 月 22 日的本地 1,018 项测试及 source / wheel 各 8 个 CLI 不算作今天重跑。冻结历史原件保留；公开副本的隐私处理见当日日报，科学结论不因发布而改变。旧“尚未公开”描述不代表当前状态。完整边界见[10 月 26 日发布日报](daily-learning/2026-10-26/README.md)。个人独立自测仍待完成，阶段保持 PyTorch 基础工程。

## 2026-10-22 历史进展：重新执行四批工程验收

详见[本次日报](daily-learning/2026-10-22/README.md)。本次推进的是已存在四批成果的实际验证与交付，不再新增发布 checker，也不把助理完成的工作记为学习者已掌握。阶段仍是 PyTorch 基础工程；历史条目按其原日期理解。

公开 AI 工程成长记录：以原创实现、可复现实验、源码研究与持续复盘建立作品集。

## 2026-10-18 历史入口：当时的本地恢复与文档整合

四批本地成果已在本恢复包中收拢：10 月 12 日固定 logits、10 月 13 日真实训练首步、10 月 14 日 saved-forward / matched-backward，以及 10 月 15 日交付验收器。本次补齐路线、能力记录、实验索引与日报导航；这是新的文档整合，不是遗失整合候选的原件恢复，也没有产生公开 commit、PR 或精确提交 CI。

当时状态见 [10 月 18 日日报](daily-learning/2026-10-18/README.md)，四批材料的可用入口见[实验索引](experiments/README.md)。原 10 月 17 日恢复包中的《恢复验收报告》（REPORT.zh.md）记录四套测试合计 1,018 项及主项目 source / wheel 各八条 CLI 通过；这些是恢复时的执行证据，不是今天重跑的结果。两个独立探针与验收器仍是脚本包，未成为主项目 wheel 模块。发布门仍未闭合，旧公开提交的绿色 CI 不覆盖这些本地批次。

下文按日期保留历史进度，不把历史“下一步”当作当前未执行事项。历史日报与实验快照保留原文；其中指向 GitHub main 的待发布文件链接不保证在远端可用，阅读本包请使用新的相对路径索引。跨仓库相对链接依赖本包两个仓库并列的目录布局；独立发布前须换成实际存在的目标链接。学习者个人独立自测仍待完成，当前阶段保持阶段 1。

## 目标与当前阶段

面向 AI / ML / Deep Learning / LLM / Agent / Research Engineer 的长期能力建设。当前从**阶段 1：基础工程与 PyTorch**开始，先建立可靠训练与实验方法，再逐步进入模型复现、现代 AI 系统和高级基础设施。

个人起点尚待诊断：没有足够证据判断 Python、数学、Git、Linux 或 PyTorch 的当前熟练度。不会用助理完成的代码替代个人能力证明。

## 记录与证据规范

- **已实现/已运行**：助理完成并留下代码、命令、结果与验证边界。
- **个人已验证**：学习者独立解释、修改或重写，提供可复查证据后再标记。
- **待验证/计划**：未运行、环境受限或尚未开展的内容。

每天实际开展的工作都记录主题、技术理解、问题、代码实验与下一步。没有执行的日期不补写虚构活动，不为了提交次数生成无意义变更。

## 导航

- [2026-11-10 批量推理与端到端成本日报](daily-learning/2026-11-10/README.md)
- [2026-10-26 发布闭环日报](daily-learning/2026-10-26/README.md)
- [AI 学习路线](roadmap/AI学习路线.md)
- [技能成长地图](roadmap/技能成长地图.md)
- [当前能力分析](skills/当前能力分析.md)
- [2026-10-18 文档整合日报](daily-learning/2026-10-18/README.md)
- 原 10 月 17 日恢复包中的《恢复验收报告》（REPORT.zh.md）
- [2026-10-15 交付验收日报](daily-learning/2026-10-15/README.md)
- [2026-10-14 saved-forward 日报](daily-learning/2026-10-14/README.md)
- [2026-10-13 真实训练首步日报](daily-learning/2026-10-13/README.md)
- [2026-10-12 固定输入日报](daily-learning/2026-10-12/README.md)
- [2026-10-11 每日报告](daily-learning/2026-10-11/README.md)
- [2026-10-10 每日报告](daily-learning/2026-10-10/README.md)
- [2026-10-09 每日报告](daily-learning/2026-10-09/README.md)
- [2026-10-08 每日报告](daily-learning/2026-10-08/README.md)
- [PyTorch 源码阅读](notes/深度学习笔记/2026-10-08-pytorch-source.md)
- [固定输入来源笔记](notes/深度学习笔记/2026-10-12-fixed-input-diagnostics.md)
- [首步 PyTorch 源码研究](https://github.com/zjDing1024/pytorch-from-zero/blob/c57de064e929bd388261e0514dd93015d10d8256/experiments/wine-first-step-2026-10-13/docs/source-study.md)
- [saved-forward PyTorch 源码研究](https://github.com/zjDing1024/pytorch-from-zero/blob/c57de064e929bd388261e0514dd93015d10d8256/experiments/wine-saved-forward-2026-10-14/docs/source-study.md)
- [交付验收 pytest / packaging 来源研究](https://github.com/zjDing1024/pytorch-from-zero/blob/c57de064e929bd388261e0514dd93015d10d8256/tools/wine-delivery/docs/source-study.md)
- [实验索引](experiments/README.md)
- [论文阅读规范](papers/README.md)

## 独立项目的阶段记录

本节保留早期阶段证据；运行入口和最新结果见[工程项目](#工程项目)。

| 项目 | 这一阶段的内容 | 验证边界 |
|---|---|---|
| [pytorch-from-zero](https://github.com/zjDing1024/pytorch-from-zero) | CPU 训练、验证、模型导出及独立进程推理 | [可运行主路径](https://github.com/zjDing1024/pytorch-from-zero/blob/d81080d81c2ffdf6db7e699c6903ccd5e142f538/docs/project-path.md)，不含 GPU／分布式验证 |
| [transformer-from-scratch](https://github.com/zjDing1024/transformer-from-scratch) | 原创 Transformer 部件、小型因果字节语言模型与固定预算对照 | [真实文本与位置编码实验](https://github.com/zjDing1024/transformer-from-scratch/blob/8d28a61ae8fb5407bd1c54e35b636c6d248d90aa/docs/position-study.md)，不等于完整论文复现或可用 LLM |
| [production-rag-system](https://github.com/zjDing1024/production-rag-system) | 文档索引、BM25、可调用检索、可选本地引用生成与双语评测 | [双语检索](https://github.com/zjDing1024/production-rag-system/blob/8270451dc3ecbd39af859e1796dbb2abb5693a7a/docs/bilingual-challenge-report.md) · [本地端到端实测](https://github.com/zjDing1024/production-rag-system/blob/8f6f9ba459ab3460529e67ca31ce0eee8d8e532d/experiments/bilingual-generation-v1/REPORT.md)，不是生产部署 |

项目入口跟随默认分支。[2026-10-26 README 快照](https://github.com/zjDing1024/pytorch-from-zero/blob/c57de064e929bd388261e0514dd93015d10d8256/README.md)保留为四批成果发布时的历史证据；各次实验的固定提交、CI 和 strict / 8-ULP 负结果仍按原日期查阅。

成长仓库保存路线、研究与总结；能独立运行、有完整结构或可持续扩展的项目放入独立仓库。后续候选包括新的模型与论文复现，以及受限 Agent。达到可运行和可验证的里程碑再创建，不为仓库数量拆分同类实验。

## 2026-10-08 至 2026-10-12 历史工程进度

以下“当前阶段”和“下一步”保留当时的语境，不作为当前任务清单；最新进度见顶部日报入口。

2026-10-08：完成原始 PyTorch 实验、自动化测试、官方源码研究及同日 Module/DataLoader 小批次增量，保留原手写基线。今天继续加入checkpoint：恢复模型、momentum优化器、配置、历史与局部随机状态；种子42/7/123新进程实验各15项断言通过、恢复参数差0，完整本地319项测试及三条CLI通过。详细数值、文件与命令见当日日报。代码与记录由 AI 助理准备，结论限定在实际检查范围内。

2026-10-08 的记录区分本地与远程执行证据。工程增量 [9a5707696c064523ee95bcaddb49ab1f07dc4467](https://github.com/zjDing1024/pytorch-from-zero/commit/9a5707696c064523ee95bcaddb49ab1f07dc4467) 已发布；精确提交对应的 [CPU checks #37751219715](https://github.com/zjDing1024/pytorch-from-zero/actions/runs/37751219715) 已成功完成，319项测试与三条CLI通过。更多提交与完整校验见[当日日报](daily-learning/2026-10-08/README.md)。

当前阶段：epoch边界checkpoint已完成本地验证、独立审查、公开发布及精确提交远程CI。第四增量已完成手写momentum与StepLR实验，本地/独立审查/精确提交远程各679项测试通过，已公开发布；真实commit与CI见后文。该历史阶段之后，2026-10-09已完成UCI Wine真实数据评估，见下节；2026-10-10完成CPU依赖/wheel交付与资源实测；2026-10-11补齐完整数值证据与独立比较合同，最终精确工程提交831项source及7条容器CLI通过。2026-10-12已推进固定logits的最小逐阶段诊断（负结果及实际状态见最新日报）；下一步为个人独立自测和另行预声明的一步训练边界。助理工程产物不等同于学习者已掌握；GPU和分布式仍待后续验证。

## 2026-10-08 第四增量：Momentum / StepLR

手写CPU float64 momentum SGD已与torch按六组配置、六步、两个参数逐步核对；最大参数/buffer误差1.11e-16/2.22e-16。StepLR每轮在optimizer更新之后调用，独立CLI保存/校验scheduler与当前LR；种子42/7/123的新进程40轮对7+33轮恢复参数差均0，各24项断言通过。

公平预算均为200次更新、3840次样本访问。测试MSE（StepLR/固定LR）：42为0.004408268/0.004360109，7为0.003279841/0.003395952，123为0.001914461/0.001906621。没有一致胜者，不用合成数据小差异宣称策略普遍更优。验证负对照包括重置scheduler、遗漏momentum与重置shuffle；整周期切点的scheduler重置可能保留LR相位，这一例外也有测试。

[实现与协议](https://github.com/zjDing1024/pytorch-from-zero/blob/main/docs/scheduler-recovery.md)、[手写推导](https://github.com/zjDing1024/pytorch-from-zero/blob/main/docs/momentum-sgd.md)、[原始42](https://github.com/zjDing1024/pytorch-from-zero/blob/main/results/2026-10-08-scheduler-cpu.json)/[7](https://github.com/zjDing1024/pytorch-from-zero/blob/main/results/2026-10-08-scheduler-seed7.json)/[123](https://github.com/zjDing1024/pytorch-from-zero/blob/main/results/2026-10-08-scheduler-seed123.json)。本增量679项本地测试、全新环境独立审查、Ruff/39文件格式、pip check、compileall和四条CLI已通过；清单核对及公开发布已完成。[工程提交2ac5b1b](https://github.com/zjDing1024/pytorch-from-zero/commit/2ac5b1b7f4aa1fce36557b09ec85ce8e837cbdd8)的[CPU checks #37785797239](https://github.com/zjDing1024/pytorch-from-zero/actions/runs/37785797239)成功；补记发布证据后的[最终工程提交c3b8893](https://github.com/zjDing1024/pytorch-from-zero/commit/c3b889348cd3bbf5588d08c67bff2e372e29df99)对应[CPU checks #37786698045](https://github.com/zjDing1024/pytorch-from-zero/actions/runs/37786698045)也已成功，远程均通过679项测试与四条CLI。助理完成工程验证不等于学习者已经独立掌握。


## 2026-10-09：公开授权真实数据分类

从已完成的合成训练机制推进到UCI Wine：固定107/36/35分层划分、训练集标准化、线性与小MLP等预算比较、验证选择、最终测试和错误行分析。验证CE选中MLP，但最终测试均值为MLP96.19%、线性97.14%，训练先验/多数类基线40%；保留这个反例，没有按测试改选。每候选三种子、每次840更新/12,840样本访问。数据来源/许可/哈希、完整行ID和所有原始结果保留。

[今日完整报告](daily-learning/2026-10-09/README.md)与[来源笔记](notes/深度学习笔记/2026-10-09-real-data-evaluation.md)保留本地检查、独立审查和公开发布证据。[工程增量a274382](https://github.com/zjDing1024/pytorch-from-zero/commit/a27438230cbb2a9b515a6ca355029e5c6889ec26)的[CPU checks #37808159705](https://github.com/zjDing1024/pytorch-from-zero/actions/runs/37808159705)已成功；补写三份发布证据文档后的[最终工程提交bd5ba68](https://github.com/zjDing1024/pytorch-from-zero/commit/bd5ba6883bee133f2fdbd68ebda168edea0ae767)对应[CPU checks #37809158872](https://github.com/zjDing1024/pytorch-from-zero/actions/runs/37809158872)也已成功。两次精确提交远程CI均通过709项测试、Ruff/格式和五条CLI。Wine是小而容易的历史任务，不代表真实生产泛化；个人能力仍待独立自测。下一工程方向转向运行时可复现和资源计量，不重复已完成增量。


## 2026-10-10：运行时与资源计量

第六增量新增目标平台10个依赖wheel哈希锁、干净环境已安装wheel六条CLI、新进程计时/CPU/RSS、实际损坏/缺失产物负对照，以及超时进程组清理。固定Wine科学结果在source/wheel各3次新进程中保持与前日一致；不据不同环境的wall/RSS差异声称性能提升。Docker在GitHub CI实际构建/运行，修复后feature与最终工程精确SHA的source/container两路径都通过。本机无容器引擎；两次CI中source/container科学hash的对应关系交换，差异已量化为最大绝对差3.61e-16，具体run与边界见[新日报](daily-learning/2026-10-10/README.md)。个人独立能力仍待自测。


## 2026-10-11：完整数值证据与预声明比较

新增完整Wine输出留存、CPU/dispatch运行信息和严格结构/类型比较器。原科学hash门不变；独立8相邻binary64步诊断门在历史比较中真实失败（最大75 ULP，932项超限），未放宽阈值。A-B-B-A仅干预ATen dispatch，验证当前主机输出会变化，不能解释历史CI原因。详细结果、工程检查与发布证据见[今日日报](daily-learning/2026-10-11/README.md)。[修复后工程025a1d7](https://github.com/zjDing1024/pytorch-from-zero/commit/025a1d7da1b68ccd1965b9bfb355eba643ee7505)的[CPU checks #38132126861](https://github.com/zjDing1024/pytorch-from-zero/actions/runs/38132126861)已通过；随后仅补记3份Markdown的[最终工程aa56d5e](https://github.com/zjDing1024/pytorch-from-zero/commit/aa56d5e3ae5ffcee428d1f4c996a04497df7bb7e)及其[CPU checks #38132800285](https://github.com/zjDing1024/pytorch-from-zero/actions/runs/38132800285)也已通过。两次精确SHA的source均通过831项测试、Ruff/格式与7条CLI；container均完成实际镜像构建和非root、只读、断网的7条已安装wheel CLI，两路artifact上传成功。助理产物不等于个人独立掌握。


## 2026-10-12：固定输入诊断与负结果

新增原创固定logits探针：预声明16×3 dyadic fixture、14个softmax/log-softmax/CE/梯度及显式运算记录，零训练更新。本次AMD EPYC 9V74上的A-B-B-A实际AVX512/DEFAULT切换、输入/控制与重复性通过，但465个输出值全部逐位相同；前次Wine干预为另一Intel主机，原计划同主机背景误述及事后更正见日报；没有本fixture的首个不等边界，不因此更换输入搜索差异，也不外推到Wine训练或历史CI。原严格hash与8 ULP失败记录保持。详细原始证据、实际检查和发布状态见[日报](daily-learning/2026-10-12/README.md)。下一步另行预声明固定真实训练输入/初始权重的一步forward/loss/gradient/update，个人独立自测仍待完成。


