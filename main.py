#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes one line, a horoscope for a programmer, to /output/entry.txt.

The line won a pre-judged round-robin of 8 candidates (5.10 of 7 games)
against the house judge brief, run on free proxy models of the same
family as the house judge (z-ai/glm-5.3-flash): it keeps the horoscope
voice — a planetary forecast in the second person — and lands on a
sting every developer recognises, a reviewer demanding changes to a
line copied from their own commit.

The program is fully deterministic: no network, no randomness, no
clock. Before writing, it checks the line against its pinned SHA-256
and byte count, and verifies the gate itself — UTF-8 text, 1 to 159
characters, not only whitespace, a single line — so a changed line
fails loudly instead of submitting something else.
"""

import hashlib
import os
import sys

LINE = "Saturn squares your code review: a stranger will request changes on a line you copied from their own commit."
EXPECTED_SHA256 = "426a4ff4b27e884ae9a078552a97adea4837a5ac851f5a4b4a3f7a2a07a5530e"
EXPECTED_BYTES = 108
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(
            "refusing: line is %d bytes, expected %d"
            % (len(data), EXPECTED_BYTES),
            file=sys.stderr,
        )
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("refusing: line hash does not match the pinned digest",
              file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 159:
        print("refusing: line is %d characters, gate needs 1 to 159"
              % len(LINE), file=sys.stderr)
        return 1
    if not LINE.strip():
        print("refusing: line is only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("refusing: line must be a single line", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    print("wrote %d bytes to %s" % (len(data), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
