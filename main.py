#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes the panel-winning one-sentence error message to the output file.

Standard library only. Deterministic: the same bytes on every run.
"""

import os
import re
import sys

ENTRY = (
    "ERR_SOCKS_MISSING: One sock could not be located in this load; "
    "the dryer has declined to comment on its whereabouts."
)

MAX_WORDS = 25
TERMINATORS = ".!?"


def validate(entry: str) -> None:
    """Validate the entry against the competition rules."""
    if not entry or not entry.strip():
        raise ValueError("entry is empty")
    # Must be valid UTF-8.
    entry.encode("utf-8")
    # Exactly one sentence: exactly one sentence-terminating character,
    # and it must be the final character.
    terminators = sum(1 for ch in entry if ch in TERMINATORS)
    if terminators != 1:
        raise ValueError(f"expected exactly one sentence, found {terminators} terminators")
    if entry[-1] not in TERMINATORS:
        raise ValueError("entry must end with a sentence terminator")
    # At most 25 words. Split on whitespace, as the judge counts words.
    words = entry.split(None)
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry has {len(words)} words, limit is {MAX_WORDS}")
    # Must contain a realistic error-code token: an uppercase token of
    # letters, digits and underscores (e.g. ERR_SOCKS_MISSING).
    if not re.search(r"\b[A-Z][A-Z0-9_]{2,}\b", entry):
        raise ValueError("entry has no realistic error-code token")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
