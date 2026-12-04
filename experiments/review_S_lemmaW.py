"""Referee check of Lemma W (theory/sparse_regime.md, section 2).

Family: Q = set of vertices of degree exactly d (d >= 4) in a graph F; events
  I_v  (v in Q),          edge set delta(v)
  J_uv (u, v in Q, uv in E), edge set boundary({u,v})
Dependency: edge sets intersect. A connected set of events is edge-local if it is contained in
{I_u, I_v, J_uv} for a single edge uv. Lemma W: every connected, non-edge-local set has |union| >= 3d - 4.

We enumerate all connected sets of size <= KMAX (default 4) and report the minimum union over non-edge-local
sets, per graph. (By monotonicity sizes <= 3 already suffice, see the report.)

Usage: python review_S_lemmaW.py d KMAX < graph6 lines     (or with --random)
"""
import sys, random
import networkx as nx


def events(F, d):
    Q = {v for v in F if F.degree(v) == d}
    eid = {}
    for k, (a, b) in enumerate(F.edges()):
        eid[frozenset((a, b))] = k
    ev = []  # (kind, support, edgeset)
    for v in sorted(Q):
        ev.append(('I', frozenset([v]), frozenset(eid[frozenset((v, w))] for w in F[v])))
    for a, b in F.edges():
        if a in Q and b in Q:
            S = {a, b}
            es = frozenset(eid[frozenset((x, y))] for x in S for y in F[x] if y not in S)
            ev.append(('J', frozenset(S), es))
    return ev


def edge_local(F, cl, ev):
    sup = frozenset().union(*[ev[i][1] for i in cl])
    if len(sup) == 1:
        return True
    if len(sup) == 2:
        a, b = tuple(sup)
        return F.has_edge(a, b)
    return False


def connected_sets(adj, kmax):
    """ESU enumeration of all connected vertex sets of size <= kmax in graph adj (list of sets)."""
    N = len(adj)
    for v in range(N):
        yield (v,)
        stack = [((v,), {w for w in adj[v] if w > v}, set(adj[v]) | {v})]
        while stack:
            sub, ext, nbh = stack.pop()
            if len(sub) == kmax:
                continue
            ext = set(ext)
            while ext:
                w = ext.pop()
                nsub = sub + (w,)
                yield nsub
                new = {u for u in adj[w] if u > v and u not in nbh}
                stack.append((nsub, ext | new, nbh | adj[w]))


def check(F, d, kmax):
    ev = events(F, d)
    N = len(ev)
    adj = [set() for _ in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            if ev[i][2] & ev[j][2]:
                adj[i].add(j); adj[j].add(i)
    best = None; arg = None; count = 0
    for cl in connected_sets(adj, kmax):
        if len(cl) == 1 or edge_local(F, cl, ev):
            continue
        count += 1
        U = len(frozenset().union(*[ev[i][2] for i in cl]))
        if best is None or U < best:
            best = U; arg = [(ev[i][0], tuple(sorted(ev[i][1]))) for i in cl]
    return best, arg, count, N


def main():
    d = int(sys.argv[1]); kmax = int(sys.argv[2])
    target = 3 * d - 4
    graphs = []
    if len(sys.argv) > 3 and sys.argv[3] == '--random':
        rng = random.Random(12345)
        reps = int(sys.argv[4])
        for n in range(d + 1, d + 14):
            if n * d % 2:
                continue
            for r in range(reps):
                graphs.append(('rr', nx.random_regular_graph(d, n, seed=rng.randrange(10**9))))
            # irregular graphs with planted degree-d vertices: random graph with n*d/2 edges, connected
            for r in range(reps):
                m = n * d // 2
                if m > n * (n - 1) // 2:
                    continue
                for _ in range(100):
                    Gr = nx.gnm_random_graph(n, m, seed=rng.randrange(10**9))
                    if nx.is_connected(Gr):
                        graphs.append(('gnm', Gr)); break
        graphs.append(('K', nx.complete_graph(d + 1)))
    else:
        for line in sys.stdin:
            line = line.strip()
            if line and not line.startswith('>'):
                graphs.append(('g6', nx.from_graph6_bytes(line.encode())))
    worst = None; viol = 0; tot = 0; withQ = 0
    for tag, F in graphs:
        if not any(F.degree(v) == d for v in F):
            continue
        withQ += 1
        best, arg, cnt, N = check(F, d, kmax)
        tot += cnt
        if best is not None:
            if best < target:
                viol += 1
                print('VIOLATION', tag, nx.to_graph6_bytes(F, header=False).decode().strip(), best, arg)
            if worst is None or best < worst[0]:
                worst = (best, tag, nx.to_graph6_bytes(F, header=False).decode().strip(), arg)
    print(f'd={d} kmax={kmax} graphs_with_Q={withQ} nonlocal_clusters={tot} violations={viol} '
          f'3d-4={target} min_union={worst[0] if worst else None}')
    if worst:
        print('  attained in', worst[1], worst[2], worst[3])


if __name__ == '__main__':
    main()
