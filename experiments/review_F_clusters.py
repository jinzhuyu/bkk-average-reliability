"""Referee sanity check for theory/fixed_degree_proof.md, Lemmas 3.1, 3.2 and Lemma 4.4 (C3).

Random graphs with MIXED degrees (vertices outside Q may have any degree, including large), Q = a random subset of the
degree-d vertices.  Standard events on Q (setting S(F,Q)):
  I_v (v in Q), J_e (e in E(F[Q])), and for d = 3 also B_P (P subset Q, F[P] an induced path).
All dependency-connected sets of distinct standard events with |U| <= UMAX are enumerated (U grows monotonically, so growing
one event at a time is complete).

d = 3 checks:  (a) |U| >= 5 for every set with >= 2 events;
               (b) non-edge-local with |U| <= 5  =>  |U| = 5, s = |W| <= 6, F[W] has a cycle of length 3 or 4;
               (C3) for such a set, the vertex set S0 of a shortest cycle of F[W] induces exactly a cycle in F and |dS0| = |S0|.
d >= 4 check:  Lemma 3.1: every non-edge-local set with >= 2 events has |U| >= 3d - 4 (enumerate up to UMAX = 3d - 5).
Also checks (0.2): distinct standard events have distinct edge sets.

usage: python experiments/review_F_clusters.py [TRIALS=400] [SEED=1]
"""
import sys, random, itertools
import networkx as nx

TRIALS = int(sys.argv[1]) if len(sys.argv) > 1 else 400
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1
rng = random.Random(SEED)


def random_graph(d, n):
    for _ in range(1000):
        degs = []
        for _ in range(n):
            r = rng.random()
            if r < 0.70:
                degs.append(d)
            else:
                degs.append(rng.choice([1, 2, d - 1, d + 1, d + 2, 2 * d]))
        degs = [min(x, n - 1) for x in degs]
        if sum(degs) % 2:
            degs[0] += 1 if degs[0] < n - 1 else -1
        try:
            G = nx.random_degree_sequence_graph(degs, seed=rng.randrange(10**9), tries=20)
        except Exception:
            continue
        if nx.is_connected(G):
            return G
    return None


def short_cycle_len(H):
    """girth of H (inf if forest)"""
    best = float('inf')
    for v in H.nodes:
        dist = {v: 0}; par = {v: None}; q = [v]
        for x in q:
            for y in H[x]:
                if y not in dist:
                    dist[y] = dist[x] + 1; par[y] = x; q.append(y)
                elif par[x] != y:
                    best = min(best, dist[x] + dist[y] + 1)
    return best


def shortest_cycle_vertices(H):
    best = None
    for v in H.nodes:
        dist = {v: 0}; par = {v: None}; q = [v]
        for x in q:
            for y in H[x]:
                if y not in dist:
                    dist[y] = dist[x] + 1; par[y] = x; q.append(y)
                elif par[x] != y:
                    L = dist[x] + dist[y] + 1
                    if best is None or L < best[0]:
                        # reconstruct
                        px, py = [], []
                        a = x
                        while a is not None: px.append(a); a = par[a]
                        a = y
                        while a is not None: py.append(a); a = par[a]
                        S = set(px) | set(py)
                        if len(S) == L:  # genuine simple cycle through v
                            best = (L, S)
    return best


def run(d, trials, UMAX):
    stats = dict(graphs=0, sets=0, nonlocal_small=0, viol=0)
    viol_examples = []
    for t in range(trials):
        n = rng.randint(10, 16)
        G = random_graph(d, n)
        if G is None:
            continue
        # occasionally plant short cycles near degree-d vertices: already frequent for small n
        degd = [v for v in G if G.degree(v) == d]
        Q = set(v for v in degd if rng.random() < 0.85)
        if not Q:
            continue
        stats['graphs'] += 1
        eid = {}
        for i, (a, b) in enumerate(G.edges()):
            eid[frozenset((a, b))] = i

        def bd(S):
            m = 0
            for a in S:
                for b in G[a]:
                    if b not in S:
                        m |= 1 << eid[frozenset((a, b))]
            return m
        events = []  # (kind, support frozenset, mask)
        for v in Q:
            events.append(('I', frozenset([v]), bd({v})))
        for a, b in G.edges():
            if a in Q and b in Q:
                events.append(('J', frozenset([a, b]), bd({a, b})))
        if d == 3:
            for P in itertools.combinations(sorted(Q), 3):
                H = G.subgraph(P)
                if H.number_of_edges() == 2 and nx.is_connected(H):
                    events.append(('B', frozenset(P), bd(set(P))))
        masks = [e[2] for e in events]
        if len(set(masks)) != len(masks):
            stats['viol'] += 1; viol_examples.append(('distinct-edge-sets', d, n))
        N = len(events)
        nbr = [[j for j in range(N) if j != i and masks[i] & masks[j]] for i in range(N)]
        seen = set()
        frontier = [frozenset([i]) for i in range(N)]
        while frontier:
            new = []
            for Sset in frontier:
                U = 0
                for i in Sset: U |= masks[i]
                cand = set()
                for i in Sset:
                    cand.update(nbr[i])
                cand -= Sset
                for j in cand:
                    T = Sset | {j}
                    if T in seen: continue
                    UT = U | masks[j]
                    if bin(UT).count('1') > UMAX: continue
                    seen.add(T); new.append(T)
            frontier = new
        for T in seen:
            stats['sets'] += 1
            U = 0; W = set()
            for i in T:
                U |= masks[i]; W |= events[i][1]
            u = bin(U).count('1')
            kinds = [events[i][0] for i in T]
            edge_local = len(W) <= 2 and all(k in 'IJ' for k in kinds)
            if d == 3:
                if u < 5:
                    stats['viol'] += 1; viol_examples.append(('a', sorted(W), u))
                if not edge_local and u <= 5:
                    stats['nonlocal_small'] += 1
                    FW = G.subgraph(W)
                    ok = (u == 5 and len(W) <= 6 and short_cycle_len(FW) <= 4)
                    sc = shortest_cycle_vertices(FW)
                    if sc is None:
                        ok = False
                    else:
                        L, S0 = sc
                        GS = G.subgraph(S0)
                        if not (GS.number_of_edges() == L and all(GS.degree(x) == 2 for x in S0)):
                            ok = False
                        if bin(bd(S0)).count('1') != len(S0) or L > 4:
                            ok = False
                    if not ok:
                        stats['viol'] += 1; viol_examples.append(('b/C3', sorted(W), u))
            else:
                if not edge_local:
                    # enumeration only reaches |U| <= 3d-5, so any non-edge-local set found is a violation
                    stats['viol'] += 1; viol_examples.append(('W', sorted(W), u))
    return stats, viol_examples[:5]


if __name__ == '__main__':
    print('review_F_clusters: TRIALS=%d SEED=%d' % (TRIALS, SEED))
    s, v = run(3, TRIALS, 5)
    print('d=3  graphs=%(graphs)d  connected sets (|U|<=5, size>=2)=%(sets)d  non-edge-local with |U|<=5=%(nonlocal_small)d  '
          'violations=%(viol)d' % s, v)
    for d in (4, 5):
        s, v = run(d, TRIALS // 2, 3 * d - 5)
        print('d=%d  graphs=%d  connected sets (|U|<=3d-5, size>=2)=%d  violations=%d' % (d, s['graphs'], s['sets'], s['viol']), v)
