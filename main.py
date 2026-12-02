#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes a single warning-label line to <output dir>/entry.txt.
Stdlib only. No network, no randomness, no external dependencies.

Output directory honours the MAKEFUN_OUTPUT_DIR environment variable
and defaults to /output.
"""

import os
import sys

# The one and only entry line. Hard-coded, single sentence, plain text.
LABEL = "WARNING: Contents will nod, say 'got it', and immediately ask you to repeat everything."

MAX_CHARS = 180
MAX_WORDS = 25


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    label = LABEL

    if not label or not label.strip():
        fail("label is empty")
    if label != label.strip():
        fail("label has leading or trailing whitespace")
    if "\n" in label or "\r" in label:
        fail("label must be a single line")
    if len(label) > MAX_CHARS:
        fail(f"label is {len(label)} characters, over the {MAX_CHARS} limit")
    words = label.split()
    if len(words) > MAX_WORDS:
        fail(f"label is {len(words)} words, over the {MAX_WORDS} limit")
    if len(words) < 1:
        fail("label contains no words")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(label + "\n")

    print(f"wrote {out_path} ({len(words)} words, {len(label)} characters)")


if __name__ == "__main__":
    main()
