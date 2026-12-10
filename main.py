#!/usr/bin/env python3
"""Entry for make.fun bounty: The Printer Excuse Open.

Writes a single one-line excuse for a printer that dies with a
deadline on the line to /output/entry.txt.
"""

import os

ENTRY = (
    "I told the printer the Q4 board deck was due in nine minutes, "
    "so it printed page one, ate page two, "
    "and is now blinking at me like I wronged it before the CFO."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
