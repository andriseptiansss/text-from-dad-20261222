#!/usr/bin/env python3
"""Text From Dad.

Writes one dad text reply to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output). Gate: UTF-8 text, 1 to 160 characters.
"""

import os
from pathlib import Path

TEXT = (
    "congrats. does he know how to change a tire? also your porch "
    "light's been out since october. i bought a bulb, it's in my truck. -dad"
)

MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 160


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(f"({len(TEXT)} chars, limit {MAX_TEXT_LENGTH})")


if __name__ == "__main__":
    main()
