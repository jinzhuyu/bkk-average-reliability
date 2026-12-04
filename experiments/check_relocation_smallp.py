"""Verify the counterexample to the small-p consequence of Theorem 5 (review item 1).

G: n = 8, m = 12. h = 0, l = 1, x = 2. G' = G - {0,2} + {1,2}.
Computes R_G, R_G' exactly as polynomials in the failure probability p (brute force over all 2^12 failure sets, and
independently via arpy deletion-contraction), A(G), A(G'), bridges, and the expansion of R_G' - R_G at p = 0.
Also checks the corrected statement (Proposition 5a in theory/relocation_identity.md) on all connected graphs with n <= 7.
"""
import os, sys, itertools
from fractions import Fraction
import networkx as nx
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
import arpy
import sympy as sp

p = sp.symbols('p')

def R_bruteforce(n, E):
    m = len(E); poly = 0
    for mask in range(1 << m):
        surv = [E[k] for k in range(m) if not (mask >> k) & 1]
        H = nx.Graph(); H.add_nodes_from(range(n)); H.add_edges_from(surv)
        if nx.is_connected(H):
            f = bin(mask).count('1'); poly += p**f * (1 - p)**(m - f)
    return sp.expand(poly)

def R_arpy(n, E):
    G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(E)
    N = arpy.N_vector(G); m = len(E)
    return sp.expand(sum(N[k] * (1 - p)**k * p**(m - k) for k in range(m + 1))), arpy.AR_exact(N, m)

E = [(0,2),(0,5),(0,6),(0,7),(1,3),(1,4),(2,3),(3,4),(2,4),(4,5),(5,6),(6,7)]
E2 = [e for e in E if e != (0,2)] + [(1,2)]
for name, EE in [('G', E), ("G'", E2)]:
    G = nx.Graph(EE)
    print(name, 'degrees', sorted(d for _, d in G.degree()), 'bridges', sorted(nx.bridges(G)),
          'G-h-l connected', nx.is_connected(G.subgraph(set(G) - {0, 1})) if name == 'G' else '')
RG, RGp = R_bruteforce(8, E), R_bruteforce(8, E2)
RG2, AG = R_arpy(8, E); RGp2, AGp = R_arpy(8, E2)
assert sp.expand(RG - RG2) == 0 and sp.expand(RGp - RGp2) == 0, 'evaluators disagree'
print('R_G  =', sp.series(RG, p, 0, 4).removeO())
print("R_G' =", sp.series(RGp, p, 0, 4).removeO())
print("R_G' - R_G =", sp.factor(sp.expand(RGp - RG)))
print("series:", sp.series(RGp - RG, p, 0, 4))
print('A(G) =', AG, float(AG), " A(G') =", AGp, float(AGp), ' A(G\')-A(G) =', AGp - AG, float(AGp - AG))
assert sp.integrate(RG, (p, 0, 1)) == AG and sp.integrate(RGp, (p, 0, 1)) == AGp
print('integrals of the brute-force polynomials match arpy A values')

# ---- Proposition 5a check: all connected graphs with n <= 7 ----
def lowest(poly):
    for i, c in enumerate(poly):
        if c: return i, c
    return None, 0

def Rpoly(G):
    """integer coefficient list of R_G in powers of p"""
    N = arpy.N_vector(G); m = G.number_of_edges()
    from math import comb
    c = [0] * (m + 1)
    for k, Nk in enumerate(N):      # (1-p)^k p^(m-k)
        for j in range(k + 1):
            c[m - k + j] += Nk * comb(k, j) * (-1) ** j
    return c

checked = viol = 0; sharp = 0
for n in range(4, 8):
    for G in nx.graph_atlas_g():
        if G.number_of_nodes() != n or not nx.is_connected(G): continue
        RG = Rpoly(G)
        for h in G:
            for l in G:
                if h == l or G.degree(h) < G.degree(l) + 2: continue
                rest = G.subgraph(set(G) - {h, l})
                if rest.number_of_nodes() == 0 or not nx.is_connected(rest): continue
                lam = nx.edge_connectivity(rest) if rest.number_of_nodes() > 1 else 10**9
                s0 = G.degree(l) - G.has_edge(h, l)
                for x in G[h]:
                    if x == l or G.has_edge(l, x): continue
                    H = G.copy(); H.remove_edge(h, x); H.add_edge(l, x)
                    RH = Rpoly(H)
                    d = [a - b for a, b in zip(RH + [0]*(len(RG)-len(RH)), RG + [0]*(len(RH)-len(RG)))]
                    o, c = lowest(d)
                    if lam > s0:
                        checked += 1
                        if not (o == G.degree(l) and c == 1): viol += 1; print('VIOLATION', nx.to_graph6_bytes(G), h, l, x, o, c)
                    elif o is not None and (o < G.degree(l) or c < 0):
                        sharp += 1
print(f'Prop 5a: {checked} relocations satisfy the hypotheses (n<=7), violations: {viol}; '
      f'relocations violating the hypothesis whose leading term is lower-order or negative: {sharp}')
