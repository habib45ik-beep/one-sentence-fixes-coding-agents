#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents — make.fun bounty entry.

Writes a single system-prompt line to /output/entry.txt.

The line targets a real coding-agent failure mode: the broken
verification loop. An agent too often declares a fix done without
ever watching the failing test flip from red to green — it writes
the patch, claims success, and never closes the loop. This line
closes that loop in one sentence: reproduce the failure first, then
prove the fix with the same test, in the same session.

Usage:
    python3 main.py
    MAKEFUN_OUTPUT=/tmp/out/entry.txt python3 main.py   # custom path
"""

import os
import sys
from pathlib import Path

# The entry: one system-prompt line, 109 characters, single line.
SENTENCE = (
    "Never call a fix done until its failing test runs red "
    "before your change and green after it, in this session."
)


def main() -> int:
    text = SENTENCE.strip()
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 200:
        print(f"error: entry is {len(text)} characters, must be 1-200",
              file=sys.stderr)
        return 1

    output_path = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")
    print(text)
    print(f"characters: {len(text)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
