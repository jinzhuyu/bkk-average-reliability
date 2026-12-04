"""Exact check of the event-family bookkeeping used in theory/sparse_regime.md.

For a graph G (n, m <= 22) and failure probability p, compute by brute force over all 2^m failure sets:
  R(p)                      all-terminal reliability
  P_fam(p)                  P(no event of the family occurs)
and compare log P_fam with the cumulant expansion -k1 + k2 - k3 (joint cumulants over connected sets of events
in the dependency graph, exactly as in Mousset-Noever-Panagiotou-Samotij, Thm 11).
Families: 'IJ' = {I_v} u {J_e}; 'IJ3' adds B_S for every connected 3-set S.
Event = "all edges of a given edge set fail".
"""
import itertools, math, sys
import numpy as np
sys.path.insert(0, 'experiments')
from maxmin_all_x import g6_decode

def graph(g6):
    n, adj = g6_decode(g6)
    E = [(i, j) for i in range(n) for j in range(i + 1, n) if adj[i] >> j & 1]
    return n, adj, E

def boundary(S, E):
    return frozenset(k for k, (a, b) in enumerate(E) if (a in S) != (b in S))

def family(n, adj, E, with3):
    ev = [boundary({v}, E) for v in range(n)] + [boundary({a, b}, E) for a, b in E]
    if with3:
        seen = set()
        for v in range(n):
            for u in range(n):
                if adj[v] >> u & 1:
                    for w in range(n):
                        if w not in (u, v) and (adj[v] >> w & 1 or adj[u] >> w & 1):
                            S = frozenset((u, v, w))
                            if S not in seen:
                                seen.add(S); ev.append(boundary(S, E))
    return ev

def brute(n, adj, E, ev, ps):
    m = len(E); masks = [sum(1 << k for k in e) for e in ev]
    full = (1 << n) - 1
    R = np.zeros(len(ps)); P = np.zeros(len(ps))
    for F in range(1 << m):  # F = set of failed edges
        k = bin(F).count('1')
        w = ps**k * (1 - ps)**(m - k)
        noev = all((F & mk) != mk for mk in masks)
        if noev: P += w
        # connectivity of surviving graph
        seen = 1; fr = 1
        sadj = [0] * n
        for idx, (a, b) in enumerate(E):
            if not F >> idx & 1:
                sadj[a] |= 1 << b; sadj[b] |= 1 << a
        while fr:
            nx = 0; f = fr
            while f:
                v = (f & -f).bit_length() - 1; f &= f - 1; nx |= sadj[v]
            fr = nx & ~seen; seen |= nx
        if seen == full: R += w
    return R, P

def cumulants(ev, p):
    N = len(ev)
    pr = lambda idx: p ** len(frozenset().union(*[ev[i] for i in idx]))
    dep = [[j for j in range(N) if j != i and ev[i] & ev[j]] for i in range(N)]
    k1 = sum(p ** len(e) for e in ev)
    k2 = 0.0; pairs = set()
    for i in range(N):
        for j in dep[i]:
            if i < j:
                pairs.add((i, j)); k2 += pr((i, j)) - pr((i,)) * pr((j,))
    k3 = 0.0; trip = set()
    for (i, j) in pairs:
        for k in set(dep[i]) | set(dep[j]):
            if k not in (i, j):
                t = tuple(sorted((i, j, k)))
                if t not in trip:
                    trip.add(t)
                    a, b, c = t
                    k3 += (pr(t) - pr((a,)) * pr((b, c)) - pr((b,)) * pr((a, c)) - pr((c,)) * pr((a, b))
                           + 2 * pr((a,)) * pr((b,)) * pr((c,)))
    return k1, k2, k3

if __name__ == '__main__':
    ps = np.array([0.05, 0.1, 0.15, 0.2, 0.3])
    for g6 in sys.argv[1:]:
        n, adj, E = graph(g6)
        degs = sorted(bin(a).count('1') for a in adj)
        print(f'{g6}  n={n} m={len(E)} degrees={degs}')
        for with3 in (False, True):
            ev = family(n, adj, E, with3)
            R, P = brute(n, adj, E, ev, ps)
            for p, r, pf in zip(ps, R, P):
                k1, k2, k3 = cumulants(ev, p)
                print(f"  fam={'IJ3' if with3 else 'IJ '} p={p:.2f}  R={r:.6f}  P_fam={pf:.6f}  R<=P:{r <= pf + 1e-12}"
                      f"  logP={math.log(pf):+.6f}  -k1={-k1:+.6f}  -k1+k2={-k1+k2:+.6f}  -k1+k2-k3={-k1+k2-k3:+.6f}")
