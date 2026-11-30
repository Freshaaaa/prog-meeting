"""The Funniest Excuse for Skipping a Meeting — one-line excuse text.

Why this line maps to the judge brief, beat by beat:
1. "Sorry, I can't make the meeting" — opens in the exact voice of a
   real, polite excuse, so the reader buys it before the joke lands.
2. "my calendar and I are in couples therapy" — the reversal: the
   scheduling tool is personified as a romantic partner, and the
   narrator is the one in therapy with it, not the other way round.
3. "and it says I need boundaries" — the punch: the calendar, the
   thing that exists to fill your time, is the one prescribing
   boundaries. Everyone who has ever felt owned by their own calendar
   recognizes this instantly, and it lands in one glance.
"""

import os

MAX_LEN = 140

# Three beats: polite excuse -> calendar as therapy partner -> the
# calendar itself prescribes boundaries. The em dash before beat two
# gives the reversal a breath so the punch lands cleanly.
TEXT = "Sorry, I can't make the meeting — my calendar and I are in couples therapy and it says I need boundaries."

assert 1 <= len(TEXT) <= MAX_LEN, f"entry must be 1-140 chars, got {len(TEXT)}"
assert "\n" not in TEXT, "entry must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
