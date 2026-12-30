#!/usr/bin/env python3
"""Write one short comment back to a father's New Year letter.

The comment answers the letter directly: it was read twice, its
quiet wishes were heard, and the reply promises presence, not
just a holiday greeting.
"""

import os

ENTRY = (
    "Dad, I read your New Year letter twice: once for the wishes, "
    "once for what you didn't quite say. You asked for so little "
    "— health, time, us together. This year I'll call before I "
    "need something, and come home before I'm asked. Happy New "
    "Year. I heard you. I love you."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
