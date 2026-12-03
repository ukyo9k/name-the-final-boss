#!/usr/bin/env python3
"""Write the final-boss name entry to /output/entry.txt.

The entry is the boss name itself, exactly twelve characters,
with no trailing newline.
"""

import os


ENTRY_TEXT = "The Godgrave"


def validated_entry() -> str:
    """Return the entry, guarding the exact 12-character requirement."""
    if len(ENTRY_TEXT) != 12:
        raise ValueError("entry must be exactly 12 characters")
    return ENTRY_TEXT


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validated_entry())


if __name__ == "__main__":
    main()
