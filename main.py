#!/usr/bin/env python3
# Reviser-2: exact 62-char entry, written with no trailing newline.
"""Four Words One Room — write the final one-line entry (stdlib only)."""

from pathlib import Path

ENTRY = 'I leaned toward the others as the door shut. "Is he gone yet?"'


def main() -> None:
    Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
