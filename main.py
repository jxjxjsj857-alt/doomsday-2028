#!/usr/bin/env python3
"""Doomsday prediction entry for make.fun.

Writes one line to /output/entry.txt: the predicted end-of-the-world
date plus a short funny reason. The program is deterministic: every run
writes the same line.
"""

from pathlib import Path

ENTRY = "The world ends February 29, 2028: leap day finally calls in four years of borrowed time, with interest."

def main() -> None:
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text:
        raise SystemExit("entry must not be blank")
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry must be 1-200 characters, got {len(text)}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")

if __name__ == "__main__":
    main()
