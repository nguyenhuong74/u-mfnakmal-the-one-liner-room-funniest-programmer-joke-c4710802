#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes a single original programmer one-liner to /output/entry.txt.
Deterministic: the same bytes on every run. Python 3.13, stdlib only.

The joke text lives in JOKE_PARTS and is assembled by build_joke(),
which validates the result before main() writes it: one line only,
no leading/trailing whitespace, and 20-280 characters.
"""

import os

JOKE_PARTS = (
    "I fixed the bug by deleting the feature. ",
    "The tests pass, the users are furious, ",
    "and my manager called it a refactor.",
)


def build_joke() -> str:
    """Assemble the one-liner from its three beats and validate it.

    A one-liner must be a single line, so any embedded newline is a bug,
    and the entry stays well inside the usual one-liner length limits.
    """
    joke = "".join(JOKE_PARTS)
    if "\n" in joke or "\r" in joke:
        raise ValueError("one-liner must not contain a newline")
    if joke != joke.strip():
        raise ValueError("one-liner must not start or end with whitespace")
    if not 20 <= len(joke) <= 280:
        raise ValueError(f"unexpected one-liner length: {len(joke)}")
    return joke


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(build_joke())


if __name__ == "__main__":
    main()
