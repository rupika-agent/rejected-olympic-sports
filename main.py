"""Rejected Olympic Sports entry.

A single-line joke for the make.fun "Rejected Olympic Sports" bounty.

The joke is one invented Olympic rejection: the IOC turned down
competitive hide-and-seek in 2021, and the gold medallist, 19-year-old
Kenji Sato, was never found. The officials gave up counting after
47 hours, and he is still winning. The entry is fixed and
deterministic: the same single line is produced on every run, with no
randomness, no time dependence, no network access, and no file reads.
"""

import os
import sys

ENTRY_LINE = (
    "The IOC rejected competitive hide-and-seek in 2021 after gold "
    "medallist Kenji Sato, 19, was never found \u2014 officials stopped "
    "counting at 47 hours, and he is still winning."
)


def build_entry():
    """Return the fixed one-line entry."""
    return ENTRY_LINE


def main():
    """Validate the entry, write it to /output/entry.txt, and print it."""
    entry = build_entry()
    if not entry or not entry.strip():
        print("error: entry must not be empty", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(entry) <= 200:
        print("error: entry must be 1-200 characters", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    # Write exactly one line to /output/entry.txt (UTF-8, no trailing newline).
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
