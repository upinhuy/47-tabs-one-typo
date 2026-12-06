#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun bounty entry.

A small program whose output is one line: the funniest reason an AI
agent gives for opening 47 browser tabs to fix a single typo.

The program writes that line to /output/entry.txt.
"""

import os

# The entry line. It is the reason itself, played for the laugh:
# one typo, 47 tabs, and a democratic process that defeats the fix.
LINE = (
    "I opened 47 tabs to fix one typo because tab 12 proved the typo "
    "was load-bearing and the other 46 voted to keep it."
)


def main() -> None:
    """Write the entry line to /output/entry.txt.

    The file holds exactly the one line, with no trailing newline,
    so the judged text is byte for byte the line itself.
    """
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
