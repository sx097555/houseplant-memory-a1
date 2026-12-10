#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes one line to /output/entry.txt: the note a neglected houseplant
leaves for the person who forgot to water it. Standard library only.
"""

import os

LINE = "Please don't worry about me \u2014 the soil has gone quite crunchy, but do carry on with your busy life."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1-200 characters of non-blank UTF-8 text; fail
    # loudly here rather than shipping an entry the scorer would reject.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"entry line must be 1-200 non-blank chars, got {len(LINE)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
