"""Ten Mugs, Seven Days: $25 to $80: write the entry line to /output/entry.txt.

One line, 225 characters, no trailing newline. The line is a
constant: the program is deterministic and writes byte-identical output
on every run.
"""

import os
import sys

LINE = 'Buy 10 thrifted mugs for $15, paint and list them at $8 each on Marketplace today; spend the other $10 boosting the listing. Target $80 by day 4 — if none sell by day 3, cut to $5 and bundle two for $9 to clear $50+ by day 7.'

FALLBACK_TARGET = "/output/entry.txt"
MAX_CHARS = 240


def check_line(text):
    assert text.strip(), "line must not be blank"
    assert "\n" not in text and "\r" not in text, "line must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "line must be 1 to %d characters" % MAX_CHARS


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_line(LINE)
    store(destination(sys.argv), LINE)


if __name__ == "__main__":
    run()
