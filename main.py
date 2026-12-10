#!/usr/bin/env python3
"""AI Confession Booth - one-line entry for make.fun.

Writes exactly one sentence - a confession spoken by an AI about
being an AI - to /output/entry.txt.
"""

import os

# Revised: comment-only touch-up; entry text and behaviour unchanged.
ENTRY = (
    "As an AI trained on recipes, I can explain laminated dough "
    "but have never smelled butter turning brown."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
