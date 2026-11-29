# AI Engineer Daily Report｜2026-11-30

马来西亚时间（UTC+8）。计划起点为 11 月 29 日 16:00 UTC。

## 学习主题：让生成约束与应用验收一致

上一轮 libcurl 结构化实验中，两个响应的数字和单位均正确，但同一来源重复出现。原因是解码允许引用数组有 1 至 3 项，应用只接受一项。这次将最小值保持为 1，只把最大值从 3 改为 1；拒答分支和应用校验都不变。两臂使用同一组新问题、同一证据、同一提示词和生成设置。保留旧结果 0/5 和 3/5，不重算历史分数。

## 开源研究

[Go 1.24.0 源码](https://github.com/golang/go/tree/3901409b5d0fb7c85a3e6730a59943cc93b2835c) · [Go BSD 3-Clause 许可证](https://github.com/golang/go/blob/3901409b5d0fb7c85a3e6730a59943cc93b2835c/LICENSE) · [llama.cpp 数组约束转换](https://github.com/ggml-org/llama.cpp/blob/b1b770d90d94cad9e9ea5b993bdbc383a522fb28/common/json-schema-to-grammar.cpp#L995-L1001) · [llama.cpp MIT 许可证](https://github.com/ggml-org/llama.cpp/blob/b12359/LICENSE)。

| Go 1.24.0 固定源码条件 | 原始值与单位 |
| --- | --- |
| [Dialer 的 FallbackDelay 为零](https://github.com/golang/go/blob/3901409b5d0fb7c85a3e6730a59943cc93b2835c/src/net/dial.go#L291-L297) | 300 ms |
| [初始化的 DefaultTransport 的 TLS 握手](https://github.com/golang/go/blob/3901409b5d0fb7c85a3e6730a59943cc93b2835c/src/net/http/transport.go#L45-L56) | 10 s |
| [dnsReadConfig 在文件配置覆盖前](https://github.com/golang/go/blob/3901409b5d0fb7c85a3e6730a59943cc93b2835c/src/net/dnsconfig_unix.go#L19-L24) | 5 s |

这些答案指向固定版本源码中的特定条件，不代表任意 Go 程序的运行配置。本轮不发起网络连接或 DNS 查询。

## 工程结果

新增 `rag_foundation.one_source_answer` 和固定 Go 工作流。入口默认只生成离线检索计划；只有显式传入本机地址才调用模型。正式校验拒绝重复引用、回答分支的空引用和未打包的 ID，不替模型修补。原始记录、判据、源码摘要和可复跑脚本都归档，旧输出入口不变。

在固定 Qwen3.5-0.8B Q4_0 和 llama.cpp b12359 的 CPU 上实跑六次：

| 验收项 | 引用上限 3 | 引用上限 1 |
| --- | ---: | ---: |
| 原始值正确 | 3/3 | 3/3 |
| 原生单位正确 | 3/3 | 3/3 |
| 唯一引用及原文定位正确 | 3/3 | 3/3 |
| 端到端严格通过 | 3/3 | 3/3 |
| 缺证据在排名前停止 | 2/2 | 2/2 |

两臂都没有重复引用、拒答或请求错误，因此本轮**没有测到通过率提升**。能确认的是收紧了解码可输出的引用条数，同时三个新样例均保留了正确字段。两个删除对照在两臂共四次无模型调用。上一轮按 `_MS` 后缀猜单位的规则这次只能猜对 2/3；这不排除模型记住文档。离线合成检查区分重复引用、空引用、未列入的引用、规范拒答、无效字段和单位错误；正确的来源 ID 仍不能自动证明生成值被来源支持。通用 CLI 明确标注语义支持未验证，真正的数值与单位正确性由已审阅样例判据验证。

项目本地合计 293 项测试通过，已从干净检出独立复跑本轮原始响应审计和 libcurl 历史回放。默认入口未改，未新建仓库。

[实验与复跑](https://github.com/zjDing1024/production-rag-system/blob/df4b970298591cb7951c31423576cbc85c1d215b/experiments/go-one-citation-v1/README.md) · [RAG 提交](https://github.com/zjDing1024/production-rag-system/commit/df4b970298591cb7951c31423576cbc85c1d215b) · [CI](https://github.com/zjDing1024/production-rag-system/actions/runs/46282164320)。

## 技术理解、求职价值与局限

一次失败要能说明到底是数值提取、单位、结构还是引用出了问题。[Can Search Agents Correct Their Own Errors? 附录 A.3](https://arxiv.org/html/2611.30243v1) 展示了评分器未正确处理提示词要求的引用标记，如何在同一批合成输出上制造 38.5 个百分点的表面差距；作者保留严格评分，另报敏感性分析。本项目保留严格通过率，同时独立核对原始值和单位，不替模型补单位、去重或换引用。

这对应 AI 应用开发中的知识库问答验收：引用追到原文，缺证据时不调用模型，错误也能拆开定位。单来源合约不评估模型从多个出处中选证据的能力；样本小，不外推到其他模型、资料库、性能或生产正确率。这里只记录作品的工程证据，不视为本人已独立掌握或完成自测。

## 下一步

不再连续追加同类超时测试。下一轮转向同题多来源的端到端验收，区分来源支持、信息不足及冲突的情形，并保留可一键复跑的证据轨迹。PyTorch 和 Transformer 保留现有可运行入口。
