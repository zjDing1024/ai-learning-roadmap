# AI Engineer Daily Report | 2026-12-24（马来西亚时间）

主题：数值正确不等于引用正确，引用已渲染也不等于可以发布。

研究 [Hugging Face Transformers 的 RAG 实现](https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/rag.md)（[Apache-2.0](https://github.com/huggingface/transformers/blob/main/LICENSE)），区分 Sequence 与 Token 及其各自评测行。独立核对 Lewis 等人的 Table 1（PDF 第 6 页）：标准 TriviaQA 的 RAG-Sequence EM 为 [arXiv v1 的 56.1](https://arxiv.org/pdf/2005.11401v1#page=6) 和 [正式版的 56.8](https://proceedings.neurips.cc/paper/2020/file/6b493230205f780e1bc26945df7481e5-Paper.pdf#page=6)；[arXiv v4](https://arxiv.org/pdf/2005.11401v4#page=6) 也印 56.8，三版 Wiki 列均为 68.0。这是文献数值复核，不是重跑评测，不复制源代码或 PDF。

工程：为现有 SQLite/论文 Agent 加入可替换的已审核记录转换和出处表，原 MuSiQue 回执逐字节保持。新增 typed 整数十分位数表格、10 个真实 WAL 迁移/故障场景、原始回执和 7 项回归测试。4 个发布，6 个停止。正式版不能用同值 v4 代替；漏数据分割要澄清。最新模式在内部引用渲染后遇到实际写入时，旧候选一次渲染但零发布；完整重读后只发布第 2 版。连续两次写入，渲染两次但完全不发布。全量本地工作流 423 个测试通过，零模型调用。首页新增两条离线可复跑命令。

求职价值：用原始回执证明候选与最终输出分开、版本正确但来源仍可能错误。已验证项目工程路径；个人独立讲解与改写未验证，不设为继续工作的门槛。不是通用 PDF 解析，也不保证最后一次观测后的实时性或线上性能。

下一步：从增加用例转向交付整合，做一次干净检出后的单入口复跑，记录真实启动与故障恢复开销和适用边界。
