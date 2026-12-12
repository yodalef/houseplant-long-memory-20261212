#!/usr/bin/env python3
"""Writes the houseplant's note to the person who forgot the watering can.

The whole entry is the single line below; this script just checks it fits
the competition's length cap and drops it where the grader looks.
"""

import os
from pathlib import Path

# The note itself. Courtesy on the surface, score-keeping underneath:
# the plant remembers which day the neglect started and has quietly
# begun living off its own oldest leaf.
NOTE = (
    "No rush at all: since Tuesday I've been drinking my own oldest leaf, "
    "and it has been a perfectly adequate vintage."
)

CHARACTER_CAP = 200

# One line only: the plant says its piece and stops, the way it has
# stopped expecting the watering can on any particular schedule.


def main() -> None:
    if not 1 <= len(NOTE) <= CHARACTER_CAP:
        raise SystemExit(f"note is {len(NOTE)} characters, cap is {CHARACTER_CAP}")
    if "\n" in NOTE:
        raise SystemExit("the note must stay on one line")

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")
    print(f"wrote {len(NOTE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
