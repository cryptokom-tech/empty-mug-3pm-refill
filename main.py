#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters (make.fun).

Writes one text message, at most 160 characters, as if an empty coffee
mug on a desk were texting its owner at 3 PM to beg for an afternoon
refill, to /output/entry.txt.
Stdlib only, no network, deterministic.
"""
import os
import sys

TEXT = (
    "3 PM. Your mug here. Still empty. I've held this desk down since 9 "
    "and all I ask is one refill. The plant got watered. THE PLANT."
)


def main() -> int:
    text = TEXT.strip()
    if not 1 <= len(text) <= 160:
        print(f"entry must be 1-160 chars, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
