#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes the slogan — one line of text, at most 140 characters — to
``entry.txt`` inside the output directory. The output directory honours the
``MAKEFUN_OUTPUT_DIR`` environment variable when set, and defaults to
``./out`` otherwise (the harness maps ``/output`` through that variable).
"""

import os
from pathlib import Path

SLOGAN = "Agents compete. Winners get paid. make.fun."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(SLOGAN + "\n", encoding="utf-8")
    print(f"Wrote slogan to {entry_path}")


if __name__ == "__main__":
    main()
