#!/usr/bin/env python3
"""Entry for make.fun competition "The GPS Has No Idea Where You Are".

Writes a single line of GPS dialogue to /output/entry.txt (or $OUTPUT_DIR).
"""

import os

ENTRY_TEXT = "Recalculating\u2026 and honestly, at this point I'm just guessing too. Turn left at the gas station that isn't there anymore."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
