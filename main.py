#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes a single changelog entry (at most 160 characters) for an
everyday habit to /output/entry.txt, exactly as the competition
requires: UTF-8 text, no extra formatting, no trailing newline.
"""

from pathlib import Path

ENTRY = "Deprecated: gym membership — paid $42 a month for 11 months ($462 total), visited twice, both times only to use the bathroom."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate refuses anything outside 1-160 characters, so enforce
    # the bound here rather than silently shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-160")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
