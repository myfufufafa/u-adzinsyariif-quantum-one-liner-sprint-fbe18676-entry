#!/usr/bin/env python3
"""Quantum One-Liner Sprint — entry program.

Writes exactly one funny line (82 characters, UTF-8) to /output/entry.txt.
Deterministic: no randomness, no time, no network, stdlib only.
The line is a single idea — a secret collapsing when observed — with no
explanation of the physics and no second joke attached.
"""

import os
from pathlib import Path

LINE = "I tried to keep a secret once. Then someone observed me, and the secret picked a side."


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
