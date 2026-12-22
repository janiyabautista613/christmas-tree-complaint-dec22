#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Writes the entry line to /output/entry.txt (the make.fun gate path),
falling back to ./output/entry.txt when /output is not writable
(e.g. a local checkout).
"""

import os
import sys

# Draft 1 (177 chars) -- kept for the revision trail in README.md:
# "I've held your crooked star, blinking lights and that heavy glass
#  angel since December 1st on an empty water bowl — so forgive the
#  needles in your cocoa; I'm molting, not merry."
# Revised below: the Santa/cookies twist lands harder in the last
# words than the cocoa joke, and "Grandma's" makes the angel specific.

LINE = (
    "Since December 1st I've held your crooked star, blinking lights "
    "and Grandma's heavy glass angel on an empty water bowl — and "
    "Santa, here nine minutes, got cookies and milk."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..{MAX_CHARS} characters, got {len(line)}")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def output_path() -> str:
    """Gate path /output/entry.txt, with a local fallback."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main() -> int:
    line = validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} characters to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
