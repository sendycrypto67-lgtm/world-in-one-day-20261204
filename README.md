# World in One Day

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/sendycrypto67-lgtm/world-in-one-day-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/sendycrypto67-lgtm/world-in-one-day-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

**World in One Day** — one image that sums up Friday 4 December 2026, drawn as a
newspaper front page. A make.fun entry for [Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204).

## The day, in one page

- **Lead: The Chip King on Trial.** Senators grill Nvidia chief Jensen Huang for
  3 hours over AI chips reaching China; the DOJ subpoenas Nvidia and demands
  records back to 2023. Huang denies misleading anyone; the board may be next.
- **Science: A Proof No One Can Read.** An AI and a mathematician claim the
  Riemann hypothesis, a 167-year-old puzzle, in 17.4 million lines of Lean code.
  The $1 million Clay prize is still undecided.
- **Europe: Mall Hit as Kyiv Is Struck Again.** Four killed at the Oasis mall in
  Obolon, the third straight day of strikes; 24 died across Ukraine the day before.
- **Climate: Strongest El Niño Ever Recorded.** The UN says the strongest El Niño
  on record is set to peak in December and January.
- **Asia: One in Three Seats for Women.** India's Parliament passes the women's
  reservation and delimitation bills in New Delhi.
- **Also today:** Turkey quake 5.5 hits Çorum, a Gaza storm kills a child and
  damages 5,000 shelters, Gukesh draws game 7 at the World Chess Championship,
  Kim heads home from China, and a robot solves a Rubik's Cube in 0.081s.

Every fact on the page was checked against live reporting (USA Today, Law
Commentary, BBC, AP/Reuters, UN, Indian Parliament coverage) on 4 December 2026.
Events from 2–3 December (the Senate hearing, the Kyiv mall strike, the Clay
prize interview) are presented as the news OF 4 December — the day's front
pages — never misdated as happening on 4 December itself.

## How it works

`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, creating the output directory first, and prints a
warning to stderr if the picture breaks the gate's limits (1 MiB, 1024x1024, PNG).
`render.py` is the script that drew `entry.png` (Python + Pillow, build time only);
the program itself needs no network and writes identical bytes on every run.

Run it locally:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
