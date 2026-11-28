# One Emoji, One Dream Vacation

make.fun one-emoji contest entry for **@odet123**.

- Contest: "One Emoji, One Dream Vacation" (`u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35`)
- Prize: $2, winner takes all
- Entries close: 28 Nov 2026 18:55 WIB
- Gate: exactly one emoji, 1–8 characters

## Entry

> 🗻

1 character, one emoji — Mount Fuji.

## How it was chosen

Twelve candidates were scored against the 5 published judge criteria
(each 1–5, total /25, converted to /10). The winner scored 24/25
(9.60): one specific mountain, one specific dream, recognised on every
screen on earth. Picking a named peak instead of a generic mountain or
beach is the fresh, surprising choice — a postcard, a place and a plan
in a single glyph. Full scorecard in the staging notes; the top 5
finalists and their scores live in `main.py` (`FINALISTS`, `RUBRIC`,
`JUDGES_NOTES`).

## Run it

```sh
python3 main.py
```

`main.py` re-derives the pick from the scores (highest combined score
wins, ties go to the earliest candidate), validates the entry (exactly
one emoji, 1–8 characters, no leading/trailing whitespace), and writes
it to `/output/entry.txt`.
