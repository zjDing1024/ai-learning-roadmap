# AI Engineer Daily Report｜2026-12-09（马来西亚时间）

## 学习主题：用一条离线命令定位 RAG 的失败层

研究 [MuSiQue Full](https://github.com/StonyBrookNLP/musique)（数据 CC BY 4.0）的正例与证据不足配对，以及固定版 [llama.cpp 的 JSON Schema 转换实现](https://github.com/ggml-org/llama.cpp/blob/b1b770d90d94cad9e9ea5b993bdbc383a522fb28/common/json-schema-to-grammar.cpp)（[MIT](https://github.com/ggml-org/llama.cpp/blob/b1b770d90d94cad9e9ea5b993bdbc383a522fb28/LICENSE)）。采样结构用于区分原始标签与送给模型的实际证据；结构化约束仅能控制回复形状，不能代替引用校验。

## 实际工程和结果

在现有 [RAG 项目](https://github.com/zjDing1024/production-rag-system)新增 `receipt_replay.py`、7 项回归测试、CI 命令及首页入口。回放用标准库校验旧收据的 SHA-256，输出逐案表格或 JSON，不下载数据/权重，不重新检索、生成或评分。不新增仓库，不改变默认行为。另用固定数据运行原 `run.py --check`，8 份请求哈希及脱敏记录一致。全套本地单测 357 项通过。

- 2922 原包、删支持、删干扰三次历史请求，排名相同，进包证据分别 2/2、1/2、2/2。两个完整包都有无引用答案且未匹配冻结别名；删支持的一行未观察到可评分字段。三次都被应用拦下。
- 964 是数据集原始正例，但实际只送入 1/2 条标注证据，模型主动拒答。821 为原始证据不足样本，干净拒答；391 同为原始证据不足，但输出无引用答案后被拦下。对负例的 1/1 只指该成员剩余标注，不表示证据充分。
- 8 次历史调用合计 2 次主动拒答、6 次未过应用验收。今天零次新模型调用；未评级不等于答错，拦截也不等于模型拒答。

项目提交（固定版本）：[bae347df](https://github.com/zjDing1024/production-rag-system/commit/bae347df48c5b90c8a6445706a49b848043f1541) · [运行说明](https://github.com/zjDing1024/production-rag-system/blob/bae347df48c5b90c8a6445706a49b848043f1541/experiments/musique-e2e-v1/README.md)。

## 求职价值、边界与明日计划

这份可直接演示的记录适合用来讲清 RAG 面试中的故障归因：HTTP 成功、证据齐全、答案匹配、引用通过并非同一个指标。已验证的是项目回放、旧请求重建和应用拦截记录；未验证本人独立实现，不作为后续推进门槛。

源码检查确认固定版转换器实现根级 `anyOf`、`const` 和数组长度约束，但今天没有运行新合同。下一步在新冻结的同题配对样本上，仅替换回答/拒答的 JSON Schema，固定输入、提示、模型和预算，分别报解析、拒答、引用验收和答对且引对的结果。不从格式通过推断准确率提高。
