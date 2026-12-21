# AI Engineer Daily Report | 2026-12-22（马来西亚时间）

## 学习主题与来源

把论文版本、PDF 页码与引用验收从离线评分器接到真实只读 Agent 的输出链路。
研究 [MuSiQue 作者项目](https://github.com/StonyBrookNLP/musique)（[CC BY 4.0](https://github.com/StonyBrookNLP/musique/blob/main/LICENSE)）与
[Crossref REST 元数据结构](https://github.com/Crossref/rest-api-doc/blob/master/api_format.md)（文档 [CC BY 4.0](https://github.com/CrossRef/rest-api-doc/blob/master/LICENSE)）。
作品关系、版本与精确页码是不同字段。引用事实均为原创摘要，未复制上游图、代码、数据；未调用 Crossref API。

## 实际工程结果

production-rag-system 新增 `rag_foundation.paper_document_agent` 可独立运行入口，沿用原 DocumentAgent 的范围预检、BM25、打包与摘要校验。将原回执作为内部候选；独立固定表绑定指定版本及精确 PDF URL，渲染前核对拥有者/候选出处，渲染后核对实际返回的 URL。禁止将本地摘要行号拼接到 PDF 页码。

冻结八个场景实际通过：三项指定版本正确回答（v1 左、v3 / TACL 右），五项停止：只有其他版本在排序前停止；错页、假借版本标签在最终引用渲染前停止；未指定版本在检索前澄清；渲染篡改在发布前停止。
新增 8 个回归测试，本地逐项执行原 CI 工作流命令及新增回放，共 406 项测试通过，原只读 Agent 与 PostgreSQL 回放保持原样。初版直接修改旧 Agent 被历史源码哈希锁拒绝，改为独立适配器，不修改冻结源文件或放宽历史检查。零模型调用，零收费资源，默认行为不变。

工程意义：通过实际请求、检索与输出链路演示“数值相同但来源错误”、引用格式漂移和不确定性停止。适用于 RAG / Agent 工程职位。证据仅限受信的固定意图与已审核目录；未验证自由文本解析、PDF 字节完整性、多文档、真实性或个人独立掌握。没有线上部署或性能提升证据。

## 下一步

合并当前版本和跨页快照的发布门，在同一可运行 Agent 中用真实 SQLite 读取路径检验缺页、混读、旧版本与最新版本请求；优先展示端到端证据和故障回执，不再堆叠孤立验证器。
