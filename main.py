#!/usr/bin/env python3
"""Entry for make.fun bounty: Works on My Machine.

Repo: xg7/makefun-works-on-my-machine
One-line joke: it works on my machine, so I shipped you my machine.
"""

from pathlib import Path

ENTRY = (
    "It works on my machine, so I have kindly shipped you my machine, "
    "my chair, and my exact version of Tuesday."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
# Shipped the whole machine.
# Written in a fresh session for the 17 Dec 2026 round.
assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
