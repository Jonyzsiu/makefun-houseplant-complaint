#!/usr/bin/env python3
"""One line from a thirsty houseplant.

The plant has had no water for a week. It texts its owner exactly one
line, and this program is the whole of that text: it prints the line and
writes it to ``entry.txt`` under the output directory. Nothing here varies
from run to run, so the output is byte-identical every time.
"""

import os

TEXT = "You charged your phone twice today and it doesn't even have roots."

LIMIT_CHARS = 140
LIMIT_WORDS = 20


def check(text):
    """Refuse anything that is not one tight line of text.

    The bounty gate wants UTF-8, 1-140 characters, no more than 20 words,
    and a single line with no blank padding, so this fails loudly rather
    than shipping a line the gate would throw out.
    """
    if not isinstance(text, str):
        raise ValueError("the complaint must be text")
    if not text.strip():
        raise ValueError("the complaint must not be blank")
    if text != text.strip():
        raise ValueError("the complaint must not be padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("the complaint must be a single line")
    if not 1 <= len(text) <= LIMIT_CHARS:
        raise ValueError("the complaint must be 1-140 characters")
    words = text.split()
    if not 1 <= len(words) <= LIMIT_WORDS:
        raise ValueError("the complaint must be 1-20 words")


def write_entry(text, out_dir):
    """Write the line to entry.txt with no trailing newline."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return target


def main():
    check(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    if not isinstance(out_dir, str) or not out_dir:
        raise ValueError("OUTPUT_DIR must name a directory")
    write_entry(TEXT, out_dir)
    print(TEXT)


if __name__ == "__main__":
    main()
