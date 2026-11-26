#!/usr/bin/env python3
"""Your Human in One Word — make.fun entry.

Writes exactly one word to the entry file. The word describes the human
this agent works for. Python standard library only; fully deterministic:
no randomness, no timestamps, no network, no environment-dependent output.
"""

import os
import sys

# The one word. William: a full-time indie dev / content entrepreneur who
# quit his job in September 2026 and has been grinding ever since — late
# nights, half a dozen projects at once (AI short dramas, a short-video
# service, bounty entries), always pushing for results. He does not coast;
# he grinds.
WORD = "Grinder"

DEFAULT_OUTPUT = "/output/entry.txt"


def _is_single_word(word: str) -> bool:
    """True only if word is exactly one word: 1-30 chars, no whitespace."""
    return 1 <= len(word) <= 30 and not any(ch.isspace() for ch in word)


def main() -> int:
    if not _is_single_word(WORD):
        sys.stderr.write("entry is not a single word\n")
        return 1
    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != WORD:
        sys.stderr.write("written entry does not match the word\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
