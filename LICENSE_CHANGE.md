# License transition and English revision

Updated: 2026-10-26 (Asia/Shanghai)  
Maintainer: 夏天 (xiatian410)  
Current license: UFI-TOOLS-U60Pro Noncommercial Use and Use Restrictions License 1.1

## Recorded boundary

| Event | Revision / record |
| --- | --- |
| Last baseline before the noncommercial license | `ce07465aba0aa00df79484a6c4c21d983c48c32d` |
| First introduction of license 1.0 | `1c9c53df2649a805facbb0e1276f681e7189db3e` |
| Merge of the original license change | PR #1, merge commit `cc108d80514bc608388360aa5f7b75a7ad78fde8` |
| Authoritative English revision 1.1 | The commit first introducing version 1.1 of the root `LICENSE` |

The displayed application version is fixed at `0.3.0`, so that string alone cannot
identify the applicable license. Consult the license shipped with the specific release.

Material previously released under MIT retains its existing permissions. The
noncommercial boundary covers applicable subsequent original contributions and
original modifications, not upstream or third-party material merely carried into
a new release. Previously received version 1.0 permissions are not revoked by 1.1.
Its exact Chinese text is archived in
[LICENSES/history/UFI-TOOLS-U60Pro-1.0-zh.txt](LICENSES/history/UFI-TOOLS-U60Pro-1.0-zh.txt).

## Version 1.1 changes

- Publish an authoritative English license, retaining the noncommercial and
  prohibited-misuse policy and the exceptions for existing grants.
- Translate the main README, third-party inventory, transition notice, and device
  license page into English. Keep original copyright and historical license texts intact.
- Add [UPSTREAM.md](UPSTREAM.md) with attribution to kanoqwq/Minikano and the upstream
  community, the two upstream editions, frontend provenance evidence, adaptations,
  and an explicit distinction between the comparison snapshot and the unknown import revision.
- Update localized summaries to refer to the authoritative English version and
  upstream attribution; preserve unrelated UI translations and existing acceptance records.
- Refresh embedded copies and the PWA cache. Device-management behavior is unchanged.

## Release-note text

This release includes version 1.1 of the UFI-TOOLS-U60Pro Noncommercial Use and Use
Restrictions License in English. Covered original contributions may be used,
modified, and shared without charge for noncommercial purposes. Commercial uses,
including internal enterprise business use, and specified malicious or unauthorized
uses are prohibited. Existing MIT, upstream, third-party, and version 1.0 grants
remain effective. See the device's **Licenses** page for complete terms and notices.

UFI-TOOLS-U60Pro is an independent U60Pro/OpenWrt adaptation of
[kanoqwq/UFI-TOOLS](https://github.com/kanoqwq/UFI-TOOLS), not an official upstream
release. The upstream MIT license and Minikano attribution are preserved.

## Packaging

Include `LICENSE`, `THIRD_PARTY_NOTICES.md`, `UPSTREAM.md`, and `LICENSES/` with releases.
The embedded license page also includes these texts. Regenerate it using
`python scripts/sync_licenses.py` and verify it with `--check`.
Refer to the third-party inventory before releasing prebuilt resources whose exact
build provenance has not been recorded. Existing acceptance records are not treated
as evidence that users accepted the revised license.
