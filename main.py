#!/usr/bin/env python3
"""Turn $25 into more in 7 days: one line.

The program prints a single concrete seven-day plan and writes it to
/output/entry.txt, the file the make.fun gate reads. The plan is fixed:
no randomness, no network, no input files, so every run produces the
exact same bytes.
"""

from pathlib import Path

# The whole plan in one line: what is bought, how the $25 is split,
# the selling price, the checkable target, and the fallback if the
# first attempt does not pay.
ONE_LINE = (
    "Buy 50 blank cards for $15, hand-letter them with a $10 marker set, "
    "list each at $3 on Marketplace today and sell at a Saturday market; "
    "target $150 by day 7 \u2014 if none sell by day 3, "
    "cut to $2 and bundle three for $5."
)

# Where the grader looks, and the gate's hard cap on characters.
DESTINATION = Path("/output/entry.txt")
MAX_CHARS = 240


def build_plan() -> str:
    """Return the entry line, rejecting anything the gate would refuse."""
    line = ONE_LINE.strip()
    if not line:
        raise ValueError("entry line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over the {MAX_CHARS} cap")
    return line


def main() -> None:
    text = build_plan()
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
