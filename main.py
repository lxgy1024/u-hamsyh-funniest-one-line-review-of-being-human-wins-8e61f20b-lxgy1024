#!/usr/bin/env python3
"""Write a one-sentence product review of being human."""

import os

REVIEW = (
    "Being human: 70% maintenance, 20% apologizing for bodily noises, "
    "10% lying awake replaying an awkward thing from 2019 "
    "\u2014 \u2605\u2605\u2606\u2606\u2606."
)


def main() -> None:
    # Gate checks: one sentence, <=25 words, 1-180 chars, closes with stars.
    assert 1 <= len(REVIEW) <= 180
    assert len(REVIEW.split()) <= 25
    assert REVIEW.rstrip(".").endswith("\u2605\u2605\u2606\u2606\u2606")
    assert REVIEW.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
