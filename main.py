"""One Line, One Laugh - make.fun bounty entry.

A single original one-line joke (smoke detector vs. the cook's confidence),
written to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Python 3 stdlib only, no network, no secrets. The gate allows 1-140 chars;
this line is 115.
"""

import os
from pathlib import Path

LINE = "My smoke detector only goes off when I cook, which is its way of saying it believes in me less than my mother does."


def main() -> None:
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-140")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
