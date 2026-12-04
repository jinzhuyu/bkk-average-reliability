"""Referee certificate for Lemma W3(b) (theory/sparse_regime.md §5), by exhaustive LOCAL enumeration.

Reduction (proved in reports/review_theorem_S3.md): for a cluster V of standard events of G with supports in V_far,
let W = union of supports.  Every vertex of W has degree 3 in G and W ⊆ V_far.  The edge sets of all standard events with
support ⊆ W, and the dependency relation among them, are determined by F := G[W] together with 3 - deg_F(v) distinct
"stub" edges at each v ∈ W (an edge leaving W is identified by its inner end and its own identity; two edges leaving W are
always distinct edges of G).  Standard events with support ⊆ W are exactly: I_v (v ∈ W), J_uv (uv ∈ E(F)), and B_P for
induced 3-vertex paths P of F (induced in G iff induced in F, since F is induced).  F ranges over all connected graphs
with max degree <= 3 that are not 3-regular (a 3-regular F = G[W] would be a whole component of the connected graph G).  So enumerating every connected F with s <= SMAX vertices (nauty geng -c -D3) and every
dependency-connected cluster of standard events with edge-union <= UMAX is a complete check for |W| <= SMAX.

Checks (for clusters with |V| >= 2 whose span W is all of V(F)):
 (L1) every dependent pair of distinct standard events has |U| >= 5;
 (L2) non-edge-local (|W| >= 3) clusters have |U| >= 5;
 (L3) |U| = 5 and non-edge-local  =>  F contains a cycle of length <= 4;
 (L4) no cluster with |U| <= 5 spans s >= 7 vertices.  Since a dependency-connected cluster can be built one event at a time
      through dependency-connected sub-clusters, and one step adds at most 3 vertices to the span, (L4) for s = 7, 8, 9
      implies that EVERY standard cluster with |U| <= 5 spans <= 6 vertices (any larger span would pass through 7..9);
 (L5) |U| >= 7s/3 - e(F) for every cluster with |U| <= UMAX_INEQ (the counting inequality in the proof of W3(b)).
Also tabulates the isomorphism classes of F (graph6) carrying standard non-edge-local clusters with |U| = 5.

usage: python experiments/review_S3_W3b_local.py GENG_PATH [SMAX=9]
"""
import sys, subprocess, os
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_lemmaC import g6_decode  # noqa: E402

GENG = sys.argv[1]
SMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 9
UMAX = 5
UMAX_INEQ = 7
SMAX_INEQ = 7


def short_cycle(s, adj):
    for a in range(s):
        for b in adj[a]:
            for c in adj[b]:
                if c == a: continue
                if a in adj[c]: return True
                for d in adj[c]:
                    if d in (a, b): continue
                    if a in adj[d]: return True
    return False


def events_of(s, E):
    adj = [set() for _ in range(s)]
    for a, b in E: adj[a].add(b); adj[b].add(a)
    # edge labels: internal edges ('e', a, b), stubs ('s', v, k)
    inc = [set() for _ in range(s)]
    for a, b in E:
        lab = ('e', min(a, b), max(a, b)); inc[a].add(lab); inc[b].add(lab)
    for v in range(s):
        for k in range(3 - len(adj[v])): inc[v].add(('s', v, k))
    def bd(S):
        out = set()
        for v in S:
            for lab in inc[v]:
                if lab[0] == 's' or not (lab[1] in S and lab[2] in S): out.add(lab)
        return frozenset(out)
    ev = []
    for v in range(s): ev.append((frozenset([v]), bd({v})))
    for a, b in E: ev.append((frozenset([a, b]), bd({a, b})))
    for y in range(s):
        nb = sorted(adj[y])
        for i in range(len(nb)):
            for j in range(i + 1, len(nb)):
                a, b = nb[i], nb[j]
                if b not in adj[a]: ev.append((frozenset([a, y, b]), bd({a, y, b})))
    return adj, ev


def clusters(ev, umax):
    """all dependency-connected clusters (frozensets of indices) with |union| <= umax, |cluster| >= 1"""
    by_edge = defaultdict(set)
    for i, (_, es) in enumerate(ev):
        for e in es: by_edge[e].add(i)
    seen = set(); stack = []
    for i in range(len(ev)):
        if len(ev[i][1]) <= umax:
            c = frozenset([i]); seen.add(c); stack.append((c, ev[i][1]))
    while stack:
        cl, U = stack.pop()
        yield cl, U
        nb = set()
        for e in U: nb |= by_edge[e]
        for j in nb - cl:
            U2 = U | ev[j][1]
            if len(U2) > umax: continue
            c2 = cl | {j}
            if c2 not in seen:
                seen.add(c2); stack.append((c2, U2))


def main():
    tot = Counter(); viol = Counter(); u5_classes = Counter(); maxspan_u5 = 0; u5_list = defaultdict(list)
    for s in range(1, SMAX + 1):
        out = subprocess.run([GENG, '-c', '-q', '-D3', str(s)], capture_output=True, text=True).stdout.split()
        for g6 in out:
            _, E = g6_decode(g6)
            e = len(E)
            if 2 * e == 3 * s:
                # F is 3-regular, so W would be a whole component of G; impossible for W ⊆ V_far in a connected G with
                # n > |W| (|W| <= 9 here).  Reported, not checked (e.g. in K4 the events J_ab and J_cd coincide).
                tot['excluded cubic F'] += 1
                continue
            adj, ev = events_of(s, E)
            sc = short_cycle(s, adj)
            # (L1) pairs
            for i in range(len(ev)):
                for j in range(i + 1, len(ev)):
                    if ev[i][1] & ev[j][1]:
                        tot['pairs'] += 1
                        if len(ev[i][1] | ev[j][1]) < 5: viol['L1'] += 1
            um = UMAX_INEQ if s <= SMAX_INEQ else UMAX
            for cl, U in clusters(ev, um):
                if len(cl) < 2: continue
                W = frozenset().union(*(ev[i][0] for i in cl))
                if len(W) != s: continue          # counted in the sub-configuration F' = G[W]
                tot[f'clusters s={s}'] += 1
                if s <= SMAX_INEQ and len(U) < 7 * s / 3 - e: viol['L5'] += 1
                if len(U) > UMAX: continue
                tot['clusters |U|<=5'] += 1
                if s >= 3 and len(U) < 5: viol['L2'] += 1
                if s >= 3 and len(U) == 5:
                    tot['non-edge-local |U|=5'] += 1
                    maxspan_u5 = max(maxspan_u5, s)
                    u5_classes[(s, g6)] += 1
                    u5_list[(s, g6)].append(sorted(tuple(sorted(ev[i][0])) for i in cl))
                    if not sc: viol['L3'] += 1
                if s >= 7: viol['L4'] += 1
        print(f's={s}: {len(out)} configurations F; cumulative {dict(tot)}', flush=True)
    print('violations:', dict(viol) if viol else 'none (L1-L5 all hold)')
    print(f'max span of a non-edge-local standard cluster with |U|=5: {maxspan_u5}')
    print('configurations F = G[W] carrying non-edge-local standard clusters with |U| = 5 (s, graph6, #clusters):')
    for (s, g6), c in sorted(u5_classes.items()):
        _, E = g6_decode(g6)
        print(f'   s={s} {g6:10s} e={len(E)} edges={E} clusters={c}')
        for cl in u5_list[(s, g6)]:
            print('        cluster (supports):', cl)


if __name__ == '__main__':
    main()
