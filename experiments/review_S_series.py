"""Referee check of Lemmas E + W + C (theory/sparse_regime.md) by exact power series.

For a graph F (m <= ~24 edges) and d, let Q = {v : deg v = d}, E_Q = edges of F[Q], family = {I_v : v in Q} u {J_e : e in E_Q}.
P(p) = P(no event of the family) is computed exactly (enumerating all 2^m failure sets), expanded as an integer
polynomial in p, and log P is expanded as an exact rational power series. Lemma C predicts

    log P(p) + |Q| p^d + |E_Q| psi(p) = O(p^{min(3d-4, 2d)}),
    psi(p) = p^{2d-2}(1-p)^2 + 2p^{3d-2}(1-p) - p^{4d-3}(1-2p).

We report the lowest order with a nonzero coefficient in the residual and its coefficient.

Usage: python review_S_series.py d [maxgraphs] < graph6 lines
"""
import sys
from fractions import Fraction
from math import comb
import numpy as np
import networkx as nx

POP16 = np.array([bin(i).count('1') for i in range(1 << 16)], dtype=np.int64)


def popcount(x):
    return POP16[x & 0xFFFF] + POP16[(x >> 16) & 0xFFFF]


def no_event_counts(m, masks):
    Nk = np.zeros(m + 1, dtype=np.int64)
    chunk = 1 << 21
    for s in range(0, 1 << m, chunk):
        F = np.arange(s, min(s + chunk, 1 << m), dtype=np.int64)
        ok = np.ones(len(F), dtype=bool)
        for mk in masks:
            ok &= (F & mk) != mk
        Nk += np.bincount(popcount(F[ok]), minlength=m + 1)
    return [int(x) for x in Nk]


def poly_from_counts(m, Nk, L):
    a = [0] * (L + 1)
    for k, c in enumerate(Nk):
        if c == 0 or k > L:
            continue
        for j in range(0, min(m - k, L - k) + 1):
            a[k + j] += c * comb(m - k, j) * (-1) ** j
    return a


def log_series(a, L):
    assert a[0] == 1
    b = [Fraction(0)] * (L + 1)
    for n in range(1, L + 1):
        s = Fraction(a[n])
        for k in range(1, n):
            s -= Fraction(k, n) * b[k] * a[n - k]
        b[n] = s
    return b


def psi_coeffs(d, L):
    c = [0] * (L + 1)
    def add(e, v):
        if e <= L: c[e] += v
    add(2 * d - 2, 1); add(2 * d - 1, -2); add(2 * d, 1)          # p^{2d-2}(1-p)^2
    add(3 * d - 2, 2); add(3 * d - 1, -2)                         # 2p^{3d-2}(1-p)
    add(4 * d - 3, -1); add(4 * d - 2, 2)                         # -p^{4d-3}(1-2p)
    return c


def analyse(F, d, L):
    F = nx.convert_node_labels_to_integers(F)
    E = list(F.edges()); m = len(E)
    idx = {frozenset(e): k for k, e in enumerate(E)}
    Q = [v for v in F if F.degree(v) == d]
    Qs = set(Q)
    masks = []
    for v in Q:
        masks.append(sum(1 << idx[frozenset((v, w))] for w in F[v]))
    EQ = [(a, b) for a, b in E if a in Qs and b in Qs]
    for a, b in EQ:
        masks.append(sum(1 << idx[frozenset((x, y))] for x in (a, b) for y in F[x] if y not in (a, b)))
    Nk = no_event_counts(m, masks)
    a = poly_from_counts(m, Nk, L)
    b = log_series(a, L)
    ps = psi_coeffs(d, L)
    r = list(b)
    if d <= L: r[d] += len(Q)
    for j in range(L + 1):
        r[j] += len(EQ) * ps[j]
    low = next((j for j in range(L + 1) if r[j] != 0), None)
    return low, (r[low] if low is not None else None), len(Q), len(EQ), m


def main():
    d = int(sys.argv[1]); maxg = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9
    pred = min(3 * d - 4, 2 * d)
    L = pred + 2
    hist = {}; bad = 0; ng = 0
    for line in sys.stdin:
        line = line.strip()
        if not line or line.startswith('>'):
            continue
        F = nx.from_graph6_bytes(line.encode())
        if not any(F.degree(v) == d for v in F):
            continue
        ng += 1
        low, c, q, eq, m = analyse(F, d, L)
        hist[(low, str(c))] = hist.get((low, str(c)), 0) + 1
        if low is not None and low < pred:
            bad += 1
            print('VIOLATION', line, low, c, q, eq)
        if ng >= maxg:
            break
    print(f'd={d} graphs={ng} predicted residual order >= {pred}; violations={bad}')
    for (low, c), k in sorted(hist.items(), key=lambda t: (t[0][0] if t[0][0] is not None else 99, t[0][1])):
        print(f'   lowest order {low}, coefficient {c}: {k} graphs')


if __name__ == '__main__':
    main()
