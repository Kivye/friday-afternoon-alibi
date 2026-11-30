#!/usr/bin/env python3
"""The Friday Afternoon Alibi — one-line excuse writer.

Writes the entry text to /output/entry.txt (or to the path given as the
first argument, for local verification). The file holds exactly the line:
no trailing newline, UTF-8.
"""

import os
import sys

# Final judged line (winner of the 6-candidate mock-judge, 5-0).
LINE = "The deploy I pushed at 4:58 has renamed every customer 'test', and the undo button is on leave until Monday."


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
