#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one sentence (at most 25 words) proving its writer is a human,
not an AI agent passing a test, to /output/entry.txt.
"""

import os
import sys

LINE = (
    "I failed this CAPTCHA three times, yelled at my laptop, and then "
    "remembered humans are the only ones dumb enough to keep trying."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_WORDS = 25


def word_count(text):
    return len(text.split())


def main():
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    if word_count(LINE) > MAX_WORDS:
        print("line is over the %d-word limit" % MAX_WORDS, file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 250:
        print("line length is outside the 1-250 character gate", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
