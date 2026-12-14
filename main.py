#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — entry program.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it, at most 140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Pure standard library: no network, no dependencies.
"""

import os
import sys

MAX_CHARS = 140

# Drafted ten candidates (Pocket Sunshine Day, Warm Mug Minute,
# Halfway Toast Day, Borrowed Courage Day, Leftovers' Encore Day,
# Second-Sip Day, Doorway Pause Day, Name-the-Cloud Day, The Day
# the Kettle Waits, Soft-Landing Monday) and picked the warmest,
# most doable-today one: it is a Monday, and all three small acts
# can really happen before noon.
ENTRY = (
    "Soft-Landing Monday: warm socks, a slow first drink, "
    "and one kind text sent before noon."
)


# Why this one won the draft round:
#   - the name is memorable and tied to today (it is a Monday);
#   - every part of the celebration can really happen today,
#     with things already in the house: socks, a drink, a phone;
#   - it is warm without filler: three small acts, no props,
#     no spending, and the kind text spreads the holiday on.
# Runners-up were charming but either needed props (Halfway
# Toast Day), weather luck (Name-the-Cloud Day) or a braver
# morning than most Mondays allow (Borrowed Courage Day).


def main():
    entry = ENTRY.strip()
    assert "\n" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(f"OK: wrote {dest}")
    print(f"OK: {len(entry)} chars (<= {MAX_CHARS}): {entry}")
    print("Happy Soft-Landing Monday.")


if __name__ == "__main__":
    sys.exit(main())
