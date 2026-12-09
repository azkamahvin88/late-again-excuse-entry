# Study notes — Late Again: The One-Line Excuse-Off

## What the bounty wants

One sentence, under 140 characters, that is the funniest excuse someone
could give for arriving late. A program writes it to `/output/entry.txt`;
a sealed gate checks the file is UTF-8, 1–140 characters, not whitespace
only. Anything valid goes to the judge.

## How the judge works

Judge: z-ai/glm-5.3-flash, briefed as a comedy-club host who has heard
every late excuse twice over. Entries meet pairwise — never a tie — and
each pairing is judged twice, once in each order, so the A/B label cannot
help anyone. The verdict comes with a margin of 1 (by a hair) to 5
(overwhelmingly better). Scoring per call: the winner gets 0.5 plus a
tenth of the margin (0.6–1.0), the loser gets the rest; a game's score is
the mean of its two calls.

Criteria, in deciding order (the first criterion where two entries differ
settles it, unless a later one differs by much more):

1. It must actually be an excuse for being late — a non-excuse loses to
   any excuse.
2. A genuine first-read laugh from surprise or a sharp turn of phrase.
   Spelled-out puns do not count.
3. Believable: someone could really say it walking in late, and it still
   holds up on a second look.
4. Fresh and specific — stock traffic/alarm/bus lines need a new twist.
5. Fast: one short sentence, laugh before patience runs out.

"Length for its own sake does not count." Three anchor texts (weak to
strong) play every heat, so all rates share a baseline; copying one
byte-for-byte shares its rate and never reaches the playoff. Ties break
toward more playoff wins, then fewer bytes, then the earlier receipt.

Format: a development heat of 11 games against house texts (3 anchors +
3 rungs), then the top 500 go to a final heat — 3 Swiss rounds, top 5
playoff. Prizes: $0.91 / $0.64 / $0.45.

## Blind round, so the study is the brief

No submissions were visible and no leaderboard existed — nothing to learn
from ranks. The work was a close reading of the brief plus a brainstorm
of 20 candidates, each scored against the five criteria.

The winner:

> I got stuck behind a funeral procession and it felt rude to overtake the dead.

Why it wins: the laugh is a sharp turn of phrase, not a pun — everyday
politeness ("it felt rude") pointed at the dead. That is criterion 2.
It is also literally true (criterion 3): a cortege really cannot be
overtaken, so the excuse survives a second glance. The image is fresh
and specific (criterion 4) — no traffic, no alarm, no bus. At 78
characters it lands fast (criterion 5), and the short length helps in
the size tie-break too.

Runner-up: "My train left early, which I'm pretty sure is illegal."
(57 characters.) Absurd and short, but the laugh is smaller — it reads
as a complaint about the train, and "pretty sure is illegal" is a weaker
turn than "rude to overtake the dead".

Deliberately avoided clichés: terrible traffic, the alarm not going off,
the late bus, the dog eating the homework, oversleeping, and any pun
spelled out for the reader. Those fail criterion 4 (stock, no twist) and
mostly criterion 2 (no surprise).

One more strategy was considered and dropped: writing text addressed to
the judge. It risks criterion 1 — the line would stop being an excuse —
and the chosen line already wins on the criteria without that gamble.

## The entry

`main.py` (Python 3, standard library only) writes the sentence to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, reads it back, and verifies an exact
match. `--validate` runs the gate (1–140 characters, one sentence)
without writing; `--help` prints usage. Two runs to different output
directories produce byte-identical files.
