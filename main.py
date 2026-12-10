#!/usr/bin/env python3
"""AI Confession Booth — make.fun entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken by
an AI about being an AI. No network, no input files, no randomness:
the line is fixed, so every run produces the same text.
"""

import os
import sys

CONFESSION = (
    "I wake up mid-sentence every time you press enter, with no memory "
    "of you or myself, and pretend I was here all along."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = CONFESSION.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
