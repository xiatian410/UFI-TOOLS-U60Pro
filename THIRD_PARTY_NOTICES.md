# Third-party notices and existing license grants

This document identifies exceptions to the root [LICENSE](LICENSE). Its noncommercial
and prohibited-use restrictions do not alter rights independently available under
the licenses below. Preserve existing notices within source files and bundled assets.

## Upstream UFI-TOOLS

This project is derived from **[kanoqwq/UFI-TOOLS](https://github.com/kanoqwq/UFI-TOOLS)**.
The upstream MIT copyright notice is `Copyright (c) [2025] [Minikano]`.
The complete upstream `LICENCE` is preserved in
[LICENSES/UFI-TOOLS-MIT.txt](LICENSES/UFI-TOOLS-MIT.txt), with Git blob SHA
`664afdd0280feab2cb0d2eb2546a06a59fa0c6c9`.

See [UPSTREAM.md](UPSTREAM.md) for the full-edition and Pocket Edition distinction,
the inherited frontend, downstream adaptations, a pinned comparison snapshot, and
verified identical files. The original import revision is not established by the
available records. This notice does not claim that all files are original downstream work.
Upstream MIT material retains its MIT permissions, including commercial use.

## Historical downstream grants

- **MIT baseline:** [`ce07465aba0aa00df79484a6c4c21d983c48c32d`](https://github.com/xiatian410/UFI-TOOLS-U60Pro/tree/ce07465aba0aa00df79484a6c4c21d983c48c32d).
  Material already released under MIT retains that grant; its original text is in
  [UFI-TOOLS-U60Pro-previous-MIT.txt](LICENSES/UFI-TOOLS-U60Pro-previous-MIT.txt).
  This is a historical record, not an MIT grant for subsequent original contributions.
- **Noncommercial license 1.0:** introduced by commit `1c9c53df2649a805facbb0e1276f681e7189db3e`.
  Its original Chinese text is retained in
  [UFI-TOOLS-U60Pro-1.0-zh.txt](LICENSES/history/UFI-TOOLS-U60Pro-1.0-zh.txt).
  Version 1.1 does not withdraw permissions already obtained under version 1.0.
- **Version 1.1:** the root [LICENSE](LICENSE) is the authoritative English license for
  material released under it. The archived Chinese 1.0 text is historical, not a
  translation of version 1.1. Translated UI summaries are informational only.

Assets with undocumented origins do not become the downstream author's original work
through this change. Verify ownership and permissions before adding or replacing assets.

## Go dependencies

Versions below are taken from `go.mod`. License and author notices were copied from
the corresponding module packages. They apply to those dependencies, not to this
project's separately licensed original contributions.

| Module | Version | Included notices |
| --- | --- | --- |
| `github.com/skip2/go-qrcode` | `v0.0.0-20200617195104-da1b6568686e` | [LICENSE](LICENSES/go/github.com/skip2/go-qrcode/LICENSE) |
| `modernc.org/sqlite` | `v1.51.0` | [AUTHORS](LICENSES/go/modernc.org/sqlite/AUTHORS), [LICENSE](LICENSES/go/modernc.org/sqlite/LICENSE) |
| `github.com/dustin/go-humanize` | `v1.0.1` | [LICENSE](LICENSES/go/github.com/dustin/go-humanize/LICENSE) |
| `github.com/google/uuid` | `v1.6.0` | [LICENSE](LICENSES/go/github.com/google/uuid/LICENSE) |
| `github.com/mattn/go-isatty` | `v0.0.20` | [LICENSE](LICENSES/go/github.com/mattn/go-isatty/LICENSE) |
| `github.com/ncruces/go-strftime` | `v1.0.0` | [LICENSE](LICENSES/go/github.com/ncruces/go-strftime/LICENSE) |
| `github.com/remyoudompheng/bigfft` | `v0.0.0-20230129092748-24d4a6f8daec` | [LICENSE](LICENSES/go/github.com/remyoudompheng/bigfft/LICENSE) |
| `golang.org/x/sys` | `v0.42.0` | [LICENSE](LICENSES/go/golang.org/x/sys/LICENSE) |
| `modernc.org/libc` | `v1.72.3` | [AUTHORS](LICENSES/go/modernc.org/libc/AUTHORS), [LICENSE](LICENSES/go/modernc.org/libc/LICENSE), [LICENSE-3RD-PARTY.md](LICENSES/go/modernc.org/libc/LICENSE-3RD-PARTY.md) |
| `modernc.org/mathutil` | `v1.7.1` | [AUTHORS](LICENSES/go/modernc.org/mathutil/AUTHORS), [LICENSE](LICENSES/go/modernc.org/mathutil/LICENSE) |
| `modernc.org/memory` | `v1.11.0` | [AUTHORS](LICENSES/go/modernc.org/memory/AUTHORS), [LICENSE](LICENSES/go/modernc.org/memory/LICENSE), [LICENSE-GO](LICENSES/go/modernc.org/memory/LICENSE-GO), [LICENSE-LOGO](LICENSES/go/modernc.org/memory/LICENSE-LOGO), [LICENSE-MMAP-GO](LICENSES/go/modernc.org/memory/LICENSE-MMAP-GO) |

## Frontend components and embedded terminal

`internal/webembed/web-page-main/` is a build copy of `web-page-main/` and carries the
same notices. Several frontend bundles also match the upstream files recorded in
[UPSTREAM.md](UPSTREAM.md); their underlying third-party licenses remain applicable.

| Component | Local location | License record |
| --- | --- | --- |
| Chart.js 4.4.9 | `web-page-main/script/lib/chart.js` | [MIT](LICENSES/vendor/Chart.js.txt); version confirmed by the file header |
| Sortable 1.15.0 | `web-page-main/script/lib/sortable.js` | [MIT](LICENSES/vendor/Sortable.txt); version confirmed by the file header |
| CryptoJS | `web-page-main/script/lib/crypto.js` | [Upstream MIT reference](LICENSES/vendor/CryptoJS.txt); local bundle has no version label |
| FileSaver.js | `web-page-main/script/lib/filesaver.js` | [Upstream MIT reference](LICENSES/vendor/FileSaver.txt); local bundle has no version label |
| Babel polyfill / core-js / regenerator runtime | `web-page-main/script/polyfill.min.js` | [Babel](LICENSES/vendor/Babel.txt), [core-js 2.6.11](LICENSES/vendor/core-js.txt), [regenerator](LICENSES/vendor/regenerator.txt); core-js version is present in the bundle; other exact versions are not recorded |
| ttyd | `internal/ttyd/ttyd.aarch64` | [Upstream MIT reference](LICENSES/vendor/ttyd.txt); this binary's version and build manifest are not recorded |

Reference texts were retrieved on 2026-10-26 to retain known upstream licensing
information. They do not establish the complete dependency composition of unversioned
bundles or precompiled binaries. Libraries linked into ttyd, its terminal frontend,
and components embedded in minified JavaScript require verification against their
actual build sources and applicable licenses. Record exact versions, build provenance,
and additional notices when replacing, rebuilding, or releasing those resources.

This inventory is not a complete software composition audit. Unidentified third-party
material is not brought under the downstream noncommercial license by omission.

## Distribution

Source and binary distributions must retain applicable copyright and license texts.
Include `LICENSE`, this document, `UPSTREAM.md`, and `LICENSES/` in release packages.
The device's **Licenses** page embeds these complete texts through the existing
`go:embed` frontend packaging. Run `python scripts/sync_licenses.py` after changing
canonical notices, then synchronize the frontend build copy as described in the README.
