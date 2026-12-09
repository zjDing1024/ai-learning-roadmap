# AI Engineer Daily Report｜2026-12-10（马来西亚时间）

## 主题：生成时的结构约束能不能提升 RAG 的真实引用质量？

研究 [llama.cpp](https://github.com/ggml-org/llama.cpp/tree/b1b770d90d94cad9e9ea5b993bdbc383a522fb28)（ggml-org，[MIT](https://github.com/ggml-org/llama.cpp/blob/b1b770d90d94cad9e9ea5b993bdbc383a522fb28/LICENSE)）把 JSON Schema 转为解码语法的方式。用 [MuSiQue Full](https://github.com/StonyBrookNLP/musique)（Stony Brook NLP，数据 CC BY 4.0）检验：生成合法结构和用正确证据回答是两件事。

## 工程执行

[项目提交及复跑入口](https://github.com/zjDing1024/production-rag-system/blob/10c3d8f7ca3801956e4241c2f62940e5f3192eb2/experiments/musique-schema-ab-v1/README.md)。新增独立 runner、冻结输入、脱敏收据和 6 项测试；在三个未参与此前端到端试验的配对 ID 上锁定六个原始证据包，按正例入包 0/1/2 个支持分层，协议和请求哈希先冻结。固定提示、上下文、小模型与推理预算，只换 Schema。共 12 次实际 CPU 推理，零重试。全仓本地 363 项单测通过，并从固定数据集重新构造、核对输入和记录。没换默认、没改旧实验。

- 两臂都 6/6 返回完整 JSON；满足新分支形状从 4/6 升到 6/6，应用接受的回答从 3/6 到 5/6。
- 这个“改善”没有产生一条新正确答案：正例答案和精确引用联合通过，两臂均 0/3；原始证据不足的三个成员，两臂都 0/3 干净拒答。
- 最值得关注的是两条原先无引用而被挡掉的回答，在新结构下加上了干扰项引用，反而被当前应用接收。因此保留旧默认，不能把语法当证据检查。

## 求职价值、缺口和后续

适合用于展示 RAG/LLM 应用工程的受控实验和错误归因：严格结构可以增加表面合规，却可能让错误更容易通过应用。已验证项目行为及可复跑能力；个人独立完成能力未测，不作为工程推进门槛。只是单模型、三个配对的选择性诊断；配对 ID 隔离不等于内容独立，顺序也未按标签打散。不外推准确率或性能。

下次不再叠格式规则：把错引案例作为回归，针对引用是否支持问题的关键前提，测试一个会拒绝干扰项、也保留证据完好的对照的验收环节。没有跨案例收益就不升默认。
