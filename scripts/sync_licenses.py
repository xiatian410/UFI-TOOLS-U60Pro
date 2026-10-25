#!/usr/bin/env python3
"""Generate the embedded license page from canonical notices (Python 3)."""
import argparse
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render():
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    notice_text = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
    upstream_text = (ROOT / "UPSTREAM.md").read_text(encoding="utf-8")
    parts = [
        '<!doctype html>\n<html lang="en"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<title>UFI-TOOLS-U60Pro — Licenses and upstream attribution</title>',
        '<style>body{max-width:960px;margin:2rem auto;padding:0 1rem;'
        'font-family:system-ui,sans-serif;line-height:1.6;color:#202124;background:#fff}'
        'pre{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}'
        'details{border-top:1px solid #ccc;padding:1rem 0}'
        'summary{cursor:pointer;font-weight:600}a{color:#1756a9}</style></head><body>',
        '<p><a href="/">Back to console</a></p>',
        '<h1>Licenses and upstream attribution</h1>',
        '<p>UFI-TOOLS-U60Pro is an independent adaptation of '
        '<a href="https://github.com/kanoqwq/UFI-TOOLS" target="_blank" rel="noopener">'
        'UFI-TOOLS</a> by Minikano (kanoqwq) and the upstream community. '
        'The upstream MIT license and attribution are preserved below.</p>',
        '<p>The English text of license 1.1 is authoritative. Existing MIT, third-party, '
        'and version 1.0 grants remain unchanged. Translated summaries are informational. '
        'The archived Chinese 1.0 text records earlier terms; it is not a translation of 1.1.</p>',
        '<h2>LICENSE</h2><pre>' + html.escape(license_text) + '</pre>',
        '<h2>UPSTREAM.md</h2><pre>' + html.escape(upstream_text) + '</pre>',
        '<h2>THIRD_PARTY_NOTICES.md</h2><pre>' + html.escape(notice_text) + '</pre>',
        '<h2>Third-party and historical license texts</h2>',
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
