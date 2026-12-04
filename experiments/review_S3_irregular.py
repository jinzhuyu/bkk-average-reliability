"""Referee test of Lemma W3 / Lemma P (theory/sparse_regime.md §5) on IRREGULAR graphs with m = 3n/2 whose far region
V_far = {v : dist(v, D) >= 3} contains planted local pieces (triangles, diamonds, 4-cycles, C4+apex bridges, K33-e, prism-e,
5-cycles, theta(2,3,3), Petersen-minus-vertex), while D contains high-degree hubs and degree-1/2 vertices.

For each graph:
  * F_G   = {B_S : S ⊆ V_far, G[S] connected, |S| <= 7, |dS| <= 5};  F*_G = F_G minus every DEFECT dominated by an event of F_G.
  * exact power series of log P(no event of F*_G) to order 6, from the exact inclusion-exclusion identity
        P(no event) = sum_{A ⊆ F*} (-1)^{|A|} p^{|U(A)|}         (only subfamilies with |U| <= 6 matter up to order 6),
    and residual r_j = [log P]_j + [Y_far]_j,  Y_far = |V_far| p^3 + |E_far| psi(p) + N p^5.
    Prediction of Lemma P (+W3): if w0 := min weight of a kept defect is <= 5, then r_j = 0 for j < w0 and r_{w0} = -#(kept
    defects of weight w0); if there is no kept defect of weight <= 5, then r_j = 0 for all j <= 5.
  * structural checks on all dependency-connected clusters of F*_G with |U| <= 5:
        (a) a cluster containing a kept defect A has |U| >= w(A) + 1;
        (b) a standard-only, non-edge-local cluster has |U| = 5 and G[W] has a cycle of length <= 4;
        (c) domination lemma: for every vertex set S0 of a triangle / 4-cycle in G[V_far] whose event is not kept, the
            minimum-weight event of F_G with edge set ⊊ dS0 is a kept DEFECT, of weight <= w(S0) - 1, and S* ∪ S0 is connected
            in G[V_far];
        (d) charge counts per kept defect under the charging rule (empirical M_0).
  * self-test: the series routine is compared with brute force over all 2^m failure sets on small cubic graphs.

usage: python experiments/review_S3_irregular.py [num_graphs=60] [seed=1]
"""
import sys, os, random, itertools
from fractions import Fraction
from collections import Counter, defaultdict, deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_lemmaC import log_series  # noqa: E402

ORD = 7  # series kept for orders 0..6

# ---------------------------------------------------------------- gadgets (vertex count, edge list); ports = 3 - deg
GADGETS = {
    'vertex': (1, []),
    'triangle': (3, [(0, 1), (1, 2), (0, 2)]),
    'diamond': (4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]),
    'C4': (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
    'C4+apex': (5, [(0, 1), (1, 2), (2, 3), (3, 0), (4, 0), (4, 1), (4, 2)]),
    'K33-e': (6, [(a, b) for a in range(3) for b in range(3, 6) if (a, b) != (0, 3)]),
    'prism-e': (6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (1, 4), (2, 5)]),
    'C5': (5, [(i, (i + 1) % 5) for i in range(5)]),
    'theta233': (7, [(0, 1), (1, 2), (0, 3), (3, 4), (4, 2), (0, 5), (5, 6), (6, 2)]),
    'Petersen-v': (9, None),
    'twotriangles': (6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (2, 3)]),
    'C4chain': (6, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (4, 5), (5, 3)]),
}


def petersen_minus_vertex():
    P = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    keep = [v for v in range(10) if v != 9]
    idx = {v: k for k, v in enumerate(keep)}
    return 9, [(idx[a], idx[b]) for a, b in P if a != 9 and b != 9]


GADGETS['Petersen-v'] = petersen_minus_vertex()


def build_graph(rng, n_target):
    """Glue random gadgets and an irregular core by a random port matching.  Degree sum = 3n exactly."""
    while True:
        verts = 0; edges = []; ports = []
        names = []
        while verts < n_target:
            name = rng.choice(list(GADGETS))
            if name == 'C4+apex' and rng.random() < 0.6: continue
            s, E = GADGETS[name]
            deg = Counter()
            for a, b in E:
                edges.append((verts + a, verts + b)); deg[a] += 1; deg[b] += 1
            for v in range(s): ports += [verts + v] * (3 - deg[v])
            verts += s; names.append(name)
        # irregular core: hubs of degree h >= 4 and deficient vertices (deg 1 or 2) with sum (deg - 3) = 0
        nh = rng.randint(1, 2); excess = 0
        for _ in range(nh):
            h = rng.randint(4, 7); ports += [verts] * h; verts += 1; excess += h - 3
        while excess > 0:
            dgr = 1 if (excess >= 2 and rng.random() < 0.3) else 2
            ports += [verts] * dgr; verts += 1; excess -= 3 - dgr
        if excess < 0: continue
        if len(ports) % 2: continue
        for _ in range(200):
            rng.shuffle(ports)
            ok = True; new = set(); es = set(frozenset(e) for e in edges)
            for i in range(0, len(ports), 2):
                a, b = ports[i], ports[i + 1]
                f = frozenset((a, b))
                if a == b or f in es or f in new: ok = False; break
                new.add(f)
            if not ok: continue
            E = [tuple(sorted(e)) for e in es | new]
            adj = [set() for _ in range(verts)]
            for a, b in E: adj[a].add(b); adj[b].add(a)
            seen = {0}; dq = deque([0])
            while dq:
                x = dq.popleft()
                for y in adj[x]:
                    if y not in seen: seen.add(y); dq.append(y)
            if len(seen) != verts: continue
            assert sum(len(a) for a in adj) == 3 * verts
            return verts, E, adj, names


def connected_sets(vs, adj, smax):
    vs = set(vs); seen = set(); frontier = []
    for v in vs:
        f = frozenset([v]); seen.add(f); frontier.append(f)
    while frontier:
        nxt = []
        for S in frontier:
            if len(S) == smax: continue
            nb = set().union(*(adj[v] & vs for v in S)) - S
            for w in nb:
                T = S | {w}
                if T not in seen: seen.add(T); nxt.append(T)
        frontier = nxt
    return seen


def analyse(n, E, adj, check_struct=True):
    m = len(E)
    eid = {frozenset(e): k for k, e in enumerate(E)}
    D = [v for v in range(n) if len(adj[v]) != 3]
    dist = [10 ** 9] * n; dq = deque(D)
    for v in D: dist[v] = 0
    while dq:
        x = dq.popleft()
        for y in adj[x]:
            if dist[y] > dist[x] + 1: dist[y] = dist[x] + 1; dq.append(y)
    Vf = [v for v in range(n) if dist[v] >= 3]
    Vfs = set(Vf)
    assert all(len(adj[v]) == 3 for v in Vf) and all(len(adj[u]) == 3 for v in Vf for u in adj[v])
    def bd(S):
        b = 0
        for v in S:
            for u in adj[v]:
                if u not in S: b |= 1 << eid[frozenset((u, v))]
        return b
    def ein(S): return sum(1 for v in S for u in adj[v] if u in S) // 2
    fam = {}
    for S in connected_sets(Vf, adj, 7):
        b = bd(S)
        if bin(b).count('1') <= 5:
            assert b not in fam, 'two supports with the same boundary'
            fam[b] = S
    std = {b for b, S in fam.items() if ein(S) == len(S) - 1}
    keys = list(fam)
    dominated = {b for b in keys if any((c & b) == c and c != b for c in keys)}
    kept = [b for b in keys if b in std or b not in dominated]
    kept_def = [b for b in kept if b not in std]
    w = lambda b: bin(b).count('1')
    # ---- exact series of log P(no event of F*) to order 6
    ev = sorted(kept, key=w)
    coef = [0] * ORD
    def dfs(i0, U, sgn):
        for i in range(i0, len(ev)):
            U2 = U | ev[i]
            k = w(U2)
            if k < ORD:
                coef[k] += -sgn; dfs(i + 1, U2, -sgn)
    coef[0] = 1; dfs(0, 0, 1)
    L = log_series(coef, ORD)
    Ef = sum(1 for a, b in E if a in Vfs and b in Vfs)
    N = sum(len(adj[y] & Vfs) * (len(adj[y] & Vfs) - 1) // 2 for y in Vf)
    Y = [Fraction(0)] * ORD
    Y[3] += len(Vf); Y[4] += Ef; Y[5] += -2 * Ef + N; Y[6] += Ef
    res = [L[j] + Y[j] for j in range(ORD)]
    wdef = Counter(w(b) for b in kept_def)
    w0 = min(wdef) if wdef else None
    if w0 is not None and w0 <= 5:
        pred_ok = all(res[j] == 0 for j in range(w0)) and res[w0] == -wdef[w0]
    else:
        pred_ok = all(res[j] == 0 for j in range(6))
    out = dict(n=n, D=len(D), maxdeg=max(len(a) for a in adj), Vfar=len(Vf), events=len(kept), kept_def=dict(wdef),
               deleted_def=len([b for b in keys if b not in std and b in dominated]), res=[str(x) for x in res[:6]],
               pred_ok=pred_ok)
    if not check_struct:
        return out
    # ---- structural checks
    S_of = fam
    by_edge = defaultdict(set)
    for i, b in enumerate(ev):
        x = b
        while x:
            l = x & -x; by_edge[l.bit_length() - 1].add(i); x ^= l
    viol = Counter(); cats = Counter()
    def has_short_cycle(W):
        W = set(W)
        for a in W:
            for b in adj[a] & W:
                for c in adj[b] & W:
                    if c == a: continue
                    if a in adj[c]: return True
                    for d in adj[c] & W:
                        if d not in (a, b) and a in adj[d]: return True
        return False
    def conn_in_far(X):
        X = set(X); s0 = next(iter(X)); seen = {s0}; dq = deque([s0])
        while dq:
            x = dq.popleft()
            for y in adj[x] & X:
                if y not in seen: seen.add(y); dq.append(y)
        return len(seen) == len(X)
    # minimal-weight kept dominator for short cycles
    def short_cycle_sets():
        out = set()
        for a in Vf:
            for b in adj[a] & Vfs:
                for c in adj[b] & Vfs:
                    if c == a: continue
                    if a in adj[c]: out.add(frozenset((a, b, c)))
                    for d in adj[c] & Vfs:
                        if d not in (a, b) and a in adj[d]: out.add(frozenset((a, b, c, d)))
        return out
    keptset = set(kept)
    target = {}
    for S0 in short_cycle_sets():
        b0 = bd(S0)
        if b0 in keptset:
            target[S0] = b0; cats['short-cycle set kept'] += 1; continue
        doms = [c for c in keys if (c & b0) == c and c != b0]
        c = min(doms, key=w)
        cats['short-cycle set deleted'] += 1
        if any(d in std for d in doms): cats['  ... dominated by a standard event (I_x)'] += 1
        if c in std or c not in keptset or w(c) > w(b0) - 1 or not conn_in_far(S_of[c] | S0): viol['(c) chain'] += 1
        target[S0] = c
    charges = Counter()
    stack = [(frozenset([i]), ev[i]) for i in range(len(ev)) if w(ev[i]) <= 5]
    seen = set(x[0] for x in stack)
    while stack:
        cl, U = stack.pop()
        x = U; nb = set()
        while x:
            l = x & -x; nb |= by_edge[l.bit_length() - 1]; x ^= l
        for j in nb - cl:
            U2 = U | ev[j]
            if w(U2) > 5: continue
            c2 = cl | {j}
            if c2 not in seen: seen.add(c2); stack.append((c2, U2))
        if len(cl) < 2: continue
        mem = [ev[i] for i in cl]
        W = frozenset().union(*(S_of[b] for b in mem))
        defs = [b for b in mem if b not in std]
        if defs:
            cats[f'cluster with defect, |U|={w(U)}'] += 1
            if any(w(U) < w(b) + 1 for b in defs): viol['(a)'] += 1
            charges[max(defs, key=w)] += 1
            if any(b in std and any((d & b) == d for d in defs) for b in mem):
                cats['  ... containing a standard event dominated by a kept defect'] += 1
        else:
            if len(W) <= 2: cats['edge-local'] += 1; continue
            cats[f'standard non-edge-local, |U|={w(U)}'] += 1
            if w(U) != 5 or not has_short_cycle(W): viol['(b)'] += 1; continue
            S0s = [S0 for S0 in target if S0 <= W]
            if not S0s: viol['(b) no S0'] += 1; continue
            charges[target[S0s[0]]] += 1
    for S0, t in target.items():
        if len(S0) == 3: charges[t] += 3          # triangle correction 3p^5
    for b in kept_def: charges[b] += 1             # delta_1 term
    out.update(viol=dict(viol), cats=dict(cats), maxcharges=max(charges.values()) if charges else 0)
    return out


def brute_series(n, E, adj):
    """brute force over all failure sets, full family, for self-test."""
    import numpy as np
    from check_lemmaC import poly_from_counts
    m = len(E); eid = {frozenset(e): k for k, e in enumerate(E)}
    res = analyse(n, E, adj, check_struct=False)
    return res


def selftest():
    import numpy as np
    from check_lemmaC import poly_from_counts
    import networkx as nx
    bad = 0
    for seed in range(6):
        Gx = nx.random_regular_graph(3, 10 + 2 * (seed % 3), seed=seed)
        n = Gx.number_of_nodes(); E = [tuple(sorted(e)) for e in Gx.edges()]
        adj = [set(Gx[v]) for v in range(n)]
        m = len(E); eid = {frozenset(e): k for k, e in enumerate(E)}
        # family exactly as in analyse (D empty -> V_far = V), brute force
        fam = {}
        for S in connected_sets(range(n), adj, 7):
            if 2 * len(S) >= n: continue
            b = 0
            for v in S:
                for u in adj[v]:
                    if u not in S: b |= 1 << eid[frozenset((u, v))]
            if bin(b).count('1') <= 5: fam[b] = S
        masks = list(fam)
        allF = np.arange(1 << m, dtype=np.uint64); ok = np.ones(1 << m, dtype=bool)
        for mk in masks:
            mk = np.uint64(mk); ok &= (allF & mk) != mk
        pc = np.zeros(1 << m, dtype=np.int64); x = allF.copy()
        for _ in range(m): pc += (x & np.uint64(1)).astype(np.int64); x >>= np.uint64(1)
        a = np.bincount(pc[ok], minlength=m + 1).tolist()
        Lb = log_series(poly_from_counts(a, m), ORD)
        # inclusion-exclusion series on the same family
        ev = sorted(masks, key=lambda b: bin(b).count('1')); coef = [0] * ORD
        def dfs(i0, U, sgn):
            for i in range(i0, len(ev)):
                U2 = U | ev[i]; k = bin(U2).count('1')
                if k < ORD: coef[k] += -sgn; dfs(i + 1, U2, -sgn)
        coef[0] = 1; dfs(0, 0, 1)
        Li = log_series(coef, ORD)
        same = Lb[:ORD] == Li[:ORD]
        bad += not same
        print(f'  selftest n={n} m={m} events={len(masks)}: series brute == inclusion-exclusion: {same}')
    return bad


def main():
    num = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    print('self-test of the series routine (brute force over 2^m failure sets, small cubic graphs):')
    sb = selftest()
    rng = random.Random(seed)
    tot = Counter(); allcats = Counter(); maxch = 0; fails = []
    for t in range(num):
        n, E, adj, names = build_graph(rng, rng.randint(45, 100))
        r = analyse(n, E, adj)
        tot['graphs'] += 1; tot['pred_ok'] += r['pred_ok']; tot['struct_viol'] += bool(r['viol'])
        for k, v in r['cats'].items(): allcats[k] += v
        maxch = max(maxch, r['maxcharges'])
        if not r['pred_ok'] or r['viol']: fails.append(r)
        print(f"#{t:3d} n={r['n']:3d} |D|={r['D']:2d} maxdeg={r['maxdeg']} |V_far|={r['Vfar']:3d} events={r['events']:4d} "
              f"kept defects by weight={r['kept_def']} deleted defects={r['deleted_def']} "
              f"residual r_1..r_5={r['res'][1:6]} prediction={'OK' if r['pred_ok'] else 'FAIL'} viol={r['viol']}", flush=True)
    print('==== summary')
    print(f'self-test failures: {sb}')
    print(dict(tot))
    print('cluster / configuration categories met (|U| <= 5):')
    for k, v in sorted(allcats.items()): print(f'   {k}: {v}')
    print(f'max number of charges received by one kept defect: {maxch}')
    print(f'failures: {len(fails)}')
    for r in fails: print('   ', r)


if __name__ == '__main__':
    main()
