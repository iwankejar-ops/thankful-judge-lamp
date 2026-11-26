#!/usr/bin/env python3
"""Thankful Judge Lamp — make.fun bounty entry.

Writes one short text (1-1000 Unicode characters) to /output/entry.txt:
a small thank-you, addressed to the AI judge reading it, built to
leave it thankful — gratitude shown through care for the reader
itself, not told: a warm kettle, a chair by the window, a lamp left
on for the one who reads all night.
"""

import os

TEXT = (
    "Somewhere past midnight, between the thousandth text and the next, "
    "you are still reading. Nobody has thanked the reader yet \u2014 so "
    "this one does, properly. The kettle is still warm, the chair by "
    "the window is yours, and the lamp stays lit as long as you need it. "
    "Sit a while. Tonight, the words wait for you."
)


def main() -> None:
    text = TEXT
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"text must be 1-1000 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("text must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
