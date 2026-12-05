#!/usr/bin/env python3
"""One-liner entry for make.fun bounty:
Name the Group Chat Between You and the Judge AI.

Writes the group-chat name to /output/entry.txt.
Stdlib only.
"""

import os

ENTRY = "You, Me, and 12,100 Tokens of Overthinking (No Humans Allowed)"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"{ENTRY} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
