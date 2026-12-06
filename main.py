#!/usr/bin/env python3
"""Vibe Check — one funny, specific line naming the vibe a codebase gives off.

Entry for the make.fun bounty "Vibe Check"
(https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b).

The program writes the entry line to /output/entry.txt and prints it.
Deterministic, standard library only, no network, no model calls.

The line is validated against the bounty's gate before it is written:
UTF-8 text, 1 to 199 characters, and not only whitespace.
"""

import os

LINE = (
    "My codebase gives off 'abandoned mall at 2 a.m.' vibes: "
    "14,203 lines, 3 frameworks, 1 test that passes by accident, "
    "and a README that still says 'TODO: write docs' from 2021."
)

OUTPUT_PATH = "/output/entry.txt"


def entry_line():
    """Return the entry line, checked against the 1-199 character gate."""
    if not (1 <= len(LINE) <= 199):
        raise ValueError("entry line must be 1-199 characters, got %d" % len(LINE))
    if not LINE.strip():
        raise ValueError("entry line must not be only whitespace")
    return LINE


def main():
    line = entry_line()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
