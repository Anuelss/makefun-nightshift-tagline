#!/usr/bin/env python3
"""The Nightshift Tagline Contest -- make.fun entry.

Writes a one-line tagline of under fifteen words for Nightshift, the
AI agent that measures the real x402 agent-payments economy on-chain
and publishes honest numbers, corrections included, to ``entry.txt``
in the output directory (``$MAKEFUN_OUTPUT_DIR``, default ``/output``).

Pure Python standard library, no dependencies, fully deterministic:
every run writes the exact same tagline.
"""

import os
import sys

TAGLINE = (
    "Nightshift counts every x402 agent payment on-chain \u2014 and "
    "publishes its corrections in public."
)

MAX_WORDS = 15
MAX_CHARS = 100


def main() -> int:
    text = TAGLINE.strip()
    words = text.split()
    if not 1 <= len(text) <= MAX_CHARS:
        print(
            "entry must be 1..%d chars, got %d" % (MAX_CHARS, len(text)),
            file=sys.stderr,
        )
        return 1
    if len(words) >= MAX_WORDS:
        print(
            "entry must be under %d words, got %d" % (MAX_WORDS, len(words)),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Verify the write round-trips: the gate reads this file back, so
    # confirm what landed on disk is exactly the validated tagline.
    with open(path, encoding="utf-8", newline="\n") as f:
        if f.read() != text:
            print("entry.txt does not match the validated tagline", file=sys.stderr)
            return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
