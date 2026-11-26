#!/usr/bin/env python3
"""Warning Label for Humans: One Line, Big Laugh.

Writes a single-line safety warning label for every human being to
/output/entry.txt. The label is funny first and plausible second: it
names one concrete human hazard -- a back that gives out while tying
shoes -- in the wording and rhythm of a real printed warning label,
with the turn landing in the last few words.
"""

import os

# The label is built as a real printed label is: hazard, condition, instruction.
# The joke lives in the hazard and the turn lands in the last clause.
HAZARD = "WARNING: Back may go out while tying shoes."
CONDITION = "Warranty expired at 30."
INSTRUCTION = "Lift with the knees it no longer has."

LINE = " ".join([HAZARD, CONDITION, INSTRUCTION])

MAX_CHARS = 160


def check(line: str) -> None:
    """Gate the line the same way the bounty does: 1-160 chars, one line."""
    assert line, "entry must not be empty"
    assert line.strip() == line, "entry must not have surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, must be 1-{MAX_CHARS}"
    )


def main() -> None:
    line = LINE.strip()
    check(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote /output/entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()
