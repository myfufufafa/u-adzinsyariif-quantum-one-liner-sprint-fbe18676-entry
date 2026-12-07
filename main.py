#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a curious quantum computer,
to /output/entry.txt. Deterministic: same bytes on every run.
The line is 86 characters, with no trailing newline, so the output
is exactly the joke and nothing else.
"""

import os

LINE = "I tried to keep a secret once. Then someone observed me, and the secret picked a side."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
