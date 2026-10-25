# Upstream origin and attribution

UFI-TOOLS-U60Pro is a derivative adaptation of **[UFI-TOOLS](https://github.com/kanoqwq/UFI-TOOLS)**,
maintained upstream by **[kanoqwq](https://github.com/kanoqwq)**, with the copyright
identity **Minikano** in its MIT license. Credit is also due to the upstream community
and the authors of separately licensed components bundled by upstream.

This repository adapts that foundation for the **ZTE U60Pro (MU5250)** running
**OpenWrt/zwrt**. It is an independently maintained downstream project, not an official
upstream release, and does not imply endorsement by the upstream maintainers or ZTE.

## Which upstream project and branch?

Upstream describes two editions in its README:

- **[Full edition — `http-server-version`](https://github.com/kanoqwq/UFI-TOOLS/tree/http-server-version):**
  installed on the target device, with web management, monitoring, system controls,
  and plugins. This is the upstream default branch inspected for the attribution below.
- **[Pocket Edition — `main`](https://github.com/kanoqwq/UFI-TOOLS/tree/main):**
  a lighter phone-side edition for controlling supported devices.

Upstream primarily documents F50/U30 Air and other ZTE/Unisoc Android devices.
Its documented platform support must not be interpreted as support provided by this
U60Pro-specific OpenWrt port. Refer to upstream's own [usage documentation](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/User_Doc.md)
and [API documentation](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/API_Doc.md)
for upstream behavior.

## Inherited foundation and downstream adaptations

| Area | Relationship |
| --- | --- |
| Web console | `web-page-main/` is adapted from the UFI-TOOLS web frontend. It retains upstream assets, scripts, interaction patterns, and compatibility conventions, alongside downstream changes. Existing author credits must be retained. |
| Bundled frontend | `internal/webembed/web-page-main/` is a build copy of `web-page-main/`, not an independent original work. Attribution and licenses follow the source files. |
| API compatibility | The downstream API maps OpenWrt/zwrt operations to UFI-TOOLS-compatible goform fields and authentication conventions. Compatibility does not establish that every handler is copied from upstream. |
| U60Pro backend | The current downstream tree implements a Go daemon for Linux ARM64, using `ubus`, `uci`, `sysfs`, and device-specific interfaces. This differs from the Android/Kotlin backend in the inspected upstream full-edition tree. This architectural distinction is not a blanket claim of original authorship for every backend file. |
| Device adaptations | The downstream README and code describe MU5250 band/cell controls, NFC and USB configuration, time correction for firmware clock behavior, startup integration, and factory-reset coordination. These describe the port's implementation and do not claim that the underlying feature ideas originated here. |
| Third-party components | Chart.js, Sortable, CryptoJS, FileSaver, polyfills, ttyd, and Go dependencies retain their own licenses. Copying a dependency through upstream does not make it exclusively upstream-owned or downstream-owned. |

## Provenance evidence and its limits

The original import was not recorded as a pinned upstream commit, submodule, or
file-by-file provenance manifest in the available downstream baseline
[`ce07465aba0aa00df79484a6c4c21d983c48c32d`](https://github.com/xiatian410/UFI-TOOLS-U60Pro/tree/ce07465aba0aa00df79484a6c4c21d983c48c32d).
Its README explicitly identified UFI-TOOLS as the upstream project.

For this attribution update, the full-edition snapshot
[`cf83b815efb114ed026f06dc90550845aafbfceb`](https://github.com/kanoqwq/UFI-TOOLS/tree/cf83b815efb114ed026f06dc90550845aafbfceb)
was inspected on **2026-10-26**. **This is a comparison snapshot, not a claim that this
was the revision originally imported.** Changed files must not be classified as wholly
original just because they differ from this snapshot.

The following 14 downstream files have the same Git blob SHA-1 as their
counterparts at that snapshot. This establishes byte-for-byte identity of those files,
not the precise date, branch, or route by which they were originally imported.

| Downstream file | Matching upstream file at the inspected snapshot |
| --- | --- |
| `web-page-main/favicon.webp` | [`app/frontEnd/public/favicon.webp`](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/app/frontEnd/public/favicon.webp) |
| `web-page-main/manifest.json` | [`app/frontEnd/public/manifest.json`](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/app/frontEnd/public/manifest.json) |
| `web-page-main/robots.txt` | [`app/frontEnd/public/robots.txt`](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/app/frontEnd/public/robots.txt) |
| `web-page-main/icons/icon-192.webp` | [`app/frontEnd/public/icons/icon-192.webp`](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/app/frontEnd/public/icons/icon-192.webp) |
| `web-page-main/icons/icon-512.webp` | [`app/frontEnd/public/icons/icon-512.webp`](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/app/frontEnd/public/icons/icon-512.webp) |
| `web-page-main/img/group.png` | [`app/frontEnd/public/img/group.png`](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/app/frontEnd/public/img/group.png) |
| `web-page-main/img/zsm.png` | [`app/frontEnd/public/img/zsm.png`](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/app/frontEnd/public/img/zsm.png) |
| `web-page-main/script/draglist.js` | [`app/frontEnd/public/script/draglist.js`](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/app/frontEnd/public/script/draglist.js) |
| `web-page-main/script/polyfill.min.js` | [`app/frontEnd/public/script/polyfill.min.js`](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/app/frontEnd/public/script/polyfill.min.js) |
| `web-page-main/script/theme.js` | [`app/frontEnd/public/script/theme.js`](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/app/frontEnd/public/script/theme.js) |
| `web-page-main/script/lib/chart.js` | [`app/frontEnd/public/script/lib/chart.js`](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/app/frontEnd/public/script/lib/chart.js) |
| `web-page-main/script/lib/crypto.js` | [`app/frontEnd/public/script/lib/crypto.js`](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/app/frontEnd/public/script/lib/crypto.js) |
| `web-page-main/script/lib/filesaver.js` | [`app/frontEnd/public/script/lib/filesaver.js`](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/app/frontEnd/public/script/lib/filesaver.js) |
| `web-page-main/script/lib/sortable.js` | [`app/frontEnd/public/script/lib/sortable.js`](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/app/frontEnd/public/script/lib/sortable.js) |

These matches are evidence examples, not an exhaustive inventory of all derived code.
Modified frontend files may still contain substantial upstream material. In particular,
third-party libraries in the table remain subject to their respective authors' licenses.
The available records do not establish the exact source/build revision of the bundled
`ttyd.aarch64`; see the limitations in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Upstream license and downstream license boundary

Upstream's [`LICENCE`](https://github.com/kanoqwq/UFI-TOOLS/blob/cf83b815efb114ed026f06dc90550845aafbfceb/LICENCE)
contains the MIT license and this exact copyright notice:

```text
Copyright (c) [2025] [Minikano]
```

The original text is preserved without rewriting in
[LICENSES/UFI-TOOLS-MIT.txt](LICENSES/UFI-TOOLS-MIT.txt).
The inspected upstream license blob is `664afdd0280feab2cb0d2eb2546a06a59fa0c6c9`.

MIT permissions for upstream material, including commercial use subject to MIT's
conditions, remain available. The downstream noncommercial restrictions do not amend
upstream's license or prohibit use of the upstream project under MIT.

The downstream MIT baseline and previously granted MIT rights are also preserved.
The noncommercial license governs only applicable new original contributions and
original modifications released under it. A mixed file or distribution can contain
material under multiple licenses; retain the notices for each applicable portion.
See [LICENSE](LICENSE), [LICENSE_CHANGE.md](LICENSE_CHANGE.md), and
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for the transition and exceptions.

When importing future upstream changes, record the upstream repository, branch/tag,
commit, paths, and local modifications, and retain all applicable author and license notices.
