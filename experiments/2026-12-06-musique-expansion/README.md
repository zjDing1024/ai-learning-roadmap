# MuSiQue 两轮检索：读论文与审计留出题

[实验设计](design.md) · [当天日报](../../daily-learning/2026-12-06/README.md) · [独立查重复核](overlap.json)

用项目同一固定提交中的前后两个 selection 文件和相同开发集：

```text
python -B experiments/2026-12-06-musique-expansion/check_overlap.py MUSIQUE_JSONL OLD_SELECTION_JSON NEW_SELECTION_JSON --check experiments/2026-12-06-musique-expansion/overlap.json
```

两个 selection 分别来自项目提交 `f6d283b518928f47b8f46069de067a8c408ef441` 的 `experiments/musique-full-paired-v1/selection.json` 与 `experiments/musique-expansion-v1/selection.json`。脚本核验输入哈希和组成员配对，仅打印计数。组件问句按 NFKC、casefold 和空白归一；文段正文只折叠空白，区分大小写。对新正例的 96 个标注段落逐一查是否出现在旧的任一成员候选；候选重合数是跨两批的不同正文集合交集。两批不共享组件 ID，但 6 个新槽位复用了 3 个旧单跳问句，不能描述为完全独立或证明不存在同义文本。
