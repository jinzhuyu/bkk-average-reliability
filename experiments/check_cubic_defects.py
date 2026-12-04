"""Brute-force checks of the d = 3 defect-charging argument (theory/sparse_regime.md §5).

For every connected cubic graph on n vertices:
 (C2) Standard events are I_v, J_uv and B_P for induced 3-vertex paths P. Every connected cluster of standard events that is not
      edge-local, has >= 2 events, and has edge-union <= 5 must have a cycle of length <= 4 inside the union W of its supports.
      Also, no non-edge-local standard-only cluster has union <= 4.
 (S)  Series check. The family F consists of all B_S with S connected, |S| <= smax, |dS| <= 5, reduced to an antichain (drop B_S if
      some other event's edge set is a proper subset of dS). Compute exact P(no event of F) and the power series of
          log P + Y,   Y = n p^3 + (3n/2) psi(p) + 3n p^5,   psi = p^4(1-p)^2 + 2p^7(1-p) - p^9(1-2p).
      The argument predicts: either every coefficient of order <= 5 vanishes, or the lowest nonzero one is negative.
      For girth >= 5 we also report the order-5 coefficient next to minus the number of weight-5 defect events.

usage: python experiments/check_cubic_defects.py n [max_graphs] [--noseries]
"""
import sys, os, subprocess, itertools
from fractions import Fraction
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'experiments'))
from check_lemmaC import g6_decode, poly_from_counts, log_series  # noqa: E402

GENG = os.path.join(ROOT, 'third_party', 'bin', 'geng.exe')


def connected_sets(n, adj, smax):
    """All connected vertex sets of size <= smax (as frozensets)."""
    seen = set()
    frontier = [frozenset([v]) for v in range(n)]
    seen.update(frontier)
    while frontier:
        nxt = []
        for S in frontier:
            if len(S) == smax: continue
            nb = set().union(*(adj[v] for v in S)) - S
            for w in nb:
                T = S | {w}
                if T not in seen:
                    seen.add(T); nxt.append(T)
        frontier = nxt
    return seen


def girth_le4_cycle_in(W, adj):
    """Does G[W] contain a cycle of length 3 or 4?"""
    W = set(W)
    for a in W:
        for b in adj[a] & W:
            for c in adj[b] & W:
                if c == a: continue
                if a in adj[c]: return True          # triangle
                for d in adj[c] & W:
                    if d in (a, b): continue
                    if a in adj[d]: return True      # 4-cycle
    return False


def main():
    n = int(sys.argv[1])
    maxg = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 10 ** 9
    do_series = '--noseries' not in sys.argv
    gs = subprocess.run([GENG, '-c', '-q', '-d3', '-D3', str(n)], capture_output=True, text=True).stdout.split()[:maxg]
    smax = min(7, (n - 1) // 2)
    N = 7
    psi = [0] * N
    for e, v in [(4, 1), (5, -2), (6, 1)]:
        psi[e] += v
    viol_C2 = 0; viol_w4 = 0; viol_S = 0; clusters_checked = 0
    stats = []
    for g6 in gs:
        _, E = g6_decode(g6); m = len(E)
        adj = [set() for _ in range(n)]
        for a, b in E: adj[a].add(b); adj[b].add(a)
        eid = {frozenset(e): k for k, e in enumerate(E)}
        def bd(S):
            return frozenset(k for k, (a, b) in enumerate(E) if (a in S) != (b in S))
        def ein(S):
            return sum(1 for a, b in E if a in S and b in S)
        # ---- (C2): standard events
        std = []
        for v in range(n): std.append((frozenset([v]), bd({v})))
        for a, b in E: std.append((frozenset([a, b]), bd({a, b})))
        for S in connected_sets(n, adj, 3):
            if len(S) == 3 and ein(S) == 2: std.append((S, bd(S)))
        def edge_local(cl):
            W = set().union(*(std[i][0] for i in cl))
            return len(W) <= 2
        # enumerate connected clusters with union <= 5 by growth (sets of indices)
        idx_by_edge = {}
        for i, (_, es) in enumerate(std):
            for e in es: idx_by_edge.setdefault(e, set()).add(i)
        seen = set()
        stack = [frozenset([i]) for i in range(len(std)) if len(std[i][1]) <= 5]
        seen.update(stack)
        while stack:
            cl = stack.pop()
            U = frozenset().union(*(std[i][1] for i in cl))
            if len(cl) >= 2:
                clusters_checked += 1
                if not edge_local(cl):
                    W = set().union(*(std[i][0] for i in cl))
                    if len(U) <= 4: viol_w4 += 1
                    if not girth_le4_cycle_in(W, adj): viol_C2 += 1
            nb = set().union(*(idx_by_edge[e] for e in U)) - cl
            for j in nb:
                U2 = U | std[j][1]
                if len(U2) > 5: continue
                c2 = cl | {j}
                if c2 not in seen:
                    seen.add(c2); stack.append(c2)
        if not do_series: continue
        # ---- (S): full reduced family and series
        fam = {}
        for S in connected_sets(n, adj, smax):
            b = bd(S)
            if len(b) <= 5 and b not in fam: fam[b] = S
        edgesets = list(fam)
        red = [b for b in edgesets if not any(c < b for c in edgesets)]
        masks = [sum(1 << k for k in b) for b in red]
        allF = np.arange(1 << m, dtype=np.uint64)
        ok = np.ones(1 << m, dtype=bool)
        for mk in masks:
            mk = np.uint64(mk); ok &= (allF & mk) != mk
        pc = np.zeros(1 << m, dtype=np.int64); x = allF.copy()
        for _ in range(m):
            pc += (x & np.uint64(1)).astype(np.int64); x >>= np.uint64(1)
        a = np.bincount(pc[ok], minlength=m + 1).tolist()
        L = log_series(poly_from_counts(a, m), N)
        Y = [0] * N; Y[3] += n; Y[5] += 3 * n
        res = [L[i] + Y[i] + Fraction(3 * n, 2) * psi[i] for i in range(N)]
        low = next((i for i in range(N) if res[i] != 0), None)
        tri = any(girth_le4_cycle_in(range(n), adj) for _ in [0])
        ndef5 = sum(1 for b in red if len(b) == 5 and ein(fam[b]) >= len(fam[b]))
        ndef = {w: sum(1 for b in red if len(b) == w and ein(fam[b]) >= len(fam[b])) for w in range(1, 6)}
        bad = low is not None and low <= 5 and res[low] > 0
        viol_S += bad
        stats.append((g6, low, res[low] if low is not None else 0, tri, ndef, res[5]))
    print(f'n={n}: {len(gs)} cubic graphs; standard clusters (>=2 events, union<=5) checked: {clusters_checked}')
    print(f'(C2) violations: {viol_C2};  non-edge-local standard clusters with union<=4: {viol_w4}')
    if do_series:
        print(f'(S) family |S|<={smax}: graphs whose lowest residual coefficient (order<=5) is positive: {viol_S}')
        from collections import Counter
        print('lowest-order distribution:', Counter((s[1], s[2] < 0) for s in stats))
        g5 = [s for s in stats if not s[3]]
        agree = sum(1 for s in g5 if (s[1] is None or s[1] >= 5) and s[5] == -s[4][5])
        print(f'girth>=5 graphs: {len(g5)}; order-5 coefficient == -(#weight-5 defects) and nothing below: {agree}')
        def minw(dd):
            ws = [w for w in range(1, 6) if dd[w] > 0]
            return ws[0] if ws else None
        lead = sum(1 for s in stats if s[1] is not None and s[1] <= 5 and minw(s[4]) == s[1] and s[2] == -s[4][s[1]])
        nolow = sum(1 for s in stats if (s[1] is None or s[1] > 5) and minw(s[4]) is None)
        print(f'lowest order == min defect weight and coefficient == -(#min-weight defects): {lead}; '
              f'no defect and nothing below order 6: {nolow}; total {len(stats)}')
        for s in stats[:6]:
            print('  ', s[0], 'lowest order', s[1], 'coef', s[2], 'short cycle' if s[3] else 'girth>=5', 'defects', s[4], 'c5', s[5])


if __name__ == '__main__':
    main()
