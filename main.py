#!/usr/bin/env python3
"""Toddler's One-Line Negotiation.

A toddler does not bargain like a lawyer. She borrows the logic she
already knows -- a tummy can be full, a cup can be full -- and points
it at whatever she wants more of. So every candidate here is a small
child applying body-logic to a bedtime stall: ears, eyes, blanket,
pillow. The scorer rewards that borrowed logic, a clear ask, and a
line short enough to land in one read, and it punishes grown-up
phrasing and the usual please-please-please begging.
"""

import os
import re

CANDIDATES = [
    "One more story, Mama, my ears aren't full yet.",
    "Mama, one more page, my eyes are still awake.",
    "Please, Mama, my blanket isn't sleepy yet.",
    "One more song, my pillow hasn't heard it.",
    "Mama, five more minutes, my feet aren't tired.",
    "Just one more story please please please Mama.",
    "I am not tired and I would like another story.",
    "One more hug, Mama, that one fell off.",
    "Mama, the moon is still up, so me too.",
    "One more story, my ears still have room.",
]

# Words a small child actually reaches for.
TODDLER_WORDS = {"mama", "one", "more", "yet", "still", "my", "please"}
# Body-logic: a body part or bedtime object doing the arguing.
BODY_LOGIC = {"ears", "eyes", "tummy", "feet", "blanket", "pillow", "moon"}
# Borrowed fullness / room: the joke mechanism.
FULLNESS = {"full", "room", "awake", "sleepy", "tired"}
# Grown-up tells that break the voice.
ADULT_TELLS = {"would", "like", "because", "therefore", "minutes"}


def score(line):
    """Score one candidate; higher wins. Gate failures score -inf."""
    if not line.strip() or "\n" in line or not 1 <= len(line) <= 120:
        return float("-inf")
    words = re.findall(r"[a-z']+", line.lower())
    word_set = set(words)
    points = 0.0
    # A clear ask up front: "one more ..." is the negotiation itself.
    if line.lower().startswith("one more"):
        points += 3.0
    points += 1.2 * len(word_set & TODDLER_WORDS)
    points += 2.0 * len(word_set & BODY_LOGIC)
    points += 2.0 * len(word_set & FULLNESS)
    points -= 2.5 * len(word_set & ADULT_TELLS)
    # The stall itself: a negation paired with yet/still ("aren't full
    # yet") is the toddler buying time, so reward that pairing.
    if word_set & {"aren't", "isn't", "hasn't", "not"} and word_set & {"yet", "still"}:
        points += 1.5
    # Negotiation needs someone being negotiated with; a line with no
    # Mama/Dada in it is a statement, not a bargain.
    if not word_set & {"mama", "dada", "mommy", "daddy"}:
        points -= 1.5
    # Repetition reads as begging, not bargaining.
    points -= 1.5 * (len(words) - len(word_set))
    # Sweet spot: long enough for a twist, short enough for one read.
    points -= abs(len(line) - 45) / 25.0
    return points


def main():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    for line in ranked:
        print(f"{score(line):6.2f}  {line}")
    best = ranked[0]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(best + "\n")
    print(f"entry ({len(best)} chars): {best}")


if __name__ == "__main__":
    main()
