"""Toddler's One-Line Negotiation.

The child negotiates like a tiny lawyer: one more story, a loophole
for falling asleep mid-story, and Mr. Bear as witness so the debt
rolls over to tomorrow.
"""

import os
import sys

LINE = "Deal: one more story, and if I fall asleep in it, it doesn't count. Mr. Bear saw, you owe me tomorrow!"
MAX_CHARS = 120


def validate(text):
    """Enforce the one-line contest shape before anything is written."""
    if not text:
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on one line")
    if text.strip() != text:
        raise ValueError("entry has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")


def output_file():
    """Where the harness expects the entry: $MAKEFUN_OUTPUT_DIR/entry.txt."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def emit(text, path):
    """Write via a staging file so entry.txt is never half-written."""
    staging = path + ".tmp"
    with open(staging, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.replace(staging, path)


def main():
    validate(LINE)
    path = output_file()
    emit(LINE, path)
    print(LINE)
    print(f"entry: {len(LINE)}/{MAX_CHARS} chars -> {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
