#!/usr/bin/env python3
"""Fail (exit 1) when any file in the repo contains an emoji or pictograph.

Prints file:line:col for every hit. Binary files (undecodable as UTF-8) and the .git
folder are skipped.

Ranges checked: U+1F000-U+1FAFF (emoji and pictographs), U+2600-U+27BF (misc symbols,
dingbats), U+2B00-U+2BFF (arrows and symbols), U+FE0F (emoji variation selector).
"""
import os
import sys

RANGES = [
    (0x1F000, 0x1FAFF),
    (0x2600, 0x27BF),
    (0x2B00, 0x2BFF),
    (0xFE0F, 0xFE0F),
]

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def is_emoji(ch):
    cp = ord(ch)
    return any(lo <= cp <= hi for lo, hi in RANGES)


def files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d != ".git")
        for name in sorted(filenames):
            yield os.path.join(dirpath, name)


def main(root=ROOT):
    hits = 0
    for path in files(root):
        try:
            with open(path, "rb") as fh:
                text = fh.read().decode("utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        rel = os.path.relpath(path, root)
        for lineno, line in enumerate(text.splitlines(), 1):
            for col, ch in enumerate(line, 1):
                if is_emoji(ch):
                    hits += 1
                    print(f"{rel}:{lineno}:{col}: emoji U+{ord(ch):04X}")
    if hits:
        print(f"{hits} emoji character(s) found", file=sys.stderr)
        return 1
    print("no emoji found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
