#!/usr/bin/env python3
"""The Secret Life of Leftover Pizza — make.fun entry.

Writes one sentence, in the voice of a leftover pizza slice waiting
in the fridge to be eaten, to /output/entry.txt.

Stdlib only: the grader image has no Pillow.
"""

import os

LINE = (
    "I used to dream of being the last slice at the party; "
    "now I just dream of being the first thing you reach for "
    "when the fridge light comes on at midnight."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
