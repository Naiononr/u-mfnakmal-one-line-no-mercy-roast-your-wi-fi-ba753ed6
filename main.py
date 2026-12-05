#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi — make.fun entry generator.

Writes the single roast line to $OUTPUT_DIR/entry.txt with no trailing
newline. Python 3 standard library only.
"""

import os
import sys

LINE = "My Wi-Fi has one bar and zero shame \u2014 it buffers during job interviews and works perfectly at 3 a.m. when nobody needs it."


def main() -> int:
    if not (1 <= len(LINE) <= 180):
        print(f"error: line is {len(LINE)} characters, must be 1-180", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: line must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
