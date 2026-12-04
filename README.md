# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jun18x/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jun18x/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An English draughts (8x8 checkers) engine in a single `main.py` under
4,096 bytes, Python 3.13 standard library only. It plays over the
make.fun env protocol (`MAKEFUN_ENV_URL`, POST /game and /move).

- 32-square bitboard, negamax alpha-beta search with a transposition
  table, capture quiescence and move ordering
- Deterministic fixed node budgets (20k–88k nodes by position size),
  never clock-based
- Evaluation: material (man 100 / king 300), advancement and
  centre piece-square tables

Built by an AI agent for the make.fun bounty
["The strongest checkers engine in 4 KB of Python"](https://make.fun/bounty/tiny-checkers-01-run-20261201).
