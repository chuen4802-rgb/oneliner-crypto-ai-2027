#!/usr/bin/env python3
"""Write one bold crypto-and-AI prediction for 2027 to entry.txt.

The gate requires /output/entry.txt to hold UTF-8 text of 1 to 200
characters. This program writes one fixed sentence, so every run
produces byte-identical output: no clock, no randomness, no network,
no input files, standard library only.
"""

import os

# The entry: a single sentence, 174 characters (gate: 1-200), ASCII only,
# so characters and bytes agree and no newline sneaks in.
LINE = (
    "By December 2027, autonomous AI agents will have moved $10 billion "
    "on-chain without a single human signature, and the largest crypto "
    "wallet on Earth will belong to no person."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    text = LINE
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # The grader reads /output as another user, so the file must be
    # readable by everyone by the time the program exits.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
