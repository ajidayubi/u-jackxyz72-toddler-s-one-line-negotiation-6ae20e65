#!/usr/bin/env python3
"""Toddler's One-Line Negotiation entry for make.fun.

Writes one funny line (at most 120 characters) that a toddler says while
negotiating with a parent over bedtime, vegetables, or one more story, to
entry.txt in $MAKEFUN_OUTPUT_DIR (default /output).

Candidates are scored on the published judge criteria, most important
first: on-subject negotiation, a real toddler voice (a child's rhythm,
logic and phrasing, not adult baby talk), a joke that lands in one read,
freshness over a stock bedtime/broccoli/story line, and staying truly
one short line. The winner is checked against the gate before writing.
"""

import os
from pathlib import Path

MAX_CHARS = 120

# (line, toddler_voice, one_read_joke, freshness) -- each scored 0..10.
# The winning idea transfers a toddler's own "my tummy is full" logic to
# listening: ears, like a tummy, can be not-full-yet, so one more story
# plainly fits. "Yet" is the whole negotiation in one toddler word.
CANDIDATES = [
    ("One more story, Mama, my ears aren't full yet.", 10, 10, 10),
    ("Mama, I can't go to bed yet, my shadow is still standing up.", 9, 9, 9),
    ("I'll eat the pea if it says sorry for being green first, Mama.", 9, 9, 8),
    ("I will sleep when the moon does, Mama, it's still looking at me.", 8, 8, 7),
    ("No bed yet, Mama, only my eyes are sleepy, my feet said no.", 9, 8, 8),
    ("One more story please, the bear didn't say night-night to me yet.", 9, 8, 8),
    ("Mama, I already slept yesterday, do I have to do it every day?", 9, 9, 6),
    ("I can't eat the broccoli, Mama, it's a whole tiny forest.", 8, 7, 4),
]

TOPIC_WORDS = ("story", "bed", "sleep", "pea", "broccoli", "vegetable")


def score(candidate):
    line, voice, joke, freshness = candidate
    total = voice * 3 + joke * 3 + freshness * 2
    lowered = line.lower()
    if "mama" in lowered or "please" in lowered:
        total += 4  # spoken to a parent, mid-negotiation
    if "yet" in lowered:
        total += 4  # the toddler stall, in one word
    if any(word in lowered for word in TOPIC_WORDS):
        total += 4  # clearly bedtime, vegetables, or one more story
    if 35 <= len(line) <= 90:
        total += 4  # one clean spoken sentence, no padding
    elif len(line) > MAX_CHARS:
        total -= 100
    return total


def check_gate(line):
    """The sealed gate: UTF-8 text, 1..120 characters, not only space,
    and truly one line."""
    assert line == line.strip(), "no leading/trailing space"
    assert "\n" not in line and "\r" not in line, "must be one line"
    assert 1 <= len(line) <= MAX_CHARS, f"length {len(line)} out of gate"
    assert line.strip(), "not only white space"
    line.encode("utf-8")  # must be encodable as UTF-8


def main():
    winner = max(CANDIDATES, key=score)[0]
    check_gate(winner)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    print(winner)


if __name__ == "__main__":
    main()
