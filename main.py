#!/usr/bin/env python3
"""Entry for make.fun: Where the GPS Finally Gives Up.

The GPS speaks its final line out loud and stops helping.
"""

import os

ENTRY = "I have decided you live here now."

MAX_CHARS = 200  # the sealed gate scorer accepts 1 to 200 UTF-8 characters


def entry() -> str:
    """Return the one line the GPS says when it finally gives up."""
    line = ENTRY.strip()
    if not line or len(line) > MAX_CHARS:
        raise ValueError("entry must be a non-empty line of at most 200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry())
