#!/usr/bin/env python3
"""The Printer Finally Answers - make.fun mini entry.

Writes the one-line comeback to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The entry is 140 characters, inside the 240-character limit.
"""

import os

ENTRY = "You pressed Print once, I printed once. You pressed it twelve times, I printed twelve times. The jam is not in the tray. It is in the chair."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
