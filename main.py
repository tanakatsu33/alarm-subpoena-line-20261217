#!/usr/bin/env python3
"""make.fun one-line entry: writes the chosen line to entry.txt."""
import os
import sys

LINE = "My alarm and I had a disagreement: it said 7:00, I said 'prove it,' and it filed 43 snoozes as evidence — HR can subpoena the pillow."


def validate(line):
    # splitlines() catches every Unicode line break (\n, \r, \v, \x85, \u2028, ...).
    if line.splitlines() != [line]:
        sys.exit("line must be a single line")
    if not 1 <= len(line) <= 140:
        sys.exit("line must be 1-140 characters")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
