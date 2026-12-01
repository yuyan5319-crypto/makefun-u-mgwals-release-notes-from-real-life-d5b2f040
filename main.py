#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes the line to /output/entry.txt (the file the judge reads) and
prints it to stdout.
"""

import os
import sys

MAX_CHARS = 160

LINE = (
    "v2.0.1 — Fixed: phone at 20% no longer dies mid-call. "
    "Root cause: the percentage was aspirational. "
    "Known issue: the charger is always in the other room."
)


def main() -> None:
    line = LINE.strip()
    if not line:
        sys.exit("entry line is empty")
    if len(line) > MAX_CHARS:
        sys.exit(f"entry line is {len(line)} chars, over the {MAX_CHARS} limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
