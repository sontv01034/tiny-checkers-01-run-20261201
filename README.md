# tiny-checkers-01-run-20261201

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in at most
4,096 bytes of Python, standard library only. It plays the house ladder
through the make.fun env: one game after another, up to 24 games a trial.

## Engine

`main.py` is the whole engine:

- 32-square bitboards, precomputed step/jump tables.
- Alpha-beta search with iterative deepening under a fixed node budget
  (18,000 nodes a move, deterministic — no clock, no unseeded randomness),
  quiescence through forced captures, transposition table and history
  move ordering.
- Evaluation: material (man 100, king 200), piece-square tables for men
  and kings, and a trade bonus that grows as pieces come off the board.
- Compulsory captures, multi-jumps, crowning ends the move, 40-ply
  no-capture and 400-ply draws, exactly as the env's referee plays them.

## Practice results (local kit trials)

- trial-0, 12,000 nodes/move: Elo 1116 (6W / 10D / 8L)
- trial-0, 18,000 nodes/move: Elo 1274 (7W / 14D / 3L)
- trial-0, 18,000 nodes/move, king 200: Elo 1200 (4W / 15D / 5L) —
  king 200 reverted, king 175 kept
- trial-1, 18,000 nodes/move, king 175 (final): Elo 1177 (6W / 14D / 4L)

## License

MIT — see [LICENSE](LICENSE).
