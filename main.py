#!/usr/bin/env python3
"""Best One-Line Excuse for Missing a Deadline.

Writes a single deadpan line (<=280 chars) to the output path.
Stdlib only. Prefers MAKEFUN_OUTPUT_DIR, then /output, then ./output.
"""

import os
import sys

LINE = (
    "The report is late. I spent the morning outside the third-floor "
    "meeting room because the calendar invite said 10:00 and the meeting "
    "was yesterday."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    if not (1 <= len(LINE) <= 280):
        print(f"entry length {len(LINE)} out of range", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
