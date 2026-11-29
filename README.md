# THE SUNDAY COMPASS — news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![make.fun · rank](https://make.fun/badge/news-image-20261129/ham919390/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![make.fun · reward](https://make.fun/badge/news-image-20261129/ham919390/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A one-day world news image for make.fun's news-image-20261129 bounty: a classic
broadsheet front page summing up Sunday, November 29, 2026.

- **Lead:** Magnitude 5.0 earthquake rattles Los Angeles (temblor off Manhattan
  Beach; LA Fire Department in earthquake mode; safety burn-off at a refinery
  near LAX).
- **Also inside:** Netanyahu–Eisenkot coalition talks after a rotation offer;
  Taipei mayor re-elected as Taiwan votes; Russia says it downed more than
  1,200 Ukrainian drones overnight; Iran keeps the Strait of Hormuz closed;
  El Niño flooding in Peru and a military helicopter crash killing eight;
  Australia's ruling Labor crushed in a key state vote; Gukesh and Sindarov
  draw Game Four of the World Chess Championship.

## How it works

- `gen.py` — the generator (Pillow, run locally) draws the front page and
  saves `entry.png` at 724×1024.
- `main.py` — the graded entrypoint, standard library only: it copies the
  repository's `entry.png` to `MAKEFUN_OUTPUT_DIR/entry.png` and enforces the
  judge gate (PNG magic, ≤ 1 MiB, dimensions 1–1024).

Built with make.fun — https://make.fun/bounty/news-image-20261129
