"""Referee check of Theorem K (c) (theory/sharp_constant.md): exact checks on small graphs.

For a connected d-regular H and u, v, x with v, x in N(u), vx not in E(H), G1 = H - ux + vx. We check exactly
(enumerating all 2^m failure sets):

  (i)   G1 simple, connected, degrees u -> d-1, v -> d+1; girth(G1) >= girth(H) - 1; |d_G1 S| >= |d_H S| - 1 for all S.
  (ii)  Harris step: for every A in L (I_u, I_v, J_e for e meeting {u,v}) and B = {no event of F_Q}, Q = V minus {u,v}:
        P(A and B) <= P(A) P(B), at a grid of rational p in (0,1).
  (iii) chain: P(no I/J of G1) >= P(B) (1 - sum_A P(A)) and P(A) <= p^{d-1}, p^{d+1}, p^{2d-3} as claimed.
  (iv)  R_G1 >= P(no I/J of G1) - sum_{3<=|S|<=n/2, G1[S] connected} p^{|dS|}.
  (v)   Lemma C residual for (F, Q) = (G1, V minus {u,v}): log P(B) + |Q| p^d + |E_Q| psi = O(p^{min(3d-4,2d)}).

Usage: python review_K_construction.py d maxtriples < graph6 lines (connected d-regular graphs)
"""
import sys
import itertools
import random
from fractions import Fraction
import numpy as np
import networkx as nx

sys.path.insert(0, __file__.rsplit('experiments', 1)[0] + 'experiments')
from review_S_series import poly_from_counts, log_series, psi_coeffs, popcount  # noqa: E402

PGRID = [Fraction(1, 1000), Fraction(1, 100), Fraction(1, 20), Fraction(1, 10), Fraction(1, 5), Fraction(1, 3),
         Fraction(1, 2), Fraction(2, 3), Fraction(9, 10)]


def girth(G):
    best = 10**9
    for s in G:
        dist = {s: 0}; par = {s: None}; q = [s]
        for a in q:
            for b in G[a]:
                if b not in dist:
                    dist[b] = dist[a] + 1; par[b] = a; q.append(b)
                elif par[a] != b:
                    best = min(best, dist[a] + dist[b] + 1)
    return best


def ev(counts, m, p):
    return sum(Fraction(int(c)) * p**k * (1 - p)**(m - k) for k, c in enumerate(counts))


def analyse(H, u, v, x, d, out):
    n = H.number_of_nodes()
    G = H.copy(); G.remove_edge(u, x); G.add_edge(v, x)
    ok = True
    # (i)
    deg = dict(G.degree())
    assert G.number_of_edges() == H.number_of_edges()
    if not nx.is_connected(G) or deg[u] != d - 1 or deg[v] != d + 1 or any(deg[w] != d for w in G if w not in (u, v)):
        out.append(f'FAIL(i) degrees/connectivity {u},{v},{x}'); ok = False
    gH, gG = girth(H), girth(G)
    if gG < gH - 1:
        out.append(f'FAIL(i) girth {gH}->{gG}'); ok = False
    nodes = list(G)
    for r in range(1, n):
        for S in itertools.combinations(nodes, r):
            Ss = set(S)
            bH = sum(1 for a, b in H.edges() if (a in Ss) != (b in Ss))
            bG = sum(1 for a, b in G.edges() if (a in Ss) != (b in Ss))
            if bG < bH - 1:
                out.append('FAIL(i) expansion'); ok = False
    # event masks
    E = list(G.edges()); m = len(E)
    idx = {frozenset(e): k for k, e in enumerate(E)}
    def star(w):
        return sum(1 << idx[frozenset((w, y))] for y in G[w])
    def bnd(a, b):
        return sum(1 << idx[frozenset((z, y))] for z in (a, b) for y in G[z] if y not in (a, b))
    Q = [w for w in G if w not in (u, v)]
    Qs = set(Q)
    EQ = [(a, b) for a, b in E if a in Qs and b in Qs]
    FQ = [star(w) for w in Q] + [bnd(a, b) for a, b in EQ]
    Lev = [('I_u', star(u), d - 1), ('I_v', star(v), d + 1)]
    for a, b in E:
        if a in (u, v) or b in (u, v):
            Lev.append((f'J_{a}{b}', bnd(a, b), 2 * d - 3))
    if len(Lev) - 2 > 2 * d + 1:
        out.append('FAIL count of L edges'); ok = False
    # connected sets S, 3 <= |S| <= n/2
    big = []
    for r in range(3, n // 2 + 1):
        for S in itertools.combinations(nodes, r):
            if nx.is_connected(G.subgraph(S)):
                Ss = set(S)
                big.append(sum(1 for a, b in E if (a in Ss) != (b in Ss)))
    # enumerate states
    N = 1 << m
    F = np.arange(N, dtype=np.int64)
    pc = popcount(F)
    noB = np.ones(N, bool)
    for mk in FQ:
        noB &= (F & mk) != mk
    occA = [(F & mk) == mk for _, mk, _ in Lev]
    noIJ = noB.copy()
    for o in occA:
        noIJ &= ~o
    # connectivity of surviving graph (surviving = bit 0)
    lab = np.tile(np.arange(n, dtype=np.int8), (N, 1))
    nodeidx = {w: i for i, w in enumerate(nodes)}
    for _ in range(n):
        changed = False
        for k, (a, b) in enumerate(E):
            alive = (F >> k) & 1 == 0
            ia, ib = nodeidx[a], nodeidx[b]
            mn = np.minimum(lab[:, ia], lab[:, ib])
            ch = alive & ((lab[:, ia] != mn) | (lab[:, ib] != mn))
            if ch.any():
                changed = True
                lab[ch, ia] = mn[ch]; lab[ch, ib] = mn[ch]
        if not changed:
            break
    conn = (lab == 0).all(axis=1)
    cnt = lambda mask: np.bincount(pc[mask], minlength=m + 1)
    cB, cIJ, cR = cnt(noB), cnt(noIJ), cnt(conn)
    cA = [cnt(o) for o in occA]; cAB = [cnt(o & noB) for o in occA]
    worst_h = Fraction(10)
    for p in PGRID:
        PB, PIJ, R = ev(cB, m, p), ev(cIJ, m, p), ev(cR, m, p)
        sA = 0
        for (nm, _, w), ca, cab in zip(Lev, cA, cAB):
            PA, PAB = ev(ca, m, p), ev(cab, m, p)
            if PAB > PA * PB:
                out.append(f'FAIL(ii) Harris {nm} p={p}'); ok = False
            if PA > p**w:
                out.append(f'FAIL(iii) P({nm})={float(PA)} > p^{w} at p={p}'); ok = False
            if PA * PB > 0:
                worst_h = min(worst_h, 1 - PAB / (PA * PB))
            sA += PA
        if PIJ < PB * (1 - sA):
            out.append(f'FAIL(iii) chain p={p}'); ok = False
        if R < PIJ - sum(p**b for b in big):
            out.append(f'FAIL(iv) p={p}'); ok = False
    # (v) series
    L = min(3 * d - 4, 2 * d) + 2
    a = poly_from_counts(m, [int(c) for c in cB], L)
    bser = log_series(a, L)
    ps = psi_coeffs(d, L)
    r = list(bser); r[d] += len(Q)
    for j in range(L + 1):
        r[j] += len(EQ) * ps[j]
    low = next((j for j in range(L + 1) if r[j] != 0), None)
    if low is not None and low < min(3 * d - 4, 2 * d):
        out.append(f'FAIL(v) residual order {low} coeff {r[low]}'); ok = False
    return ok, gH, gG, low, (r[low] if low is not None else None), float(worst_h)


def main():
    d = int(sys.argv[1]); maxt = int(sys.argv[2])
    random.seed(1)
    ng = nt = bad = 0
    lows = {}
    min_rel_slack = 10.0
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        H = nx.from_graph6_bytes(line.encode())
        ng += 1
        triples = [(u, v, x) for u in H for v in H[u] for x in H[u] if x != v and not H.has_edge(v, x)]
        random.shuffle(triples)
        for (u, v, x) in triples[:maxt]:
            out = []
            ok, gH, gG, low, c, wh = analyse(H, u, v, x, d, out)
            nt += 1
            lows[(low, str(c))] = lows.get((low, str(c)), 0) + 1
            min_rel_slack = min(min_rel_slack, wh)
            if not ok:
                bad += 1
                print('VIOLATION', line, (u, v, x), out)
        if ng % 10 == 0:
            print(f'  ... {ng} graphs, {nt} triples, bad={bad}', flush=True)
    print(f'd={d}: graphs={ng} triples={nt} violations={bad}; min over A,p of 1 - P(A&B)/(P(A)P(B)) = {min_rel_slack:.3e}')
    for k, v in sorted(lows.items(), key=lambda t: (t[0][0] or 99, t[0][1])):
        print(f'   Lemma C residual (G1, Q=V-{{u,v}}): lowest order {k[0]}, coeff {k[1]}: {v} triples')


if __name__ == '__main__':
    main()
