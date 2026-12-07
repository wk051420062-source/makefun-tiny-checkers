[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/wk051420062-source/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/wk051420062-source/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers

A checkers engine in 4,047 bytes of Python, built for the make.fun bounty
**“The strongest checkers engine in 4 KB of Python”**
(https://make.fun/bounty/tiny-checkers-01-run-20261201).

## The engine

`main.py` (Python 3.13 standard library only, no network, no wall clock,
no randomness) plays American checkers on 32-bit bitboards: alpha-beta
search with a transposition table, killer moves, capture extensions and
iterative deepening, on a fixed budget of 6,000 nodes per move. The
evaluation follows the kit's house evaluation (man 100 / king 130,
advancement, centre/edge and trade terms).

Local results with the kit's own grader (`grade-local`, process driver):
about **1169 BayesElo** over three practice trials (72 games), deterministic
in every run, roughly 0.07 seconds per move — far inside the 10-second
limit. The kit starter (greedy one-ply) scores 168 on the same trial.

## Files

| Path | What it is |
| --- | --- |
| `main.py` | The whole engine, 4,047 bytes |
| `LICENSE` | MIT |

MIT licensed (see `LICENSE`).
