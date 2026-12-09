#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

A tiny program that writes a single line — a cat's one-line review of
its human's life choices — to $OUTPUT_DIR/entry.txt.

Stdlib only. No network, no reads outside the repository, deterministic:
the same bytes on every run.
"""

import os
import sys

LINE = (
    "Two stars: the food arrives on time, but my human keeps leaving "
    "to stare at a glowing rectangle, so I now sit on it during every "
    "important call."
)


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("review line must be a single line")
    output_dir = os.environ.get("OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
