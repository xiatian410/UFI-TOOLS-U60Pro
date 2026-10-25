#!/usr/bin/env python3
"""Generate the embedded license page from canonical notices (Python 3)."""
import argparse
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render():
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    notice_text = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
    parts = [
        '<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<title>UFI-TOOLS-U60Pro — 许可证 / Licenses</title>',
        '<style>body{max-width:960px;margin:2rem auto;padding:0 1rem;'
        'font-family:system-ui,sans-serif;line-height:1.6;color:#202124;background:#fff}'
        'pre{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}'
        'details{border-top:1px solid #ccc;padding:1rem 0}'
        'summary{cursor:pointer;font-weight:600}a{color:#1756a9}</style></head><body>',
        '<p><a href="/">返回控制台 / Back</a></p>',
        '<h1>许可证 / Licenses</h1>',
        '<p>以下为随本版本提供的完整中文许可证、第三方声明及许可原文。'
        '第三方和旧版本 MIT 权利不受新协议限制。中文许可证为准，其他语言摘要仅供参考。</p>',
        '<p>The Chinese license governs. Existing MIT and third-party rights remain unchanged. '
        'Translated summaries are informational only.</p>',
        '<h2>LICENSE</h2><pre>' + html.escape(license_text) + '</pre>',
        '<h2>THIRD_PARTY_NOTICES.md</h2><pre>' + html.escape(notice_text) + '</pre>',
        '<h2>第三方及历史许可全文 / Third-party and historical licenses</h2>',
    ]
    for path in sorted((ROOT / "LICENSES").rglob("*"), key=lambda p: p.as_posix()):
        if path.is_file():
            name = path.relative_to(ROOT).as_posix()
            parts.append(
                '<details><summary>' + html.escape(name) + '</summary><pre>'
                + html.escape(path.read_text(encoding="utf-8")) + '</pre></details>'
            )
    parts.append('</body></html>\n')
    return "\n".join(parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if either page is stale")
    args = parser.parse_args()
    content = render().encode("utf-8")
    for directory in ("web-page-main", "internal/webembed/web-page-main"):
        target = ROOT / directory / "licenses.html"
        if args.check:
            if not target.exists() or target.read_bytes() != content:
                raise SystemExit("Stale license page: " + target.relative_to(ROOT).as_posix())
        else:
            target.write_bytes(content)
    print("License pages are up to date." if args.check else "Generated both license pages.")


if __name__ == "__main__":
    main()
