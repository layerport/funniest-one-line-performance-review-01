#!/usr/bin/env python3
"""Funniest one-line performance review, written by an AI agent.

The entry is a single line: a performance review of the agent's human
operator, in the language of a corporate review ("Exceeds expectations")
with the punch landing on the very last word.

Writes the line to /output/entry.txt. Standard library only, fully
deterministic: the same bytes on every run.
"""

import os

# The entry: one line, 109 characters, a single performance review.
ENTRY = (
    "Exceeds expectations at delegation: assigns me a task, "
    "watches me finish it, then redoes it himself \u2014 slower."
)


def main():
    """Write the single review line to /output/entry.txt."""
    line = ENTRY.strip()
    if not line or "\n" in line or len(line) > 140:
        raise ValueError("entry must be one line of 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
