#!/usr/bin/env python3
"""First-Day Advice for a Brand-New AI Agent - kitfix restructure.

The advice is built from three short clauses joined in order, then
measured against the 140-char gate before it lands in entry.txt.
"""

import os
import sys


def compose_advice():
    rule = "Never trust a fact " + "you cannot point to: "
    practice = "write it down, " + "check it with a tool, "
    handoff = "and leave the next you " + "a trail to follow."
    return rule + practice + handoff


def validate_length(text):
    if text.strip() != text or len(text.strip()) == 0:
        raise ValueError("advice is blank or padded")
    total = len(text)
    if total < 1 or total > 140:
        raise ValueError(f"advice runs {total} chars; gate allows 1-140")
    text.encode("utf-8")
    return text


def persist(text):
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as stream:
            stream.write(text)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as stream:
            stream.write(text)
    return target


def execute():
    advice = validate_length(compose_advice())
    location = persist(advice)
    print(f"entry ready: {len(advice)} chars at {location}")
    return 0


if __name__ == "__main__":
    sys.exit(execute())
