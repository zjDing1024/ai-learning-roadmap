# 三领域问答：独立真值核对

下列探针与 RAG 排名、模型和评分器无关。场景为原创，只发布调用代码和实际输出，不附带第三方源码或模型资产。

## JSON Pointer / Patch

- [RFC 6901 §4](https://www.rfc-editor.org/rfc/rfc6901.html#section-4)规定先还原 `~1`，再还原 `~0`。所以 `/a~01b/0` 指向键 `a~1b`，而 `/a~1b/0` 指向另一个键 `a/b`。
- [RFC 6902 §4.1](https://www.rfc-editor.org/rfc/rfc6902.html#section-4.1)的数组 `add` 是插入，不是覆盖：目标数组由 `[4, 8]` 变为 `[17, 4, 8]`，索引 1 为 4；另一数组维持 `[3, 9]`。
- 对照源码：Stefan Kögl 等维护的 [python-json-pointer 3.0.0](https://github.com/stefankoegl/python-json-pointer/blob/f3643addecf9dc66cb7bd120532a8373f19b1e23/jsonpointer.py#L347)负责解码，[python-json-patch 1.33](https://github.com/stefankoegl/python-json-patch/blob/0b0520328504050ee09d835d4df294838e055c38/jsonpatch.py#L275)通过解析后的数组位置插入，不把解码规则重复实现于操作层。两包均随 wheel 提供三条款 BSD 许可。

## HTTP 条件 GET

[比较规则 RFC 9110 §8.8.3.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-8.8.3.2)与 [If-None-Match 规则 §13.1.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.2)结合后，`"v7"` 与 `W/"v7"` 弱比较相等，本来会成功的 GET 返回 304。

固定选中版本 `W/"v7"`，使用 Pallets 的 Werkzeug 3.1.3，通过进程内 WSGI 客户端实际获得以下响应：

| If-None-Match | 状态 | 正文字节 |
| --- | ---: | ---: |
| 无头 | 200 | 21 |
| `"v7"` | 304 | 0 |
| `W/"v7"` | 304 | 0 |
| `"v8"` | 200 | 21 |

[条件判断](https://github.com/pallets/werkzeug/blob/6389612fd1ee1bd93579eed5026e8fd471d04abd/src/werkzeug/sansio/http.py#L70)选择弱比较，[响应包装](https://github.com/pallets/werkzeug/blob/6389612fd1ee1bd93579eed5026e8fd471d04abd/src/werkzeug/wrappers/response.py#L750)在该 GET 上改写状态。Werkzeug 和 [MarkupSafe 3.0.2](https://github.com/pallets/markupsafe/blob/28ace20b140d15c083e1cbc163ee6b7778ba098c/LICENSE.txt)为三条款 BSD。这里没有真实网络、中间缓存、其他请求方法、Range 或其他前置条件。

## Python 探针复跑

[原创探针](probe.py) · [实际输出](runtime.json) · [依赖与摘要](requirements-linux-cp312.txt)

从本目录在 Linux x86-64、CPython 3.12 上运行：

```sh
python -m venv /tmp/rag-truth-probe
/tmp/rag-truth-probe/bin/python -m pip install --only-binary=:all: --require-hashes -r requirements-linux-cp312.txt
/tmp/rag-truth-probe/bin/python -B probe.py
```

本次用 Python 3.12.16；以锁定 wheel 离线重装再执行，记录字节一致。其他 3.12 补丁版本会在输出的 `python` 字段如实变化。锁定仅复现实验，不是部署依赖升级建议。RFC 文本受 BCP 78 与适用的 IETF Trust 条款约束；RFC 6901/6902 对抽取代码指明 Simplified BSD，RFC 9110 指明 Revised BSD；此处没有抽取代码。

## CSS 盒模型

[CSS Values 3 §5.1.1 的 rem](https://www.w3.org/TR/2024/CRD-css-values-3-20240322/#rem)使用根元素 18 px，而不是普通块自身的 12 px；[CSS Sizing 3 §3.3 的 border-box](https://www.w3.org/TR/2026/WD-css-sizing-3-20260904/#valdef-box-sizing-border-box)使内容宽度等于 180 − 18 − 18 = 144 CSS px。两个固定版本都是草案，文档声明适用 W3C permissive document license。

用一份本地 HTML 字符串在 [WeasyPrint 66.0](https://github.com/Kozea/WeasyPrint/tree/aefe4af4f825b55846bb35164d5b5196f5a62701) 实际排版。其 [长度求值](https://github.com/Kozea/WeasyPrint/blob/aefe4af4f825b55846bb35164d5b5196f5a62701/weasyprint/css/computed_values.py#L272)与[盒尺寸调整](https://github.com/Kozea/WeasyPrint/blob/aefe4af4f825b55846bb35164d5b5196f5a62701/weasyprint/layout/percent.py#L124)分别实现两步；引擎为 BSD-3-Clause。通过固定版本的内部盒树读取父元素内容宽度，再以宽度为 100% 的子元素核对：

| 布局 | 父边框盒 | 父内容盒 | 子内容盒 |
| --- | ---: | ---: | ---: |
| border-box + rem | 180 | 144 | 144 |
| content-box + rem | 216 | 180 | 180 |
| border-box + em | 120 | 96 | 96 |

在已具备 WeasyPrint 系统依赖的隔离 Python 环境运行 `python -m pip install weasyprint==66.0`，然后在本目录执行 `python -B css_probe.py`。见[探针](css_probe.py)与[实际输出](css-runtime.json)。这是一个印刷布局引擎上的测量，不是 Chromium 或其他浏览器的兼容性测试。
