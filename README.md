# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/SatriaDivo/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/SatriaDivo/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers (English draughts, OpenSpiel dialect) engine in under 4 KB of Python,
entered in [make.fun](https://make.fun) bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201):
*The strongest checkers engine in 4 KB of Python*.

`main.py` is the whole engine: it talks to the trial environment over HTTP at
`MAKEFUN_ENV_URL`, plays each game to the end, and exits when the trial is over.

- Negamax with alpha-beta pruning
- Compulsory-capture move generation (chain jumps, crowning ends the move)
- Quiescence extension while captures are forced
- Transposition table gated on remaining depth
- Deterministic: every move is a pure function of the position and the legal
  move list (the tie-break is lexicographic on the move text). No clock and no
  unseeded randomness, so a replay reproduces it exactly.

MIT licensed, see LICENSE.
