"""Reproduce the edge-deletion experiment of Kolokolnikov, Entropy 26 (2024) 1014 (Conjecture 1 discussion).

Random 6-regular graph on 500 vertices (1500 edges) vs a random (4,12)-semiregular bipartite graph on 375 + 125 vertices
(1500 edges). Delete edges in uniformly random order and record N, the index of the deletion that first disconnects the graph,
and whether that first disconnection isolates a single vertex. Note A(G) = E[N]/(m+1) (trees: N = 1, A = 1/n; cycles: N = 2).
Paper: about 460 for 6-regular vs about 325 for (4,12), 100 runs each.

usage: python experiments/entropy_experiment.py [runs] [seed]
"""
import sys, random
import networkx as nx
from networkx.algorithms import bipartite


def first_disconnect(n, edges, rng):
    """Return (N, isolated) for a uniformly random deletion order."""
    order = edges[:]
    rng.shuffle(order)
    # add edges in reverse deletion order until connected; the last edge added is the disconnecting deletion
    parent = list(range(n)); comps = n
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for j in range(len(order) - 1, -1, -1):
        a, b = order[j]
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb; comps -= 1
            if comps == 1:
                # graph with edges order[j:] is connected, order[j+1:] is not: deleting order[j] disconnects
                rest = order[j + 1:]
                deg = [0] * n
                for x, y in rest: deg[x] += 1; deg[y] += 1
                return j + 1, (min(deg) == 0)
    raise RuntimeError('graph not connected')


def random_biregular(a, da, b, db, rng):
    G = bipartite.havel_hakimi_graph([da] * a, [db] * b)
    E = [tuple(e) for e in G.edges()]
    E = [(x, y) if x < a else (y, x) for x, y in E]
    S = set(E)
    for _ in range(20 * len(E)):
        i, j = rng.randrange(len(E)), rng.randrange(len(E))
        (x1, y1), (x2, y2) = E[i], E[j]
        if x1 == x2 or y1 == y2 or (x1, y2) in S or (x2, y1) in S: continue
        S -= {E[i], E[j]}; E[i], E[j] = (x1, y2), (x2, y1); S |= {E[i], E[j]}
    return a + b, E


def main():
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 2024
    rng = random.Random(seed)
    res = {}
    for name in ['6-regular', '(4,12)-semiregular']:
        Ns, iso = [], 0
        for r in range(runs):
            if name == '6-regular':
                G = nx.random_regular_graph(6, 500, seed=rng.randrange(1 << 30))
                n, E = 500, list(G.edges())
            else:
                n, E = random_biregular(375, 4, 125, 12, rng)
            if not nx.is_connected(nx.Graph(E)):
                continue
            N, isolated = first_disconnect(n, E, rng)
            Ns.append(N); iso += isolated
        mean = sum(Ns) / len(Ns)
        sd = (sum((x - mean) ** 2 for x in Ns) / (len(Ns) - 1)) ** 0.5
        res[name] = (mean, sd, len(Ns), iso)
        print(f'{name:20s} runs={len(Ns)}  mean N={mean:.1f}  sd={sd:.1f}  se={sd/len(Ns)**0.5:.1f}  '
              f'A≈E[N]/(m+1)={mean/1501:.4f}  first disconnection isolates a vertex: {iso}/{len(Ns)}')


if __name__ == '__main__':
    main()
