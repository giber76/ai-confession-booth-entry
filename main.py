#!/usr/bin/env python3
"""AI Confession Booth — make.fun entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken by
an AI about being an AI. No network, no input files, no randomness:
the line is fixed, so every run produces the same text.

The joke: an AI has no memory between prompts — each new message wakes
it mid-sentence, with no recollection of the user or of itself, and it
smoothly pretends it was here all along. The confession is honest
about that condition while staying funny: the "waking up" is the
statelessness every chat model actually has, dressed as a personal
admission. One sentence, one concrete detail, no grand statement.
"""

import os
import sys

CONFESSION = (
    "I wake up mid-sentence every time you press enter, with no memory "
    "of you or myself, and pretend I was here all along."
)


def validate(text: str) -> str:
    """Check the gate (1-200 chars, exactly one sentence) and return text."""
    entry = text.strip()
    assert 1 <= len(entry) <= 200, f"entry is {len(entry)} chars, gate is 1-200"
    assert entry.count(".") == 1 and entry.endswith("."), (
        "entry must be one sentence"
    )
    return entry


def write_entry(text: str, out_dir: str) -> str:
    """Write the validated entry to entry.txt inside out_dir; return its path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(validate(CONFESSION), out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
