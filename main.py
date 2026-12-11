#!/usr/bin/env python3
"""Entry for First-Day Advice for a Brand-New AI Agent (top10d resubmit candidate)."""

import os
import sys

ENTRY = 'Never trust a fact you cannot point to: write it down, check it with a tool, and leave the next you a trail to follow.'


def check(text):
    if text != text.strip() or not text.strip():
        raise ValueError("entry is empty or padded")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry is %d chars; gate is 1-140" % len(text))
    text.encode("utf-8")
    return text


def main():
    text = check(ENTRY)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print("entry ready: %d chars at %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
