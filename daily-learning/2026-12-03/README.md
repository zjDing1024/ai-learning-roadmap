# AI Engineer Daily Report｜2026-12-03

马来西亚时间（UTC+8），任务计划起点为 12 月 2 日 16:00 UTC。

## 今日主题：答案正确，两个引用也要各证其事

三道新题覆盖 [JSON Pointer](https://www.rfc-editor.org/rfc/rfc6901.html#section-4) 与 [JSON Patch](https://www.rfc-editor.org/rfc/rfc6902.html#section-4.1)、[RFC 9110 条件 GET](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.2)、[CSS rem](https://www.w3.org/TR/2024/CRD-css-values-3-20240322/#rem) 与 [border-box](https://www.w3.org/TR/2026/WD-css-sizing-3-20260904/#valdef-box-sizing-border-box)。IETF 文本遵循 BCP 78 与对应 Trust 条款，W3C 引用固定草案与文档许可证；只发布原创摘要。另阅读 python-json-patch、python-json-pointer、Werkzeug 与 WeasyPrint 的相关实现和三条款 BSD 许可，见[独立运行核对](../../experiments/2026-12-03-cross-domain-runtime/README.md)。

| 真值 | 两条待引用的规则 | 独立运行观察 |
| --- | --- | --- |
| 4 | Pointer 转义顺序；数组插入右移 | jsonpatch 与 jsonpointer 实际得到 `[17,4,8]`，另一键不变 |
| 304 | 弱标签比较；匹配后成功 GET 变为 304 | Werkzeug 进程内 WSGI 客户端实际得 304、空响应体；不同标签得到 200 |
| 144 CSS px | rem 取根字体大小；边框盒减两侧内边距 | WeasyPrint 66.0 实际父外框 180，父子内容区均 144；两个单因素对照为 180/96 |

## 代码、实验与结果

新增可选整数／单位及双引用归因评分器、冻结题库与输入、离线复跑入口、原始响应和回归测试；在推理前锁定题、评分及配置。一场实验使用固定的本机 Qwen3.5-0.8B Q4_0（Apache-2.0）和 llama.cpp b12359（MIT），每道有证据题只调用一次，不重试。模型看到匿名文段、题目和两角色的同一组候选编号；不提供参考映射。单位由题干和结构约束给定，单位通过只量合同遵守，不证明模型能从证据提取单位。

- 真实 CPU 三次：数字 1/3；引用角色 2/3；完整验收 0/3。单位字段 3/3；已打包、不同的合法引用 3/3；模型拒答 0 次，传输错误 0 次，格式无效 0 次。
- 离线 12 个场景：3 个证据完整、6 个分别删除必要前提、3 个数字和打包不变但调换引用角色。完整夹具放行 3/3；缺证据误放行 0/6，均在排序前停止；错角色误放行 0/3，均在排序后拒绝。这 9 个对照未向模型发请求，不能称为模型拒答。
- 本地 316 项测试通过（180 项核心、136 项实验，其中新增 7 项）；离线回放不下载模型。所有独立真值探针均已运行，不使用付费算力。CSS 仅测印刷布局引擎，HTTP 没走真实网络。

JSON 题回答 17、CSS 题回答 10 px，两题都引用对了规则，却没有算出所问值。HTTP 返回 304，但把条件结果当成匹配规则，又把强比较的干扰段当成结果证据。三题都未完整通过。

## 发布与复现

[RAG 仓库](https://github.com/zjDing1024/production-rag-system) · [RAG 提交](https://github.com/zjDing1024/production-rag-system/commit/cb71d2731a889f8056bff5c6584ea98fd04f11d5) · [实验入口](https://github.com/zjDing1024/production-rag-system/blob/cb71d2731a889f8056bff5c6584ea98fd04f11d5/experiments/cross-domain-citations-v1/README.md) · [原始响应](https://github.com/zjDing1024/production-rag-system/blob/cb71d2731a889f8056bff5c6584ea98fd04f11d5/experiments/cross-domain-citations-v1/recorded-live.json) · [提交检查](https://github.com/zjDing1024/production-rag-system/commit/cb71d2731a889f8056bff5c6584ea98fd04f11d5/checks)。

```sh
python -B experiments/cross-domain-citations-v1/audit.py --check
```

学习路线、实验索引与本日记录在本仓库更新。PyTorch、Transformer 未重复跑旧实验；没有另建仓库或更改默认路径。

## 工程价值、不足和下一步

这个项目可用于 AI/LLM Engineer 面试：展示怎样把数值准确、引用编号存在、引用是否支撑各自前提和最终放行分开验收。工程验证由助理执行，不等于使用者已能独立开发或复现，也不影响项目继续。

三题是小样本、证据经预审，不是全库检索、通用语义验证、真实模型负例拒答或生产准确率。两种失败都保留原分。下一步用同一批文档建检索索引，不按题预选文段。先在新的留出题上分开量化证据召回、整数计算和引用归因，再与确定性参考计算对照；不以本次三题反复调分。
