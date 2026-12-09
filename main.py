#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line — the review a cat would write about its human's life
choices, in the cat's own voice — to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1-199 characters.
"""

import os

ENTRY = (
    "He says the overtime pays for my vet bills. I have never been to the "
    'vet. I have seen the receipts. They say "gaming chair."'
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text.strip(), "entry must not be whitespace-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
