import os

_G9 = (0, 1, 2, 3, 4, 5, 6, 7, 8)
_I9 = False
_WC = {}


def _i9():
    global _I9, _SW, _M5, _TR, _AJ, _P2, _GF, _GB, _BF, _BB, _RP
    a = (1 << 512) - 1
    bo = [(a // ((1 << (2 << b)) - 1)) * (((1 << (1 << b)) - 1) << (1 << b)) for b in range(9)]
    _SW = tuple(bo[i] & ~bo[j] for i, j in ((0,1),(0,2),(0,3),(1,2),(0,4),(1,3),(0,5),(1,4),(2,3),(0,6),(1,5),(2,4),(0,7),(1,6),(2,5),(3,4)))
    _M5 = (a ^ 0x8B, a ^ bo[1], a ^ bo[2], a ^ bo[3], a ^ bo[4], a ^ bo[5], a ^ bo[6], a ^ bo[7], bo[8])
    a12 = (1 << 4096) - 1
    b12 = [(a12 // ((1 << (2 << b)) - 1)) * (((1 << (1 << b)) - 1) << (1 << b)) for b in range(12)]
    _TR = tuple((~b12[hi]) & b12[lo] & a12 for hi, lo in ((9,6),(6,3),(3,0),(10,7),(7,4),(4,1),(11,8),(8,5),(5,2)))
    p2 = [1 << i for i in range(512)]
    _P2 = p2
    r8 = [0]
    for _ in range(8):
        r8 = [x << 1 for x in r8] + [(x << 1) | 1 for x in r8]
    rps = []; ajs = []
    for k in range(2, 9):
        w = k - 1; mw = (1 << w) - 1; sh = 8 - w; km = (~((1 << k) - 1)) & 511; bt = 1 << w
        arr = [None] * 512; aj = [0] * 512
        for m in range(512):
            r0 = (m & km) | (r8[m & mw] >> sh); r1 = r0 | bt
            arr[m] = (r0, r1); aj[m] = p2[r0] | p2[r1]
        rps.append(arr); ajs.append(aj)
    a9 = [(r8[m & 255], r8[m & 255] | 256) for m in range(512)]
    aj9 = [(p2[r0] | p2[r1]) if (m & 256) else p2[r1] for m, (r0, r1) in enumerate(a9)]
    rps.append(a9); ajs.append(aj9)
    _RP = tuple(rps); _AJ = tuple(ajs)
    _GF = [[0 if abs(i - j) == 1 else 1 for j in range(9)] for i in range(9)]
    _GB = [[1] * 9 for _ in range(9)]
    _BF = [[] for _ in range(320)]
    _BB = [[] for _ in range(320)]
    _I9 = True


def _h512(bk, sm, ms):
    d = c = nv = x = t = lo = m = 0
    w2, w3, w4, w5, w6, w7, w8, w9 = bk
    bk = [0] * 100
    p2 = _P2; bl = int.bit_length
    nv, a2, a3, a4, a5, a6, a7, a8, b9 = _M5
    s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15 = _SW
    am0, am1, am2, am3, am4, am5, am6, am7 = _AJ
    bk[w2] |= 4; bk[w3] |= 16; bk[w4] |= 256; bk[w5] |= 65536
    bk[w6] |= p2[32]; bk[w7] |= p2[64]; bk[w8] |= p2[128]; bk[w9] |= p2[256]
    q0 = q1 = q2 = q3 = q4 = q5 = q6 = 0
    d = min(w2, w3, w4, w5, w6, w7, w8, w9)
    while d <= ms:
        c = bk[d] & nv
        if c:
            nv ^= c
            if d & 1: q0 |= c
            if d & 2: q1 |= c
            if d & 4: q2 |= c
            if d & 8: q3 |= c
            if d & 16: q4 |= c
            if d & 32: q5 |= c
            if d & 64: q6 |= c
            if not (nv & sm):
                break
            if c.bit_count() <= 8:
                m = c
                while m:
                    x = bl(m) - 1; m ^= p2[x]
                    bk[d + w2] |= am0[x]; bk[d + w3] |= am1[x]; bk[d + w4] |= am2[x]; bk[d + w5] |= am3[x]
                    bk[d + w6] |= am4[x]; bk[d + w7] |= am5[x]; bk[d + w8] |= am6[x]; bk[d + w9] |= am7[x]
            else:
                lo = (c | (c >> 2)) & a2; bk[d + w2] |= lo | (lo << 2)
                lo = (c | (c >> 4)) & a3; x = lo | (lo << 4); t = ((x >> 1) ^ x) & s0; x ^= t ^ (t << 1); bk[d + w3] |= x
                lo = (c | (c >> 8)) & a4; x = lo | (lo << 8); t = ((x >> 3) ^ x) & s1; x ^= t ^ (t << 3); bk[d + w4] |= x
                lo = (c | (c >> 16)) & a5; x = lo | (lo << 16); t = ((x >> 7) ^ x) & s2; x ^= t ^ (t << 7); t = ((x >> 2) ^ x) & s3; x ^= t ^ (t << 2); bk[d + w5] |= x
                lo = (c | (c >> 32)) & a6; x = lo | (lo << 32); t = ((x >> 15) ^ x) & s4; x ^= t ^ (t << 15); t = ((x >> 6) ^ x) & s5; x ^= t ^ (t << 6); bk[d + w6] |= x
                lo = (c | (c >> 64)) & a7; x = lo | (lo << 64); t = ((x >> 31) ^ x) & s6; x ^= t ^ (t << 31); t = ((x >> 14) ^ x) & s7; x ^= t ^ (t << 14); t = ((x >> 4) ^ x) & s8; x ^= t ^ (t << 4); bk[d + w7] |= x
                lo = (c | (c >> 128)) & a8; x = lo | (lo << 128); t = ((x >> 63) ^ x) & s9; x ^= t ^ (t << 63); t = ((x >> 30) ^ x) & s10; x ^= t ^ (t << 30); t = ((x >> 12) ^ x) & s11; x ^= t ^ (t << 12); bk[d + w8] |= x
                x = (c >> 256) | ((c | (c << 256)) & b9); t = ((x >> 127) ^ x) & s12; x ^= t ^ (t << 127); t = ((x >> 62) ^ x) & s13; x ^= t ^ (t << 62); t = ((x >> 28) ^ x) & s14; x ^= t ^ (t << 28); t = ((x >> 8) ^ x) & s15; x ^= t ^ (t << 8); bk[d + w9] |= x
        if d == ms:
            break
        d += 1
    m = d + 1
    if m & 1: q0 |= nv
    if m & 2: q1 |= nv
    if m & 4: q2 |= nv
    if m & 8: q3 |= nv
    if m & 16: q4 |= nv
    if m & 32: q5 |= nv
    if m & 64: q6 |= nv
    tr = _TR
    x = q0 | (q1 << 512) | (q2 << 1024) | (q3 << 1536) | (q4 << 2048) | (q5 << 2560) | (q6 << 3072)
    t = ((x >> 448) ^ x) & tr[0]; x ^= t ^ (t << 448)
    t = ((x >> 56) ^ x) & tr[1]; x ^= t ^ (t << 56)
    t = ((x >> 7) ^ x) & tr[2]; x ^= t ^ (t << 7)
    t = ((x >> 896) ^ x) & tr[3]; x ^= t ^ (t << 896)
    t = ((x >> 112) ^ x) & tr[4]; x ^= t ^ (t << 112)
    t = ((x >> 14) ^ x) & tr[5]; x ^= t ^ (t << 14)
    t = ((x >> 1792) ^ x) & tr[6]; x ^= t ^ (t << 1792)
    t = ((x >> 224) ^ x) & tr[7]; x ^= t ^ (t << 224)
    t = ((x >> 28) ^ x) & tr[8]; x ^= t ^ (t << 28)
    return list(x.to_bytes(512, "little")), d


def _bae9(ha, dc):
    s0 = s1 = s2 = s3 = s4 = s5 = s6 = s7 = gr1 = gr2 = nom = ntm = nxt = ng2 = 0
    s8 = h1 = nb = do = bc = g2 = om = tm = lk = ug = limb = bkt = g1 = g2t = bt1 = bt2 = omin = bmin = 0
    sd, bfm, bbm, U2, w2, w3, w4, w5, w6, w7, w8, w9 = dc
    w22 = w2 << 1; w32 = w3 << 1; w42 = w4 << 1; w52 = w5 << 1
    w62 = w6 << 1; w72 = w7 << 1; w82 = w8 << 1; w92 = w9 << 1
    rp2, rp3, rp4, rp5, rp6, rp7, rp8, rp9 = _RP
    U2m1 = U2 - 1
    while True:
        omin = U2m1 - bbm
        while bfm < omin and not _BF[bfm]: bfm += 1
        if bfm >= omin: break
        bmin = U2m1 - bfm
        while bbm < bmin and not _BB[bbm]: bbm += 1
        if bbm >= bmin: break
        if len(_BF[bfm]) <= len(_BB[bbm]):
            bkt = _BF[bfm]; dc = sd[0]; do = sd[1]; bc = _BF; omin = bbm; bmin = bfm
            g1 = _GF; g2t = _GB; bt1 = 8; bt2 = sd[2]; bfm += 1
        else:
            bkt = _BB[bbm]; dc = sd[1]; do = sd[0]; bc = _BB; omin = bfm; bmin = bbm
            g1 = _GB; g2t = _GF; bt1 = sd[2]; bt2 = 8; bbm += 1
        limb = U2m1 - omin
        for nxt, g2, om, tm, lk in bkt:
            if dc[nxt] != g2: continue
            s0, s1, s2, s3, s4, s5, s6, s7, s8 = nxt
            gr1 = g1[s0]; gr2 = g2t[s0]; ug = (U2 - g2) >> 1
            if lk != 2:
                nom = rp2[om][gr1[s2]]; h1 = ha[nom]
                if w2 + h1 < ug:
                    ng2 = g2 + w22; ntm = rp2[tm][gr2[s2]]; nb = ng2 + h1 - ha[ntm]
                    if nb < limb:
                        nxt = (s1, s0, s2, s3, s4, s5, s6, s7, s8)
                        if nxt not in dc or ng2 < dc[nxt]:
                            dc[nxt] = ng2
                            if nxt in do and ng2 + do[nxt] < U2:
                                U2 = ng2 + do[nxt]; U2m1 = U2 - 1; limb = U2m1 - omin; ug = (U2 - g2) >> 1
                                if bmin >= limb: break
                            bc[nb].append((nxt, ng2, nom, ntm, 2))
            if lk != 3:
                nom = rp3[om][gr1[s3]]; h1 = ha[nom]
                if w3 + h1 < ug:
                    ng2 = g2 + w32; ntm = rp3[tm][gr2[s3]]; nb = ng2 + h1 - ha[ntm]
                    if nb < limb:
                        nxt = (s2, s1, s0, s3, s4, s5, s6, s7, s8)
                        if nxt not in dc or ng2 < dc[nxt]:
                            dc[nxt] = ng2
                            if nxt in do and ng2 + do[nxt] < U2:
                                U2 = ng2 + do[nxt]; U2m1 = U2 - 1; limb = U2m1 - omin; ug = (U2 - g2) >> 1
                                if bmin >= limb: break
                            bc[nb].append((nxt, ng2, nom, ntm, 3))
            if lk != 4:
                nom = rp4[om][gr1[s4]]; h1 = ha[nom]
                if w4 + h1 < ug:
                    ng2 = g2 + w42; ntm = rp4[tm][gr2[s4]]; nb = ng2 + h1 - ha[ntm]
                    if nb < limb:
                        nxt = (s3, s2, s1, s0, s4, s5, s6, s7, s8)
                        if nxt not in dc or ng2 < dc[nxt]:
                            dc[nxt] = ng2
                            if nxt in do and ng2 + do[nxt] < U2:
                                U2 = ng2 + do[nxt]; U2m1 = U2 - 1; limb = U2m1 - omin; ug = (U2 - g2) >> 1
                                if bmin >= limb: break
                            bc[nb].append((nxt, ng2, nom, ntm, 4))
            if lk != 5:
                nom = rp5[om][gr1[s5]]; h1 = ha[nom]
                if w5 + h1 < ug:
                    ng2 = g2 + w52; ntm = rp5[tm][gr2[s5]]; nb = ng2 + h1 - ha[ntm]
                    if nb < limb:
                        nxt = (s4, s3, s2, s1, s0, s5, s6, s7, s8)
                        if nxt not in dc or ng2 < dc[nxt]:
                            dc[nxt] = ng2
                            if nxt in do and ng2 + do[nxt] < U2:
                                U2 = ng2 + do[nxt]; U2m1 = U2 - 1; limb = U2m1 - omin; ug = (U2 - g2) >> 1
                                if bmin >= limb: break
                            bc[nb].append((nxt, ng2, nom, ntm, 5))
            if lk != 6:
                nom = rp6[om][gr1[s6]]; h1 = ha[nom]
                if w6 + h1 < ug:
                    ng2 = g2 + w62; ntm = rp6[tm][gr2[s6]]; nb = ng2 + h1 - ha[ntm]
                    if nb < limb:
                        nxt = (s5, s4, s3, s2, s1, s0, s6, s7, s8)
                        if nxt not in dc or ng2 < dc[nxt]:
                            dc[nxt] = ng2
                            if nxt in do and ng2 + do[nxt] < U2:
                                U2 = ng2 + do[nxt]; U2m1 = U2 - 1; limb = U2m1 - omin; ug = (U2 - g2) >> 1
                                if bmin >= limb: break
                            bc[nb].append((nxt, ng2, nom, ntm, 6))
            if lk != 7:
                nom = rp7[om][gr1[s7]]; h1 = ha[nom]
                if w7 + h1 < ug:
                    ng2 = g2 + w72; ntm = rp7[tm][gr2[s7]]; nb = ng2 + h1 - ha[ntm]
                    if nb < limb:
                        nxt = (s6, s5, s4, s3, s2, s1, s0, s7, s8)
                        if nxt not in dc or ng2 < dc[nxt]:
                            dc[nxt] = ng2
                            if nxt in do and ng2 + do[nxt] < U2:
                                U2 = ng2 + do[nxt]; U2m1 = U2 - 1; limb = U2m1 - omin; ug = (U2 - g2) >> 1
                                if bmin >= limb: break
                            bc[nb].append((nxt, ng2, nom, ntm, 7))
            if lk != 8:
                nom = rp8[om][gr1[s8]]; h1 = ha[nom]
                if w8 + h1 < ug:
                    ng2 = g2 + w82; ntm = rp8[tm][gr2[s8]]; nb = ng2 + h1 - ha[ntm]
                    if nb < limb:
                        nxt = (s7, s6, s5, s4, s3, s2, s1, s0, s8)
                        if nxt not in dc or ng2 < dc[nxt]:
                            dc[nxt] = ng2
                            if nxt in do and ng2 + do[nxt] < U2:
                                U2 = ng2 + do[nxt]; U2m1 = U2 - 1; limb = U2m1 - omin; ug = (U2 - g2) >> 1
                                if bmin >= limb: break
                            bc[nb].append((nxt, ng2, nom, ntm, 8))
            if lk != 9:
                nom = rp9[om][0] if s0 == bt1 else rp9[om][1]; h1 = ha[nom]
                if w9 + h1 < ug:
                    ng2 = g2 + w92; ntm = rp9[tm][0] if s0 == bt2 else rp9[tm][1]; nb = ng2 + h1 - ha[ntm]
                    if nb < limb:
                        nxt = (s8, s7, s6, s5, s4, s3, s2, s1, s0)
                        if nxt not in dc or ng2 < dc[nxt]:
                            dc[nxt] = ng2
                            if nxt in do and ng2 + do[nxt] < U2:
                                U2 = ng2 + do[nxt]; U2m1 = U2 - 1; limb = U2m1 - omin; ug = (U2 - g2) >> 1
                                if bmin >= limb: break
                            bc[nb].append((nxt, ng2, nom, ntm, 9))
        bkt.clear()
    return U2, bfm, bbm


def _s9(perm, weights):
    if not _I9:
        _i9()
    st = tuple(perm); gl = _G9
    if st == gl:
        return 0
    w2, w3, w4, w5, w6, w7, w8, w9 = weights
    sc = 1
    if w2 == w3 == w4 == w5 == w6 == w7 == w8 == w9:
        if w2 > 1:
            sc = w2; w2 = w3 = w4 = w5 = w6 = w7 = w8 = w9 = 1
    elif not ((w2 | w3 | w4 | w5 | w6 | w7 | w8 | w9) & 1):
        while not ((w2 | w3 | w4 | w5 | w6 | w7 | w8 | w9) & 1):
            w2 >>= 1; w3 >>= 1; w4 >>= 1; w5 >>= 1; w6 >>= 1; w7 >>= 1; w8 >>= 1; w9 >>= 1; sc <<= 1
    gf = _GF
    p0, p1, p2, p3, p4, p5, p6, p7, p8 = st
    mfs = (
        gf[p0][p1] | (gf[p1][p2] << 1) | (gf[p2][p3] << 2) | (gf[p3][p4] << 3)
        | (gf[p4][p5] << 4) | (gf[p5][p6] << 5) | (gf[p6][p7] << 6) | (gf[p7][p8] << 7)
        | (0 if p8 == 8 else 256)
    )
    U = 1000; wk = (w2, w3, w4, w5, w6, w7, w8, w9)
    if not (mfs & (mfs - 1)):
        k1 = mfs.bit_length()
        if (st[::-1] if k1 == 9 else st[k1 - 1 :: -1] + st[k1:]) == gl:
            U = wk[k1 - 2]
            sw = sorted(wk)
            if U <= sw[0] + sw[1]:
                return U * sc
    gb = _GB
    for i in range(8):
        a = st[i]; b = st[i + 1]; gb[a][b] = 0; gb[b][a] = 0
    mbe = (
        gb[0][1] | (gb[1][2] << 1) | (gb[2][3] << 2) | (gb[3][4] << 3)
        | (gb[4][5] << 4) | (gb[5][6] << 5) | (gb[6][7] << 6) | (gb[7][8] << 7)
        | (0 if p8 == 8 else 256)
    )
    ce = _WC.get(wk)
    if ce is not None and ce[0][mfs] <= ce[1] and ce[0][mbe] <= ce[1]:
        ha = ce[0]
    else:
        ha, dm = _h512(wk, (1 << mfs) | (1 << mbe), U - 1 if U < 1000 else 999)
        if ce is None or dm > ce[1]:
            _WC[wk] = (ha, dm)
    hfs = ha[mfs]; hbe = ha[mbe]
    if U <= hfs or U <= hbe:
        for i in range(8):
            a = st[i]; b = st[i + 1]; gb[a][b] = 1; gb[b][a] = 1
        return U * sc

    bf = _BF; bb = _BB
    bf[hfs].append((st, 0, mfs, 0, 15))
    bb[hbe].append((gl, 0, mbe, 0, 15))
    U2, bfm, bbm = _bae9(ha, (({st: 0}, {gl: 0}, p8), hfs, hbe, U << 1, w2, w3, w4, w5, w6, w7, w8, w9))
    mw4 = (max(wk) << 2) + 1
    ef = bfm + mw4
    if ef > 320: ef = 320
    for i in range(bfm, ef):
        if bf[i]: bf[i].clear()
    eb = bbm + mw4
    if eb > 320: eb = 320
    for i in range(bbm, eb):
        if bb[i]: bb[i].clear()
    for i in range(8):
        a = st[i]; b = st[i + 1]; gb[a][b] = 1; gb[b][a] = 1
    return (U2 >> 1) * sc


def _sg(n, perm, w):
    st = bytes(perm); gl = bytes(range(n))
    if st == gl: return 0
    mw = min(w); fl = tuple((k, w[k - 2]) for k in range(2, n + 1))
    df = {st: 0}; db = {gl: 0}; bf = [[st]]; bb = [[gl]]; gf = gb = 0; best = 10**9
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
            for k, wk in fl:
                nd = gd + wk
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
    _WC.clear()
    id_ = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    od = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    fn = next(f for f in os.listdir(id_) if f.endswith(".in"))
    v = list(map(int, open(os.path.join(id_, fn), "r", encoding="utf-8").read().split()))
    out = []; app = out.append; i = 0; tot = len(v); s9 = _s9; sg = _sg
    while i < tot:
        t = v[i]; i += 1
        for _ in range(t):
            n = v[i]; i += 1
            p = [v[i + j] - 1 for j in range(n)]; i += n
            w = v[i : i + n - 1]; i += n - 1
            app(str(s9(p, w) if n == 9 else sg(n, p, w)))
    open(os.path.join(od, fn[:-3] + ".out"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
