#!/usr/bin/env python3
"""One-line excuse for the make.fun bounty "Works on My Machine".

The joke: the code runs fine locally, so the author ships the whole
machine (plus chair and a specific Tuesday) instead of fixing the bug.
"""

import os

JOKE = (
    "It works on my machine, so I have kindly shipped you my machine, "
    "my chair, and my exact version of Tuesday."
)

# make.fun gate for this bounty: entry must be between 1 and 280 chars.
if not 1 <= len(JOKE) <= 280:
    raise SystemExit(f"entry is {len(JOKE)} chars, must be 1-280")


def save_entry() -> str:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    # Read it back to prove what landed on disk is exactly the entry.
    with open("/output/entry.txt", encoding="utf-8") as handle:
        saved = handle.read()
    assert saved == JOKE, "entry.txt does not match the entry"
    return JOKE


if __name__ == "__main__":
    text = save_entry()
    print(f"entry saved ({len(text)} chars): {text}")
