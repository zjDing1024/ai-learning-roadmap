# AI Engineer Daily Report | 2026-12-20（马来西亚时间）

## 主题：同名古籍的年份不能按标题直接合并

研究 Wikimedia [Wikibase DataModel](https://www.mediawiki.org/wiki/Wikibase/DataModel/Primer) 的限定条件与来源分离设计（[PHP 实现 GPL-2.0-or-later](https://github.com/wmde/WikibaseDataModel/blob/master/composer.json)）。仅参考设计，Python 回放为原创。

本地实验待发布，目标仓库 [production-rag-system](https://github.com/zjDing1024/production-rag-system) 用《本草纲目》七条出处记录检验日期角色：NDL 金陵本 1590 是序年；157-42 的 1672 是版木年代，实物的刷印年明确不详。作品层面，中国中医科学院图书馆提名书称首次出版于 1593，NDL 展览称 1596；并列归因，不裁决历史。

## 结果

固定十个对照，按判定、年份集合和引用 ID 联合评分。正序和倒序分别为：只按书名取首条数字日期 1/10、0/10；用馆藏、日期角色与预冻结证据目录限制发布 10/10、10/10。移除一条分歧证据时必须标记核验不完整，不能把剩下的年份升级为确定答案。5 项新增回归、392 项本地工作流测试通过，0 次模型调用。生产默认不变。

## 求职价值和下一步

可演示如何区分需澄清、来源明确未知、证据缺失与真实分歧，并针对错误发布构造可回归的反例。只验证结构化问法和预先整理的证据，不代表线上检索、自由文本理解或本人独立实现已验证。下一步用论文预印本与正式版检验数字正确但引用错版，并比较与版本无关的结论是否被不必要地拦截。
