#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan: one line, at most 150 characters."""

import os

LINE = 'When the Wi-Fi dies, we deal the emergency cards and finally learn which of us was only pretending to know how to shuffle.'
MAX_CHARS = 150


def validate(line):
    assert line == line.strip()
    assert "\n" not in line and "\r" not in line
    assert "  " not in line, "no double spaces"
    assert all(word.strip(".,:;!?") for word in line.split()), "no empty words"
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return len(line)


def main():
    validate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
