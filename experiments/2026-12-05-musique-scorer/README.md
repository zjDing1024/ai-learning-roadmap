# MuSiQue 官方评分器边界核对

本目录调用 [MuSiQue 官方实现](https://github.com/StonyBrookNLP/musique/tree/922ac98f19a201998dbdae6d7f2887a5258dbdeb)的固定版本，不复制其代码，不读取公开题的文本或作答结果。输入均为原创合成记录；这里的分数仅验证评测行为，不是模型成绩。官方仓库说明数据按 CC BY 4.0 发布，本目录未随附数据集。

```sh
git clone https://github.com/StonyBrookNLP/musique.git /tmp/musique-official
git -C /tmp/musique-official checkout --detach 922ac98f19a201998dbdae6d7f2887a5258dbdeb
python -B experiments/2026-12-05-musique-scorer/probe.py /tmp/musique-official
```

| 合成对照 | 官方配对答案 F1 / 支持段落 F1 |
| --- | ---: |
| 正例答对，负例不输出猜测 | 1 / 1 |
| 负例标记不可答，但仍附猜测和引文 | 1 / 1 |
| 正例交换两个支持段落的列表顺序 | 1 / 1 |
| 交换同一 ID 的正负预测行 | 0 / 0，未触发 ID 对齐报错 |

[实测记录](observed.json) 两次运行完全一致。[源码](https://github.com/StonyBrookNLP/musique/blob/922ac98f19a201998dbdae6d7f2887a5258dbdeb/evaluate_v1.0.py) 按行配对；相同 ID 不足以验证正负成员对齐。配对指标用正例内容和两边的可回答性标签，不验负例是否附加猜测；支持指标比集合、不是跳序。如果产品要求干净拒答或逐跳引用，必须另设指标，不能改名冒充官方分数。

## 对照本地真实小样本

可用 RAG 项目的本地私有收据再次调用官方评分器。先按 RAG 实验说明取得校验通过的数据、用 `--assets` 和 `--private-receipt` 获得自有本地收据，再执行：

```sh
python -B experiments/2026-12-05-musique-scorer/score_private_pilot.py \
  /tmp/musique-official /path/to/production-rag-system /path/to/full-dev.jsonl /tmp/private-receipt.json
```

映射前校验原始行序、重建的请求、模型回复字段与引用候选。把仅模型可见的匿名引用号映射回该成员的原始索引；按官方格式把 `null` 映射为空字符串。官方格式允许空引用列表，即便这种正例输出在项目应用合约里不通过。对实际留存的两组四条输出，五项官方指标均为 0（[仅汇总记录](pilot-official-metrics.json)）；这是小样本二次审计，不是完整开发集成绩。原始数据和本地私有收据都不纳入提交。
