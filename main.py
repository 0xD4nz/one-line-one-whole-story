#!/usr/bin/env python3
"""One Line, One Whole Story.

Writes a single line holding a complete tiny story -- a character, a
change, and an ending that makes the earlier words mean more -- to
/output/entry.txt.
"""

import os

ENTRY = (
    "For nine years Mara wrote 11,842 parking tickets and never once got one "
    "herself, until the yellow envelope on her own windshield at 6:03 a.m. "
    "\u2014 and she smiled, because after 11,842 warnings, somebody had finally "
    "noticed her."
)


def main() -> None:
    line = ENTRY.strip()
    # Gate: 1 to 240 characters, not only white space, exactly one line.
    assert 1 <= len(line) <= 240, f"entry is {len(line)} chars, must be 1-240"
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
