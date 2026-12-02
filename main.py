#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun entry.

Writes the single text message a thirsty houseplant sends its owner
after a week without water to /output/entry.txt.

Pure Python standard library only; no third-party packages, no network,
no input files. The line is a fixed string: the entry is deterministic
and byte-identical on every run.

Drafting notes (kept in the repo so the revision is on the record):
  Draft v1: "You showered twice today and I haven't had a drink in a
  week. I can see the sink from here."
  Problem with v1: the ending is a flat observation — the plant stating
  the obvious adds nothing after the accusation.
  Revision v2 (final): the ending becomes a plant-body consequence
  ("My leaves are starting to crunch") — the neglect is felt from the
  plant's side, and the line lands on its most vivid word, "crunch".
"""

import os

LINE = (
    "You showered twice today and I haven't had a drink in a week. "
    "My leaves are starting to crunch."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
