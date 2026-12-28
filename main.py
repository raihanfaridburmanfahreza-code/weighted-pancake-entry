import os

_M5 = (
    0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff74,
    0xececececececececececececececececececececececececececececececec64ececececececececececececececec64ececececececec64ececec64ec642420,
    0x33333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333311,
    0xcccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc44,
    0xfef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0fef0eef06660,
    0xf0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0d05,
    0xf0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0b030,
    0xfffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fffeff00fefeff00feb6fe00,
    0xff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00fd0075,
    0xff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ef002f00,
    0xfffffffeffff0000fffffffeffff0000fffffffeffff0000fffffffeffff0000fffffffeffff0000fffffffeffff0000fffefffeffff0000fffeefb6fffe0000,
    0xffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000fffd0000ff75,
    0xffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000feff0000aeff0000,
    0xfffffffffffffffeffffffff00000000fffffffffffffffeffffffff00000000fffffffefffffffeffffffff00000000fffffffefeffefb6fffffffe00000000,
    0xffffffff00000000ffffffff00000000ffffffff00000000ffffffff00000000ffffffff00000000ffffffff00000000fffffffd00000000ffffff75,
    0xffffffff00000000ffffffff00000000ffffffff00000000ffffffff00000000ffffffff00000000ffffffff00000000fffeffff00000000eefeffff00000000,
    0xfffffffffffffffefffffffffffffffeffffffffffffffff0000000000000000fffffffffffffffefffefffffeffefb6fffffffffffffffe0000000000000000,
    0xffffffffffffffff0000000000000000ffffffffffffffff0000000000000000fffffffffffffffd0000000000000000ffffffffffffff75,
    0xffffffffffffffff0000000000000000ffffffffffffffff0000000000000000fffffffeffffffff0000000000000000fefefffeffffffff0000000000000000,
    0xfffffffffffffffffffffffffffffffefffffffefffffffffffefffffeffefb6fffffffffffffffffffffffffffffffe00000000000000000000000000000000,
    0xfffffffffffffffffffffffffffffffd00000000000000000000000000000000ffffffffffffffffffffffffffffff75,
    0xfffffffffffffffeffffffffffffffff00000000000000000000000000000000fffefffefffffffeffffffffffffffff00000000000000000000000000000000,
    0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0000000000000000000000000000000000000000000000000000000000000000,
    0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff75,
    0xfffffffefffffffefffffffffffffffeffffffffffffffffffffffffffffffff0000000000000000000000000000000000000000000000000000000000000000,
)

_GOAL9 = (0, 1, 2, 3, 4, 5, 6, 7, 8)
_INIT9 = False
_WCACHE = {}


def _init_9():
    global _INIT9, _SW, _POW2, _GAP_F01, _GB01, _BF, _BB, _RP
    a512 = (1 << 512) - 1
    bo = []
    for b in range(8):
        s = 1 << b
        bo.append((a512 // ((1 << (s << 1)) - 1)) * (((1 << s) - 1) << s))
    _SW = tuple(bo[i] & ~bo[j] for i, j in ((0,1),(0,2),(0,3),(1,2),(0,4),(1,3),(0,5),(1,4),(2,3),(0,6),(1,5),(2,4),(0,7),(1,6),(2,5),(3,4)))
    rev8 = [0]
    for _ in range(8):
        rev8 = [x << 1 for x in rev8] + [(x << 1) | 1 for x in rev8]
    rps = [[[m & 509, (m & 509) | 2] for m in range(512)]]
    for k in range(3, 9):
        w = k - 1; mw = (1 << w) - 1; sh = 8 - w; km = (~((1 << k) - 1)) & 511; bit = 1 << w
        arr = [None] * 512
        for m in range(512):
            r = (m & km) | (rev8[m & mw] >> sh); arr[m] = [r, r | bit]
        rps.append(arr)
    rps.append([[rev8[m & 255], rev8[m & 255] | 256] for m in range(512)])
    _RP = tuple(rps)
    _POW2 = [1 << i for i in range(512)]
    _GAP_F01 = [
        [1,0,1,1,1,1,1,1,1],[0,1,0,1,1,1,1,1,1],[1,0,1,0,1,1,1,1,1],
        [1,1,0,1,0,1,1,1,1],[1,1,1,0,1,0,1,1,1],[1,1,1,1,0,1,0,1,1],
        [1,1,1,1,1,0,1,0,1],[1,1,1,1,1,1,0,1,0],[1,1,1,1,1,1,1,0,1],
    ]
    _GB01 = [[1] * 9 for _ in range(9)]
    _BF = [[] for _ in range(320)]
    _BB = [[] for _ in range(320)]
    _INIT9 = True


def _build_h512(w2, w3, w4, w5, w6, w7, w8, w9, stop_mask, max_stop):
    pow2 = _POW2; bl = int.bit_length
    not_vis, s2, a2, b2, s3, a3, b3, s4, a4, b4, s5, a5, b5, s6, a6, b6, s7, a7, b7, s8, a8, b8, s9, a9, b9 = _M5
    sw0, sw1, sw2, sw3, sw4, sw5, sw6, sw7, sw8, sw9, sw10, sw11, sw12, sw13, sw14, sw15 = _SW
    buckets = [0] * 92
    buckets[w2] |= 4; buckets[w3] |= 16; buckets[w4] |= 256; buckets[w5] |= 65536
    buckets[w6] |= 4294967296; buckets[w7] |= 18446744073709551616
    buckets[w8] |= 340282366920938463463374607431768211456
    buckets[w9] |= 115792089237316195423570985008687907853269984665640564039457584007913129639936
    layers = []; l_app = layers.append
    d = w2
    if w3 < d: d = w3
    if w4 < d: d = w4
    if w5 < d: d = w5
    if w6 < d: d = w6
    if w7 < d: d = w7
    if w8 < d: d = w8
    if w9 < d: d = w9
    while d <= max_stop:
        cur = buckets[d] & not_vis
        if cur:
            not_vis ^= cur; l_app((d, cur))
            if not (not_vis & stop_mask):
                break
            buckets[d + w2] |= (cur & s2) | ((cur & a2) << 2) | ((cur & b2) >> 2)
            x = (cur & s3) | ((cur & a3) << 4) | ((cur & b3) >> 4); t = ((x >> 1) ^ x) & sw0; x ^= t ^ (t << 1); buckets[d + w3] |= x
            x = (cur & s4) | ((cur & a4) << 8) | ((cur & b4) >> 8); t = ((x >> 3) ^ x) & sw1; x ^= t ^ (t << 3); buckets[d + w4] |= x
            x = (cur & s5) | ((cur & a5) << 16) | ((cur & b5) >> 16); t = ((x >> 7) ^ x) & sw2; x ^= t ^ (t << 7); t = ((x >> 2) ^ x) & sw3; x ^= t ^ (t << 2); buckets[d + w5] |= x
            x = (cur & s6) | ((cur & a6) << 32) | ((cur & b6) >> 32); t = ((x >> 15) ^ x) & sw4; x ^= t ^ (t << 15); t = ((x >> 6) ^ x) & sw5; x ^= t ^ (t << 6); buckets[d + w6] |= x
            x = (cur & s7) | ((cur & a7) << 64) | ((cur & b7) >> 64); t = ((x >> 31) ^ x) & sw6; x ^= t ^ (t << 31); t = ((x >> 14) ^ x) & sw7; x ^= t ^ (t << 14); t = ((x >> 4) ^ x) & sw8; x ^= t ^ (t << 4); buckets[d + w7] |= x
            x = (cur & s8) | ((cur & a8) << 128) | ((cur & b8) >> 128); t = ((x >> 63) ^ x) & sw9; x ^= t ^ (t << 63); t = ((x >> 30) ^ x) & sw10; x ^= t ^ (t << 30); t = ((x >> 12) ^ x) & sw11; x ^= t ^ (t << 12); buckets[d + w8] |= x
            x = (cur & s9) | ((cur & a9) << 256) | ((cur & b9) >> 256); t = ((x >> 127) ^ x) & sw12; x ^= t ^ (t << 127); t = ((x >> 62) ^ x) & sw13; x ^= t ^ (t << 62); t = ((x >> 28) ^ x) & sw14; x ^= t ^ (t << 28); t = ((x >> 8) ^ x) & sw15; x ^= t ^ (t << 8); buckets[d + w9] |= x
        if d == max_stop:
            break
        d += 1
    h = [d + 1] * 512
    h[0] = 0
    for dd, m in layers:
        while m:
            b = bl(m) - 1; h[b] = dd; m ^= pow2[b]
    return h, d


def _solve_9(perm, weights):
    if not _INIT9:
        _init_9()
    start = tuple(perm)
    goal = _GOAL9
    if start == goal:
        return 0
    w2, w3, w4, w5, w6, w7, w8, w9 = weights
    scale = 1
    if w2 == w3 == w4 == w5 == w6 == w7 == w8 == w9:
        if w2 > 1:
            scale = w2; w2 = w3 = w4 = w5 = w6 = w7 = w8 = w9 = 1
    elif not ((w2 | w3 | w4 | w5 | w6 | w7 | w8 | w9) & 1):
        while not ((w2 | w3 | w4 | w5 | w6 | w7 | w8 | w9) & 1):
            w2 >>= 1; w3 >>= 1; w4 >>= 1; w5 >>= 1; w6 >>= 1; w7 >>= 1; w8 >>= 1; w9 >>= 1; scale <<= 1
    gap_f = _GAP_F01
    p0, p1, p2, p3, p4, p5, p6, p7, p8 = perm
    mf_s = (
        gap_f[p0][p1] | (gap_f[p1][p2] << 1) | (gap_f[p2][p3] << 2) | (gap_f[p3][p4] << 3)
        | (gap_f[p4][p5] << 4) | (gap_f[p5][p6] << 5) | (gap_f[p6][p7] << 6) | (gap_f[p7][p8] << 7)
        | (0 if p8 == 8 else 256)
    )
    U = 1000
    wkey = (w2, w3, w4, w5, w6, w7, w8, w9)
    if not (mf_s & (mf_s - 1)):
        k1 = mf_s.bit_length()
        if (start[::-1] if k1 == 9 else start[k1 - 1 :: -1] + start[k1:]) == goal:
            U = wkey[k1 - 2]
            sw = sorted(wkey)
            if U <= sw[0] + sw[1]:
                return U * scale
    gap_b = _GB01
    for i in range(8):
        a = perm[i]; b = perm[i + 1]; gap_b[a][b] = 0; gap_b[b][a] = 0
    bot_s = p8
    mb_e = (
        gap_b[0][1] | (gap_b[1][2] << 1) | (gap_b[2][3] << 2) | (gap_b[3][4] << 3)
        | (gap_b[4][5] << 4) | (gap_b[5][6] << 5) | (gap_b[6][7] << 6) | (gap_b[7][8] << 7)
        | (0 if p8 == 8 else 256)
    )
    ce = _WCACHE.get(wkey)
    if ce is not None and ce[0][mf_s] <= ce[1] and ce[0][mb_e] <= ce[1]:
        h_arr = ce[0]
    else:
        h_arr, dc = _build_h512(w2, w3, w4, w5, w6, w7, w8, w9, (1 << mf_s) | (1 << mb_e), U - 1 if U < 1000 else 999)
        if ce is None or dc > ce[1]:
            _WCACHE[wkey] = (h_arr, dc)
    hfs = h_arr[mf_s]; hbe = h_arr[mb_e]
    if U > hfs and U > hbe:
        rp2, rp3, rp4, rp5, rp6, rp7, rp8, rp9 = _RP
        U2m1 = (U << 1) - 1; bf = _BF; bb = _BB; max_bf = hfs; max_bb = hbe
        bf[hfs].append((start, 0, mf_s, 0, 15)); bb[hbe].append((goal, 0, mb_e, 0, 15))
        df = {start: 0}; db = {goal: 0}; bf_min = hfs; bb_min = hbe
        w2_2 = w2 << 1; w3_2 = w3 << 1; w4_2 = w4 << 1; w5_2 = w5 << 1
        w6_2 = w6 << 1; w7_2 = w7 << 1; w8_2 = w8 << 1; w9_2 = w9 << 1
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
                bkt = bf[bf_min]; d_cur = df; d_oth = db; b_cur = bf
                oth_min = bb_min; b_min = bf_min; cur_max = max_bf
                g1 = gap_f; g2_tbl = gap_b; bot1 = 8; bot2 = bot_s; is_f = True
            else:
                bkt = bb[bb_min]; d_cur = db; d_oth = df; b_cur = bb
                oth_min = bf_min; b_min = bb_min; cur_max = max_bb
                g1 = gap_b; g2_tbl = gap_f; bot1 = bot_s; bot2 = 8; is_f = False
            b_pop = bkt.pop; lim_b = U2m1 - oth_min
            while bkt:
                s, g, om, tm, lk = b_pop()
                if d_cur[s] != g: continue
                s0, s1, s2, s3, s4, s5, s6, s7, s8 = s
                gr1 = g1[s0]; gr2 = g2_tbl[s0]; g2 = g << 1; ug = U - g
                if lk != 2:
                    nom = rp2[om][gr1[s2]]; h1 = h_arr[nom]
                    if w2 + h1 < ug:
                        ntm = rp2[tm][gr2[s2]]; nb = g2 + w2_2 + h1 - h_arr[ntm]
                        if nb < lim_b:
                            ng = g + w2; nxt = (s1, s0, s2, s3, s4, s5, s6, s7, s8)
                            if nxt not in d_cur or ng < d_cur[nxt]:
                                d_cur[nxt] = ng
                                if nxt in d_oth and ng + d_oth[nxt] < U:
                                    U = ng + d_oth[nxt]; U2m1 = (U << 1) - 1; lim_b = U2m1 - oth_min; ug = U - g
                                    if b_min >= lim_b: break
                                if nb < lim_b:
                                    b_cur[nb].append((nxt, ng, nom, ntm, 2))
                                    if nb > cur_max: cur_max = nb
                if lk != 3:
                    nom = rp3[om][gr1[s3]]; h1 = h_arr[nom]
                    if w3 + h1 < ug:
                        ntm = rp3[tm][gr2[s3]]; nb = g2 + w3_2 + h1 - h_arr[ntm]
                        if nb < lim_b:
                            ng = g + w3; nxt = (s2, s1, s0, s3, s4, s5, s6, s7, s8)
                            if nxt not in d_cur or ng < d_cur[nxt]:
                                d_cur[nxt] = ng
                                if nxt in d_oth and ng + d_oth[nxt] < U:
                                    U = ng + d_oth[nxt]; U2m1 = (U << 1) - 1; lim_b = U2m1 - oth_min; ug = U - g
                                    if b_min >= lim_b: break
                                if nb < lim_b:
                                    b_cur[nb].append((nxt, ng, nom, ntm, 3))
                                    if nb > cur_max: cur_max = nb
                if lk != 4:
                    nom = rp4[om][gr1[s4]]; h1 = h_arr[nom]
                    if w4 + h1 < ug:
                        ntm = rp4[tm][gr2[s4]]; nb = g2 + w4_2 + h1 - h_arr[ntm]
                        if nb < lim_b:
                            ng = g + w4; nxt = (s3, s2, s1, s0, s4, s5, s6, s7, s8)
                            if nxt not in d_cur or ng < d_cur[nxt]:
                                d_cur[nxt] = ng
                                if nxt in d_oth and ng + d_oth[nxt] < U:
                                    U = ng + d_oth[nxt]; U2m1 = (U << 1) - 1; lim_b = U2m1 - oth_min; ug = U - g
                                    if b_min >= lim_b: break
                                if nb < lim_b:
                                    b_cur[nb].append((nxt, ng, nom, ntm, 4))
                                    if nb > cur_max: cur_max = nb
                if lk != 5:
                    nom = rp5[om][gr1[s5]]; h1 = h_arr[nom]
                    if w5 + h1 < ug:
                        ntm = rp5[tm][gr2[s5]]; nb = g2 + w5_2 + h1 - h_arr[ntm]
                        if nb < lim_b:
                            ng = g + w5; nxt = (s4, s3, s2, s1, s0, s5, s6, s7, s8)
                            if nxt not in d_cur or ng < d_cur[nxt]:
                                d_cur[nxt] = ng
                                if nxt in d_oth and ng + d_oth[nxt] < U:
                                    U = ng + d_oth[nxt]; U2m1 = (U << 1) - 1; lim_b = U2m1 - oth_min; ug = U - g
                                    if b_min >= lim_b: break
                                if nb < lim_b:
                                    b_cur[nb].append((nxt, ng, nom, ntm, 5))
                                    if nb > cur_max: cur_max = nb
                if lk != 6:
                    nom = rp6[om][gr1[s6]]; h1 = h_arr[nom]
                    if w6 + h1 < ug:
                        ntm = rp6[tm][gr2[s6]]; nb = g2 + w6_2 + h1 - h_arr[ntm]
                        if nb < lim_b:
                            ng = g + w6; nxt = (s5, s4, s3, s2, s1, s0, s6, s7, s8)
                            if nxt not in d_cur or ng < d_cur[nxt]:
                                d_cur[nxt] = ng
                                if nxt in d_oth and ng + d_oth[nxt] < U:
                                    U = ng + d_oth[nxt]; U2m1 = (U << 1) - 1; lim_b = U2m1 - oth_min; ug = U - g
                                    if b_min >= lim_b: break
                                if nb < lim_b:
                                    b_cur[nb].append((nxt, ng, nom, ntm, 6))
                                    if nb > cur_max: cur_max = nb
                if lk != 7:
                    nom = rp7[om][gr1[s7]]; h1 = h_arr[nom]
                    if w7 + h1 < ug:
                        ntm = rp7[tm][gr2[s7]]; nb = g2 + w7_2 + h1 - h_arr[ntm]
                        if nb < lim_b:
                            ng = g + w7; nxt = (s6, s5, s4, s3, s2, s1, s0, s7, s8)
                            if nxt not in d_cur or ng < d_cur[nxt]:
                                d_cur[nxt] = ng
                                if nxt in d_oth and ng + d_oth[nxt] < U:
                                    U = ng + d_oth[nxt]; U2m1 = (U << 1) - 1; lim_b = U2m1 - oth_min; ug = U - g
                                    if b_min >= lim_b: break
                                if nb < lim_b:
                                    b_cur[nb].append((nxt, ng, nom, ntm, 7))
                                    if nb > cur_max: cur_max = nb
                if lk != 8:
                    nom = rp8[om][gr1[s8]]; h1 = h_arr[nom]
                    if w8 + h1 < ug:
                        ntm = rp8[tm][gr2[s8]]; nb = g2 + w8_2 + h1 - h_arr[ntm]
                        if nb < lim_b:
                            ng = g + w8; nxt = (s7, s6, s5, s4, s3, s2, s1, s0, s8)
                            if nxt not in d_cur or ng < d_cur[nxt]:
                                d_cur[nxt] = ng
                                if nxt in d_oth and ng + d_oth[nxt] < U:
                                    U = ng + d_oth[nxt]; U2m1 = (U << 1) - 1; lim_b = U2m1 - oth_min; ug = U - g
                                    if b_min >= lim_b: break
                                if nb < lim_b:
                                    b_cur[nb].append((nxt, ng, nom, ntm, 8))
                                    if nb > cur_max: cur_max = nb
                if lk != 9:
                    nom = rp9[om][0] if s0 == bot1 else rp9[om][1]; h1 = h_arr[nom]
                    if w9 + h1 < ug:
                        ntm = rp9[tm][0] if s0 == bot2 else rp9[tm][1]; nb = g2 + w9_2 + h1 - h_arr[ntm]
                        if nb < lim_b:
                            ng = g + w9; nxt = (s8, s7, s6, s5, s4, s3, s2, s1, s0)
                            if nxt not in d_cur or ng < d_cur[nxt]:
                                d_cur[nxt] = ng
                                if nxt in d_oth and ng + d_oth[nxt] < U:
                                    U = ng + d_oth[nxt]; U2m1 = (U << 1) - 1; lim_b = U2m1 - oth_min; ug = U - g
                                    if b_min >= lim_b: break
                                if nb < lim_b:
                                    b_cur[nb].append((nxt, ng, nom, ntm, 9))
                                    if nb > cur_max: cur_max = nb
            if is_f: max_bf = cur_max
            else: max_bb = cur_max
        for i in range(bf_min, max_bf + 1):
            if bf[i]: bf[i].clear()
        for i in range(bb_min, max_bb + 1):
            if bb[i]: bb[i].clear()
    for i in range(8):
        a = perm[i]; b = perm[i + 1]; gap_b[a][b] = 1; gap_b[b][a] = 1
    return U * scale


def _solve_general(n, perm, weights):
    start = bytes(perm); goal = bytes(range(n))
    if start == goal: return 0
    mw = min(weights); flips = tuple((k, weights[k - 2]) for k in range(2, n + 1))
    df = {start: 0}; db = {goal: 0}; bf = [[start]]; bb = [[goal]]; gf = gb = 0; best = 10**9
    while True:
        while gf < len(bf) and not bf[gf]: gf += 1
        while gb < len(bb) and not bb[gb]: gb += 1
        if gf >= len(bf) or gb >= len(bb) or gf + gb + mw >= best: break
        if len(bf[gf]) <= len(bb[gb]):
            cur = bf[gf]; bf[gf] = None; dc = df; do = db; bk = bf; gd = gf; lim = best - gb; gf += 1
        else:
            cur = bb[gb]; bb[gb] = None; dc = db; do = df; bk = bb; gd = gb; lim = best - gf; gb += 1
        for s in cur:
            if dc[s] != gd: continue
            for k, w in flips:
                nd = gd + w
                if nd >= lim: continue
                nxt = s[k - 1 :: -1] + s[k:]
                if nxt not in dc or nd < dc[nxt]:
                    dc[nxt] = nd
                    if nxt in do and nd + do[nxt] < best:
                        best = nd + do[nxt]; lim = best - (gb if dc is df else gf)
                    if nd + mw < lim:
                        while len(bk) <= nd: bk.append([])
                        bk[nd].append(nxt)
    return best


def main():
    _WCACHE.clear()
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, in_name), "r", encoding="utf-8") as f:
        vals = list(map(int, f.read().split()))
    out = []; out_app = out.append; idx = 0; total = len(vals)
    solve9 = _solve_9; solveg = _solve_general
    while idx < total:
        t = vals[idx]; idx += 1
        for _ in range(t):
            n = vals[idx]; idx += 1
            perm = [vals[idx + i] - 1 for i in range(n)]; idx += n
            weights = vals[idx : idx + n - 1]; idx += n - 1
            out_app(str(solve9(perm, weights) if n == 9 else solveg(n, perm, weights)))
    with open(os.path.join(out_dir, in_name[:-3] + ".out"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
