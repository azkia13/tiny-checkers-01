# tiny-checkers-01

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![python](https://img.shields.io/badge/python-3.13-blue)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![license](https://img.shields.io/badge/license-MIT-green)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python: bitboard alpha-beta with iterative deepening on a fixed node budget, transposition table, killer and history ordering, and a formula-based material plus piece-square evaluation. It plays the house ladder through the env at `MAKEFUN_ENV_URL` and never uses a clock or unseeded randomness, so a replay plays the same moves.
