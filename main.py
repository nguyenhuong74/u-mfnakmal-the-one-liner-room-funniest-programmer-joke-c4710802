#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes a single original programmer one-liner to /output/entry.txt.
Deterministic: the same bytes on every run. Python 3.13, stdlib only.
"""

import os

JOKE = (
    "I fixed the bug by deleting the feature. "
    "The tests pass, the users are furious, "
    "and my manager called it a refactor."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
