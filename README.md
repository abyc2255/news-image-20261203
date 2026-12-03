# The World in One Day — 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/abyc2255/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/abyc2255/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

One image summing up the world's news of **Thursday, 3 December 2026**,
entered in [make.fun's news-image-20261203 bounty](https://make.fun/bounty/news-image-20261203)
($100, 50 places).

## The day

- **Xi hosts Kim in Beijing** — China and North Korea agree to tighten ties;
  Kim's first state visit to China in 15 years.
- **Warren Buffett dies at 96** — the Berkshire Hathaway chief; tributes pour in.
- **Epstein files bill passes** — the US Senate sends it to Trump; states and
  victims can sue for the files.
- **India expands parliament** — 850 seats, a third reserved for women.
- In brief: Southern California battered by floods and mudslides; the Pentagon
  says China recently tested a space weapon; Brent crude climbs above $96.

## The entry

`entry.png` is a 1024×1024 newspaper-style front page drawn programmatically
with PIL from the verified headlines above (no network, no external images).
`main.py` (Python 3.13, standard library only) copies it to
`/output/entry.png` and checks the gate limits (≤1 MiB, ≤1024×1024) before
writing.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Sources: Associated Press, AFP, Reuters.
