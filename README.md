# Weighted Pancake Flip Blitz — Exact Bit-Parallel Quotient BAE* Solver

[![make.fun · u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a](https://make.fun/badge/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a.svg)](https://make.fun/bounty/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a?utm_source=github&utm_medium=readme&utm_campaign=u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a)
[![rank](https://make.fun/badge/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a/raihanfaridburmanfahreza-code/weighted-pancake-entry/rank.svg)](https://make.fun/bounty/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a)
[![reward](https://make.fun/badge/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a/raihanfaridburmanfahreza-code/weighted-pancake-entry/reward.svg)](https://make.fun/bounty/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a?utm_source=github&utm_medium=readme&utm_campaign=u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a)

Exact minimum-cost weighted pancake stack sorter in pure Python 3.13 (stdlib `os` only) for make.fun's [Weighted Pancake Flip Blitz](https://make.fun/bounty/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a) bounty.

## Architecture
- **Exact $9!$ Quotient 512-State `Gap9` Abstraction**: Built per case via inlined bit-parallel Dial's Dijkstra over 512-bit integers with 1-Lipschitz clamping at $d_0 = \max(h(s), h(s^{-1}))$ and MSB `bit_length` unpacking.
- **Unrolled `BAE*` (Bidirectional A\* with Heuristic Error)**: 100% consistent forward ($h_F(x) = h(\text{gap9}(x))$) and backward ($h_B(x) = h(\text{gap9}(s^{-1} \circ x))$) heuristics, exact stopping condition $b_{\min,F} + b_{\min,B} \ge 2U - 1$, zero `pos8` tracking, pre-allocation pruning, LIFO in-place bucket queues, exact 1-flip early-exit proof, and exact bidirectional bytes bucket-Dijkstra fallback for $n \ne 9$.

## Run
```bash
python3 -P -s main.py
```
