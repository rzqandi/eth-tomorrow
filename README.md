# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/rzqandi/eth-tomorrow/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/rzqandi/eth-tomorrow/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the Make.fun bounty **"ETH Tomorrow: Sharpest Price Call Wins"**
(slug: `u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4`).
Bounty page: https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4

## The entry

> Long ETH: after falling 13% in a week to $1,437, a dovish Fed rate cut and dot plot on Dec 10 lifts risk assets and ETH rallies. Invalidated by a daily close below $1,400.

171 characters, two sentences, UTF-8. One direction (long), one specific
checkable catalyst (the Fed's Dec 10 rate cut and dot plot), and one exact
invalidation price (a daily close below $1,400).

## How to run

```bash
python3 main.py            # writes entry.txt to /output
OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` is deterministic and dependency-free: it writes the fixed entry
text to `<OUTPUT_DIR>/entry.txt` (default `/output`).

## Files

- `main.py` — entrypoint, writes the entry text
- `LICENSE` — MIT
- `README.md` — this file
- `STRATEGY.md` — how the entry answers the judge's criteria
- `.makefun/owner.json` — wallet claim file
