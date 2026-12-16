# AI Engineer Daily Report｜2026-12-17（马来西亚时间）

## 主题：引用存在不等于可交付，冲突也可能在检索预算外

研究 [SQLite 3.39.0](https://sqlite.org/releaselog/3_39_0.html)（[源代码公有领域声明](https://sqlite.org/copyright.html)）。版本说明证实何时支持 FULL OUTER JOIN，[SELECT 手册](https://www.sqlite.org/lang_select.html#fromclause)解释未匹配行如何补 NULL，[版本固定的回归测试](https://github.com/sqlite/sqlite/blob/version-3.39.0/test/joinH.test#L16-L29)则验证具体查询形状。手册和回归测试是同一项目的两种替代依据，不当作独立证实。只借鉴验证方式，未复制代码。

## 工程实践与结果

在 [production-rag-system 的独立离线实验](https://github.com/zjDing1024/production-rag-system/blob/da04ee7efc12fab5f42efe8677b8db027f9b798d/experiments/sqlite-full-join-contract-v1/README.md) 增加版本前提、替代行为证据、冲突和类型四层检查，另用 SQLite 内存库给出独立答案：FULL JOIN 投影为 1 行 SQL NULL，LEFT JOIN 对照为 0 行。SQLite 3.39.0 原版和本机 3.55.0 均复现，前者核对了发布哈希与 source ID。没有新增仓库或改变服务默认配置。

|策略|误放 / 10|误挡 / 6|
|---|---:|---:|
|只验引用 ID 在包内|9|1|
|看引文前提、包内冲突并检查类型答案|1|1|
|再查完整的预标注小目录|0|1|

16 个固定对照执行了 16 次 BM25 排序，0 次模型推理，376 项离线测试通过。排名第三的合成冲突在 top-2 时被漏掉，top-3 时即使未被引用也能拦住；另一个正确答案因 top-1 缺失引用而被拦。完整目录能补冲突，但不能让遗漏的引用变得可见。JSON 的 null 与字符串 "NULL" 不同，数字 1 也不是布尔 true。这里的误放／误挡只代表手工设计对照，不代表线上准确率。

## 求职价值、边界与下一步

适合作为 RAG/Agent 工程面试案例：用一个同输入、只改上下文预算的对照定位错放原因，而不是一股脑归咎于模型。已验证的是项目回归行为，个人独立复现及解释尚未核验，不作为继续开发的门槛。下一步优先看预标注目录不完整时如何显式区分未知和已检查，做一次无完整目录标签的盲测，再决定是否进入受限 Agent。
