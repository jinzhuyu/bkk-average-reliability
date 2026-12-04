"""Referee checks for Theorem K3 (theory/cubic_sharp.md).  Writes to stdout; redirect to results/review_K3_series.txt.

Checks:
 (S0) self-test: the truncated inclusion-exclusion series of P(no event) agrees with brute force over all 2^m failure sets.
 (S1) Lemma C3 with F = H (cubic, girth >= 5), Q = V:      log P(no standard event) + Y   = O(p^6)   (coeffs p^1..p^5 vanish).
 (S2) Lemma C3 with F = G1 = H - ux + vx, Q = V \ {u,v}:   log P(no event of F_Q) + Y_Q  = O(p^6).
 (S3) The exceptional list L of G1 (standard events whose support meets {u,v}): count and weight profile; claim
      sum_L P(A) = p^2 + p^3 + 4p^4 + 7p^5 + 9p^6  (paper: <= p^2 + p^3 + 40 p^4, |L| <= 40); girth(G1) >= girth(H) - 1;
      degrees of Q are 3; Y_Q <= Y coefficientwise.
 (S4) Harris step, exactly (brute force, small m): P(A & no F_Q) <= P(A) P(no F_Q) for every A in L, and
      P(no standard event of G1) >= P(no F_Q) (1 - sum_L P(A)), at several p.
 (S5) Lemma P for REGULAR G with short cycles (used in part (a)): with F*_G built as in the S3 review (S connected, |S| <= 7,
      |dS| <= 5, dominated defects removed), the lowest nonzero coefficient of order <= 5 of log P(no event of F*_G) + Y is
      negative (Lemma P: log P <= -Y - (1/2) sum_A p^{w(A)} + C n p^6).
usage: python experiments/review_K3_series.py
"""
import itertools, random, sys
from fractions import Fraction
import networkx as nx
import numpy as np

ORD = 6


def edges_index(G):
    E = [tuple(sorted(e)) for e in G.edges()]
    return E, {e: i for i, e in enumerate(E)}


def boundary(G, S, eidx):
    S = set(S)
    m = 0
    for a in S:
        for b in G[a]:
            if b not in S:
                m |= 1 << eidx[tuple(sorted((a, b)))]
    return m


def connected_sets(G, kmax):
    """all connected vertex sets of size <= kmax (as frozensets), by level-wise extension."""
    level = {frozenset([v]) for v in G.nodes()}
    out = set(level)
    for _ in range(kmax - 1):
        nxt = set()
        for S in level:
            nb = {z for s in S for z in G[s]} - S
            for z in nb:
                nxt.add(S | {z})
        out |= nxt
        level = nxt
    return out


def standard_events(G, eidx, allowed=None):
    """I_w, J_e, B_P (connected 3-sets) with support in `allowed` (default all). returns list of (support, mask)."""
    ev = []
    for S in connected_sets(G, 3):
        if allowed is not None and not set(S) <= allowed:
            continue
        ev.append((S, boundary(G, S, eidx)))
    return ev


def series_P(masks, order=ORD):
    """sum over subfamilies with |U| <= order of (-1)^|A| p^|U|  (exact up to p^order)."""
    masks = sorted(set(masks), key=lambda x: bin(x).count('1'))
    coef = [0] * (order + 1)
    coef[0] = 1
    pc = [bin(x).count('1') for x in masks]
    N = len(masks)

    def dfs(start, U, sign):
        for i in range(start, N):
            if pc[i] > order:
                break
            V = U | masks[i]
            c = bin(V).count('1')
            if c <= order:
                coef[c] += -sign
                dfs(i + 1, V, -sign)
    dfs(0, 0, 1)
    return [Fraction(c) for c in coef]


def series_log(a, order=ORD):
    # a[0] = 1
    b = [Fraction(0)] * (order + 1)
    for k in range(1, order + 1):
        s = a[k]
        for j in range(1, k):
            s -= Fraction(j, k) * b[j] * a[k - j]
        b[k] = s
    return b


def Y_series(nQ, eQ, NQ):
    y = [Fraction(0)] * (ORD + 1)
    y[3] += nQ
    y[4] += eQ
    y[5] += -2 * eQ + NQ
    y[6] += eQ
    return y


def NQ_of(G, Q):
    return sum(len([z for z in G[y] if z in Q]) * (len([z for z in G[y] if z in Q]) - 1) // 2 for y in Q)


def brute_poly(m, masks_list):
    """for each family in masks_list (list of masks), and an optional extra event, count failure sets by size.
    returns function computing exact probabilities. Uses numpy over all 2^m subsets."""
    allm = np.arange(1 << m, dtype=np.int64)
    pop = np.zeros(1 << m, dtype=np.int64)
    x = allm.copy()
    while x.any():
        pop += x & 1
        x >>= 1
    return allm, pop


def prob_from_indicator(ind, pop, m, p):
    cnt = np.bincount(pop[ind], minlength=m + 1)
    q = 1 - p
    return sum(int(cnt[k]) * p ** k * q ** (m - k) for k in range(m + 1))


def no_event(allm, masks):
    ok = np.ones(allm.shape[0], dtype=bool)
    for mk in masks:
        ok &= (allm & mk) != mk
    return ok


def girth(G):
    return nx.girth(G)


def fmt(s):
    return '[' + ', '.join(str(c) for c in s) + ']'


def test_graphs():
    gs = [('Petersen', nx.petersen_graph()), ('Heawood', nx.heawood_graph()),
          ('MobiusKantor', nx.LCF_graph(16, [5, -5], 8)), ('Pappus', nx.pappus_graph()),
          ('Dodecahedron', nx.dodecahedral_graph()), ('Desargues', nx.desargues_graph()),
          ('McGee', nx.LCF_graph(24, [12, 7, -7], 8))]
    return [(nm, nx.convert_node_labels_to_integers(g)) for nm, g in gs]


def main():
    print('# review_K3_series: Lemma C3, exceptional list L, Harris step, Lemma P for regular G')
    # ---------- S0 self-test
    print('\n## S0 self-test of truncated series vs brute force')
    for nm, H in test_graphs()[:2]:
        E, eidx = edges_index(H)
        ev = standard_events(H, eidx)
        ser = series_P([mk for _, mk in ev])
        allm, pop = brute_poly(len(E), None)
        ind = no_event(allm, [mk for _, mk in ev])
        cnt = np.bincount(pop[ind], minlength=len(E) + 1)
        # expand sum cnt_k p^k (1-p)^(m-k) to order ORD
        m = len(E)
        exact = [Fraction(0)] * (ORD + 1)
        for k in range(ORD + 1):
            for j in range(0, ORD + 1 - k):
                from math import comb
                exact[k + j] += int(cnt[k]) * comb(m - k, j) * (-1) ** j
        print(f'{nm}: series={fmt(ser)} brute={fmt(exact)} agree={ser == exact}')

    # ---------- S1, S2, S3
    print('\n## S1/S2/S3 Lemma C3 on H and on G1; exceptional list L')
    allok = True
    for nm, H in test_graphs():
        n = H.number_of_nodes()
        gH = girth(H)
        E, eidx = edges_index(H)
        ev = standard_events(H, eidx)
        lp = series_log(series_P([mk for _, mk in ev]))
        Y = Y_series(n, 3 * n // 2, 3 * n)
        r1 = [lp[k] + Y[k] for k in range(ORD + 1)]
        ok1 = all(r1[k] == 0 for k in range(1, 6))
        print(f'{nm} (n={n}, girth {gH}): S1 log P + Y coeffs p^1..p^6 = {fmt(r1[1:])}  vanish<=5: {ok1}')
        allok &= ok1
        # all relocations (u, v, x) up to the first few
        prof_set = set()
        nrel = 0
        for u in list(H.nodes())[:2]:
            for v, x in itertools.permutations(list(H[u]), 2):
                G1 = H.copy()
                G1.remove_edge(u, x)
                G1.add_edge(v, x)
                assert not H.has_edge(v, x)
                assert nx.is_connected(G1)
                g1 = girth(G1)
                Q = set(G1.nodes()) - {u, v}
                assert all(G1.degree(z) == 3 for z in Q) and G1.degree(u) == 2 and G1.degree(v) == 4
                E1, eidx1 = edges_index(G1)
                evQ = standard_events(G1, eidx1, Q)
                evall = standard_events(G1, eidx1)
                L = [(S, mk) for S, mk in evall if S & {u, v}]
                assert len(L) + len(evQ) == len(evall)
                lpQ = series_log(series_P([mk for _, mk in evQ]))
                eQ = G1.subgraph(Q).number_of_edges()
                NQ = NQ_of(G1, Q)
                YQ = Y_series(len(Q), eQ, NQ)
                r2 = [lpQ[k] + YQ[k] for k in range(ORD + 1)]
                ok2 = all(r2[k] == 0 for k in range(1, 6))
                prof = [0] * 8
                for S, mk in L:
                    prof[bin(mk).count('1')] += 1
                yq_le_y = (len(Q) <= n and eQ <= 3 * n // 2 and NQ <= 3 * n)
                prof_set.add((tuple(prof), len(L)))
                allok &= ok2 and g1 >= gH - 1 and yq_le_y
                nrel += 1
                if nrel <= 2:
                    print(f'   G1(u={u},v={v},x={x}): girth {g1}; |Q|={len(Q)} |E_Q|={eQ} N_Q={NQ}; '
                          f'S2 log P(no F_Q)+Y_Q coeffs p^1..p^6 = {fmt(r2[1:])} vanish<=5: {ok2}; '
                          f'|L|={len(L)} weight profile w->count {dict((w, c) for w, c in enumerate(prof) if c)}')
                elif not ok2:
                    print('   FAIL', nm, u, v, x, r2)
        print(f'   {nrel} relocations checked; distinct (L weight profile, |L|) = {prof_set}')
    print(f'S1/S2/S3 all ok: {allok}')

    # ---------- S4 Harris step, exact
    print('\n## S4 exact Harris step on G1 (brute force over all 2^m failure sets)')
    for nm, H in test_graphs()[:2]:
        u = 0
        v, x = list(H[u])[:2]
        G1 = H.copy(); G1.remove_edge(u, x); G1.add_edge(v, x)
        Q = set(G1.nodes()) - {u, v}
        E1, eidx1 = edges_index(G1)
        evQ = [mk for _, mk in standard_events(G1, eidx1, Q)]
        L = [mk for S, mk in standard_events(G1, eidx1) if S & {u, v}]
        m = len(E1)
        allm, pop = brute_poly(m, None)
        noQ = no_event(allm, evQ)
        noAll = noQ & no_event(allm, L)
        for p in [0.01, 0.05, 0.1, 0.2, 0.3]:
            PQ = prob_from_indicator(noQ, pop, m, p)
            Pall = prob_from_indicator(noAll, pop, m, p)
            sL = sum(p ** bin(mk).count('1') for mk in L)
            worst = 0.0
            for mk in L:
                A = (allm & mk) == mk
                PA = p ** bin(mk).count('1')
                worst = max(worst, prob_from_indicator(A & noQ, pop, m, p) - PA * PQ)
            bound = PQ * (1 - sL)
            bound2 = PQ * (1 - p ** 2 - 2 * p ** 3)
            print(f'{nm} p={p}: P(no F_Q)={PQ:.6g} P(no std)={Pall:.6g} >= PQ(1-sum_L)={bound:.6g}: {Pall >= bound - 1e-15}; '
                  f'max_A [P(A,noF_Q)-P(A)P(noF_Q)] = {worst:.3g} (<=0 required); paper bound PQ(1-p^2-2p^3)={bound2:.6g} '
                  f'valid(sum_L<=p^2+2p^3): {sL <= p**2 + 2*p**3}')

    # ---------- S5 Lemma P for regular G with short cycles
    print('\n## S5 Lemma P for connected CUBIC G with short cycles (F*_G as in the S3 review)')
    rng = random.Random(12345)
    tested = 0
    viol = 0
    tries = 0
    while tested < 30 and tries < 2000:
        tries += 1
        n = rng.choice([16, 18, 20])
        G = nx.random_regular_graph(3, n, seed=rng.randrange(10 ** 9))
        if not nx.is_connected(G):
            continue
        g = nx.girth(G)
        if g >= 5 and tested % 3 != 0:
            continue
        E, eidx = edges_index(G)
        Fam = []
        for S in connected_sets(G, 7):
            if len(S) > 7:
                continue
            mk = boundary(G, S, eidx)
            w = bin(mk).count('1')
            if w <= 5:
                sub = G.subgraph(S)
                defect = sub.number_of_edges() >= len(S)
                Fam.append((S, mk, w, defect))
        masks = [mk for _, mk, _, _ in Fam]
        assert len(set(masks)) == len(masks)
        kept = []
        for S, mk, w, d in Fam:
            if d and any((m2 & mk) == m2 and m2 != mk for m2 in masks):
                continue
            kept.append((S, mk, w, d))
        lp = series_log(series_P([mk for _, mk, _, _ in kept]))
        Y = Y_series(n, 3 * n // 2, 3 * n)
        r = [lp[k] + Y[k] for k in range(ORD + 1)]
        low = next((k for k in range(1, 6) if r[k] != 0), None)
        defw = sorted(w for _, _, w, d in kept if d)
        ok = (low is None) or (r[low] < 0)
        # Lemma P sharper: coefficient at lowest defect weight = -#(kept defects of that weight)
        pred = None
        if defw and defw[0] <= 5:
            pred = -sum(1 for w in defw if w == defw[0])
        tested += 1
        viol += (not ok)
        print(f'n={n} girth={g} kept defects weights={defw[:12]}{"..." if len(defw) > 12 else ""} '
              f'log P+Y coeffs p^1..p^6={fmt(r[1:])} lowest<=5: {low} sign ok: {ok} '
              f'(pred coeff at min defect weight {defw[0] if defw else None}: {pred})')
    print(f'S5: {tested} cubic graphs, {viol} violations')


if __name__ == '__main__':
    main()
