#!/usr/bin/env python3
"""Emit one Friday force-push excuse.

The competition gate is a single line of 1-200 characters in
``entry.txt``. This script keeps that contract explicit and writes
only that file, using nothing outside the standard library.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Yes, I force-pushed to main Friday at 4:58 p.m.; history is "
    "written by the victor, and Dave has the on-call phone this weekend."
)


def output_directory() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    return Path(os.environ.get("OUTPUT_DIR") or "/output")


def main() -> None:
    line = EXCUSE.strip()
    if not line:
        raise SystemExit("excuse must not be empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be a single line")
    if len(line) > 200:
        raise SystemExit("excuse must be at most 200 characters")

    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
