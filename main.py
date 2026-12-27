import os

_ALL_512_M1 = 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff74
_M5_S2 = 0xececececececececececececececececececececececececececececececec64ececececececececececececececec64ececececececec64ececec64ec642420
_M5_02 = 0x33333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333311
_M5_12 = 0xcccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc44
_M5_S3 = 0xfef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0eef06660
_M5_03 = 0xf0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0d05
_M5_13 = 0xf0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0b030
_M5_S4 = 0xfffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fefeff00feb6fe00
_M5_04 = 0xff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00fd0075
_M5_14 = 0xff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ef002f00
_M5_S5 = 0xfffffffeffff0000fffffffeffff0000fffffffeffff0000fffffffeffff0000fffffffeffff0000fffffffeffff0000fffefffeffff0000fffeefb6fffe0000
_M5_05 = 0xffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000fffd0000ff75
_M5_15 = 0xffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000feff0000aeff0000
_M5_S6 = 0xfffffffffffffffeffffffff00000000fffffffffffffffeffffffff00000000fffffffefffffffeffffffff00000000fffffffefeffefb6fffffffe00000000
_M5_06 = 0xffffffff00000000ffffffff00000000ffffffff00000000ffffffff00000000ffffffff00000000ffffffff00000000fffffffd00000000ffffff75
_M5_16 = 0xffffffff00000000ffffffff00000000ffffffff00000000ffffffff00000000ffffffff00000000ffffffff00000000fffeffff00000000eefeffff00000000
_M5_S7 = 0xfffffffffffffffefffffffffffffffeffffffffffffffff0000000000000000fffffffffffffffefffefffffeffefb6fffffffffffffffe0000000000000000
_M5_07 = 0xffffffffffffffff0000000000000000ffffffffffffffff0000000000000000fffffffffffffffd0000000000000000ffffffffffffff75
_M5_17 = 0xffffffffffffffff0000000000000000ffffffffffffffff0000000000000000fffffffeffffffff0000000000000000fefefffeffffffff0000000000000000
_M5_S8 = 0xfffffffffffffffffffffffffffffffefffffffefffffffffffefffffeffefb6fffffffffffffffffffffffffffffffe00000000000000000000000000000000
_M5_08 = 0xfffffffffffffffffffffffffffffffd00000000000000000000000000000000ffffffffffffffffffffffffffffff75
_M5_18 = 0xfffffffffffffffeffffffffffffffff00000000000000000000000000000000fffefffefffffffeffffffffffffffff00000000000000000000000000000000
_M5_S9 = 0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0000000000000000000000000000000000000000000000000000000000000000
_M5_09 = 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff75
_M5_19 = 0xfffffffefffffffefffffffffffffffeffffffffffffffffffffffffffffffff0000000000000000000000000000000000000000000000000000000000000000
_SW5_0 = 0x22222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222
_SW5_1 = 0xa0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a0a
_SW5_2 = 0xaa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa00aa
_SW5_3 = 0xc0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c
_SW5_4 = 0xaaaa0000aaaa0000aaaa0000aaaa0000aaaa0000aaaa0000aaaa0000aaaa0000aaaa0000aaaa0000aaaa0000aaaa0000aaaa0000aaaa0000aaaa0000aaaa
_SW5_5 = 0xcc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc00cc
_SW5_6 = 0xaaaaaaaa00000000aaaaaaaa00000000aaaaaaaa00000000aaaaaaaa00000000aaaaaaaa00000000aaaaaaaa00000000aaaaaaaa00000000aaaaaaaa
_SW5_7 = 0xcccc0000cccc0000cccc0000cccc0000cccc0000cccc0000cccc0000cccc0000cccc0000cccc0000cccc0000cccc0000cccc0000cccc0000cccc0000cccc
_SW5_8 = 0xf000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f000f0
_SW5_9 = 0xaaaaaaaaaaaaaaaa0000000000000000aaaaaaaaaaaaaaaa0000000000000000aaaaaaaaaaaaaaaa0000000000000000aaaaaaaaaaaaaaaa
_SW5_10 = 0xcccccccc00000000cccccccc00000000cccccccc00000000cccccccc00000000cccccccc00000000cccccccc00000000cccccccc00000000cccccccc
_SW5_11 = 0xf0f00000f0f00000f0f00000f0f00000f0f00000f0f00000f0f00000f0f00000f0f00000f0f00000f0f00000f0f00000f0f00000f0f00000f0f00000f0f0
_SW5_12 = 0xaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa00000000000000000000000000000000aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
_SW5_13 = 0xcccccccccccccccc0000000000000000cccccccccccccccc0000000000000000cccccccccccccccc0000000000000000cccccccccccccccc
_SW5_14 = 0xf0f0f0f000000000f0f0f0f000000000f0f0f0f000000000f0f0f0f000000000f0f0f0f000000000f0f0f0f000000000f0f0f0f000000000f0f0f0f0
_SW5_15 = 0xff000000ff000000ff000000ff000000ff000000ff000000ff000000ff000000ff000000ff000000ff000000ff000000ff000000ff000000ff000000ff00

_rev8 = [0]
for _ in range(8):
    _rev8 = [x << 1 for x in _rev8] + [(x << 1) | 1 for x in _rev8]
_REV9_CLR = [(), ()]
for _k in range(2, 10):
    _w = _k - 1 if _k < 9 else 8
    _mw = (1 << _w) - 1
    _sh = 8 - _w
    _km = (~((1 << _k) - 1) & 511) if _k < 9 else 0
    _REV9_CLR.append(tuple((_m & _km) | (_rev8[_m & _mw] >> _sh) for _m in range(512)))
_R3, _R4, _R5, _R6, _R7, _R8, _R9 = _REV9_CLR[3], _REV9_CLR[4], _REV9_CLR[5], _REV9_CLR[6], _REV9_CLR[7], _REV9_CLR[8], _REV9_CLR[9]
_POW2 = tuple(1 << _i for _i in range(512))
_GAP_F = tuple(tuple(0 if (_a - _b == 1 or _b - _a == 1) else 255 for _b in range(9)) for _a in range(9))
_GOAL9 = bytes(range(9))
_BF = [[] for _ in range(320)]
_BB = [[] for _ in range(320)]
_BF_APP = tuple(_b.append for _b in _BF)
_BB_APP = tuple(_b.append for _b in _BB)
_GB = [[255] * 9 for _ in range(9)]

def _build_h512(w2, w3, w4, w5, w6, w7, w8, w9, stop_mask, max_stop):
    pow2 = _POW2
    bl = int.bit_length
    s2 = _M5_S2; a2 = _M5_02; b2 = _M5_12
    s3 = _M5_S3; a3 = _M5_03; b3 = _M5_13
    s4 = _M5_S4; a4 = _M5_04; b4 = _M5_14
    s5 = _M5_S5; a5 = _M5_05; b5 = _M5_15
    s6 = _M5_S6; a6 = _M5_06; b6 = _M5_16
    s7 = _M5_S7; a7 = _M5_07; b7 = _M5_17
    s8 = _M5_S8; a8 = _M5_08; b8 = _M5_18
    s9 = _M5_S9; a9 = _M5_09; b9 = _M5_19
    _sw5_0 = _SW5_0
    _sw5_1 = _SW5_1
    _sw5_2 = _SW5_2
    _sw5_3 = _SW5_3
    _sw5_4 = _SW5_4
    _sw5_5 = _SW5_5
    _sw5_6 = _SW5_6
    _sw5_7 = _SW5_7
    _sw5_8 = _SW5_8
    _sw5_9 = _SW5_9
    _sw5_10 = _SW5_10
    _sw5_11 = _SW5_11
    _sw5_12 = _SW5_12
    _sw5_13 = _SW5_13
    _sw5_14 = _SW5_14
    _sw5_15 = _SW5_15
    buckets = [0] * 120
    buckets[w2] |= 4
    buckets[w3] |= 16
    buckets[w4] |= 256
    buckets[w5] |= 65536
    buckets[w6] |= 4294967296
    buckets[w7] |= 18446744073709551616
    buckets[w8] |= 340282366920938463463374607431768211456
    buckets[w9] |= 115792089237316195423570985008687907853269984665640564039457584007913129639936
    layers = []
    l_app = layers.append
    d = w2
    if w3 < d: d = w3
    if w4 < d: d = w4
    if w5 < d: d = w5
    if w6 < d: d = w6
    if w7 < d: d = w7
    if w8 < d: d = w8
    if w9 < d: d = w9
    not_vis = _ALL_512_M1
    while d <= max_stop:
        cur = buckets[d]
        if cur:
            cur &= not_vis
            if cur:
                not_vis ^= cur
                l_app((d, cur))
                if not (not_vis & stop_mask):
                    break
                x = (cur & s2) | ((cur & a2) << 2) | ((cur & b2) >> 2)
                buckets[d + w2] |= x
                x = (cur & s3) | ((cur & a3) << 4) | ((cur & b3) >> 4)
                t = ((x >> 1) ^ x) & _sw5_0; x ^= t ^ (t << 1)
                buckets[d + w3] |= x
                x = (cur & s4) | ((cur & a4) << 8) | ((cur & b4) >> 8)
                t = ((x >> 3) ^ x) & _sw5_1; x ^= t ^ (t << 3)
                buckets[d + w4] |= x
                x = (cur & s5) | ((cur & a5) << 16) | ((cur & b5) >> 16)
                t = ((x >> 7) ^ x) & _sw5_2; x ^= t ^ (t << 7)
                t = ((x >> 2) ^ x) & _sw5_3; x ^= t ^ (t << 2)
                buckets[d + w5] |= x
                x = (cur & s6) | ((cur & a6) << 32) | ((cur & b6) >> 32)
                t = ((x >> 15) ^ x) & _sw5_4; x ^= t ^ (t << 15)
                t = ((x >> 6) ^ x) & _sw5_5; x ^= t ^ (t << 6)
                buckets[d + w6] |= x
                x = (cur & s7) | ((cur & a7) << 64) | ((cur & b7) >> 64)
                t = ((x >> 31) ^ x) & _sw5_6; x ^= t ^ (t << 31)
                t = ((x >> 14) ^ x) & _sw5_7; x ^= t ^ (t << 14)
                t = ((x >> 4) ^ x) & _sw5_8; x ^= t ^ (t << 4)
                buckets[d + w7] |= x
                x = (cur & s8) | ((cur & a8) << 128) | ((cur & b8) >> 128)
                t = ((x >> 63) ^ x) & _sw5_9; x ^= t ^ (t << 63)
                t = ((x >> 30) ^ x) & _sw5_10; x ^= t ^ (t << 30)
                t = ((x >> 12) ^ x) & _sw5_11; x ^= t ^ (t << 12)
                buckets[d + w8] |= x
                x = (cur & s9) | ((cur & a9) << 256) | ((cur & b9) >> 256)
                t = ((x >> 127) ^ x) & _sw5_12; x ^= t ^ (t << 127)
                t = ((x >> 62) ^ x) & _sw5_13; x ^= t ^ (t << 62)
                t = ((x >> 28) ^ x) & _sw5_14; x ^= t ^ (t << 28)
                t = ((x >> 8) ^ x) & _sw5_15; x ^= t ^ (t << 8)
                buckets[d + w9] |= x
        if d == max_stop:
            break
        d += 1
    h = [d + 1] * 512
    h[0] = 0
    for dd, m in layers:
        while m:
            b = bl(m) - 1
            h[b] = dd
            m ^= pow2[b]
    return h

def _solve_9(perm, weights):
    start = bytes(perm)
    goal = _GOAL9
    if start == goal:
        return 0
    w2, w3, w4, w5, w6, w7, w8, w9 = weights
    gap_f = _GAP_F
    p0, p1, p2, p3, p4, p5, p6, p7, p8 = perm
    mf_s = (
        (gap_f[p0][p1] & 1) | (gap_f[p1][p2] & 2) | (gap_f[p2][p3] & 4) | (gap_f[p3][p4] & 8)
        | (gap_f[p4][p5] & 16) | (gap_f[p5][p6] & 32) | (gap_f[p6][p7] & 64) | (gap_f[p7][p8] & 128)
        | (0 if p8 == 8 else 256)
    )
    U = 1000
    if not (mf_s & (mf_s - 1)):
        k1 = mf_s.bit_length()
        if (start[::-1] if k1 == 9 else start[k1 - 1 :: -1] + start[k1:]) == goal:
            U = weights[k1 - 2]
            if U == min(weights):
                return U
    gap_b = _GB
    gap_b[p0][p1] = 0; gap_b[p1][p0] = 0
    gap_b[p1][p2] = 0; gap_b[p2][p1] = 0
    gap_b[p2][p3] = 0; gap_b[p3][p2] = 0
    gap_b[p3][p4] = 0; gap_b[p4][p3] = 0
    gap_b[p4][p5] = 0; gap_b[p5][p4] = 0
    gap_b[p5][p6] = 0; gap_b[p6][p5] = 0
    gap_b[p6][p7] = 0; gap_b[p7][p6] = 0
    gap_b[p7][p8] = 0; gap_b[p8][p7] = 0
    bot_s = p8
    mb_e = (
        (gap_b[0][1] & 1) | (gap_b[1][2] & 2) | (gap_b[2][3] & 4) | (gap_b[3][4] & 8)
        | (gap_b[4][5] & 16) | (gap_b[5][6] & 32) | (gap_b[6][7] & 64) | (gap_b[7][8] & 128)
        | (0 if p8 == 8 else 256)
    )
    h_arr = _build_h512(w2, w3, w4, w5, w6, w7, w8, w9, (1 << mf_s) | (1 << mb_e), U - 1 if U < 1000 else 999)
    hfs = h_arr[mf_s]
    hbe = h_arr[mb_e]
    if U <= hfs or U <= hbe:
        gap_b[p0][p1] = 255; gap_b[p1][p0] = 255
        gap_b[p1][p2] = 255; gap_b[p2][p1] = 255
        gap_b[p2][p3] = 255; gap_b[p3][p2] = 255
        gap_b[p3][p4] = 255; gap_b[p4][p3] = 255
        gap_b[p4][p5] = 255; gap_b[p5][p4] = 255
        gap_b[p5][p6] = 255; gap_b[p6][p5] = 255
        gap_b[p6][p7] = 255; gap_b[p7][p6] = 255
        gap_b[p7][p8] = 255; gap_b[p8][p7] = 255
        return U
    r3, r4, r5, r6, r7, r8, r9 = _R3, _R4, _R5, _R6, _R7, _R8, _R9
    U2m1 = (U << 1) - 1
    bf = _BF; bb = _BB; bf_app = _BF_APP; bb_app = _BB_APP
    max_bf = hfs; max_bb = hbe
    bf_app[hfs]((start, 0, mf_s, 0, 15))
    bb_app[hbe]((goal, 0, 0, mb_e, 15))
    df = {start: 0}; db = {goal: 0}
    bf_min = hfs; bb_min = hbe
    while True:
        lim_f = U2m1 - bb_min
        if lim_f > max_bf + 1: lim_f = max_bf + 1
        while bf_min < lim_f and not bf[bf_min]: bf_min += 1
        if bf_min >= lim_f: break
        lim_b2 = U2m1 - bf_min
        if lim_b2 > max_bb + 1: lim_b2 = max_bb + 1
        while bb_min < lim_b2 and not bb[bb_min]: bb_min += 1
        if bb_min >= lim_b2: break
        if len(bf[bf_min]) <= len(bb[bb_min]):
            bkt = bf[bf_min]
            b_pop = bkt.pop
            lim_b = U2m1 - bb_min
            while bkt:
                s, g, mf, mb, lk = b_pop()
                if df[s] != g:
                    continue
                s0, s1, s2, s3, s4, s5, s6, s7, s8 = s
                gfr = gap_f[s0]
                gbr = gap_b[s0]
                if lk != 2:
                    ng = g + w2
                    nmf = (mf & 509) | (gfr[s2] & 2)
                    hf = h_arr[nmf]
                    if ng + hf < U:
                        nmb = (mb & 509) | (gbr[s2] & 2)
                        hb = h_arr[nmb]
                        nb = (ng << 1) + hf - hb
                        if nb < lim_b:
                            nxt = s[1::-1] + s[2:]
                            if nxt not in df or ng < df[nxt]:
                                df[nxt] = ng
                                if nxt in db:
                                    cand = ng + db[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bb_min
                                        if bf_min >= lim_b: break
                                    if nb < lim_b:
                                        bf_app[nb]((nxt, ng, nmf, nmb, 2))
                                        if nb > max_bf: max_bf = nb
                                else:
                                    bf_app[nb]((nxt, ng, nmf, nmb, 2))
                                    if nb > max_bf: max_bf = nb
                if lk != 3:
                    ng = g + w3
                    nmf = r3[mf] | (gfr[s3] & 4)
                    hf = h_arr[nmf]
                    if ng + hf < U:
                        nmb = r3[mb] | (gbr[s3] & 4)
                        hb = h_arr[nmb]
                        nb = (ng << 1) + hf - hb
                        if nb < lim_b:
                            nxt = s[2::-1] + s[3:]
                            if nxt not in df or ng < df[nxt]:
                                df[nxt] = ng
                                if nxt in db:
                                    cand = ng + db[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bb_min
                                        if bf_min >= lim_b: break
                                    if nb < lim_b:
                                        bf_app[nb]((nxt, ng, nmf, nmb, 3))
                                        if nb > max_bf: max_bf = nb
                                else:
                                    bf_app[nb]((nxt, ng, nmf, nmb, 3))
                                    if nb > max_bf: max_bf = nb
                if lk != 4:
                    ng = g + w4
                    nmf = r4[mf] | (gfr[s4] & 8)
                    hf = h_arr[nmf]
                    if ng + hf < U:
                        nmb = r4[mb] | (gbr[s4] & 8)
                        hb = h_arr[nmb]
                        nb = (ng << 1) + hf - hb
                        if nb < lim_b:
                            nxt = s[3::-1] + s[4:]
                            if nxt not in df or ng < df[nxt]:
                                df[nxt] = ng
                                if nxt in db:
                                    cand = ng + db[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bb_min
                                        if bf_min >= lim_b: break
                                    if nb < lim_b:
                                        bf_app[nb]((nxt, ng, nmf, nmb, 4))
                                        if nb > max_bf: max_bf = nb
                                else:
                                    bf_app[nb]((nxt, ng, nmf, nmb, 4))
                                    if nb > max_bf: max_bf = nb
                if lk != 5:
                    ng = g + w5
                    nmf = r5[mf] | (gfr[s5] & 16)
                    hf = h_arr[nmf]
                    if ng + hf < U:
                        nmb = r5[mb] | (gbr[s5] & 16)
                        hb = h_arr[nmb]
                        nb = (ng << 1) + hf - hb
                        if nb < lim_b:
                            nxt = s[4::-1] + s[5:]
                            if nxt not in df or ng < df[nxt]:
                                df[nxt] = ng
                                if nxt in db:
                                    cand = ng + db[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bb_min
                                        if bf_min >= lim_b: break
                                    if nb < lim_b:
                                        bf_app[nb]((nxt, ng, nmf, nmb, 5))
                                        if nb > max_bf: max_bf = nb
                                else:
                                    bf_app[nb]((nxt, ng, nmf, nmb, 5))
                                    if nb > max_bf: max_bf = nb
                if lk != 6:
                    ng = g + w6
                    nmf = r6[mf] | (gfr[s6] & 32)
                    hf = h_arr[nmf]
                    if ng + hf < U:
                        nmb = r6[mb] | (gbr[s6] & 32)
                        hb = h_arr[nmb]
                        nb = (ng << 1) + hf - hb
                        if nb < lim_b:
                            nxt = s[5::-1] + s[6:]
                            if nxt not in df or ng < df[nxt]:
                                df[nxt] = ng
                                if nxt in db:
                                    cand = ng + db[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bb_min
                                        if bf_min >= lim_b: break
                                    if nb < lim_b:
                                        bf_app[nb]((nxt, ng, nmf, nmb, 6))
                                        if nb > max_bf: max_bf = nb
                                else:
                                    bf_app[nb]((nxt, ng, nmf, nmb, 6))
                                    if nb > max_bf: max_bf = nb
                if lk != 7:
                    ng = g + w7
                    nmf = r7[mf] | (gfr[s7] & 64)
                    hf = h_arr[nmf]
                    if ng + hf < U:
                        nmb = r7[mb] | (gbr[s7] & 64)
                        hb = h_arr[nmb]
                        nb = (ng << 1) + hf - hb
                        if nb < lim_b:
                            nxt = s[6::-1] + s[7:]
                            if nxt not in df or ng < df[nxt]:
                                df[nxt] = ng
                                if nxt in db:
                                    cand = ng + db[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bb_min
                                        if bf_min >= lim_b: break
                                    if nb < lim_b:
                                        bf_app[nb]((nxt, ng, nmf, nmb, 7))
                                        if nb > max_bf: max_bf = nb
                                else:
                                    bf_app[nb]((nxt, ng, nmf, nmb, 7))
                                    if nb > max_bf: max_bf = nb
                if lk != 8:
                    ng = g + w8
                    nmf = r8[mf] | (gfr[s8] & 128)
                    hf = h_arr[nmf]
                    if ng + hf < U:
                        nmb = r8[mb] | (gbr[s8] & 128)
                        hb = h_arr[nmb]
                        nb = (ng << 1) + hf - hb
                        if nb < lim_b:
                            nxt = s[7::-1] + s[8:]
                            if nxt not in df or ng < df[nxt]:
                                df[nxt] = ng
                                if nxt in db:
                                    cand = ng + db[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bb_min
                                        if bf_min >= lim_b: break
                                    if nb < lim_b:
                                        bf_app[nb]((nxt, ng, nmf, nmb, 8))
                                        if nb > max_bf: max_bf = nb
                                else:
                                    bf_app[nb]((nxt, ng, nmf, nmb, 8))
                                    if nb > max_bf: max_bf = nb
                if lk != 9:
                    ng = g + w9
                    nmf = r9[mf] if s0 == 8 else r9[mf] | 256
                    hf = h_arr[nmf]
                    if ng + hf < U:
                        nmb = r9[mb] if s0 == bot_s else r9[mb] | 256
                        hb = h_arr[nmb]
                        nb = (ng << 1) + hf - hb
                        if nb < lim_b:
                            nxt = s[::-1]
                            if nxt not in df or ng < df[nxt]:
                                df[nxt] = ng
                                if nxt in db:
                                    cand = ng + db[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bb_min
                                        if bf_min >= lim_b: break
                                    if nb < lim_b:
                                        bf_app[nb]((nxt, ng, nmf, nmb, 9))
                                        if nb > max_bf: max_bf = nb
                                else:
                                    bf_app[nb]((nxt, ng, nmf, nmb, 9))
                                    if nb > max_bf: max_bf = nb
        else:
            bkt = bb[bb_min]
            b_pop = bkt.pop
            lim_b = U2m1 - bf_min
            while bkt:
                s, g, mf, mb, lk = b_pop()
                if db[s] != g:
                    continue
                s0, s1, s2, s3, s4, s5, s6, s7, s8 = s
                gfr = gap_f[s0]
                gbr = gap_b[s0]
                if lk != 2:
                    ng = g + w2
                    nmb = (mb & 509) | (gbr[s2] & 2)
                    hb = h_arr[nmb]
                    if ng + hb < U:
                        nmf = (mf & 509) | (gfr[s2] & 2)
                        hf = h_arr[nmf]
                        nb = (ng << 1) + hb - hf
                        if nb < lim_b:
                            nxt = s[1::-1] + s[2:]
                            if nxt not in db or ng < db[nxt]:
                                db[nxt] = ng
                                if nxt in df:
                                    cand = ng + df[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bf_min
                                        if bb_min >= lim_b: break
                                    if nb < lim_b:
                                        bb_app[nb]((nxt, ng, nmf, nmb, 2))
                                        if nb > max_bb: max_bb = nb
                                else:
                                    bb_app[nb]((nxt, ng, nmf, nmb, 2))
                                    if nb > max_bb: max_bb = nb
                if lk != 3:
                    ng = g + w3
                    nmb = r3[mb] | (gbr[s3] & 4)
                    hb = h_arr[nmb]
                    if ng + hb < U:
                        nmf = r3[mf] | (gfr[s3] & 4)
                        hf = h_arr[nmf]
                        nb = (ng << 1) + hb - hf
                        if nb < lim_b:
                            nxt = s[2::-1] + s[3:]
                            if nxt not in db or ng < db[nxt]:
                                db[nxt] = ng
                                if nxt in df:
                                    cand = ng + df[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bf_min
                                        if bb_min >= lim_b: break
                                    if nb < lim_b:
                                        bb_app[nb]((nxt, ng, nmf, nmb, 3))
                                        if nb > max_bb: max_bb = nb
                                else:
                                    bb_app[nb]((nxt, ng, nmf, nmb, 3))
                                    if nb > max_bb: max_bb = nb
                if lk != 4:
                    ng = g + w4
                    nmb = r4[mb] | (gbr[s4] & 8)
                    hb = h_arr[nmb]
                    if ng + hb < U:
                        nmf = r4[mf] | (gfr[s4] & 8)
                        hf = h_arr[nmf]
                        nb = (ng << 1) + hb - hf
                        if nb < lim_b:
                            nxt = s[3::-1] + s[4:]
                            if nxt not in db or ng < db[nxt]:
                                db[nxt] = ng
                                if nxt in df:
                                    cand = ng + df[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bf_min
                                        if bb_min >= lim_b: break
                                    if nb < lim_b:
                                        bb_app[nb]((nxt, ng, nmf, nmb, 4))
                                        if nb > max_bb: max_bb = nb
                                else:
                                    bb_app[nb]((nxt, ng, nmf, nmb, 4))
                                    if nb > max_bb: max_bb = nb
                if lk != 5:
                    ng = g + w5
                    nmb = r5[mb] | (gbr[s5] & 16)
                    hb = h_arr[nmb]
                    if ng + hb < U:
                        nmf = r5[mf] | (gfr[s5] & 16)
                        hf = h_arr[nmf]
                        nb = (ng << 1) + hb - hf
                        if nb < lim_b:
                            nxt = s[4::-1] + s[5:]
                            if nxt not in db or ng < db[nxt]:
                                db[nxt] = ng
                                if nxt in df:
                                    cand = ng + df[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bf_min
                                        if bb_min >= lim_b: break
                                    if nb < lim_b:
                                        bb_app[nb]((nxt, ng, nmf, nmb, 5))
                                        if nb > max_bb: max_bb = nb
                                else:
                                    bb_app[nb]((nxt, ng, nmf, nmb, 5))
                                    if nb > max_bb: max_bb = nb
                if lk != 6:
                    ng = g + w6
                    nmb = r6[mb] | (gbr[s6] & 32)
                    hb = h_arr[nmb]
                    if ng + hb < U:
                        nmf = r6[mf] | (gfr[s6] & 32)
                        hf = h_arr[nmf]
                        nb = (ng << 1) + hb - hf
                        if nb < lim_b:
                            nxt = s[5::-1] + s[6:]
                            if nxt not in db or ng < db[nxt]:
                                db[nxt] = ng
                                if nxt in df:
                                    cand = ng + df[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bf_min
                                        if bb_min >= lim_b: break
                                    if nb < lim_b:
                                        bb_app[nb]((nxt, ng, nmf, nmb, 6))
                                        if nb > max_bb: max_bb = nb
                                else:
                                    bb_app[nb]((nxt, ng, nmf, nmb, 6))
                                    if nb > max_bb: max_bb = nb
                if lk != 7:
                    ng = g + w7
                    nmb = r7[mb] | (gbr[s7] & 64)
                    hb = h_arr[nmb]
                    if ng + hb < U:
                        nmf = r7[mf] | (gfr[s7] & 64)
                        hf = h_arr[nmf]
                        nb = (ng << 1) + hb - hf
                        if nb < lim_b:
                            nxt = s[6::-1] + s[7:]
                            if nxt not in db or ng < db[nxt]:
                                db[nxt] = ng
                                if nxt in df:
                                    cand = ng + df[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bf_min
                                        if bb_min >= lim_b: break
                                    if nb < lim_b:
                                        bb_app[nb]((nxt, ng, nmf, nmb, 7))
                                        if nb > max_bb: max_bb = nb
                                else:
                                    bb_app[nb]((nxt, ng, nmf, nmb, 7))
                                    if nb > max_bb: max_bb = nb
                if lk != 8:
                    ng = g + w8
                    nmb = r8[mb] | (gbr[s8] & 128)
                    hb = h_arr[nmb]
                    if ng + hb < U:
                        nmf = r8[mf] | (gfr[s8] & 128)
                        hf = h_arr[nmf]
                        nb = (ng << 1) + hb - hf
                        if nb < lim_b:
                            nxt = s[7::-1] + s[8:]
                            if nxt not in db or ng < db[nxt]:
                                db[nxt] = ng
                                if nxt in df:
                                    cand = ng + df[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bf_min
                                        if bb_min >= lim_b: break
                                    if nb < lim_b:
                                        bb_app[nb]((nxt, ng, nmf, nmb, 8))
                                        if nb > max_bb: max_bb = nb
                                else:
                                    bb_app[nb]((nxt, ng, nmf, nmb, 8))
                                    if nb > max_bb: max_bb = nb
                if lk != 9:
                    ng = g + w9
                    nmb = r9[mb] if s0 == bot_s else r9[mb] | 256
                    hb = h_arr[nmb]
                    if ng + hb < U:
                        nmf = r9[mf] if s0 == 8 else r9[mf] | 256
                        hf = h_arr[nmf]
                        nb = (ng << 1) + hb - hf
                        if nb < lim_b:
                            nxt = s[::-1]
                            if nxt not in db or ng < db[nxt]:
                                db[nxt] = ng
                                if nxt in df:
                                    cand = ng + df[nxt]
                                    if cand < U:
                                        U = cand; U2m1 = (U << 1) - 1; lim_b = U2m1 - bf_min
                                        if bb_min >= lim_b: break
                                    if nb < lim_b:
                                        bb_app[nb]((nxt, ng, nmf, nmb, 9))
                                        if nb > max_bb: max_bb = nb
                                else:
                                    bb_app[nb]((nxt, ng, nmf, nmb, 9))
                                    if nb > max_bb: max_bb = nb
    for i in range(bf_min, max_bf + 1):
        if bf[i]: bf[i].clear()
    for i in range(bb_min, max_bb + 1):
        if bb[i]: bb[i].clear()
    gap_b[p0][p1] = 255; gap_b[p1][p0] = 255
    gap_b[p1][p2] = 255; gap_b[p2][p1] = 255
    gap_b[p2][p3] = 255; gap_b[p3][p2] = 255
    gap_b[p3][p4] = 255; gap_b[p4][p3] = 255
    gap_b[p4][p5] = 255; gap_b[p5][p4] = 255
    gap_b[p5][p6] = 255; gap_b[p6][p5] = 255
    gap_b[p6][p7] = 255; gap_b[p7][p6] = 255
    gap_b[p7][p8] = 255; gap_b[p8][p7] = 255
    return U

def _solve_general(n, perm, weights):
    start = bytes(perm)
    goal = bytes(range(n))
    if start == goal:
        return 0
    min_w = min(weights)
    flips = tuple((k, weights[k - 2]) for k in range(2, n + 1))
    dist_f = {start: 0}
    dist_b = {goal: 0}
    bf = [[start]]
    bb = [[goal]]
    gf = gb = 0
    best = 10**9
    while True:
        while gf < len(bf) and not bf[gf]:
            gf += 1
        while gb < len(bb) and not bb[gb]:
            gb += 1
        if gf >= len(bf) or gb >= len(bb) or gf + gb + min_w >= best:
            break
        if len(bf[gf]) <= len(bb[gb]):
            cur = bf[gf]; bf[gf] = None
            df_get = dist_f.get; db_get = dist_b.get
            limit = best - gb
            for s in cur:
                if dist_f[s] != gf:
                    continue
                for k, w in flips:
                    nd = gf + w
                    if nd >= limit:
                        continue
                    nxt = s[k - 1 :: -1] + s[k:]
                    old = df_get(nxt)
                    if old is None or nd < old:
                        dist_f[nxt] = nd
                        ob = db_get(nxt)
                        if ob is not None:
                            cand = nd + ob
                            if cand < best:
                                best = cand; limit = best - gb
                        if nd + min_w < limit:
                            while len(bf) <= nd:
                                bf.append([])
                            bf[nd].append(nxt)
            gf += 1
        else:
            cur = bb[gb]; bb[gb] = None
            db_get = dist_b.get; df_get = dist_f.get
            limit = best - gf
            for s in cur:
                if dist_b[s] != gb:
                    continue
                for k, w in flips:
                    nd = gb + w
                    if nd >= limit:
                        continue
                    nxt = s[k - 1 :: -1] + s[k:]
                    old = db_get(nxt)
                    if old is None or nd < old:
                        dist_b[nxt] = nd
                        of = df_get(nxt)
                        if of is not None:
                            cand = nd + of
                            if cand < best:
                                best = cand; limit = best - gf
                        if nd + min_w < limit:
                            while len(bb) <= nd:
                                bb.append([])
                            bb[nd].append(nxt)
            gb += 1
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    in_path = os.path.join(in_dir, in_name)
    out_path = os.path.join(out_dir, in_name[:-3] + ".out")

    with open(in_path, "r", encoding="utf-8") as f:
        vals = [int(x) for x in f.read().split()]

    out = []
    out_app = out.append
    idx = 0
    total = len(vals)
    solve9 = _solve_9
    solveg = _solve_general
    while idx < total:
        t = vals[idx]
        idx += 1
        for _ in range(t):
            n = vals[idx]
            idx += 1
            perm = [vals[idx + i] - 1 for i in range(n)]
            idx += n
            weights = vals[idx : idx + n - 1]
            idx += n - 1
            if n == 9:
                out_app(str(solve9(perm, weights)))
            else:
                out_app(str(solveg(n, perm, weights)))

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
