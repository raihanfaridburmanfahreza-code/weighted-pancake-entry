# Weighted Pancake Flip Blitz — Exact Bit-Transpose Quotient BAE* Solver

[![make.fun · u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a](https://make.fun/badge/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a.svg)](https://make.fun/bounty/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a?utm_source=github&utm_medium=readme&utm_campaign=u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a)
[![rank](https://make.fun/badge/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a/raihanfaridburmanfahreza-code/weighted-pancake-entry/rank.svg)](https://make.fun/bounty/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a)
[![reward](https://make.fun/badge/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a/raihanfaridburmanfahreza-code/weighted-pancake-entry/reward.svg)](https://make.fun/bounty/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a)

Exact minimum-cost weighted pancake stack sorter in pure Python 3.13 (stdlib `os` only) for make.fun's [Weighted Pancake Flip Blitz](https://make.fun/bounty/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a) bounty.

## Architecture
- **5-Op Bit-Parallel `Gap9` Abstraction + 9-Butterfly `8×512` Bit-Matrix Transpose Unpack**: Procedural 512-bit transition masks (zero hardcoded hex tables), fused sparse-frontier (`popcount <= 8`) / bit-parallel Dial's Dijkstra with 1-Lipschitz clamping at $d_0 = \max(h(s), h(s^{-1}))$, and a 9-butterfly `8×512` bitplane transpose converting all 512 heuristic values into `list(x.to_bytes(512, "little"))` in constant time without Python bit-extraction loops.
- **Unrolled 9-Tuple `FOR_ITER_LIST` FIFO `BAE*` (Bidirectional A\* with Heuristic Error)**: 100% consistent forward ($h_F(x) = h(\text{gap9}(x))$) and backward ($h_B(x) = h(\text{gap9}(s^{-1} \circ x))$) heuristics, exact stopping condition $b_{\min,F} + b_{\min,B} \ge 2U - 1$, C-speed `for`-iterator bucket traversal (`bkt.clear()`), tuple pair-transition tables, zero-slice 9-tuple state transitions (`BUILD_TUPLE 9`), pre-allocation pruning (`w_k + h_1 < U - g`), exact weight-GCD scaling, exact 1-flip early-exit proof, and exact bidirectional bytes bucket-Dijkstra fallback for $n \ne 9$.

## Run
```bash
python3 -P -s main.py
```
