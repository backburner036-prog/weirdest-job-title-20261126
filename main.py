#!/usr/bin/env python3
"""Weirdest Job Title entry for make.fun.

Writes a single weird job title to /output/entry.txt.
Deterministic: no randomness, no network, no input.
The title is 32 characters, inside the bounty gate of 1-60.
"""

from pathlib import Path

ENTRY = "Senior Apologizer to Houseplants"

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 60, "entry must be 1-60 characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
