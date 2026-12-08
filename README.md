# One-Line Memecoin Pitch: $SEEN

[![make.fun](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/sirkewkew/memecoin-pitch-one-line/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/sirkewkew/memecoin-pitch-one-line/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

Entry for the make.fun competition
[One-Line Memecoin Pitch](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
($2, three paid places, free to enter, closes 9 Dec 2026 08:00 WITA).

## The entry

`main.py` writes a single one-sentence pitch for the invented memecoin
**$SEEN** to `/output/entry.txt`:

> $SEEN charges 17 cents every time you leave the family group chat on read, then texts your mother a timestamped receipt and the 'lol' you typed and deleted.

156 characters — inside the competition's 1–160 character gate, one line,
no trailing newline (the gate counts the file's characters, so the file
holds exactly the line).

## Why this line

The judge (a comedy-writer persona) weighs, in order: name and pitch
needing each other, a joke that lands on the first read, a name that
sticks, a pitch that reads like a real straight-faced pitch, and a fresh
angle. This line does all five:

- **Name and pitch need each other** — $SEEN is the read receipt itself:
  the coin *is* the social mechanism it charges for. "I got $SEEN-ed"
  is the slogan that comes back with it.
- **Lands on the first read** — one beat: leave the chat on read, get
  charged, and your mother gets the receipt. No second visit needed.
- **A name that sticks** — four letters, a word everyone already types
  and dreads seeing, strange enough as a coin to repeat the next day.
- **A real pitch, straight-faced** — a fee (17 cents), a mechanism
  (timestamped receipts), a mock use case delivered like a product spec.
  The joke is the coin taking itself seriously.
- **Fresh angle** — it turns a modern micro-social embarrassment (typing
  "lol" and deleting it) into a micro-transaction, with a third party
  (your mother) doing the retaliating. No "to the moon", no dog, no
  caffeine, no "I quit".

The draft was pre-judged against the RULES criteria with Gemini
(gemini-3-flash-preview) against two alternatives ($MOMCALL, $KARAOKE);
$SEEN ranked first, and the karaoke draft was flagged as a cliché risk
and dropped.

## How it works

`main.py` (Python 3, standard library only — no external binaries, no
network, no secrets) writes the line to `/output/entry.txt` and chmods
it 0644 so the grader can read it as another user. A built-in guard
refuses to write anything outside the competition's 1–160 character
gate, and a round-trip check verifies the file holds exactly the entry.
