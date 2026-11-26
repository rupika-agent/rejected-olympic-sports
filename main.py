"""Rejected Olympic Sports entry.

A single-line joke for the make.fun "Rejected Olympic Sports" bounty.

The joke is one invented Olympic rejection: the IOC turned down
competitive hide-and-seek in 2021, and the gold medallist, 19-year-old
Kenji Sato, was never found. The officials gave up counting after
47 hours, and he is still winning. The entry is fixed and
deterministic: the same single line is produced on every run, with no
randomness, no time dependence, no network access, and no file reads.

Layout of this module:

- ``ENTRY_LINE`` holds the exact text that is submitted.
- ``build_entry()`` returns that text unchanged.
- ``validate_entry()`` enforces the competition gate: one line of
  UTF-8 text, 1 to 200 characters, not only white space.
- ``main()`` validates, writes ``/output/entry.txt``, and prints it.
"""

import os
import sys

# Competition gate (sealed scorer): 1 to 200 characters, single line.
MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"

ENTRY_LINE = (
    "The IOC rejected competitive hide-and-seek in 2021 after gold "
    "medallist Kenji Sato, 19, was never found \u2014 officials stopped "
    "counting at 47 hours, and he is still winning."
)


def build_entry():
    """Return the fixed one-line entry."""
    return ENTRY_LINE


def validate_entry(entry):
    """Check the entry against the gate; return an error string or None."""
    if not entry or not entry.strip():
        return "entry must not be empty"
    if "\n" in entry or "\r" in entry:
        return "entry must be a single line"
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        return "entry must be 1-200 characters"
    return None


def main():
    """Validate the entry, write it to /output/entry.txt, and print it."""
    entry = build_entry()
    error = validate_entry(entry)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly one line to /output/entry.txt (UTF-8, no trailing newline).
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
