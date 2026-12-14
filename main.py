#!/usr/bin/env python3
"""Write the one-line alarm-clock excuse entry to /output/entry.txt."""

import os
import sys

ENTRY = (
    "You threw me at the wall for ringing at 7 yesterday, "
    "so today I filed my silence under workplace safety."
)
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Reject anything that is not exactly one quotable line."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Validate the entry, then write it with one trailing newline."""
    validate(ENTRY)
    output_dir = os.path.dirname(path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


def main() -> int:
    write_entry()
    return 0


if __name__ == "__main__":
    sys.exit(main())
