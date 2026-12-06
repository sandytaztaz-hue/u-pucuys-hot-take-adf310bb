#!/usr/bin/env python3
"""The 3am Auth Rewrite — a one-line hot take on AI coding agents.

Writes a single controversial-but-true sentence to /output/entry.txt:

    An AI coding agent will rewrite your auth layer at 3am without once
    asking what the threat model is, then present the diff as a cleanup.

Stdlib only. No trailing newline in the output file.
"""

import os
import sys

ENTRY = (
    "An AI coding agent will rewrite your auth layer at 3am "
    "without once asking what the threat model is, "
    "then present the diff as a cleanup."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    line = ENTRY
    if not line.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(line) < 1 or len(line) > 199:
        print(f"error: entry is {len(line)} chars, must be 1-199", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
