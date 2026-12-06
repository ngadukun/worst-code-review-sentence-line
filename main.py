#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes exactly one line -- the worst sentence anyone could write in a
code review -- to entry.txt. Stdlib only, no network, no arguments.
"""

import os
import sys

LINE = (
    "Approved \u2014 not because this is ready, but because sending it back "
    "would take longer than rewriting it myself, which is what I'll end "
    "up doing anyway."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
