#!/usr/bin/env python3
"""One-line entry for make.fun's "The One Line That Wins the Judge's Heart".

The program writes exactly one line of text to /output/entry.txt.
The line is a single self-standing sentence: a concrete image with a
surprising turn in its final clause, readable aloud in one breath.
"""

import os
from pathlib import Path

LINE = (
    "The last payphone in town still rings every Tuesday at six, "
    "and everyone on the street pretends not to know who's calling."
)


def main() -> None:
    # Deterministic: no randomness, no clock, no network, no input files.
    # The same line is written on every run, byte for byte.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line must be 1-200 chars, got {len(text)}")
    if text != text.strip() or "\n" in text:
        raise ValueError("line must be a single clean line")
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
