#!/usr/bin/env python3
"""Last Words at One Percent — a dying battery's final line, written to /output/entry.txt."""

import os
import sys

LINE = "I begged at 20%, screamed at 10%, whispered at 5% — and you still opened TikTok. Goodnight."


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    for ch in line:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    line.encode("utf-8")  # ensure UTF-8 encodable


def main() -> int:
    validate(LINE)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
