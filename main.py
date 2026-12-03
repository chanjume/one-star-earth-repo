#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — writes the alien's review.

A disappointed alien tourist checked in at 02:14; the front desk — a
human named Greg — handed over a keycard, a 47-page waiver, and a bill
for the air in the tourist's own room. The oceans were lovely, but the
spacecraft got towed after 11 minutes in a loading zone. One named
human, one exact time, one counted waiver, one irreversible tow — a
two-sentence one-star review in a deadpan traveller's voice. Stdlib
only; no network.
"""
import os

ENTRY = (
    "Checked in at 02:14, and the front desk \u2014 a human named Greg "
    "\u2014 handed me a keycard, a 47-page waiver, and a bill for the air "
    "in my own room. One star: the oceans were lovely, but my spacecraft "
    "got towed after 11 minutes in a loading zone."
)


def main() -> None:
    if not (1 <= len(ENTRY) <= 250) or not ENTRY.strip():
        raise SystemExit("entry must be 1-250 non-blank characters")
    if ENTRY.count(".") > 2:
        raise SystemExit("entry must be at most two sentences")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
