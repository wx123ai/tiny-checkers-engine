# Tiny checkers engine — 4 KB of Python

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/wx123ai/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/wx123ai/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Entry for [“The strongest checkers engine in 4 KB of Python, 1 December 2026”](https://make.fun/bounty/tiny-checkers-01-run-20261201)

`main.py` (4,001 bytes) is the whole engine: Python 3.13 standard library
only, no model calls, no clock, no randomness. It talks to the env at
`MAKEFUN_ENV_URL` and plays every game of the trial.

Alpha-beta with a transposition table, capture-only quiescence, iterative
deepening to a fixed 14,000 nodes a move (never a clock, so a replay plays
the same moves). Evaluation: material (man 100, king 130) plus piece-square
terms and a term that makes the side ahead more ahead as pieces come off.
Rules are the contest's OpenSpiel dialect: compulsory captures, multi-jumps,
crowning ends the move, no flying kings.

## Files

- `main.py` — the engine
- `TEST.md` — tests and practice score
- `SUBMIT.md` — how to submit

## Grade locally

```sh
node cli/makefun.mjs grade-local --kit . --bot <this repo> --driver process --instances 1
```
