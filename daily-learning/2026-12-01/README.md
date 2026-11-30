# AI Engineer Daily Report｜2026-12-01

马来西亚时间（UTC+8）；计划起点为 11 月 30 日 16:00 UTC。

## 学习主题：两条出处是否分别支撑结论

本轮改用 CPython 3.13.0 与 SQLite 3.46.1 的真实交互。问题固定：如果外键检查起初关闭，在新建的 `autocommit=False` 连接上立即设置 `PRAGMA foreign_keys=ON`，能否开启？不能。两条不同来源的前提缺一不可。

- [CPython 连接构造](https://github.com/python/cpython/blob/60403a5409ff2c3f3b07dd2ca91a7a3e096839c7/Modules/_sqlite/connection.c#L334-L340)：禁用 Python 端自动提交时，构造连接会执行 BEGIN；回放引用同版本的[官方文档段落](https://github.com/python/cpython/blob/60403a5409ff2c3f3b07dd2ca91a7a3e096839c7/Doc/library/sqlite3.rst#L2664-L2672)。[CPython 许可证](https://github.com/python/cpython/blob/60403a5409ff2c3f3b07dd2ca91a7a3e096839c7/LICENSE)。
- [SQLite 的 PRAGMA 实现](https://github.com/sqlite/sqlite/blob/f3d536d37825302e31ed0eddd811c689f38f85a3/src/pragma.c#L1136-L1162)：事务内设置该标志时，外键开关从可修改位中去除。[SQLite 公共领域声明](https://www.sqlite.org/copyright.html)。
- [SQLite 的另一个标志](https://github.com/sqlite/sqlite/blob/f3d536d37825302e31ed0eddd811c689f38f85a3/src/pragma.h#L266-L271)只处理外键约束推迟检查，不能替代外键开关证据。

## 工程实践和结果

新增双前提验收模块和离线回放 CLI。两个必需前提各先核对范围和审核值，才进入实际 BM25 排序；邻近但不相关的材料可以出现在上下文里，不能当作必需前提的来源。

| 场景 | 实际结果 |
| --- | --- |
| 两条前提齐全 | 通过，结论为不能开启，两个固定原文位置分别支撑各自前提 |
| 单独删除任意一条 | 2/2 排名前停止，指出相应证据缺失 |
| 使用确实已检索、已打包的 `defer_foreign_keys` 填错前提 | 排名后拒绝；无结论，不修补引用 |
| 改用 `autocommit=True` | 明确超出本题范围，排名前停止 |
| 加入人工构造的同范围反例 | 报告冲突，排名前停止；不是发布文档发生矛盾 |

总计 1 个放行、5 个停止，实际排名 6 次，模型调用 0 次。错误证据指派是故意构造的测试输入，不是模型输出。

两份固定的内存库运行记录分别来自 CPython 3.12.14 / SQLite 3.53.1 和 CPython 3.13.5 / SQLite 3.46.1（发行包构建）。两套都观测到初始开关为 0：事务外尝试开启后为 1，事务中仍为 0。另在前一套环境明确初始化为 OFF 后验证了实际约束：事务外拒绝无父记录的子记录，事务中允许写入。运行结果是交叉印证，不是固定源码版本的精确联合构建。

本地合计 302 项测试通过。独立从干净检出运行了新复跑入口及历史回放。未新建仓库；PyTorch 和 Transformer 保留原交付。

[实验与复跑](https://github.com/zjDing1024/production-rag-system/blob/a5b6f1eb613e03494e26c3603626028679a98b62/experiments/sqlite-joint-premises-v1/README.md) · [RAG 提交](https://github.com/zjDing1024/production-rag-system/commit/a5b6f1eb613e03494e26c3603626028679a98b62) · [CI](https://github.com/zjDing1024/production-rag-system/actions/runs/46458070608)。

## 技术理解、求职价值与局限

一条材料能打开、ID 也在上下文里，并不代表它支撑对应前提。把必需前提、适用范围和原文位置分开，能在面试中展示 RAG 的可审计工程：怎么定位缺证据、错误归因和真实冲突。结论来自固定问题、人工审核的事实和规则，不是对任意文字的语义保证。这里验证的是项目；没有把助理完成的工程当作用户已独立掌握。

## 下一步

换到不同领域的多前提案例，检查这种归因规则能否迁移，同时让同一条命令展示完整依据、缺口和错误引文。保留已有测试与原始响应，不改变默认模型入口。
