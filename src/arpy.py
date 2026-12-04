"""arpy.py -- independent exact average-reliability tools (pure Python, exact integers).

Independent of src/arel.cpp: graph6 parsing via networkx, N-vectors via
deletion-contraction on multigraphs with memoisation, exact AR as a Fraction.

    R_G(q) = sum_k N_k (1-q)^k q^(m-k)          (q = edge failure probability)
    AR(G)  = int_0^1 R_G = S(G)/(m+1)!,  S(G) = sum_k N_k k! (m-k)!
"""
from __future__ import annotations

import sys
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial

import networkx as nx


def from_g6(s: str) -> nx.Graph:
    s = s.strip()
    if s.startswith(">>graph6<<"):
        s = s[10:]
    return nx.from_graph6_bytes(s.encode())


def to_g6(G: nx.Graph) -> str:
    return nx.to_graph6_bytes(nx.convert_node_labels_to_integers(G), header=False).decode().strip()


# ---------------------------------------------------------------- polynomials in x (lists of ints)
def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def pshift(a, s=1):
    return [0] * s + list(a)


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def one_plus_x_pow(k):
    return [comb(k, i) for i in range(k + 1)]


# ---------------------------------------------------------------- deletion-contraction
def _canon(n, edges):
    """Relabel vertices by first appearance; return (n, sorted edge tuple). Not a canonical
    form under isomorphism -- only used as a memo key, correctness does not depend on it."""
    edges = tuple(sorted((min(a, b), max(a, b)) for a, b in edges))
    return n, edges


@lru_cache(maxsize=None)
def _conn_poly(n, edges):
    """Generating polynomial (in x, by #edges kept) of connected spanning subgraphs of the
    multigraph on vertices 0..n-1 with edge multiset `edges` (no loops)."""
    if n == 1:
        return (1,) if not edges else tuple(one_plus_x_pow(len(edges)))
    if not edges:
        return (0,)
    # connectivity check
    adj = {i: set() for i in range(n)}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    seen = {0}
    stack = [0]
    while stack:
        v = stack.pop()
        for w in adj[v]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    if len(seen) < n:
        return (0,)
    # pick the edge (a,b) with highest multiplicity handled in one go:
    a, b = edges[0]
    mult = sum(1 for e in edges if e == (a, b))
    rest = [e for e in edges if e != (a, b)]
    # deletion of all `mult` parallel copies:
    dele = _conn_poly(*_canon(n, rest))
    # contraction: at least one copy kept: ((1+x)^mult - 1) * C(G / ab)
    # contract b into a; relabel vertices > b down by one
    def rl(v):
        if v == b:
            v = a
        return v - 1 if v > b else v
    cedges = []
    loops = 0
    for (u, v) in rest:
        u2, v2 = rl(u), rl(v)
        if u2 == v2:
            loops += 1
        else:
            cedges.append((u2, v2))
    con = _conn_poly(*_canon(n - 1, cedges))
    con = pmul(list(con), one_plus_x_pow(loops))
    factor = one_plus_x_pow(mult)
    factor[0] -= 1
    con = pmul(con, factor)
    return tuple(padd(list(dele), con))


def N_vector(G: nx.Graph):
    G = nx.convert_node_labels_to_integers(G)
    n, m = G.number_of_nodes(), G.number_of_edges()
    p = list(_conn_poly(*_canon(n, list(G.edges()))))
    p = p + [0] * (m + 1 - len(p))
    return p[: m + 1]


def N_vector_bruteforce(G: nx.Graph):
    G = nx.convert_node_labels_to_integers(G)
    n = G.number_of_nodes()
    E = list(G.edges())
    m = len(E)
    N = [0] * (m + 1)
    for X in range(1 << m):
        parent = list(range(n))

        def f(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        comps = n
        k = 0
        for i, (a, b) in enumerate(E):
            if X >> i & 1:
                k += 1
                ra, rb = f(a), f(b)
                if ra != rb:
                    parent[ra] = rb
                    comps -= 1
        if comps == 1:
            N[k] += 1
    return N


# ---------------------------------------------------------------- exact AR
def S_value(N, m):
    return sum(N[k] * factorial(k) * factorial(m - k) for k in range(m + 1))


def AR_exact(N, m=None) -> Fraction:
    if m is None:
        m = len(N) - 1
    return Fraction(S_value(N, m), factorial(m + 1))


def AR_from_C(G: nx.Graph) -> Fraction:
    """AR via the cut-set form 1 - (1/(m+1)) sum C_k / C(m,k), C_k = C(m,k) - N_{m-k}."""
    N = N_vector(G)
    m = len(N) - 1
    tot = Fraction(0)
    for k in range(m + 1):
        Ck = comb(m, k) - N[m - k]
        tot += Fraction(Ck, comb(m, k))
    return 1 - tot / (m + 1)


def reliability_poly_q(N):
    """Coefficients c_j (power basis in failure prob q) of R(q)."""
    m = len(N) - 1
    c = [0] * (m + 1)
    for k, Nk in enumerate(N):
        if not Nk:
            continue
        # (1-q)^k q^(m-k)
        for i in range(k + 1):
            c[m - k + i] += Nk * comb(k, i) * (-1) ** i
    return c


if __name__ == "__main__":
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        G = from_g6(line)
        N = N_vector(G)
        a = AR_exact(N)
        print(line, G.number_of_nodes(), G.number_of_edges(), float(a), a, ",".join(map(str, N)))
