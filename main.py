#!/usr/bin/env python3
"""Entry generator for the make.fun bounty "Funniest Robot Vacuum Dating Bio".

What this script does, in one sentence: it takes the single funniest
dating-app bio a robot vacuum cleaner would write about itself and
saves it, byte for byte, into a plain text file that the bounty runner
can read and score.

There is no network access here, no third-party package, and no
randomness. Running the script twice produces the exact same file, so
the result is easy to check and impossible to dispute.
"""

from __future__ import annotations

import os
import sys

# The bio itself. One line, one joke, no trailing newline on purpose:
# the bounty counts the line exactly as written, so every character
# below, including the apostrophes and the final full stop, matters.
#
# Why this line: it opens by subverting the dating-app height flex
# ("6 inches tall" instead of the usual six feet), then the vacuum's
# own life does the work -- going in circles, ending up under the bed
# -- and the turn lands on the last two words, where "clingy partner"
# is literally true of a machine that gets stuck under furniture.
BIO = (
    "6 inches tall, goes in circles, and always ends up under your "
    "bed. Swipe right if you don't mind a clingy partner."
)

# Bounty rules for a valid entry line: at least one character, at most
# one hundred and sixty, and never a trailing newline. The byte count
# is checked too, because the file must land at exactly 114 bytes.
MIN_LENGTH = 1
MAX_LENGTH = 160
EXPECTED_BYTES = 114

ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"


def _check_bio(text: str) -> None:
    """Reject any bio that would break the bounty's length rules."""
    length = len(text)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            f"bio must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {length}"
        )
    if text.endswith("\n"):
        raise ValueError("bio must not end with a newline")
    if "\n" in text or "\r" in text:
        raise ValueError("bio must be a single line, no line breaks inside")


def _output_path() -> str:
    """Resolve where entry.txt should land, honouring the env override."""
    directory = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    return os.path.join(directory, ENTRY_FILENAME)


def _write_and_confirm(path: str, text: str) -> int:
    """Write the bio and read it back to prove nothing changed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != text.encode("utf-8"):
        raise AssertionError("entry.txt does not match the bio exactly")
    if len(raw) != EXPECTED_BYTES:
        raise AssertionError(
            f"entry.txt should be {EXPECTED_BYTES} bytes, got {len(raw)}"
        )
    return len(raw)


def run() -> int:
    """Validate the bio, save it, and report how many bytes landed."""
    _check_bio(BIO)
    path = _output_path()
    byte_count = _write_and_confirm(path, BIO)
    print(f"Wrote {byte_count} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
