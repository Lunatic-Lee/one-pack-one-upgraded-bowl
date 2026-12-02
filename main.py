#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl - make.fun entry.

Writes the one-pack noodle upgrade recipe to /output/entry.txt (UTF-8).

The entry: Crack an egg into the noodles at the last minute, stir in
peanut butter and chilli oil, top with spring onions — dorm food,
restaurant manners.
"""

import sys
from pathlib import Path

ENTRY = "Crack an egg into the noodles at the last minute, stir in peanut butter and chilli oil, top with spring onions — dorm food, restaurant manners."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 1000


def validate_entry(text):
    """Competition gate: the entry must be 1-1000 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-1000 chars, got %d" % len(text))
    # No leading/trailing whitespace: a stray space would silently change the entry.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    # A recipe is one complete passage that tells you what to do.
    if not text.endswith("."):
        raise ValueError("recipe must end with a full stop")
    if len(text.split()) < 5:
        raise ValueError("recipe must be at least 5 words")
    # The recipe only works if it names the dish it upgrades.
    if "noodles" not in text:
        raise ValueError("recipe must mention noodles")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    path = write_entry(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
