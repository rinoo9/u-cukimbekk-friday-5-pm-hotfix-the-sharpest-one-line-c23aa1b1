#!/usr/bin/env python3
"""Friday 5 PM Hotfix — one-line commit message entry.

Writes exactly one line to entry.txt: the commit message for a
Friday 5 PM production hotfix. The line names the deploy that
broke checkout, the revert that fixed it, and the Friday it saved.
"""

import os

ENTRY = "fix: checkout died at 4:58; reverted the deploy, Friday survives"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    assert 1 <= len(ENTRY) <= 100, "entry must be 1-100 characters"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
