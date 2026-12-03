# 共享索引 RAG：独立真值核对

运行 `python -B experiments/2026-12-04-shared-index-runtime/probe.py`。脚本只用 Python 标准库和内存 SQLite；断言同时检查中间结果和对照，不查询外部数据库。实测 CPython 3.12.16、SQLite 3.53.1，连续两次输出与 [记录](observed.json) 完全一致。所引用文档定义语义，未从文档源码重新构建这两个本机运行时。

| 新题 | 主测 | 对照 |
|---|---|---|
| 先做带初值的累加，再对各项求整数平方根并求和 | 初值 1 加入输出，累加项 1、3、6、10；各项根为 1、1、2、3，总和 **7** | 去掉初值后为 **6** |
| 左连接后用所有行数减去右列非 NULL 行数 | 四行中存在一个匹配的 NULL 和一个未匹配补出的 NULL；整数 0 计入非 NULL。计数为 4、2，差 **2** | 改成内连接，失去未匹配行，差 **1** |

**一手资料：** [CPython accumulate](https://github.com/python/cpython/blob/60403a5409ff2c3f3b07dd2ca91a7a3e096839c7/Doc/library/itertools.rst#L101-L111)、[math.isqrt](https://github.com/python/cpython/blob/60403a5409ff2c3f3b07dd2ca91a7a3e096839c7/Doc/library/math.rst#L206-L210)（[PSF 许可证](https://github.com/python/cpython/blob/60403a5409ff2c3f3b07dd2ca91a7a3e096839c7/LICENSE)）；[SQLite SELECT](https://www.sqlite.org/lang_select.html#fromclause)、[聚合函数](https://www.sqlite.org/lang_aggfunc.html)（[SQLite 公共领域说明](https://www.sqlite.org/copyright.html)）。这里只记录原创题目、真值和实测，不复制上游实现。标准库真值不是检索分数或模型准确率。
