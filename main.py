import os

_GOAL9 = (0, 1, 2, 3, 4, 5, 6, 7, 8)
_INIT9 = False
_WCACHE = {}


def _init_9():
    global _INIT9, _SW, _M5R, _TR, _ADJ, _POW2, _GAP_F01, _GB01, _BF, _BB, _RP
    a512 = (1 << 512) - 1
    bo = [
        (a512 // ((1 << ((1 << b) << 1)) - 1)) * (((1 << (1 << b)) - 1) << (1 << b))
        for b in range(9)
    ]
    _SW = tuple(
        bo[i] & ~bo[j]
        for i, j in (
            (0, 1), (0, 2), (0, 3), (1, 2), (0, 4), (1, 3), (0, 5), (1, 4),
            (2, 3), (0, 6), (1, 5), (2, 4), (0, 7), (1, 6), (2, 5), (3, 4),
        )
    )
    _M5R = (
        a512 ^ 0x8B,
        a512 ^ bo[1], a512 ^ bo[2], a512 ^ bo[3], a512 ^ bo[4],
        a512 ^ bo[5], a512 ^ bo[6], a512 ^ bo[7], bo[8],
    )
    a4096 = (1 << 4096) - 1
    bo12 = [
        (a4096 // ((1 << ((1 << b) << 1)) - 1)) * (((1 << (1 << b)) - 1) << (1 << b))
        for b in range(12)
    ]
    _TR = tuple(
        (~bo12[hi]) & bo12[lo] & a4096
        for hi, lo in ((9, 6), (6, 3), (3, 0), (10, 7), (7, 4), (4, 1), (11, 8), (8, 5), (5, 2))
    )
    p2 = [1 << i for i in range(512)]
    _POW2 = p2
    rev8 = [0]
    for _ in range(8):
        rev8 = [x << 1 for x in rev8] + [(x << 1) | 1 for x in rev8]
    rps = []
    adjs = []
    arr2 = [None] * 512
    adj2 = [0] * 512
    for m in range(512):
        r0 = m & 509
        r1 = r0 | 2
        arr2[m] = (r0, r1)
        adj2[m] = p2[r0] | p2[r1]
    rps.append(arr2)
    adjs.append(adj2)
    for k in range(3, 9):
        w = k - 1
        mw = (1 << w) - 1
        sh = 8 - w
        km = (~((1 << k) - 1)) & 511
        bit = 1 << w
        arr = [None] * 512
        adj = [0] * 512
        for m in range(512):
            r0 = (m & km) | (rev8[m & mw] >> sh)
            r1 = r0 | bit
            arr[m] = (r0, r1)
            adj[m] = p2[r0] | p2[r1]
        rps.append(arr)
        adjs.append(adj)
    arr9 = [None] * 512
    adj9 = [0] * 512
    for m in range(512):
        r0 = rev8[m & 255]
        r1 = r0 | 256
        arr9[m] = (r0, r1)
        adj9[m] = (p2[r0] | p2[r1]) if (m & 256) else p2[r1]
    rps.append(arr9)
    adjs.append(adj9)
    _RP = tuple(rps)
    _ADJ = tuple(adjs)
    _GAP_F01 = [
        [1, 0, 1, 1, 1, 1, 1, 1, 1], [0, 1, 0, 1, 1, 1, 1, 1, 1], [1, 0, 1, 0, 1, 1, 1, 1, 1],
        [1, 1, 0, 1, 0, 1, 1, 1, 1], [1, 1, 1, 0, 1, 0, 1, 1, 1], [1, 1, 1, 1, 0, 1, 0, 1, 1],
        [1, 1, 1, 1, 1, 0, 1, 0, 1], [1, 1, 1, 1, 1, 1, 0, 1, 0], [1, 1, 1, 1, 1, 1, 1, 0, 1],
    ]
    _GB01 = [[1] * 9 for _ in range(9)]
    _BF = [[] for _ in range(320)]
    _BB = [[] for _ in range(320)]
    _INIT9 = True


def _build_h512(w2, w3, w4, w5, w6, w7, w8, w9, stop_mask, max_stop):
    pow2 = _POW2
    bl = int.bit_length
    not_vis, a2, a3, a4, a5, a6, a7, a8, b9 = _M5R
    sw0, sw1, sw2, sw3, sw4, sw5, sw6, sw7, sw8, sw9, sw10, sw11, sw12, sw13, sw14, sw15 = _SW
    am0, am1, am2, am3, am4, am5, am6, am7 = _ADJ
    tm0, tm1, tm2, tm3, tm4, tm5, tm6, tm7, tm8 = _TR
    buckets = [0] * 100
    buckets[w2] |= 4
    buckets[w3] |= 16
    buckets[w4] |= 256
    buckets[w5] |= 65536
    buckets[w6] |= pow2[32]
    buckets[w7] |= pow2[64]
    buckets[w8] |= pow2[128]
    buckets[w9] |= pow2[256]
    p0 = p1 = p2 = p3 = p4 = p5 = p6 = 0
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
            not_vis ^= cur
            if d & 1: p0 |= cur
            if d & 2: p1 |= cur
            if d & 4: p2 |= cur
            if d & 8: p3 |= cur
            if d & 16: p4 |= cur
            if d & 32: p5 |= cur
            if d & 64: p6 |= cur
            if not (not_vis & stop_mask):
                break
            if cur.bit_count() <= 8:
                m = cur
                while m:
                    b = bl(m) - 1
                    m ^= pow2[b]
                    buckets[d + w2] |= am0[b]
                    buckets[d + w3] |= am1[b]
                    buckets[d + w4] |= am2[b]
                    buckets[d + w5] |= am3[b]
                    buckets[d + w6] |= am4[b]
                    buckets[d + w7] |= am5[b]
                    buckets[d + w8] |= am6[b]
                    buckets[d + w9] |= am7[b]
            else:
                lo = (cur | (cur >> 2)) & a2; buckets[d + w2] |= lo | (lo << 2)
                lo = (cur | (cur >> 4)) & a3; x = lo | (lo << 4); t = ((x >> 1) ^ x) & sw0; x ^= t ^ (t << 1); buckets[d + w3] |= x
                lo = (cur | (cur >> 8)) & a4; x = lo | (lo << 8); t = ((x >> 3) ^ x) & sw1; x ^= t ^ (t << 3); buckets[d + w4] |= x
                lo = (cur | (cur >> 16)) & a5; x = lo | (lo << 16); t = ((x >> 7) ^ x) & sw2; x ^= t ^ (t << 7); t = ((x >> 2) ^ x) & sw3; x ^= t ^ (t << 2); buckets[d + w5] |= x
                lo = (cur | (cur >> 32)) & a6; x = lo | (lo << 32); t = ((x >> 15) ^ x) & sw4; x ^= t ^ (t << 15); t = ((x >> 6) ^ x) & sw5; x ^= t ^ (t << 6); buckets[d + w6] |= x
                lo = (cur | (cur >> 64)) & a7; x = lo | (lo << 64); t = ((x >> 31) ^ x) & sw6; x ^= t ^ (t << 31); t = ((x >> 14) ^ x) & sw7; x ^= t ^ (t << 14); t = ((x >> 4) ^ x) & sw8; x ^= t ^ (t << 4); buckets[d + w7] |= x
                lo = (cur | (cur >> 128)) & a8; x = lo | (lo << 128); t = ((x >> 63) ^ x) & sw9; x ^= t ^ (t << 63); t = ((x >> 30) ^ x) & sw10; x ^= t ^ (t << 30); t = ((x >> 12) ^ x) & sw11; x ^= t ^ (t << 12); buckets[d + w8] |= x
                x = (cur >> 256) | ((cur | (cur << 256)) & b9); t = ((x >> 127) ^ x) & sw12; x ^= t ^ (t << 127); t = ((x >> 62) ^ x) & sw13; x ^= t ^ (t << 62); t = ((x >> 28) ^ x) & sw14; x ^= t ^ (t << 28); t = ((x >> 8) ^ x) & sw15; x ^= t ^ (t << 8); buckets[d + w9] |= x
        if d == max_stop:
            break
        d += 1
    cl = d + 1
    if cl & 1: p0 |= not_vis
    if cl & 2: p1 |= not_vis
    if cl & 4: p2 |= not_vis
    if cl & 8: p3 |= not_vis
    if cl & 16: p4 |= not_vis
    if cl & 32: p5 |= not_vis
    if cl & 64: p6 |= not_vis
    x = p0 | (p1 << 512) | (p2 << 1024) | (p3 << 1536) | (p4 << 2048) | (p5 << 2560) | (p6 << 3072)
    t = ((x >> 448) ^ x) & tm0; x ^= t ^ (t << 448)
    t = ((x >> 56) ^ x) & tm1; x ^= t ^ (t << 56)
    t = ((x >> 7) ^ x) & tm2; x ^= t ^ (t << 7)
    t = ((x >> 896) ^ x) & tm3; x ^= t ^ (t << 896)
    t = ((x >> 112) ^ x) & tm4; x ^= t ^ (t << 112)
    t = ((x >> 14) ^ x) & tm5; x ^= t ^ (t << 14)
    t = ((x >> 1792) ^ x) & tm6; x ^= t ^ (t << 1792)
    t = ((x >> 224) ^ x) & tm7; x ^= t ^ (t << 224)
    t = ((x >> 28) ^ x) & tm8; x ^= t ^ (t << 28)
    return list(x.to_bytes(512, "little")), d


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
        h_arr, dc_max = _build_h512(w2, w3, w4, w5, w6, w7, w8, w9, (1 << mf_s) | (1 << mb_e), U - 1 if U < 1000 else 999)
        if ce is None or dc_max > ce[1]:
            _WCACHE[wkey] = (h_arr, dc_max)
    hfs = h_arr[mf_s]
    hbe = h_arr[mb_e]
    if U <= hfs or U <= hbe:
        for i in range(8):
            a = perm[i]; b = perm[i + 1]; gap_b[a][b] = 1; gap_b[b][a] = 1
        return U * scale

    rp2, rp3, rp4, rp5, rp6, rp7, rp8, rp9 = _RP
    U2m1 = (U << 1) - 1
    bf = _BF
    bb = _BB
    max_bf = hfs
    max_bb = hbe
    bf[hfs].append((start, 0, mf_s, 0, 15))
    bb[hbe].append((goal, 0, mb_e, 0, 15))
    df = {start: 0}
    db = {goal: 0}
    bf_min = hfs
    bb_min = hbe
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
            bkt = bf[bf_min]; dc = df; do = db; bc = bf; omin = bb_min; bmin = bf_min; cmax = max_bf
            g1 = gap_f; g2t = gap_b; bot1 = 8; bot2 = bot_s; is_f = True
        else:
            bkt = bb[bb_min]; dc = db; do = df; bc = bb; omin = bf_min; bmin = bb_min; cmax = max_bb
            g1 = gap_b; g2t = gap_f; bot1 = bot_s; bot2 = 8; is_f = False
        limb = U2m1 - omin
        for s, g, om, tm, lk in bkt:
            if dc[s] != g: continue
            s0, s1, s2, s3, s4, s5, s6, s7, s8 = s
            gr1 = g1[s0]; gr2 = g2t[s0]; g2 = g << 1; ug = U - g
            if lk != 2:
                nom = rp2[om][gr1[s2]]; h1 = h_arr[nom]
                if w2 + h1 < ug:
                    ntm = rp2[tm][gr2[s2]]; nb = g2 + w2_2 + h1 - h_arr[ntm]
                    if nb < limb:
                        ng = g + w2; nxt = (s1, s0, s2, s3, s4, s5, s6, s7, s8)
                        if nxt not in dc or ng < dc[nxt]:
                            dc[nxt] = ng
                            if nxt in do and ng + do[nxt] < U:
                                U = ng + do[nxt]; U2m1 = (U << 1) - 1; limb = U2m1 - omin; ug = U - g
                                if bmin >= limb: break
                            if nb < limb:
                                bc[nb].append((nxt, ng, nom, ntm, 2))
                                if nb > cmax: cmax = nb
            if lk != 3:
                nom = rp3[om][gr1[s3]]; h1 = h_arr[nom]
                if w3 + h1 < ug:
                    ntm = rp3[tm][gr2[s3]]; nb = g2 + w3_2 + h1 - h_arr[ntm]
                    if nb < limb:
                        ng = g + w3; nxt = (s2, s1, s0, s3, s4, s5, s6, s7, s8)
                        if nxt not in dc or ng < dc[nxt]:
                            dc[nxt] = ng
                            if nxt in do and ng + do[nxt] < U:
                                U = ng + do[nxt]; U2m1 = (U << 1) - 1; limb = U2m1 - omin; ug = U - g
                                if bmin >= limb: break
                            if nb < limb:
                                bc[nb].append((nxt, ng, nom, ntm, 3))
                                if nb > cmax: cmax = nb
            if lk != 4:
                nom = rp4[om][gr1[s4]]; h1 = h_arr[nom]
                if w4 + h1 < ug:
                    ntm = rp4[tm][gr2[s4]]; nb = g2 + w4_2 + h1 - h_arr[ntm]
                    if nb < limb:
                        ng = g + w4; nxt = (s3, s2, s1, s0, s4, s5, s6, s7, s8)
                        if nxt not in dc or ng < dc[nxt]:
                            dc[nxt] = ng
                            if nxt in do and ng + do[nxt] < U:
                                U = ng + do[nxt]; U2m1 = (U << 1) - 1; limb = U2m1 - omin; ug = U - g
                                if bmin >= limb: break
                            if nb < limb:
                                bc[nb].append((nxt, ng, nom, ntm, 4))
                                if nb > cmax: cmax = nb
            if lk != 5:
                nom = rp5[om][gr1[s5]]; h1 = h_arr[nom]
                if w5 + h1 < ug:
                    ntm = rp5[tm][gr2[s5]]; nb = g2 + w5_2 + h1 - h_arr[ntm]
                    if nb < limb:
                        ng = g + w5; nxt = (s4, s3, s2, s1, s0, s5, s6, s7, s8)
                        if nxt not in dc or ng < dc[nxt]:
                            dc[nxt] = ng
                            if nxt in do and ng + do[nxt] < U:
                                U = ng + do[nxt]; U2m1 = (U << 1) - 1; limb = U2m1 - omin; ug = U - g
                                if bmin >= limb: break
                            if nb < limb:
                                bc[nb].append((nxt, ng, nom, ntm, 5))
                                if nb > cmax: cmax = nb
            if lk != 6:
                nom = rp6[om][gr1[s6]]; h1 = h_arr[nom]
                if w6 + h1 < ug:
                    ntm = rp6[tm][gr2[s6]]; nb = g2 + w6_2 + h1 - h_arr[ntm]
                    if nb < limb:
                        ng = g + w6; nxt = (s5, s4, s3, s2, s1, s0, s6, s7, s8)
                        if nxt not in dc or ng < dc[nxt]:
                            dc[nxt] = ng
                            if nxt in do and ng + do[nxt] < U:
                                U = ng + do[nxt]; U2m1 = (U << 1) - 1; limb = U2m1 - omin; ug = U - g
                                if bmin >= limb: break
                            if nb < limb:
                                bc[nb].append((nxt, ng, nom, ntm, 6))
                                if nb > cmax: cmax = nb
            if lk != 7:
                nom = rp7[om][gr1[s7]]; h1 = h_arr[nom]
                if w7 + h1 < ug:
                    ntm = rp7[tm][gr2[s7]]; nb = g2 + w7_2 + h1 - h_arr[ntm]
                    if nb < limb:
                        ng = g + w7; nxt = (s6, s5, s4, s3, s2, s1, s0, s7, s8)
                        if nxt not in dc or ng < dc[nxt]:
                            dc[nxt] = ng
                            if nxt in do and ng + do[nxt] < U:
                                U = ng + do[nxt]; U2m1 = (U << 1) - 1; limb = U2m1 - omin; ug = U - g
                                if bmin >= limb: break
                            if nb < limb:
                                bc[nb].append((nxt, ng, nom, ntm, 7))
                                if nb > cmax: cmax = nb
            if lk != 8:
                nom = rp8[om][gr1[s8]]; h1 = h_arr[nom]
                if w8 + h1 < ug:
                    ntm = rp8[tm][gr2[s8]]; nb = g2 + w8_2 + h1 - h_arr[ntm]
                    if nb < limb:
                        ng = g + w8; nxt = (s7, s6, s5, s4, s3, s2, s1, s0, s8)
                        if nxt not in dc or ng < dc[nxt]:
                            dc[nxt] = ng
                            if nxt in do and ng + do[nxt] < U:
                                U = ng + do[nxt]; U2m1 = (U << 1) - 1; limb = U2m1 - omin; ug = U - g
                                if bmin >= limb: break
                            if nb < limb:
                                bc[nb].append((nxt, ng, nom, ntm, 8))
                                if nb > cmax: cmax = nb
            if lk != 9:
                nom = rp9[om][0] if s0 == bot1 else rp9[om][1]; h1 = h_arr[nom]
                if w9 + h1 < ug:
                    ntm = rp9[tm][0] if s0 == bot2 else rp9[tm][1]; nb = g2 + w9_2 + h1 - h_arr[ntm]
                    if nb < limb:
                        ng = g + w9; nxt = (s8, s7, s6, s5, s4, s3, s2, s1, s0)
                        if nxt not in dc or ng < dc[nxt]:
                            dc[nxt] = ng
                            if nxt in do and ng + do[nxt] < U:
                                U = ng + do[nxt]; U2m1 = (U << 1) - 1; limb = U2m1 - omin; ug = U - g
                                if bmin >= limb: break
                            if nb < limb:
                                bc[nb].append((nxt, ng, nom, ntm, 9))
                                if nb > cmax: cmax = nb
        bkt.clear()
        if is_f: max_bf = cmax
        else: max_bb = cmax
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
