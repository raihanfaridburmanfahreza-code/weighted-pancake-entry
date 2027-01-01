# Weighted Pancake Flip Blitz — Exact Zero-Check Superinstruction BAE* Solver

[![make.fun · u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a](https://make.fun/badge/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a.svg)](https://make.fun/bounty/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a?utm_source=github&utm_medium=readme&utm_campaign=u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a)
[![rank](https://make.fun/badge/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a/raihanfaridburmanfahreza-code/weighted-pancake-entry/rank.svg)](https://make.fun/bounty/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a)
[![reward](https://make.fun/badge/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a/raihanfaridburmanfahreza-code/weighted-pancake-entry/reward.svg)](https://make.fun/bounty/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a)

Exact minimum-cost weighted pancake stack sorter in pure Python 3.13 (stdlib `os` only) for make.fun's [Weighted Pancake Flip Blitz](https://make.fun/bounty/u-wu-wu-weighted-pancake-flip-blitz-fastest-minimum-eb5e0b6a) bounty.

## Architecture
- **5-Op Bit-Parallel `Gap9` Abstraction + 9-Butterfly `8×512` Bit-Matrix Transpose (`_h512`, `<= 60` locals)**: Procedural 512-bit transition masks (zero hardcoded hex tables), fused sparse-frontier (`popcount <= 8`) / bit-parallel Dial's Dijkstra with 1-Lipschitz clamping at $d_0 = \max(h(s), h(s^{-1}))$, and a 9-butterfly `8×512` bitplane transpose unpacking all 512 heuristic values via `list(x.to_bytes(512, "little"))` with zero `LOAD_FAST_CHECK` instructions and 4-bit CPython 3.13 superinstruction fusion (`co_varnames[0..15]`).
- **Register-Allocated Unrolled 9-Tuple FIFO `BAE*` (`_bae9`, `<= 63` locals)**: 100% consistent forward ($h_F(x) = h(\text{gap9}(x))$) and backward ($h_B(x) = h(\text{gap9}(s^{-1} \circ x))$) heuristics, exact stopping condition $b_{\min,F} + b_{\min,B} \ge 2U - 1$, doubled-cost $g_2 = 2g$ storage, exact $b_{\min} + 4w_{\max}$ bucket cleanup bound (eliminating per-push max tracking and redundant `nb < limb` checks), zero-`LOAD_FAST_CHECK` local-slot layout (`<= 63` locals) with hot inner-loop variables pinned to `co_varnames[0..15]` for CPython 3.13 `LOAD_FAST_LOAD_FAST` / `STORE_FAST_LOAD_FAST` fusion, zero-slice 9-tuple transitions (`BUILD_TUPLE 9`), exact weight-GCD scaling, exact 1-flip early-exit proof, and exact bidirectional bytes bucket-Dijkstra fallback for $n \ne 9$.

## Run
```bash
python3 -P -s main.py
```
