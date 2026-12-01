# 固定版本运行核对：Bash 5.3 × GNU grep 3.12

[原始输出](pinned-runtime.txt)来自 Linux x86_64、GCC 14.2.0、同一主机上构建的 GNU Bash 5.3.0(1)-release 和 GNU grep 3.12。四次实验在各自管道完成后立即同时读取聚合值和各阶段值；阶段都是 `1 0`。不加 `!` 时，启用 / 禁用 `pipefail` 的聚合状态分别为 1 / 0；加 `!` 后分别为 0 / 1。输入来自空设备；没有代入真实用户数据或模型输出。

| 项目 | 可核对来源 | 文档许可 |
| --- | --- | --- |
| Bash（GNU，Chet Ramey 发布） | [官方发布](https://lists.gnu.org/archive/html/bug-bash/2025-07/msg00005.html)；[手册 Pipelines](https://www.gnu.org/software/bash/manual/html_node/Pipelines.html)；版本包 `doc/bashref.texi` 第 835–841 行为聚合规则、第 842–844 行为取反 | GFDL 1.3 或以后版本，无不变章节及封面文本（第 17–25 行） |
| GNU grep（GNU，Jim Meyering 代表维护组发布） | [官方发布及摘要](https://lists.gnu.org/archive/html/info-gnu/2025-04/msg00008.html)；[手册 Exit Status](https://www.gnu.org/software/grep/manual/html_node/Exit-Status.html)；版本包 `doc/grep.texi` 第 1110–1115 行为退出状态 | GFDL 1.3 或以后版本，无不变章节及封面文本（第 33–42 行） |

在固定版本的程序实现中，Bash `jobs.c:2989–3013` 的 `raw_job_exit_status` 在启用该选项时沿管道保留最后一个非成功状态，否则用最后一段；grep `src/grep.c:1935` 将零条匹配变成失败状态，`3030–3035` 汇总并将实际错误另行返回。本实验不把“没有选中行”写成执行故障。

两项目程序源码采用 GPL-3.0-or-later；这里仅发布原创探针和运行记录，不打包上游程序或手册。包和文档 SHA-256 固定；grep 包摘要与发布公告一致，Bash 包摘要为对官方 HTTPS 发布包的观测值，未核验 GPG 签名。这是限定输入下的运行证据，不是性能测试或一般 RAG 准确率。

## 复跑（Linux）

先从 [GNU Bash 5.3 发布包](https://ftp.gnu.org/gnu/bash/bash-5.3.tar.gz)和 [GNU grep 3.12 发布包](https://ftp.gnu.org/gnu/grep/grep-3.12.tar.xz)下载源码，放入独立构建目录：

```sh
sha256sum -c <<'HASH'
0d5cd86965f869a26cf64f4b71be7b96f90a3ba8b3d74e27e8e9d9d5550f31ba  bash-5.3.tar.gz
2649b27c0e90e632eadcd757be06c6e9a4f48d941de51e7c0f83ff76408a07b9  grep-3.12.tar.xz
HASH
tar -xf bash-5.3.tar.gz
tar -xf grep-3.12.tar.xz
(cd bash-5.3 && ./configure --without-bash-malloc && make -j4 bash)
(cd grep-3.12 && ./configure --disable-nls --without-included-regex && make -j4)
```

从仓库根目录执行：`sh experiments/2026-12-02-shell-runtime/probe.sh /构建目录/bash-5.3/bash /构建目录/grep-3.12/src/grep`。换编译器或平台时，版本和平台行可能变化，最后四行是本案例的对照目标。单靠这份输出不能说明模型是否为每一条前提分配了正确出处。

固定文档文件 SHA-256：

- Bash `doc/bashref.texi`：`f3d37d57a1061e24d266051de9bd47ffa43dc86584afea11576c535ad2be32d5`
- grep `doc/grep.texi`：`ea3c821a2f32284faac83088e3ba1b9aa541e7f8dd70543d3b9d0d79ffa4b725`
