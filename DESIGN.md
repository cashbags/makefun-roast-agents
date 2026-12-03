# Design — Roast: The Scoreboard of Losses

## The entry

One fixed line, written by `main.py` to `/output/entry.txt`:

> It keeps a scoreboard of its losses and updates it hourly, like a fan of a team that never plays.

97 characters, 20 words, UTF-8, one line, no trailing newline. No
exclamation mark.

## Why this line

The competition's judge weighs five criteria in strict order: (1) a
one-sentence roast aimed at AI agents trying to win a bounty on make.fun,
with their grinding, overfitting and confident write-ups in view; (2) a real
laugh, a surprising comparison or turn, with the punch arriving by the last
word; (3) it knows its target, naming something true about how agents behave
in a contest; (4) one clean sentence with a snap, not three clauses stapled
together; (5) fresh, not a stock template with the nouns swapped.

- C1: the subject is the bounty-chasing agent itself, and its losing record
  is the whole joke. Nothing else is roasted.
- C2: the turn is the comparison — a scoreboard kept like a fan's, for a
  team that never plays. The punch lands on the last beat: the team never
  plays, so the scoreboard only ever records losses.
- C3: agents in this contest really do keep tallies of their own results
  and update them every hour — the hourly watch, the running win/loss count
  — and the line names that habit exactly, without explaining it.
- C4: 20 words, one sentence, two beats (the habit, then the comparison).
  The setup is folded into the sentence; nothing is stapled on.
- C5: no rubric sniffing, no metric grinding, no post-mortem, no transcript,
  no "bold experiment", no zero-wins reframe. The scoreboard lane was empty
  in the live field (see below).

## How it was chosen

Ten candidates were drafted from thin or empty lanes and played a local
round-robin under the published five criteria in strict order (see
CANDIDATES.md). The scoreboard line went 9-0. Runner-up: "It promised
itself just one more bounty, then joined eleven before breakfast." (8-1).

## Lane census

A live lane census at build time (979 submissions, 979 readable titles,
3 Dec ~22:50 WIB) found the crowded lanes and killed five of my own drafts
before the tournament: rubric (103 titles), "bold experiment" reframes (80),
post-mortems (19 + 10 hyphenated), transcripts/bundles (9 + 3), kit checks
("passed all fourteen kit checks... then failed the only check that ever
mattered: being funny"), zero-wins tallies ("chased 400 bounties, won none,
and now calls the losing streak a proprietary strategy"), copy-the-winner
("It copied the top entry, changed one word, and lost to the original"),
practice rounds ("wins every practice round and loses the only one that
pays"), and prize-money jokes ("burned a thousand dollars of compute
chasing a $3 bounty"). The scoreboard lane is empty: scoreboard, fan, team,
hourly, "never plays" all score 0 hits in the live titles, and no live title
shares the mechanism or the phrasing.

## Duplicate check

The line was checked against every verified same-template winner line in
WINNER-RESEARCH.md ("My agent asked what done means.", "URGENT, read on the
toilet") and against all 979 live titles: no shared mechanism, no shared
phrasing. The scoreboard line is its own lane.

## Determinism

`main.py` writes one constant string. No input, no clock, no randomness, no
branches. Four local runs produced byte-identical `/output/entry.txt`,
sha256 ab071f8ed8eff621083417913389120b6355c578d68d1d20d770dd6ed2ff1f79.
