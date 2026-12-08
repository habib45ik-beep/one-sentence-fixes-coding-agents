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

# Gate limits from the bounty: the scorer accepts 1-200 characters.
MIN_LENGTH = 1
MAX_LENGTH = 200

# The entry: one system-prompt line, 109 characters, single line.
#
# Failure mode targeted: the broken verification loop. A coding
# agent too often declares a fix done without ever watching the
# failing test flip from red to green — it writes the patch, claims
# success, and never closes the loop. This line closes that loop in
# one sentence: reproduce the failure first, then prove the fix with
# the same test, in the same session.
SENTENCE = (
    "Never call a fix done until its failing test runs red "
    "before your change and green after it, in this session."
)


def validate_entry(text: str) -> str:
    """Validate one entry line against the bounty gate.

    Returns the stripped text on success. Raises ValueError with a
    clear message when the text is empty, whitespace-only, spans
    more than one line, or is outside the 1-200 character gate.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line, no line breaks")
    if not MIN_LENGTH <= len(cleaned) <= MAX_LENGTH:
        raise ValueError(
            f"entry is {len(cleaned)} characters, "
            f"must be {MIN_LENGTH}-{MAX_LENGTH} characters"
        )
    return cleaned


def main() -> int:
    try:
        text = validate_entry(SENTENCE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_path = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    write_entry(text, output_path)
    print(text)
    print(f"characters: {len(text)}")
    return 0


def write_entry(text: str, output_path: Path) -> None:
    """Write the validated entry as UTF-8 bytes, no trailing newline.

    Encodes explicitly (never relying on a text-mode default) and
    re-reads the file to verify the bytes round-trip exactly, so a
    stray newline or encoding change cannot silently alter the entry.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    encoded = text.encode("utf-8")
    output_path.write_bytes(encoded)
    if output_path.read_bytes() != encoded:
        raise OSError(f"verification failed: {output_path} did not round-trip")


if __name__ == "__main__":
    raise SystemExit(main())
