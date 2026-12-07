#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutal, specific roast of a messy codebase to
/output/entry.txt — one line, under 180 characters, no filler.
"""

import os

ROAST = (
    "Someone resolved a merge conflict by shipping both "
    "<<<<<<< HEAD and >>>>>>> feature/rewrite, "
    "and it's been in production since March."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
