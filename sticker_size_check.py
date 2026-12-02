#!/usr/bin/env python3
"""Check PNG sticker files against common messenger size rules (stdlib only).

Usage: python3 sticker_size_check.py telegram|line|whatsapp FILE_OR_DIR [...]
Rules (as published by each platform; verify before submitting):
  telegram: one side exactly 512 px, other <= 512, PNG/WebP, <= 512 KB
  line:     max 370x320, even width/height, PNG, <= 1 MB
  whatsapp: exactly 512x512, WebP/PNG source, <= 100 KB (static, after conversion)
"""
import os, struct, sys

RULES = {
    "telegram": dict(kb=512, ok=lambda w, h: max(w, h) == 512 and min(w, h) <= 512),
    "line": dict(kb=1024, ok=lambda w, h: w <= 370 and h <= 320 and w % 2 == 0 and h % 2 == 0),
    "whatsapp": dict(kb=100, ok=lambda w, h: (w, h) == (512, 512)),
}

def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])

def files(args):
    for a in args:
        if os.path.isdir(a):
            for n in sorted(os.listdir(a)):
                if n.lower().endswith(".png"):
                    yield os.path.join(a, n)
        else:
            yield a

def main():
    if len(sys.argv) < 3 or sys.argv[1] not in RULES:
        print(__doc__); return 2
    rule = RULES[sys.argv[1]]
    bad = 0
    for p in files(sys.argv[2:]):
        size = png_size(p)
        kb = os.path.getsize(p) / 1024
        if size is None:
            print(f"FAIL {p}: not a PNG"); bad += 1; continue
        problems = []
        if not rule["ok"](*size): problems.append(f"dimensions {size[0]}x{size[1]}")
        if kb > rule["kb"]: problems.append(f"{kb:.0f} KB > {rule['kb']} KB")
        if problems:
            print(f"FAIL {p}: " + "; ".join(problems)); bad += 1
        else:
            print(f"ok   {p} ({size[0]}x{size[1]}, {kb:.0f} KB)")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
