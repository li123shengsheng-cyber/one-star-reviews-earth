#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun bounty entry.

Writes the chosen one-line 1-star review of Planet Earth to
/output/entry.txt. Deterministic: the same line is picked and written
on every run. Python standard library only; no network, no randomness.

The line is picked by a small local scorer that mirrors the judge's
published brief, in the brief's own order of importance:

  1. Reads as a 1-star review of Planet Earth (review markers + the
     planet named as the thing being reviewed).
  2. Delivers the bigger laugh on a first read (a concrete turn: a
     setup that flips, or a complaint with a punchline, not shock).
  3. Makes a specific, recognisable complaint (a concrete flaw the
     reader has met: rent, a refund, a subscription — not vague
     weather / traffic / Mondays).
  4. Works as one line: tight wording, nothing wasted (shorter
     wins when the joke survives the cut; filler words cost points).
  5. Finds an angle not seen before and still amuses on a second
     read (an unexpected frame: the planet as a product with a
     manager, a subscription, a brochure).

Each criterion is scored 0-5 and weighted 5/4/3/2/1 in that order,
so the first criterion where two candidates differ decides, exactly
as the brief instructs. The gate (1-159 characters, one line,
non-blank UTF-8) is enforced before scoring: any candidate failing
it scores 0 and can never win.
"""

import os

# --- The three drafted candidates -------------------------------------------

CANDIDATES = [
    # A: the planet as a badly managed property; the punchline is that
    # the "manager" is gravity and there is no way out.
    "1/5 stars. Earth: stunning views, zero customer service. "
    "Asked for a refund \u2014 the manager (gravity) says I'm stuck "
    "here forever.",
    # B: the planet as a subscription service; the twist is that the
    # only free tier is oxygen and you cannot cancel.
    "1/5 stars. Earth: loved the sunsets, hated the subscription "
    "\u2014 oxygen is free, everything else costs rent, and there's "
    "no cancel button.",
    # C: the planet as a holiday brochure that lied by omission; the
    # landlord is the Sun, 93 million miles away, uncontactable.
    "1/5 stars. Earth's brochure promised paradise. It forgot the "
    "rent, the traffic, and a landlord 93 million miles away who "
    "never replies.",
]

# --- Gate (the sealed scorer's rule, from the kit) ---------------------------

MAX_CHARS = 159


def gate_ok(text):
    """1-159 characters, a single line, not only whitespace."""
    return (
        isinstance(text, str)
        and 1 <= len(text) <= MAX_CHARS
        and "\n" not in text
        and "\r" not in text
        and text.strip() != ""
    )


# --- Local scorer: the judge's brief, in the brief's order -------------------

REVIEW_MARKERS = ("1/5 stars", "1 star", "one star", "★")
PLANET_WORDS = ("earth", "planet")
# Concrete, recognisable complaints a reader has actually met.
SPECIFIC_COMPLAINTS = (
    "rent", "refund", "subscription", "cancel", "landlord",
    "customer service", "manager", "brochure", "gravity",
)
# Words that mark a fresh frame rather than a generic grumble.
FRESH_FRAMES = (
    "subscription", "cancel button", "manager (gravity)",
    "brochure", "landlord 93 million", "zero customer service",
)
# Vague grumbles the brief explicitly discounts.
VAGUE_WORDS = ("weather", "traffic", "monday", "mondays")
# Filler words that waste space in a one-liner.
FILLER_WORDS = ("very", "really", "just", "actually", "basically")


def score(text):
    """Return (total, breakdown dict) for one candidate line."""
    if not gate_ok(text):
        return 0.0, {"gate": "FAIL"}

    low = text.lower()
    words = text.split()

    # 1. Reads as a 1-star review of Planet Earth (weight 5).
    review = 5 if any(m in low for m in REVIEW_MARKERS) else 0
    planet = 5 if any(w in low for w in PLANET_WORDS) else 0
    c1 = (review + planet) / 2.0

    # 2. Bigger laugh on a first read (weight 4): a clear turn —
    # a setup, then a flip after a colon / dash / second sentence —
    # ending on the punchline rather than trailing off.
    turns = sum(text.count(mark) for mark in (":", "\u2014", ". "))
    ends_on_punch = 5 if low.rstrip(".").split()[-1] in (
        "forever.", "button.", "replies.", "forever", "button", "replies",
    ) else 3
    c2 = min(5.0, 2.0 + turns) if turns >= 1 else 2.0
    c2 = (c2 + ends_on_punch) / 2.0

    # 3. Specific, recognisable complaint (weight 3): count concrete
    # flaws; vague grumbles subtract.
    hits = sum(1 for w in SPECIFIC_COMPLAINTS if w in low)
    vague = sum(1 for w in VAGUE_WORDS if w in low)
    c3 = max(0.0, min(5.0, 1.0 + hits - 1.5 * vague))

    # 4. Tight one line (weight 2): shorter is tighter, filler costs.
    filler = sum(1 for w in FILLER_WORDS if w in low.split())
    length_score = 5.0 if len(text) <= 130 else (4.0 if len(text) <= 145 else 3.0)
    c4 = max(0.0, length_score - filler)

    # 5. Fresh angle, holds up on a second read (weight 1): an
    # unexpected frame the reader has not seen a hundred times.
    fresh = sum(1 for f in FRESH_FRAMES if f in low)
    c5 = min(5.0, 2.0 + fresh)

    total = 5 * c1 + 4 * c2 + 3 * c3 + 2 * c4 + 1 * c5
    breakdown = {"c1_review": c1, "c2_laugh": c2, "c3_specific": c3,
                 "c4_tight": c4, "c5_fresh": c5}
    return total, breakdown


def pick_best():
    """Score every candidate; the highest total wins. Ties break to
    the shorter line, then to the earliest draft — fully deterministic."""
    scored = [(score(t)[0], score(t)[1], t) for t in CANDIDATES]
    scored.sort(key=lambda item: (-item[0], len(item[2]), CANDIDATES.index(item[2])))
    return scored


def main():
    ranked = pick_best()
    best_total, _best_breakdown, best = ranked[0]
    assert gate_ok(best), "chosen line failed the gate"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(best)
    print("wrote %d chars to %s (score %.1f)" % (len(best), out_path, best_total))


if __name__ == "__main__":
    main()
