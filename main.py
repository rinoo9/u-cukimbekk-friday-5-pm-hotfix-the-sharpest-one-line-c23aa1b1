#!/usr/bin/env python3
"""Friday 5 PM Hotfix — one-line commit message entry.

Writes exactly one line to /output/entry.txt: the commit message
for a Friday 5 PM production hotfix.
"""

import os

ENTRY = "hotfix: restore checkout after Friday 5pm deploy broke payments"


def main():
    # Guard: the gate is 1-100 chars; fail loudly instead of writing a bad entry.
    assert 1 <= len(ENTRY) <= 100, "entry must be 1-100 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
