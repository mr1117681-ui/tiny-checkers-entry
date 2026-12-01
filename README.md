# Tiny Checkers — 4 KB checkers engine

A checkers engine (8x8 English draughts, OpenSpiel dialect) in one file of
standard-library Python, at most 4,096 bytes, written for the make.fun bounty
"The strongest checkers engine in 4 KB of Python".

## Design

- Board as a 32-square list with precomputed diagonal neighbours.
- Full move generator: compulsory captures, multi-jumps with the same piece,
  crowning ends the move, kings move one square in all four diagonals.
- Negamax alpha-beta with iterative deepening (depth 1–12), a fixed node
  budget of 20,000 nodes per move (deterministic — no clock in the search),
  a transposition table, capture-first move ordering by victim value, and
  quiescence through forced captures.
- Evaluation: material (man 100, king 165) plus a rank-advance bonus for
  men; the 40-ply no-capture draw is seen inside the search.
- Driver: talks to the env at `MAKEFUN_ENV_URL` (`POST /game`, `/move`,
  `/resign`), falls back to the env's own `legal_moves` if a move is ever
  refused, and resigns only if two sends in a row fail.

## Run

`python3 main.py` with `MAKEFUN_ENV_URL` set to the trial env. No model
calls, no network beyond the env, no files read or written.
