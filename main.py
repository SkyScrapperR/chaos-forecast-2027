#!/usr/bin/env python3
"""Entry for make.fun: "The 2027 Chaos Forecast Open".

Writes a single line, at most 140 characters, forecasting how chaotic
the 2027 economic crisis will be, to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt). Stdlib only, no network, fully
deterministic.

The line: one concrete, photographable scene (a bakery queue wrapping
twice round the block), one precise number (bread at $11 a loaf), and
one thing a person shouts out loud when it happens — the contrast
between queuing for concerts and queuing for bread, which is what
makes the price chaos stick in memory.
"""

import os
import sys

LINE = (
    "In 2027, bread costs $11 a loaf, the queue wraps twice around "
    "the block, and I shout, 'I used to queue for concerts — now "
    "it's bread!'"
)


def main() -> int:
    if not (1 <= len(LINE) <= 140):
        print(f"line length {len(LINE)} out of range 1-140", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
