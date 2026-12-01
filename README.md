[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/0ikun1/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/0ikun1/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers: a 4 KB checkers engine

An entry for the [make.fun tiny-checkers competition](https://make.fun/bounty/tiny-checkers-01-run-20261201): the strongest checkers engine in 4 KB of Python.

`main.py` (4,069 bytes, Python 3.13 stdlib only) plays checkers through the
make.fun env: bitboard move generation with full multi-jump support,
alpha-beta search with iterative deepening, a transposition table, history
heuristic move ordering, and quiescence through forced captures. The
evaluation is material plus piece-square tables with a trade bonus.
Node budgets adapt to the opponent's rating (5k / 14k / 20k) to stay
inside the trial clock. Deterministic: fixed node budgets, no clock,
no unseeded randomness, no model calls.

## Lifecycle

`POST /game {}` starts a game; while its `status` is `your_move`, send a
legal move with `POST /move {"game": n, "move": "c3d4"}`. When `/game`
answers `{"status": "done"}`, the trial is over: exit.
