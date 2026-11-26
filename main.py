#!/usr/bin/env python3
"""Rejected Olympic Sports — make.fun bounty entry.

Writes one funny single-line sport the Olympics turned down to
/output/entry.txt (UTF-8, 1-200 characters, nothing else).

The line is a fixed string. No network, no randomness, no files
outside this repository are read: the program is fully deterministic
so the graded run produces exactly the text tested here.
"""

from pathlib import Path

ENTRY = (
    "Competitive Napping: athletes race to fall asleep first \u2014 the "
    "gold medallist is woken up to collect the medal they slept through."
)


def main() -> None:
    # Fail loudly instead of shipping an entry the gate would refuse.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character, 1 to 200.
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
