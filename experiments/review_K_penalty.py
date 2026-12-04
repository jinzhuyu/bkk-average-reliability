"""Referee checks of Theorem K (b) and of the elementary/integral steps (theory/sharp_constant.md).

Part 1 (exact, small graphs; graph6 on stdin, argument d): for every connected irregular G with average degree d,
  P0(p) := P(no I_v, v in D-) is computed exactly (enumeration over the edges of the union of the deficient stars) and checked:
    Case 1 (some deg <= d-2):  P0 <= exp(-p^{d-2})
    Case 2 (all deficient deg d-1, k = |D-|): P0 <= exp(-k p^{d-1} + k^2 p^{2d-3}); also the min over pairs of |d(u) u d(v)| >= 2d-3.
Part 2 (combinatorial, random large graphs): V_far/E_far excision; edge-disjointness of deficient stars from the far family;
  Q = V_far has all degrees d; |V - V_far| <= (2+2d^2)T, |E - E_far| <= (2d+2d^3)T.
Part 3 (analytic): the scalar inequalities used, and the Gamma-integral formulas, by quadrature.

Usage: python review_K_penalty.py exact d < g6     |   python review_K_penalty.py random   |   python review_K_penalty.py analytic
"""
import sys
import math
import random
import numpy as np
import networkx as nx

PG = [1e-3, 3e-3, 1e-2, 3e-2, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9]


def exact(d):
    ng = bad = n1 = n2 = 0
    minpair = 10**9
    worst = {1: -1e9, 2: -1e9}
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        G = nx.convert_node_labels_to_integers(nx.from_graph6_bytes(line.encode()))
        deg = dict(G.degree())
        Dm = [v for v in G if deg[v] < d]
        if not Dm:
            continue
        ng += 1
        U = sorted({tuple(sorted(e)) for v in Dm for e in G.edges(v)})
        idx = {e: i for i, e in enumerate(U)}
        masks = [sum(1 << idx[tuple(sorted((v, w)))] for w in G[v]) for v in Dm]
        mu = len(U)
        F = np.arange(1 << mu, dtype=np.int64)
        ok = np.ones(len(F), bool)
        for mk in masks:
            ok &= (F & mk) != mk
        pc = np.array([bin(int(f)).count('1') for f in F[ok]])
        cnt = np.bincount(pc, minlength=mu + 1)
        k = len(Dm)
        case1 = any(deg[v] <= d - 2 for v in Dm)
        if not case1:
            for a, b in zip(*np.triu_indices(k, 1)):
                minpair = min(minpair,
                              len({frozenset(e) for e in G.edges(Dm[a])} | {frozenset(e) for e in G.edges(Dm[b])}))
        for p in PG:
            P0 = sum(int(c) * p**j * (1 - p)**(mu - j) for j, c in enumerate(cnt))
            if case1:
                bound = math.exp(-p**(d - 2)); cs = 1
            else:
                bound = math.exp(-k * p**(d - 1) + k * k * p**(2 * d - 3)); cs = 2
            worst[cs] = max(worst[cs], P0 - bound)
            if P0 > bound * (1 + 1e-12):
                bad += 1
                print('VIOLATION', line, 'case', cs, 'p', p, P0, bound)
        n1 += case1; n2 += (not case1)
    print(f'd={d}: irregular graphs={ng} (case1={n1}, case2={n2}); violations={bad}; '
          f'max(P0-bound) case1={worst[1]:.3e}, case2={worst[2]:.3e}; min |d(u) u d(v)| over deficient pairs (case 2) = {minpair} '
          f'(claim >= 2d-3 = {2*d-3})')


def excision_check(G, d):
    deg = dict(G.degree())
    D = {v for v in G if deg[v] != d}
    Dm = [v for v in G if deg[v] < d]
    T = sum(max(0, d - deg[v]) for v in G)
    dist = nx.multi_source_dijkstra_path_length(G, D) if D else {}
    Vfar = {v for v in G if dist.get(v, 10**9) >= 3}
    Efar = [e for e in G.edges() if e[0] in Vfar and e[1] in Vfar]
    bad = []
    if any(deg[v] != d for v in Vfar):
        bad.append('Vfar degree')
    near = set()
    for v in Dm:
        near |= {frozenset(e) for e in G.edges(v)}
    far = set()
    for w in Vfar:
        far |= {frozenset(e) for e in G.edges(w)}
    for a, b in Efar:
        far |= {frozenset((z, y)) for z in (a, b) for y in G[z] if y not in (a, b)}
    if near & far:
        bad.append('not disjoint')
    if len(G) - len(Vfar) > (2 + 2 * d * d) * T:
        bad.append('|V-Vfar|')
    if G.number_of_edges() - len(Efar) > (2 * d + 2 * d**3) * T:
        bad.append('|E-Efar|')
    return bad, T, len(Vfar)


def random_mode():
    rng = random.Random(7)
    tot = bad = 0
    for d in (4, 5, 6):
        for n in (60, 120, 300):
            if n * d % 2:
                continue
            for trial in range(40):
                G = nx.random_regular_graph(d, n, seed=rng.randrange(10**9))
                # random endpoint relocations, some concentrated on one hub to create large degrees
                moves = rng.choice([1, 2, 3, 5, 10, 30])
                hub = rng.randrange(n) if rng.random() < 0.5 else None
                for _ in range(moves):
                    a, b = rng.choice(list(G.edges()))
                    c = hub if hub is not None else rng.randrange(n)
                    if c in (a, b) or G.has_edge(a, c):
                        continue
                    G.remove_edge(a, b); G.add_edge(a, c)
                if not nx.is_connected(G):
                    continue
                if all(dd == d for _, dd in G.degree()):
                    continue
                tot += 1
                b_, T, nf = excision_check(G, d)
                if b_:
                    bad += 1
                    print('VIOLATION', d, n, T, b_)
    print(f'random excision checks: graphs={tot}, violations={bad}')


def analytic():
    from scipy.integrate import quad
    from math import gamma
    bad = 0
    # scalar inequalities
    for eps in np.linspace(0, 1 / 3, 301):
        for x in np.concatenate([np.linspace(0, 5, 501), [10, 50]]):
            if math.exp(-eps) - math.exp(-x + eps) < (1 - math.exp(-x)) - 3 * eps - 1e-15:
                bad += 1; print('FAIL e^-e - e^{-x+e}', eps, x)
        if math.exp(eps) - math.exp(-eps) > 3 * eps + 1e-15:
            bad += 1; print('FAIL sinh', eps)
    for y in np.linspace(0, 20, 2001):
        if 1 - math.exp(-y) < (1 - math.exp(-1)) * min(y, 1) - 1e-15:
            bad += 1; print('FAIL concavity', y)
        if 1 - math.exp(-y) < y - y * y / 2 - 1e-15:
            bad += 1; print('FAIL x-x^2/2', y)
    print(f'scalar inequalities: failures={bad}')
    # Gamma integrals int_0^inf p^j e^{-n p^d} dp = Gamma((j+1)/d) / (d n^{(j+1)/d})
    for d in (4, 5, 7):
        n = 10**4
        for j in (d - 1, d, d + 1, 2 * d - 3, 2 * d - 2, 2 * d, 3 * d - 4, 3 * d - 3):
            num = quad(lambda p: p**j * math.exp(-n * p**d), 0, 1, points=[n**(-1 / d)], epsabs=0, epsrel=1e-12, limit=200)[0]
            ref = gamma((j + 1) / d) / (d * n**((j + 1) / d))
            if abs(num / ref - 1) > 1e-7:
                bad += 1
            print(f'  d={d} j={j}: quad={num:.6e} formula={ref:.6e}')
        # (b) main-term pieces, k = 2
        k = 2
        i2 = quad(lambda p: k * p**(d - 1) * 2 * d * n * p**(2 * d - 2) * math.exp(-n * p**d), 0, 1,
                  points=[n**(-1 / d)], epsrel=1e-12, limit=200)[0]
        print(f'  d={d}: int k p^(d-1) 2dn p^(2d-2) e^(-np^d) = {i2:.6e}; claimed 2k Gamma(3-2/d) n^(-2+2/d) = '
              f'{2*k*gamma(3-2/d)*n**(-2+2/d):.6e}')
        # (b) Case 1 main term constant
        ps = n**(-1 / d)
        c1 = quad(lambda p: p**(d - 2), 0, ps)[0]
        print(f'  d={d}: int_0^p* p^(d-2) = {c1:.6e} = n^(-(d-1)/d)/(d-1) = {n**(-(d-1)/d)/(d-1):.6e}')
    print(f'analytic: total failures={bad}')


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'exact':
        exact(int(sys.argv[2]))
    elif mode == 'random':
        random_mode()
    else:
        analytic()
