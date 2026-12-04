"""Completeness of graph generation: sum over m of geng's connected-graph counts must equal OEIS A001349(n)
(number of connected graphs on n unlabeled vertices), and for n <= 7 the networkx graph atlas gives an independent count per m."""
import os, subprocess, sys
from collections import Counter
import networkx as nx
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENG = os.path.join(ROOT, 'third_party', 'bin', 'geng.exe')
A001349 = {1: 1, 2: 1, 3: 2, 4: 6, 5: 21, 6: 112, 7: 853, 8: 11117, 9: 261080, 10: 11716571}
def cnt(n, m):
    r = subprocess.run([GENG, '-c', '-u', str(n), f'{m}:{m}'], capture_output=True, text=True)
    return int([l for l in r.stderr.splitlines() if '>Z' in l][0].split()[1])
atlas = Counter((G.number_of_nodes(), G.number_of_edges()) for G in nx.graph_atlas_g() if G.number_of_nodes() > 0 and nx.is_connected(G))
for n in range(2, 11):
    per = {m: cnt(n, m) for m in range(n - 1, n * (n - 1) // 2 + 1)}
    tot = sum(per.values())
    ok_atlas = all(per[m] == atlas[(n, m)] for m in per) if n <= 7 else None
    print(f'n={n}: sum_m geng = {tot}, OEIS A001349 = {A001349[n]}, match = {tot == A001349[n]}, per-m atlas match (n<=7) = {ok_atlas}')
