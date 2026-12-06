# tiny_checkers

A portable checkers engine in Python under 4 KB, built for the make.fun bounty.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/adibdismay/tiny_checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/adibdismay/tiny_checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

## Engine

- `main.py` — a single-file, dependency-free checkers engine (3,267 bytes).
- Iterative deepening with quiescence search, alpha-beta pruning, and bitboard move generation.
- Plays the standard 8x8 game of checkers (captures mandatory, kings move diagonally).
- Run it: `python3 main.py` (accepts moves via stdin).

## License

MIT — see `LICENSE`.
