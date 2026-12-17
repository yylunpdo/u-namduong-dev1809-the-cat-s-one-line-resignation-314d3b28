#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter -- make.fun program/v1 entry.

Writes one line, at most 25 words, in which a house cat formally
resigns its job of living with its human, to /output/entry.txt.
Pure Python standard library; no dependencies, no network.
"""

import os

ENTRY = (
    "Dear Human, I resign effective immediately: 6 a.m. yowling "
    "earned only dry kibble and a filthy litter box; the neighbor's "
    "tuna offer starts Monday."
)

MAX_CHARS = 200
MAX_WORDS = 25


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, limit is {MAX_WORDS}")
    # The resignation must name the real terms of employment:
    # the 6 a.m. schedule, the food, and the litter box.
    for required in ("resign", "6 a.m.", "kibble", "litter box"):
        if required not in text:
            raise ValueError(f"entry is missing required detail: {required}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
