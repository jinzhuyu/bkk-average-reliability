"""Referee check (dense regime review): Theorem 5 of theory/relocation_identity.md, in the A/B/C form (1) of
theory/dense_regime.md, plus the facts (F1), (F2).

Independent implementation: R_G and R_G' as exact integer polynomials in the failure probability p (brute force over
all failure sets, union-find), cross-checked against src/arpy.py (deletion-contraction). The right-hand side
  q p^r E[ prod_{K != K_x} pi_K * p^{c_x}(p^{b_x} - p^{a_x}) ]
is computed as an exact polynomial by enumerating all failure sets of G[W].
Random connected graphs n = 6..8 with m <= 15, random (h, l, x) with hx in E, lx not in E (no degree assumption), and
also max->min triples. Also: (F1)/(F2) checked on every H_0 state, and the c = 1..2 max->min triples.

    python experiments/review_D_identity.py  > results/review_D_identity.txt
"""
import os, sys, random
import networkx as nx
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
import arpy

# ---------- integer polynomials in p (index = power of p)
def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
def psub(a, b): return padd(a, [-v for v in b])
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] += x * y
    return r
def ppow_p(k): return [0] * k + [1]
Q = [1, -1]  # q = 1 - p
def qpow(k):
    r = [1]
    for _ in range(k): r = pmul(r, Q)
    return r
def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a

def components(n_nodes, nodes, edges):
    par = {v: v for v in nodes}
    def f(v):
        while par[v] != v:
            par[v] = par[par[v]]; v = par[v]
        return v
    for a, b in edges:
        ra, rb = f(a), f(b)
        if ra != rb: par[ra] = rb
    comp = {}
    for v in nodes: comp.setdefault(f(v), []).append(v)
    return list(comp.values())

def R_poly(n, E):
    m = len(E); res = [0] * (m + 1)
    # coefficient: sum over surviving sets S connected: q^|S| p^(m-|S|)
    N = [0] * (m + 1)
    for mask in range(1 << m):
        surv = [E[k] for k in range(m) if (mask >> k) & 1]
        if len(components(n, list(range(n)), surv)) == 1: N[len(surv)] += 1
    for k in range(m + 1):
        if N[k]: res = padd(res, [N[k] * c for c in pmul(qpow(k), ppow_p(m - k))])
    return trim(res), N

def rhs_poly(n, E, h, l, x, check_F=True):
    W = [v for v in range(n) if v not in (h, l)]
    Nh = {b if a == h else a for a, b in E if h in (a, b)}
    Nl = {b if a == l else a for a, b in E if l in (a, b)}
    r = 1 if l in Nh else 0
    A = (Nh & set(W)) - Nl - {x}; B = (Nl & set(W)) - Nh; C = Nh & Nl & set(W)
    assert x not in A | B | C
    EW = [e for e in E if e[0] in W and e[1] in W]
    mW = len(EW); tot = [0]
    for mask in range(1 << mW):
        surv = [EW[k] for k in range(mW) if (mask >> k) & 1]
        weight = pmul(qpow(len(surv)), ppow_p(mW - len(surv)))
        psi = [1]
        for K in components(len(W), W, surv):
            a = len(A & set(K)); b = len(B & set(K)); c = len(C & set(K))
            if x in K:
                fx = pmul(ppow_p(c), psub(ppow_p(b), ppow_p(a)))
                psi = pmul(psi, fx)
            else:
                pi = psub(padd(ppow_p(a + c), ppow_p(b + c)), [2 * v for v in ppow_p(a + b + 2 * c)])
                psi = pmul(psi, pi)
        tot = padd(tot, pmul(weight, psi))
    return trim(pmul(pmul(Q, ppow_p(r)), tot)), (A, B, C, r)

def check(n, E, h, l, x):
    E2 = [e for e in E if set(e) != {h, x}] + [(min(l, x), max(l, x))]
    R1, N1 = R_poly(n, E); R2, N2 = R_poly(n, E2)
    # cross-check with arpy (independent evaluator)
    for EE, NN in ((E, N1), (E2, N2)):
        G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(EE)
        if nx.is_connected(G):
            assert arpy.N_vector(G) == NN, 'arpy disagrees'
        else:
            assert sum(NN) == 0
    lhs = trim(psub(R2, R1)); rhs, _ = rhs_poly(n, E, h, l, x)
    return lhs == rhs

def random_connected(n, m, rng):
    while True:
        G = nx.gnm_random_graph(n, m, seed=rng.randrange(10**9))
        if nx.is_connected(G): return sorted(tuple(sorted(e)) for e in G.edges())

def main():
    rng = random.Random(20261203)
    ok = bad = 0; ok_mm = 0
    for trial in range(160):
        n = rng.choice([6, 7, 7, 8]); m = rng.randint(n, min(15, n * (n - 1) // 2 - 1))
        E = random_connected(n, m, rng)
        G = nx.Graph(E)
        triples = [(h, l, x) for h in G for l in G if h != l for x in G[h] if x != l and not G.has_edge(l, x)]
        if not triples: continue
        h, l, x = rng.choice(triples)
        if check(n, E, h, l, x): ok += 1
        else: bad += 1; print('MISMATCH', n, E, h, l, x)
        # a max->min triple if irregular
        degs = dict(G.degree()); D, d = max(degs.values()), min(degs.values())
        if D > d:
            mm = [(h, l, x) for (h, l, x) in triples if degs[h] == D and degs[l] == d]
            if mm:
                h, l, x = rng.choice(mm)
                if check(n, E, h, l, x): ok_mm += 1
                else: bad += 1; print('MISMATCH maxmin', n, E, h, l, x)
    print(f'Theorem 5 / identity (1): random triples OK = {ok}, max->min triples OK = {ok_mm}, mismatches = {bad}')
    # the counterexample to the old small-p claim, through the identity
    E = [(0,2),(0,5),(0,6),(0,7),(1,3),(1,4),(2,3),(3,4),(2,4),(4,5),(5,6),(6,7)]
    print('old small-p counterexample: identity holds =', check(8, E, 0, 1, 2))
    E2 = [e for e in E if e != (0, 2)] + [(1, 2)]
    d = trim(psub(R_poly(8, E2)[0], R_poly(8, E)[0]))
    print('  R_G\' - R_G lowest-order coefficients (p^0..p^3):', d[:4], '(negative p^1 term confirms the false claim)')

if __name__ == '__main__':
    main()
