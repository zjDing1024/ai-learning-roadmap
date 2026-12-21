# AI Engineer Daily Report | 2026-12-21（马来西亚时间）

研究 [MuSiQue](https://aclanthology.org/2022.tacl-1.31/) 与[作者仓库](https://github.com/StonyBrookNLP/musique)（[CC BY 4.0](https://github.com/StonyBrookNLP/musique/blob/main/LICENSE)），原创验证器不复用上游代码或图。arXiv v1 的 Figure 1 连贯链在左（3 跳），arXiv v3 与 TACL 正式版都在右（2 跳）。相同的图号和内容不能代替正式版的出处。

10 个固定对照在正反顺序的结果相同：只按论文、图号和引用值核对，5/10，误放 4 个；加版本和 PDF 页码，10/10。未指定版本的面板问题先澄清，跨版不变的研究目的正常回答。6 项新增回归，398 项本地工作流测试通过，0 次推理，未改线上默认。

工程与求职价值：可演示单独评估内容正确性与引用归属，区分缺少指定版本、引用错版、页码错和应澄清。不证明自由文本解析、线上效果或本人独立掌握。结果保存在 production-rag-system 的 experiments/paper-edition-v1，提交暂未推到远端。下一步优先核实安全发布通路，再将检查接到已有只读 Agent 的发布回执，避免继续堆独立演示。
