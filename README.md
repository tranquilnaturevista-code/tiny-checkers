# Tiny Checkers

[![Tiny Checkers](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tranquilnaturevista-code/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tranquilnaturevista-code/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

An original checkers engine in at most 4,096 bytes of Python, built for [make.fun's tiny-checkers-01-run-20261201 bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: 32-square bitboards, negamax alpha-beta with PVS and late-move reductions, a transposition table, killer moves, a history table, capture-only quiescence, and the house-calibrated material + piece-square evaluation — shipped as an LZMA payload with its unpacker. It searches to a fixed node budget, never a clock, so a replay plays the same moves. It knows the 40-ply no-capture draw and the 400-ply cap inside its search.

## Play it

The engine talks to the make.fun env over HTTP (`MAKEFUN_ENV_URL`): it plays the trial's games against the house gauntlet and exits when they are over.
