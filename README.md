# checkers-engine-entry

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/gdgeges/checkers-engine-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/gdgeges/checkers-engine-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in a single Python 3.13 file: negamax alpha-beta search with fixed node budgets, capture extensions, and a material plus piece-square evaluation. Deterministic, standard library only.

## Run it

```sh
MAKEFUN_ENV_URL=<env server url> python3 main.py
```

## Protocol

- The engine reads its server address from the `MAKEFUN_ENV_URL` environment variable at startup; when that variable is unset, it simply exits without playing.
- It talks to the server over plain HTTP, issuing POST requests with JSON-encoded bodies and an `application/json` content type.
- To join or refresh a game it posts an empty object to `/game`, then keeps polling the returned state while the status says it is the engine's turn; the state carries the game id, the current board position with the side to move, and the list of legal moves.
- Its answer is a POST to `/move` naming the game id and the chosen move as one string of concatenated square names tracing the full path, including every hop of a multi-capture.

## Design

- Negamax alpha-beta search with a transposition table over a bitboard move generator.
- Fixed node budgets (8000 early, 16000 later) keep every reply inside the referee time limit.
- Evaluation combines material, king value, mobility and advancement.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
