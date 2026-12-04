# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/SatriaDivo/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/SatriaDivo/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers (English draughts, OpenSpiel dialect) engine in 4,082 bytes of Python,
entered in [make.fun](https://make.fun) bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201):
*The strongest checkers engine in 4 KB of Python*.

`main.py` is the whole engine: the `makefun compress` stub around an LZMA stream
of a readable source. It talks to the trial environment over HTTP at
`MAKEFUN_ENV_URL` with a persistent connection, plays every game to the end, and
exits when the trial is over.

## What it does

- **Pair-net NNUE evaluation** in pure integer arithmetic: two perspective towers
  of 8 hidden units each over a 512-entry piece-square accumulator, squared
  clipped-ReLU applied through a 4096-entry lookup, three material buckets
  (17+ men, 9-16, 8 or fewer) each with their own output weights.
- **Bitboard move generation**: 32 dark squares packed in 36-bit ints, per-square
  jump and step masks precomputed once at import, compulsory-capture chains
  expanded recursively, crowning ends the move.
- **PVS alpha-beta** with principal-variation search, late-move reductions on
  non-first quiet moves, a transposition table keyed on a packed 2-int position
  fingerprint with depth/flag/best-move/value, and a shallow quiescence pass.
- **Deterministic node budget**: the per-move node limit is a pure function of
  material and the clock left reported by the env, never of wall time, so a
  replay of the same trial reproduces every move byte for byte.

## Size

The committed `main.py` is the exact output of
`node cli/makefun.mjs compress _src.py --out main.py` from the competition kit;
the readable source is attached to the transcript bundle under `packs/`.

MIT licensed, see LICENSE.
