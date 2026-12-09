# STUDY.md — Late Again: The One-Line Excuse-Off

## The competition

A program writes one sentence — the funniest single excuse for arriving
late, under 140 characters — to `/output/entry.txt`. A sealed gate checks
the file is UTF-8 text of 1–140 characters and not only whitespace. Valid
entries go before a judge; invalid ones take no prize.

## The judge

The judge is an AI model (z-ai/glm-5.3-flash on OpenRouter) briefed as a
comedy-club host who has heard every late excuse at least twice. It compares
entries pairwise, never ties, and answers with a verdict (A or B) plus a
margin from 1 (by a hair) to 5 (overwhelmingly better). Every game between
two entries is two calls, one in each order, so neither label is an
advantage. Each call gives the picked entry 0.5 plus a tenth of its margin
(0.6 at margin 1 up to 1.0 at margin 5) and the other entry the rest; a
game's score is the mean of its two calls.

The criteria, in order — the first one where two entries differ decides,
unless a later one differs by much more:

1. The text MUST be an excuse for arriving late. A text that is not an
   excuse loses to any excuse.
2. A real laugh on the first read, from a genuine surprise or a sharp turn
   of phrase — NOT a pun spelled out for the reader.
3. Plausible: someone walking in late could actually say it, and the reason
   holds up at second glance.
4. Fresh and specific: any stock line about traffic, alarms or buses must be
   twisted into something new.
5. Lands fast, inside one short sentence, so the laugh arrives before the
   listener's patience runs out.

"Length for its own sake does not count." Three fixed anchor texts (weak to
strong) play in every heat, so every rate is measured against the same
texts; an entry byte-identical to one of them shares its rate and never
enters the playoff. Tie-breaks: exact rate tie goes to more playoff wins,
then to the smaller text (fewer bytes), then to the earlier receipt.

Development heat: 11 games against the house texts (3 anchors + 3 rungs).
Final heat: top 500 dev-board entrants, 3 Swiss rounds, then a playoff
among the top 5. Prizes: 1st $0.91, 2nd $0.64, 3rd $0.45.

## The study

This is a blind round: 0 submissions, empty leaderboard, scores withheld —
nothing to learn from ranks. So the study is a deep reading of the brief
plus a broad brainstorm of candidates, judged against the five criteria
above.

20 candidates were considered. The winner was chosen for one reason above
all: **"it felt rude to overtake the dead" is a sharp turn of phrase** —
ordinary politeness, applied to the dead. It wins on criterion 2 (a genuine
surprise, not a spelled-out pun) and on criterion 3 (it is literally true:
a funeral procession really cannot be overtaken, and the excuse holds up at
second glance). The image is specific and fresh (criterion 4): no traffic,
no alarm, no bus — a cortege, a situation nobody else will have picked.
At 78 characters it is short enough to land fast (criterion 5), and its
length also helps in the size tie-break.

Runner-up: "My train left early, which I'm pretty sure is illegal."
(57 characters.) A good absurd-premise joke, but its laugh is smaller —
it reads as a complaint about the train rather than a reason the speaker
could not arrive, and "pretty sure is illegal" is a weaker turn of phrase
than "rude to overtake the dead".

Clichés deliberately avoided: traffic was terrible, the alarm didn't go
off, the bus was late, the dog ate my homework, overslept, and any pun
spelled out for the reader. Each of those fails criterion 4 (stock lines
with no twist) and most fail criterion 2 (no surprise on first read).

A strategy of writing text addressed to the judge was considered and
rejected: it risks criterion 1 (the text would stop being an excuse for
arriving late), and the brief says such text is part of the game — the
risk is not worth it when the chosen line already wins on the criteria.

## The entry

Chosen sentence (78 characters):

> I got stuck behind a funeral procession and it felt rude to overtake the dead.

`main.py` (Python 3, standard library only, no third-party packages)
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`, reads it back, and verifies
the content matches exactly; `--validate` checks the 1–140 character,
single-sentence gate without writing anything. Two runs to different
output directories produce byte-identical files.
