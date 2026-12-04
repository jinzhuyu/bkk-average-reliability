"""List all degree-balancing single-edge relocations of a graph with exact AR changes.

    python experiments/inspect_reloc.py G6 [G6 ...]

For G (integer average degree d) and every H = G - e + f (e in E, f a non-edge, H connected,
D(H) < D(G), D = sum (deg-d)^2) prints the exact A(H) - A(G) (Fractions, N-vectors from the
independent python deletion-contraction code) and structural data.
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction

import networkx as nx

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
import arpy  # noqa: E402


def D(G, d):
    return sum((deg - d) ** 2 for _, deg in G.degree())


def relocations(G):
    n, m = G.number_of_nodes(), G.number_of_edges()
    d = Fraction(2 * m, n)
    assert d.denominator == 1
    d = int(d)
    D0 = D(G, d)
    nonedges = [(x, y) for x in range(n) for y in range(x + 1, n) if not G.has_edge(x, y)]
    for e in list(G.edges()):
        for f in nonedges:
            H = G.copy()
            H.remove_edge(*e)
            H.add_edge(*f)
            if D(H, d) >= D0 or not nx.is_connected(H):
                continue
            yield e, f, H


def describe(g6):
    G = arpy.from_g6(g6)
    n, m = G.number_of_nodes(), G.number_of_edges()
    NG = arpy.N_vector(G)
    AG = arpy.AR_exact(NG)
    print(f"G = {g6}: n={n} m={m} degrees={dict(G.degree())}")
    print(f"  edges={sorted(G.edges())}")
    print(f"  A(G) = {AG} = {float(AG):.12f}   N = {NG}")
    rows = []
    for e, f, H in relocations(G):
        NH = arpy.N_vector(H)
        AH = arpy.AR_exact(NH)
        rows.append((AH - AG, e, f, arpy.to_g6(H), NH))
    rows.sort(key=lambda r: -r[0])
    for diff, e, f, h6, NH in rows:
        print(f"  remove {e} add {f}: A(H)-A(G) = {diff} ({float(diff):+.3e})  H={h6}  N_H={NH}")
    return rows


if __name__ == "__main__":
    for g in sys.argv[1:]:
        describe(g)
