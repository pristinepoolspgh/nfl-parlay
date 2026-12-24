#!/usr/bin/env python3
"""Wrap a board snapshot as a complete HTML document for the claude.ai artifact.

The snapshot that make_snapshot.py writes (and that web/index.html mirrors) is a
page body that starts at <meta charset>. The artifact publisher needs a full
document that begins with <!DOCTYPE html>. This adds the same small skeleton the
published board has always been served inside, so it renders exactly as before.

Usage:  python3 board/wrap_artifact.py <snapshot.html> <out_dir>
Writes <out_dir>/index.html. Publish that file to the board's artifact.
"""
import os
import sys

SKELETON = (
    '<!DOCTYPE html><html><head><meta charset=utf8>'
    '<meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover">'
    '<style>:root{color-scheme:light;box-sizing:border-box;'
    'padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
    'html{scroll-padding-top:env(safe-area-inset-top,0px)}'
    'body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;'
    'background:#fff;color:#000}img{max-width:100%}'
    '[hidden]:not([hidden=until-found i]){display:none!important}</style></head><body>\n'
)


def main():
    src, out_dir = sys.argv[1], sys.argv[2]
    body = open(src, encoding="utf-8").read()
    if body.lstrip().lower().startswith("<!doctype"):
        sys.exit("snapshot is already a full document; publish it as is")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "index.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(SKELETON + body.rstrip("\n") + "\n</body></html>\n")
    print(out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
