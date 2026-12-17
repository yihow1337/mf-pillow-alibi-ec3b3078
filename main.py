#!/usr/bin/env python3
"""Write the pillow's alibi to the competition output directory.

The line lives in entry.txt beside this file. It is read, stripped of any
trailing newline and written as UTF-8 to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt. Nothing varies between runs, so every
run writes identical bytes.
"""

import os
import pathlib

ENTRY = "entry.txt"


def alibi() -> str:
    """Return the pillow's one line, without a trailing newline."""
    source = pathlib.Path(__file__).resolve().parent / ENTRY
    return source.read_text(encoding="utf-8").strip()


def main() -> None:
    line = alibi()
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / ENTRY).write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
