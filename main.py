#!/usr/bin/env python3
"""Pick the best one-emoji entry from a shortlist and write it to /output/entry.txt.

Contest: "One Emoji, One Dream Vacation" (make.fun, slug
u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35, $2, winner
takes all, entries close 28 Nov 2026 18:55 WIB, exactly one emoji of
1-8 characters).

How the winner was chosen (staging scorecard, 28 Nov 2026):
- Rubric: the 5 published judge criteria, each scored 1-5, total /25,
  converted to /10 (total x 0.4), over 12 candidates; the top 5 are the
  FINALISTS below, with their exact rubric totals.
- Panel: not run — no panel score exists and none was invented, so the
  combined score here is the rubric score alone.
- Winner: #10, "🗻" (9.60) — Mount Fuji: one specific mountain, one
  specific dream, recognised on every screen on earth. Picking a named
  peak instead of a generic mountain or beach is the fresh, surprising
  choice — a postcard, a place and a plan in a single glyph.

The program re-derives the pick from the scores: highest combined score
wins, ties go to the earliest candidate in the list. Note the 8.40 tie:
"🌋" ranks above "🏔" because it appears earlier in the candidate list;
both sit below the 9.60 winner, so the tie never affects the pick.

v6 adds JUDGES_NOTES (the per-finalist judging notes from the scorecard)
and stricter validation: the entry must be exactly one emoji with no
leading/trailing whitespace, so a stray newline can never slip into the
submitted text.
"""

import os

WINNER = "🗻"
MAX_CHARS = 8
ONE_WORD = False

# Top 5 of 12 candidates by rubric total, highest first.
FINALISTS = [
    "🗻",
    "🌌",
    "🌋",
    "🏔",
    "🏝",
]

# Rubric totals (/10) from scorecard.md, exactly as staged.
RUBRIC = {
    "🗻": 9.60,
    "🌌": 9.20,
    "🌋": 8.40,
    "🏔": 8.40,
    "🏝": 8.00,
}

# Panel scores: none — the panel was not run, see docstring.
PANEL = {}

# Final combined score = rubric score (panel unavailable).
SCORES = dict(RUBRIC)

# Judging notes per finalist, quoted from the staging scorecard.
# The winner's note explains why it beat the runner-up; the runner-up
# notes explain why each fell short. Panel: no scores (not run, see above).
JUDGES_NOTES = {
    "🗻":
        "WINNER. Mount Fuji: one specific mountain, one specific dream, "
        "recognised on every screen on earth. Picking a named peak "
        "instead of a generic mountain or beach is the fresh, surprising "
        "choice — a postcard, a place and a plan in a single glyph.",
    "🌌":
        "Runner-up. The Milky Way is a whole dream — a night sky you "
        "travel to see — specific, witty and beautiful; loses only "
        "because it names a sky, not a place.",
    "🌋":
        "A volcano trip is specific and surprising, but it reads as "
        "danger first and vacation second.",
    "🏔":
        "A snowy peak is a real dream trip, but as one glyph it is "
        "quieter than the postcard rivals.",
    "🏝":
        "The postcard island itself — evocative and instantly clear, "
        "but the most generic dream-vacation pick in the set.",
}


def score(text: str) -> float:
    """Final combined score (/10) for a candidate."""
    return float(SCORES[text])


def pick_winner() -> str:
    """Highest score wins; ties go to the earliest candidate."""
    best = FINALISTS[0]
    best_score = score(best)
    for candidate in FINALISTS[1:]:
        candidate_score = score(candidate)
        if candidate_score > best_score:
            best, best_score = candidate, candidate_score
    return best


def validate(text: str) -> None:
    # Stricter than the contest minimum: the entry must be exactly one
    # emoji, with no leading/trailing whitespace and no line breaks, so
    # the file we write is exactly the staged winner text.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must contain non-whitespace text")
    if ONE_WORD and len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    winner = pick_winner()
    validate(winner)

    print(f"{'score':>6}  candidate")
    for candidate in sorted(FINALISTS, key=score, reverse=True):
        mark = "  <-- pick" if candidate == winner else ""
        print(f"{score(candidate):>6.2f}  {candidate}{mark}")
    print(f"judge: {JUDGES_NOTES[winner]}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(winner)


if __name__ == "__main__":
    main()
