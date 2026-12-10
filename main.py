#!/usr/bin/env python3
"""The 3 A.M. Refactor: Commit Message in One Line.

Writes one funny one-line commit message to /output/entry.txt.
Python 3.13, standard library only, deterministic.
"""

import os
from pathlib import Path

LINE = "3 a.m. refactor: auth looked lonely, so now everyone is an admin until someone braver reverts this."


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
