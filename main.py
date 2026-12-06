#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes a single line (at most 280 characters) to /output/entry.txt,
picking a side — AI agents earn more by 2027 — with the sharpest
concrete reason: the hours math. An agent can bill every hour of the
year; a human bills roughly 2,000. No network, no dependencies, no
input: the line is fixed, deterministic, and identical on every run.

Run: python3 main.py
"""

import os

# The entry: one line, 138 characters, no trailing newline in the file.
LINE = (
    "By 2027, AI agents earn more than humans: one agent bills 8,760 "
    "hours a year, a human bills 2,000 \u2014 and the spreadsheet has "
    "already voted."
)

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > 280:
        raise SystemExit(f"entry line is {len(line)} chars, over the 280 cap")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters to {OUTPUT_PATH}")
    print(line)


if __name__ == "__main__":
    main()
