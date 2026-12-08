#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line review of its caretaker to /output/entry.txt.
"""

import os

LINE = "Two stars. Great light, but he keeps introducing me as 'low maintenance' in front of guests who can see me."

def main():
    # The gate requires 1-199 characters of non-whitespace text; guard it here
    # so a future edit to LINE can never silently produce an invalid entry.
    assert 1 <= len(LINE) <= 199, "review line must be 1-199 characters"
    assert LINE.strip(), "review line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
