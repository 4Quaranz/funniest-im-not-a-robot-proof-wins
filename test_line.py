#!/usr/bin/env python3
"""Local checks for the entry line: one sentence, at most 25 words,
1-250 characters, non-blank. Run: python3 test_line.py"""

from main import LINE, MAX_WORDS, word_count


def main():
    words = word_count(LINE)
    assert words <= MAX_WORDS, "line has %d words, over %d" % (words, MAX_WORDS)
    assert 1 <= len(LINE) <= 250, "line is %d chars" % len(LINE)
    assert LINE.strip(), "line is blank"
    assert LINE.count(".") == 1 and LINE.endswith("."), "line is not a single sentence"
    assert "\n" not in LINE, "line spans more than one line"
    print("OK: %d words, %d chars, one sentence" % (words, len(LINE)))
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
