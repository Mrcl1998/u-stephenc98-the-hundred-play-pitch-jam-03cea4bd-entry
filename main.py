#!/usr/bin/env python3
"""Echo Cartographer — a game pitch for The Hundred-Play Pitch Jam.

Writes exactly four lines to /output/entry.txt:
  Name / Hook / Core loop / Why replay.
Pure standard library only.
"""

import os

ENTRY = (
    "Echo Cartographer\n"
    "You map a dungeon by shouting, and the walls shout back in lies.\n"
    "Shout to reveal the maze, then run the route before your echoes fade "
    "and the walls rearrange.\n"
    "Every shout reshuffles the maze, and each run deals a new lie-pattern "
    "to outsmart.\n"
)


def validate(text):
    """Check the entry gate: exactly 4 lines, <=120 words, <=800 chars."""
    lines = text.splitlines()
    assert len(lines) == 4, "expected 4 lines, got %d" % len(lines)
    assert all(line.strip() for line in lines), "blank line found"
    words = len(text.split())
    assert words <= 120, "too many words: %d" % words
    assert len(text) <= 800, "too many chars: %d" % len(text)
    return words, len(text)


def main():
    words, chars = validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d words, %d chars, 4 lines)" % (path, words, chars))


if __name__ == "__main__":
    main()
