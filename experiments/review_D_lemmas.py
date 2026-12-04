"""Referee check (dense regime review): numerical falsification attempts for Lemmas F, Q, T (and the T-variant used in
Regime II) and for Lemma M of theory/dense_regime.md. Conventions: p = failure probability, q = 1 - p.

  Lemma F: R <= P(no isolated vertex) <= (1 - p^{n-1})^{k/2} + (2ekq)^{k/4}      (2ekq <= 1), brute force n <= 7.
  Lemma Q: P(H0[W\\O] conn, cut fails, E_O) <= P(H0 conn) prod tau_v P(E_O),      brute force |W| <= 7.
  Lemma T: E[prod_K 2q|K|] <= e^{s+2} s! q^s   (exact for K_s by recursion up to s = 60; brute force random graphs).
  T-variant: E[prod_K kappa q|K|^2] <= e^kappa (2e)^s s! q^s.
  Lemma M: brute force over omega_LO on random small instances (O-components, free / K-attached clusters, random
           A/B/C labels, random G-edges L'-O), with 10c replaced by L = |L'| (the proof only uses |L'| <= 10c):
           LHS = E[Phi_low * prod_{non-giant M} pi_M (|f_x| for M_x)]  <=  RHS = prod_K kappa1 q|K|^2 *
           prod_{C free}[p^{e(C,O)} pi_C + sum_K (1 - p^{e(C,K)})],  kappa1 = 4(1+L) + 2L^2.
           Also the per-cluster ratio [p^e pi + sum_K(1-p^{e_K})] <= (1 + 2 max(1, q e)) [p^e pi + 1 - p^e].

    python experiments/review_D_lemmas.py > results/review_D_lemmas.txt
"""
import math, random, itertools
import networkx as nx
import mpmath as mp

rng = random.Random(7)
PGRID = [0.001, 0.01, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.99, 0.999]

def comps(nodes, edges):
    par = {v: v for v in nodes}
    def f(v):
        while par[v] != v:
            par[v] = par[par[v]]; v = par[v]
        return v
    for a, b in edges:
        ra, rb = f(a), f(b)
        if ra != rb: par[ra] = rb
    out = {}
    for v in nodes: out.setdefault(f(v), []).append(v)
    return list(out.values())

# ------------------------------------------------------------------ Lemma F
import numpy as np
P = np.array(PGRID)

def lemma_F():
    worst = 0.0; cnt = 0
    for _ in range(40):
        n = rng.randint(4, 7); m = rng.randint(n - 1, min(14, n * (n - 1) // 2))
        G = nx.gnm_random_graph(n, m, seed=rng.randrange(10**9)); E = list(G.edges())
        Nc = [0] * (m + 1); Ni = [0] * (m + 1)
        for mask in range(1 << m):
            surv = [E[i] for i in range(m) if mask >> i & 1]
            cs = comps(list(range(n)), surv)
            if len(cs) == 1: Nc[len(surv)] += 1
            if all(len(c) > 1 for c in cs): Ni[len(surv)] += 1
        for q in [0.005, 0.01, 0.02, 0.05, 0.1, 0.15]:
            p = 1 - q
            R = sum(Nc[k] * q ** k * p ** (m - k) for k in range(m + 1))
            NI = sum(Ni[k] * q ** k * p ** (m - k) for k in range(m + 1))
            assert R <= NI + 1e-12
            for k in range(1, n + 1):
                if 2 * math.e * k * q > 1: continue
                bound = (1 - p ** (n - 1)) ** (k / 2) + (2 * math.e * k * q) ** (k / 4)
                worst = max(worst, NI / bound); cnt += 1
    print(f'Lemma F: {cnt} (graph,q,k) cases, max P(no isolated)/bound = {worst:.4f}  (must be <= 1)', flush=True)

# ------------------------------------------------------------------ Lemma Q
def lemma_Q():
    worst = 0.0; cnt = 0
    for _ in range(60):
        w = rng.randint(4, 7); m = rng.randint(w, min(13, w * (w - 1) // 2))
        G = nx.gnm_random_graph(w, m, seed=rng.randrange(10**9))
        if not nx.is_connected(G): continue
        E = list(G.edges()); s = rng.randint(1, w - 2); O = set(rng.sample(range(w), s)); R_ = set(range(w)) - O
        eout = {v: sum(1 for u in G[v] if u in R_) for v in O}
        if min(eout.values()) == 0: continue
        Nconn = [0] * (m + 1); Nl = [0] * (m + 1)
        for mask in range(1 << m):
            surv = [E[i] for i in range(m) if mask >> i & 1]
            if len(comps(list(range(w)), surv)) == 1: Nconn[len(surv)] += 1
            cut_fail = all(not ((a in O) != (b in O)) for a, b in surv)
            inR = [e for e in surv if e[0] in R_ and e[1] in R_]
            inO = [e for e in surv if e[0] in O and e[1] in O]
            if cut_fail and len(comps(sorted(O), inO)) == 1 and len(comps(sorted(R_), inR)) == 1: Nl[len(surv)] += 1
        EOedges = [e for e in E if e[0] in O and e[1] in O]; mo = len(EOedges); NE = [0] * (mo + 1)
        for mask in range(1 << mo):
            surv = [EOedges[i] for i in range(mo) if mask >> i & 1]
            if len(comps(sorted(O), surv)) == 1: NE[len(surv)] += 1
        for p in PGRID:
            q = 1 - p
            conn = sum(Nconn[k] * q ** k * p ** (m - k) for k in range(m + 1))
            lhs = sum(Nl[k] * q ** k * p ** (m - k) for k in range(m + 1))
            PE = sum(NE[k] * q ** k * p ** (mo - k) for k in range(mo + 1))
            tau = 1.0
            for v in O: tau *= p ** eout[v] / (1 - p ** eout[v])
            rhs = conn * tau * PE
            if rhs > 0: worst = max(worst, lhs / rhs); cnt += 1
            else: assert lhs <= 1e-15
    print(f'Lemma Q (E_O = "O internally connected"): {cnt} cases, max LHS/RHS = {worst:.12f}  (must be <= 1; = 1 is attained e.g. for |O| = 1)', flush=True)

# ------------------------------------------------------------------ Lemma T (exact for K_s) and variant
def lemma_T():
    # EXACT rational arithmetic (an earlier floating-point version suffered catastrophic cancellation in
    # P(K_k connected) = 1 - sum(...) for small q and produced spurious ratios > 1).
    from fractions import Fraction as Fr
    from math import comb
    mp.mp.dps = 50
    def ratio(E, rhs_mp):
        return mp.mpf(E.numerator) / mp.mpf(E.denominator) / rhs_mp
    worst = mp.mpf(0); worstv = {1: mp.mpf(0), 4: mp.mpf(0), 44: mp.mpf(0)}
    S = 40
    for q in [Fr(1, 1000), Fr(1, 100), Fr(1, 20), Fr(1, 10), Fr(3, 10), Fr(3, 5), Fr(9, 10), Fr(999, 1000)]:
        p = 1 - q
        Cn = [Fr(0)] * (S + 1)  # P(K_k connected), exact
        for k in range(1, S + 1):
            Cn[k] = 1 - sum(comb(k - 1, j - 1) * Cn[j] * p ** (j * (k - j)) for j in range(1, k))
            assert Cn[k] > 0
        def Eprod(f):
            Ev = [Fr(1)] + [Fr(0)] * S
            for s_ in range(1, S + 1):
                Ev[s_] = sum(comb(s_ - 1, j - 1) * Cn[j] * f(j) * p ** (j * (s_ - j)) * Ev[s_ - j] for j in range(1, s_ + 1))
            return Ev
        E1 = Eprod(lambda k: 2 * q * k)
        qm = mp.mpf(q.numerator) / q.denominator
        for s_ in range(1, S + 1):
            worst = max(worst, ratio(E1[s_], mp.e ** (s_ + 2) * mp.factorial(s_) * qm ** s_))
        for kap in worstv:
            E2 = Eprod(lambda k: kap * q * k * k)
            for s_ in range(1, S + 1):
                worstv[kap] = max(worstv[kap], ratio(E2[s_], mp.e ** kap * (2 * mp.e) ** s_ * mp.factorial(s_) * qm ** s_))
    print(f'Lemma T on K_s (s<={S}, exact rationals): max ratio = {mp.nstr(worst, 6)}  (must be <= 1)', flush=True)
    print('T-variant on K_s (exact): max ratio by kappa =', {k: mp.nstr(v, 6) for k, v in worstv.items()}, flush=True)
    # random graphs, brute force
    w2 = 0
    for _ in range(40):
        s = rng.randint(2, 7); m = rng.randint(1, min(14, s * (s - 1) // 2))
        G = nx.gnm_random_graph(s, m, seed=rng.randrange(10**9)); E = list(G.edges())
        for p in PGRID:
            q = 1 - p; val = 0.0
            for mask in range(1 << m):
                surv = [E[i] for i in range(m) if mask >> i & 1]
                pr = q ** len(surv) * p ** (m - len(surv)); prod = 1.0
                for K in comps(list(range(s)), surv): prod *= 2 * q * len(K)
                val += pr * prod
            w2 = max(w2, val / (math.e ** (s + 2) * math.factorial(s) * q ** s))
    print(f'Lemma T on random graphs (brute force, s<=7): max ratio = {w2:.3e}')

# ------------------------------------------------------------------ Lemma M
def pi_val(a, b, c, p):
    return p ** (a + c) + p ** (b + c) - 2 * p ** (a + b + 2 * c)

def lemma_M(trials=400):
    worst = 0.0; worst_inst = None; cnt = 0; worst_cl = 0.0; worst_cl2 = 0.0
    Q_ = 1 - P
    for t in range(trials):
        j = rng.randint(1, 4)
        Ksizes = [rng.randint(1, 3) for _ in range(j)]
        Overts = []; Kof = {}
        for i, sz in enumerate(Ksizes):
            for _ in range(sz):
                v = ('o', len(Overts)); Overts.append(v); Kof[v] = i
        ncl = rng.randint(1, 3)
        clusters = []; Lverts = []
        for i in range(ncl):
            sz = rng.randint(1, 2); vs = [('l', len(Lverts) + k) for k in range(sz)]; Lverts += vs
            clusters.append({'v': vs, 'att': rng.random() < 0.35})
        L = len(Lverts)
        lab = {v: rng.choice('ABCN') for v in Overts + Lverts}
        x = rng.choice(Overts); lab[x] = 'N'
        rho = rng.choice([0.3, 0.6, 1.0])
        GE = [(a, b) for a in Lverts for b in Overts if rng.random() < rho]
        if len(GE) > 12: GE = rng.sample(GE, 12)
        clof = {v: i for i, C in enumerate(clusters) for v in C['v']}
        kap1 = 4 * (1 + L) + 2 * L * L
        cnt_abc = lambda vs: (sum(lab[v] == 'A' for v in vs), sum(lab[v] == 'B' for v in vs), sum(lab[v] == 'C' for v in vs))
        LHS = np.zeros_like(P)
        nodes = ['g'] + [('K', i) for i in range(j)] + [('C', i) for i in range(ncl)]
        for mask in range(1 << len(GE)):
            surv = [GE[i] for i in range(len(GE)) if mask >> i & 1]
            pr = Q_ ** len(surv) * P ** (len(GE) - len(surv))
            ed = [(('C', i), 'g') for i, C in enumerate(clusters) if C['att']]
            ed += [(('C', clof[a]), ('K', Kof[b])) for a, b in surv]
            val = np.ones_like(P)
            for comp in comps(nodes, ed):
                if 'g' in comp: continue
                vs = []
                for nd in comp:
                    if nd[0] == 'K': vs += [v for v in Overts if Kof[v] == nd[1]]
                    else: vs += clusters[nd[1]]['v']
                a, b, c = cnt_abc(vs)
                if x in vs: val = val * np.abs(P ** c * (P ** b - P ** a))
                else: val = val * pi_val(a, b, c, P)
            LHS += pr * val
        RHS = np.ones_like(P)
        for sz in Ksizes: RHS = RHS * kap1 * Q_ * sz * sz
        for i, C in enumerate(clusters):
            if C['att']: continue
            eCO = sum(1 for a, b in GE if clof[a] == i)
            eCK = [sum(1 for a, b in GE if clof[a] == i and Kof[b] == k) for k in range(j)]
            a, b, c = cnt_abc(C['v'])
            piC = pi_val(a, b, c, P)
            num = P ** eCO * piC + sum(1 - P ** e for e in eCK)
            den = P ** eCO * piC + 1 - P ** eCO
            RHS = RHS * num
            ok = den > 0
            assert np.all(num[~ok] <= 1e-15)
            if not ok.any(): continue
            worst_cl = max(worst_cl, float(np.max(num[ok] / den[ok] / (1 + 2 * np.maximum(1, Q_[ok] * eCO)))))
            worst_cl2 = max(worst_cl2, float(np.max(num[ok] / den[ok] / (2 + Q_[ok] * eCO))))
        cnt += len(P)
        pos = RHS > 0
        assert np.all(LHS[~pos] <= 1e-15)
        r = LHS[pos] / RHS[pos]
        if len(r) and r.max() > worst:
            worst = float(r.max()); worst_inst = (Ksizes, [(len(C['v']), C['att']) for C in clusters], len(GE), float(P[pos][r.argmax()]))
    print(f'Lemma M: {cnt} (instance,p) cases, max LHS/RHS = {worst:.6f} at {worst_inst}  (must be <= 1)', flush=True)
    print(f'Lemma M free-cluster factor: max N_C/(D_C (1+2max(1,qe))) = {worst_cl:.4f}; max N_C/(D_C (2+qe)) = {worst_cl2:.4f}  (both must be <= 1)', flush=True)

if __name__ == '__main__':
    lemma_F(); lemma_Q(); lemma_T(); lemma_M()
