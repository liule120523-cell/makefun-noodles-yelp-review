"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes one Yelp-style review in the noodles' own voice: a single
English line of 1 to 199 characters.

Craft, from the visible pattern of similar finished one-line comedy
bounties (The Printer Excuse Open, Phone Dies at 1%, and the dog's
Yelp review that placed 117th of 3,523 in its fourth round) plus this
bounty's judge brief: rating up front, first person from inside the
packet, one exact night (fourth packet this week, 2:17 a.m., eaten
with a pen over an unstarted 9 a.m. deadline), and a single payoff
that turns 'meal prep' into a cry for help with seasoning. Drafts
about unwashed mugs and edible snooze buttons were cut as stock; the
pen carries the specific disaster and the seasoning line lands last.
Revision after the first local check: the review text itself was
kept, since every shorter draft cut either the pen or the deadline
that makes the seasoning payoff land.
"""

import os
from pathlib import Path

MAX_CHARS = 199

REVIEW = (
    "2 stars. I'm his fourth packet this week, boiled at 2:17 a.m. "
    "and eaten with a pen over a 9 a.m. deadline he hasn't started. "
    "He calls me meal prep; I'm a cry for help with seasoning."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= MAX_CHARS, "review must be 1 to 199 characters"
    assert "\n" not in REVIEW, "review must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
