#!/usr/bin/env python3
"""One-line doomsday prediction entry for make.fun.

Writes a single line to /output/entry.txt.
"""
import os

LINE = "February 29, 2028 \u2014 the leap day finally collects all the extra time we borrowed, at once."

def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()
