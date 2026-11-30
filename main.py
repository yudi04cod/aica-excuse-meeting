#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting (make.fun).

Writes exactly one line -- the funniest excuse for skipping a meeting --
to /output/entry.txt. Deterministic: the same bytes on every run.
"""

import os

EXCUSE = (
    "Can't make it \u2014 my cat sat on my keyboard, joined the meeting "
    "as me, and honestly she's more qualified."
)


def validate(line: str) -> str:
    """Gate check: one non-blank line, 1-140 chars, UTF-8."""
    text = line.strip()
    if not text:
        raise ValueError("excuse must not be blank")
    if len(text) > 140:
        raise ValueError(f"excuse is {len(text)} chars, over the 140 cap")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    text.encode("utf-8")
    return text


def main() -> None:
    line = validate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
