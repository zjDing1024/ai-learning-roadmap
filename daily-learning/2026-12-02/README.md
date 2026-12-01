# AI Engineer Daily Report｜2026-12-02

马来西亚时间（UTC+8）；计划起点为 12 月 1 日 16:00 UTC。

## 今日主题与研究项目

[GNU Bash 5.3](https://lists.gnu.org/archive/html/bug-bash/2025-07/msg00005.html) 和 [GNU grep 3.12](https://lists.gnu.org/archive/html/info-gnu/2025-04/msg00008.html) 属于两个独立的程序。grep 遇到空输入且未出错时返回 1；Bash 启用 `pipefail` 后使用最右侧非零状态，`true` 的 0 不会盖过 grep 的 1。关闭后整个管道返回 0。两份手册均为 GFDL 1.3 或更高版本；源码许可、固定位置和包摘要见[运行核对](../../experiments/2026-12-02-shell-runtime/README.md)。

## 代码、实验与实际结果

新增可选结构化引用评分、双证据实验、冻结的协议和输入、无模型下载的原始响应复跑、测试及 README。不给模型参考角色到 ID 的正确映射；两角色使用同一组匿名 ID，证据与候选 ID 枚举各做三个循环序，交叉成 9 次 CPU 推理。使用本机 [Qwen3.5-0.8B Q4_0](https://huggingface.co/ggml-org/Qwen3.5-0.8B-GGUF/tree/004fd086eccea9f7cf867aa07ba328773beef81d)（[Apache-2.0](https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/2fc06364715b967f1860aea9cf38778875588b17/LICENSE)）和 [llama.cpp b12359](https://github.com/ggml-org/llama.cpp/releases/tag/b12359)（[MIT](https://github.com/ggml-org/llama.cpp/blob/b1b770d90d94cad9e9ea5b993bdbc383a522fb28/LICENSE)），不调用付费服务。数字、合法不同 ID、两前提归因和完整验收均 9/9。

离线 7 个场景：齐全放行；分别删掉 Bash 或 grep 的必需来源、把 `pipefail` 关闭（超出本次检索验收范围）、人工构造同范围冲突，四者均在排序前停止；互换两个有效 ID 或拿已打包的取反文段替代 Bash 规则，两者数字仍对、上下文不变，但均在排序后拒绝。所有离线对照无模型调用，互换及取反替代是人工构造的错误，不是模型犯错。

我另编译了固定版本的两个程序。四次探针的阶段状态均为 1、0；开启/关闭时整体返回 1/0，分别加 `!` 后为 0/1。与模型推理实验独立。[探针及构建方式](../../experiments/2026-12-02-shell-runtime/README.md) · [原始输出](../../experiments/2026-12-02-shell-runtime/pinned-runtime.txt)。

## 发布与复现

[离线运行入口](https://github.com/zjDing1024/production-rag-system/blob/6682b025ff272ca44403363fdce6186df424f137/experiments/bash-pipefail-citations-v1/README.md)：`python -B experiments/bash-pipefail-citations-v1/audit.py --check`。[RAG 提交](https://github.com/zjDing1024/production-rag-system/commit/6682b025ff272ca44403363fdce6186df424f137) · [原始模型响应](https://github.com/zjDing1024/production-rag-system/blob/6682b025ff272ca44403363fdce6186df424f137/experiments/bash-pipefail-citations-v1/recorded-live.json)。本地 309 项测试通过（180 项核心、129 项实验）；另在独立检出复核了回放。 未另建仓库，未改动 PyTorch 或 Transformer。

## 技术理解、求职价值和下一步

一个数字正确、两个 ID 也出现在上下文中，引用仍可能分错前提；运行真值、输出合同与引用归因各自验收。对 AI/LLM Engineer 岗位，这个案例展示怎样用运行探针、可复核出处和失败对照定位错因。这里只证明项目行为，不代表用户已经可以独立设计或解释这套评测。

不足：真实模型只测一题、只做循环顺序和固定候选，9 次不是独立题目；未测负例模型自身拒答能力、任意文本语义蕴含或生产准确率。 下一步冻结小型多领域盲测，预先列出可答、缺证据和错角色样例，再报告覆盖率与误放行率，避免用多次重复同题替代跨题验证。
