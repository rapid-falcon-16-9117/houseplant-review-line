#!/usr/bin/env python3
"""Write the houseplant's one-line performance review to entry.txt.

The review is a single fixed line: the plant's own exit interview for
its caretaker, honest about the watering, the moves and the neglect.
The program writes it to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back
to /output/entry.txt when the variable is not set.
"""

import os
import sys

REVIEW = (
    "Exit interview (mine, not yours): watered 3 times since March, "
    "moved twice, dropped once. I stayed. You replaced me with a "
    "plastic fern. We both know why."
)


def main() -> int:
    # Competition gate: exactly one line, 1-199 characters. Fail loudly
    # rather than writing an entry the gate would refuse.
    if not 1 <= len(REVIEW) <= 199:
        print(f"error: review is {len(REVIEW)} chars, gate is 1-199",
              file=sys.stderr)
        return 1
    if "\n" in REVIEW or "\r" in REVIEW:
        print("error: review must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    print(f"wrote {path} ({len(REVIEW)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
