#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes the plant's one-line performance review of its caretaker to
/output/entry.txt (1-199 characters, per the bounty gate).
"""

import os

LINE = (
    "Q4 review: waters on vibes, not schedule; light is a rumor; "
    "growth stalled. Morale: still photosynthesizing. "
    "Two stars \u2014 I'd re-pot elsewhere if I had legs."
)


def main() -> None:
    # The review is framed as a quarterly performance review: the plant
    # is the reviewer, the human is the employee under review. Every
    # clause is a specific, fresh complaint (vibes-based watering,
    # rumoured light, stalled growth) and the punchline lands last.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
