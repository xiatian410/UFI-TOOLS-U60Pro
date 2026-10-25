# 第三方内容与既有许可声明

本文件界定根目录 [LICENSE](LICENSE) 的例外。新协议中的商业用途及滥用限制，
不改变以下内容按原许可证可以独立行使的权利。保留文件中的原有版权及许可注释。

## 既有项目版本与上游

- 本项目切换前基线：[`ce07465aba0aa00df79484a6c4c21d983c48c32d`](https://github.com/xiatian410/UFI-TOOLS-U60Pro/tree/ce07465aba0aa00df79484a6c4c21d983c48c32d)。
  该基线及此前依 MIT 发布的项目内容保留其原有授权；完整原文见
  [UFI-TOOLS-U60Pro-previous-MIT.txt](LICENSES/UFI-TOOLS-U60Pro-previous-MIT.txt)。
  此文件是历史授权记录，不是对切换后新增原创内容的 MIT 授权。
- 本项目衍生自 [kanoqwq/UFI-TOOLS](https://github.com/kanoqwq/UFI-TOOLS)。
  从该项目继承的代码及资源保留原有许可，版权声明为 `Copyright (c) [2025] [Minikano]`。
  完整原文见 [UFI-TOOLS-MIT.txt](LICENSES/UFI-TOOLS-MIT.txt)，来源文件 `LICENCE`，
  内容对象 SHA 为 `664afdd0280feab2cb0d2eb2546a06a59fa0c6c9`。新增协议不将这些上游内容改为非商业授权。
- 基线中没有明确来源的资源不因本次变更而被宣称为项目作者原创；继续保留既有声明，
  增补或替换资源时应核实权属及许可。

## Go 依赖

以下版本取自当前 `go.mod`；许可和作者声明从对应版本模块包原样保存，
适用于各自依赖，不适用于本项目的新增原创内容。

| 模块 | 版本 | 随附声明 |
| --- | --- | --- |
| `github.com/skip2/go-qrcode` | `v0.0.0-20200617195104-da1b6568686e` | [LICENSE](LICENSES/go/github.com/skip2/go-qrcode/LICENSE) |
| `modernc.org/sqlite` | `v1.51.0` | [AUTHORS](LICENSES/go/modernc.org/sqlite/AUTHORS)、[LICENSE](LICENSES/go/modernc.org/sqlite/LICENSE) |
| `github.com/dustin/go-humanize` | `v1.0.1` | [LICENSE](LICENSES/go/github.com/dustin/go-humanize/LICENSE) |
| `github.com/google/uuid` | `v1.6.0` | [LICENSE](LICENSES/go/github.com/google/uuid/LICENSE) |
| `github.com/mattn/go-isatty` | `v0.0.20` | [LICENSE](LICENSES/go/github.com/mattn/go-isatty/LICENSE) |
| `github.com/ncruces/go-strftime` | `v1.0.0` | [LICENSE](LICENSES/go/github.com/ncruces/go-strftime/LICENSE) |
| `github.com/remyoudompheng/bigfft` | `v0.0.0-20230129092748-24d4a6f8daec` | [LICENSE](LICENSES/go/github.com/remyoudompheng/bigfft/LICENSE) |
| `golang.org/x/sys` | `v0.42.0` | [LICENSE](LICENSES/go/golang.org/x/sys/LICENSE) |
| `modernc.org/libc` | `v1.72.3` | [AUTHORS](LICENSES/go/modernc.org/libc/AUTHORS)、[LICENSE](LICENSES/go/modernc.org/libc/LICENSE)、[LICENSE-3RD-PARTY.md](LICENSES/go/modernc.org/libc/LICENSE-3RD-PARTY.md) |
| `modernc.org/mathutil` | `v1.7.1` | [AUTHORS](LICENSES/go/modernc.org/mathutil/AUTHORS)、[LICENSE](LICENSES/go/modernc.org/mathutil/LICENSE) |
| `modernc.org/memory` | `v1.11.0` | [AUTHORS](LICENSES/go/modernc.org/memory/AUTHORS)、[LICENSE](LICENSES/go/modernc.org/memory/LICENSE)、[LICENSE-GO](LICENSES/go/modernc.org/memory/LICENSE-GO)、[LICENSE-LOGO](LICENSES/go/modernc.org/memory/LICENSE-LOGO)、[LICENSE-MMAP-GO](LICENSES/go/modernc.org/memory/LICENSE-MMAP-GO) |

## 前端依赖与内嵌终端

`internal/webembed/web-page-main/` 为 `web-page-main/` 的构建副本，适用相同声明。

| 内容 | 仓库内位置 | 许可记录 |
| --- | --- | --- |
| Chart.js 4.4.9 | `web-page-main/script/lib/chart.js` | [MIT](LICENSES/vendor/Chart.js.txt)，版本由文件头确认 |
| Sortable 1.15.0 | `web-page-main/script/lib/sortable.js` | [MIT](LICENSES/vendor/Sortable.txt)，版本由文件头确认 |
| CryptoJS | `web-page-main/script/lib/crypto.js` | [上游 MIT 参考文本](LICENSES/vendor/CryptoJS.txt)，本地文件未标注版本 |
| FileSaver.js | `web-page-main/script/lib/filesaver.js` | [上游 MIT 参考文本](LICENSES/vendor/FileSaver.txt)，本地文件未标注版本 |
| Babel polyfill / core-js / regenerator runtime | `web-page-main/script/polyfill.min.js` | [Babel](LICENSES/vendor/Babel.txt)、[core-js 2.6.11](LICENSES/vendor/core-js.txt)、[regenerator](LICENSES/vendor/regenerator.txt)；core-js 版本来自包内字符串，其他组件精确版本未标注 |
| ttyd | `internal/ttyd/ttyd.aarch64` | [上游 MIT 参考文本](LICENSES/vendor/ttyd.txt)，仓库未附此二进制的版本和构建清单 |

上述参考文本取得于 2026-10-26，仅用于保留已识别上游的许可信息，不能证明
未标版本文件或预编译二进制的完整依赖构成。尤其 ttyd 的链接库、终端前端依赖，
以及压缩 JavaScript 内可能打包的其他组件，应以实际构建来源及其许可为准。
替换、重编译或发布这些资源时，应补齐精确版本、构建来源和适用的附加许可。
本清单不是完整的软件成分审计，也不将任何未识别第三方内容纳入新协议。

## 分发

源码和二进制分发须保留适用的版权及许可文本。根目录 `LICENSE`、本文件和
`LICENSES/` 应随发布包提供；网页中的“许可证 / Licenses”页面内嵌上述全文，
由现有 `go:embed` 随程序打包。更新根目录许可文本后，应同步生成网页副本。
