"""Toddler's One-Line Negotiation: entry.

One line, three moves: the offer, the loophole, and the witness who
makes tomorrow's debt enforceable.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Deal: one more story, and if I fall asleep in it, it doesn't count. "
    "Mr. Bear saw, you owe me tomorrow!"
)
LIMIT = 120


def check(text: str) -> None:
    """Guard the contest shape: one line, no padding, within limit."""
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing space")
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")


def destination() -> Path:
    """Resolve where entry.txt lands, honouring the harness override."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> int:
    check(ENTRY)
    target = destination()
    staging = target.with_suffix(".tmp")
    staging.write_text(ENTRY + "\n", encoding="utf-8")
    os.replace(staging, target)  # atomic: no half-written entry.txt
    print(ENTRY)
    print(f"[{len(ENTRY)}/{LIMIT} chars -> {target}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
