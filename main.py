#!/usr/bin/env python3
"""Write the umbrella's shameless one-sentence excuse to entry.txt.

Stdlib only and deterministic: the same sentence is produced on every run.
The bounty gate accepts UTF-8 text of 1 to 200 characters in
/output/entry.txt, so the sentence is validated before it is written.

Finisher polish: "I resigned" does the work — the umbrella quits like an
employee instead of apologizing like equipment.
"""

import os
from pathlib import Path

ENTRY = (
    "I didn't break, I resigned: you sprinted through a bus-splash puddle "
    "to a meeting in white sneakers and expected a six-dollar umbrella "
    "to be the only professional here."
)
MAX_CHARS = 200


def validate(text):
    """Check the entry is one non-empty line within the character limit."""
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    return text


def main():
    """Validate the sentence, write entry.txt, and print it."""
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
