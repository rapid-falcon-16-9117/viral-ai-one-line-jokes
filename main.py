#!/usr/bin/env python3
"""Write the final one-line joke to entry.txt.

Tournament champion (repaired variant V3): a bittersweet micro-fiction
with a named child, a concrete time, and a hard twist in the final clause.
"""

import os

JOKE = (
    "Elias, 9, asked the robot if it missed its mom; it thought for "
    "3 seconds, then said, 'I was never turned off long enough to miss anyone.'"
)


def main() -> None:
    # Gate self-check: entry must be UTF-8, 1-280 chars, a single line.
    text = JOKE
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
