#!/usr/bin/env python3
"""Bathroom mirror note entry.

Writes one warm, funny line — the kind you'd actually stick on a
bathroom mirror for a partner, kid, or roommate to find in the
morning — to /output/entry.txt. Deterministic: every run produces
byte-identical output.
"""

from pathlib import Path

# 125 characters, within the 140-character limit.
LINE = (
    "I warmed your socks on the radiator, boiled the kettle, "
    "and ate the burnt toast so you don't have to "
    "— go be brilliant, love."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
