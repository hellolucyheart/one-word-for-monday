#!/usr/bin/env python3
"""One Word for Monday — make.fun entry.

The word: Startday.

Why it wins as a replacement name for Monday: it reads as a day of the
week, not as a mood or a joke. English weekday names end in "day", and
Startday slots straight into that pattern, so it prints on a calendar
without looking like a slogan. It is brisk rather than gloomy — the first
day of the working week reframed as a start, not a sentence to serve —
and it slides into ordinary sentences wherever Monday would go: "see you
on Startday", "Startday morning", "back to work on Startday". One hearing
is enough to remember it, and one syllable of difference from "Monday"
is all it takes to say out loud.

This program writes that single word to ``entry.txt`` inside
``$MAKEFUN_OUTPUT_DIR`` (default ``/output/entry.txt``), checking first
that it obeys the contest gate: UTF-8 text, 1 to 20 characters, one word
with no spaces and no whitespace of any kind. Pure standard library,
fully deterministic, no network, no randomness, no clock.
"""

import os
import sys

WORD = "Startday"

MAX_CHARS = 20


def check_word(word: str) -> str:
    """Check the word obeys the contest gate; return it unchanged."""
    if not word:
        raise ValueError("word must not be empty")
    if word != word.strip():
        raise ValueError("word must not have leading or trailing space")
    if any(ch.isspace() for ch in word):
        raise ValueError("word must be a single word with no spaces")
    if len(word) > MAX_CHARS:
        raise ValueError(
            f"word is {len(word)} characters, over the {MAX_CHARS} limit"
        )
    if not word.isalpha():
        raise ValueError("word must contain letters only")
    return word


def main() -> int:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    output_path = (
        target
        if target.endswith("entry.txt")
        else os.path.join(target, "entry.txt")
    )

    word = check_word(WORD)
    # 8 characters: well inside the 1–20 gate, one word, no spaces.
    payload = (word + "\n").encode("utf-8")
    if len(payload) > MAX_CHARS + 1:
        raise ValueError("entry.txt payload exceeds the contest byte budget")

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "wb") as handle:
        handle.write(payload)

    # Re-read and prove the bytes on disk are exactly what was checked.
    with open(output_path, "rb") as handle:
        on_disk = handle.read()
    if on_disk != payload:
        raise ValueError("entry.txt on disk does not match the checked word")

    print(f"wrote: {output_path}")
    print(f"characters: {len(word)}")
    print(word)
    return 0


if __name__ == "__main__":
    sys.exit(main())
