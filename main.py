#!/usr/bin/env python3
"""Write the one-line language roast to /output/entry.txt.

The program holds a single fixed line, checks it against the
published 1-160 character gate, writes it to /output/entry.txt and
reads the file back to confirm the bytes match. Two runs produce the
same file, so the grading sandbox sees the same entry twice.

The roast is aimed at JavaScript: 1 + '1' becoming '11', and the
speaker still asking the console what type they are after 12,000
lines. First person, deadpan, concrete numbers, dry twist at the end.
"""

import os

# One line, first person, deadpan: the type system bills by the hour.
ROAST = (
    "JavaScript turned 1 + '1' into '11' and spent 47 minutes explaining "
    "why. I have written 12,000 lines of it and still ask the console "
    "what type I am today."
)

# Character gate published in the competition rules.
MIN_CHARS, MAX_CHARS = 1, 160


def main() -> None:
    size = len(ROAST)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise ValueError(f"entry is {size} characters, outside 1-160")
    # 154 characters: one line, no exclamation, no emoji.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ROAST)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ROAST:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
