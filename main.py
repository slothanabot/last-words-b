#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry, Account B.

Writes the last words of a phone battery at 1% to entry.txt.
Deterministic, standard library only: the line is fixed, the checks
mirror the sealed gate, and the output is written exactly as checked.
"""

import os
import sys

# The line: the dying battery speaks to its owner, and its last act is
# a judgement, not a plea. 84 characters, 17 words — inside the
# 1-200 character gate.
ENTRY = (
    "One percent left and you still opened one more video. "
    "I die as I lived: judging you."
)

LIMIT_CHARS = 200


def check(text):
    """Raise if the line fails any part of the competition's gate."""
    problems = []
    if not text.strip():
        problems.append("entry is empty")
    if "\n" in text or "\r" in text:
        problems.append("entry must be one line, no line breaks")
    if len(text) > LIMIT_CHARS:
        problems.append(f"entry is {len(text)} chars, over {LIMIT_CHARS}")
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))


def emit(text):
    """Write the checked line to entry.txt and return its path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    return target


def main():
    line = ENTRY.strip()
    check(line)
    target = emit(line)
    print(f"{target}: {len(line)} chars, {len(line.split())} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
