"""Exact check of the expansion in Lemma C of theory/sparse_regime.md.

For a d-regular graph, take F = {I_v} ∪ {J_uv}, where I_v = "all edges at v fail" and J_uv = "all edges of ∂{u,v} fail".
Compute P(no event of F) exactly as a polynomial in the failure probability p (brute force over failure sets), then the power
series of
    resid(p) = log P(no event) + n p^d + m psi(p),
    psi = p^{2d-2}(1-p)^2 + 2 p^{3d-2}(1-p) - p^{4d-3}(1-2p).
Lemma C predicts that resid has no term of order below min(3d-4, 2d).
Also reports the lowest order of log R + n p^d + m psi, where R is the true all-terminal reliability.

usage: python experiments/check_lemmaC.py d n [max_graphs]
"""
import sys, subprocess, os
from fractions import Fraction
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENG = os.path.join(ROOT, 'third_party', 'bin', 'geng.exe')


def g6_decode(s):
    data = [ord(c) - 63 for c in s.strip()]
    n = data[0]; bits = []
    for x in data[1:]:
        bits += [(x >> (5 - i)) & 1 for i in range(6)]
    E = []; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: E.append((i, j))
            k += 1
    return n, E


def poly_from_counts(a, m):
    """sum_k a_k p^k (1-p)^(m-k) as integer coefficient list."""
    from math import comb
    c = [0] * (m + 1)
    for k, ak in enumerate(a):
        if not ak: continue
        for j in range(m - k + 1):
            c[k + j] += ak * comb(m - k, j) * (-1) ** j
    return c


def log_series(c, N):
    """log of a polynomial with c[0] = 1, as Fractions up to order N (exclusive)."""
    assert c[0] == 1
    u = [Fraction(0)] + [Fraction(x) for x in c[1:N]] + [Fraction(0)] * max(0, N - len(c))
    u = u[:N]
    res = [Fraction(0)] * N
    powk = [Fraction(1)] + [Fraction(0)] * (N - 1)
    for k in range(1, N):
        new = [Fraction(0)] * N
        for i, x in enumerate(powk):
            if x == 0: continue
            for j in range(1, N - i):
                if u[j]: new[i + j] += x * u[j]
        powk = new
        if not any(powk): break
        sgn = Fraction((-1) ** (k + 1), k)
        for i in range(N): res[i] += sgn * powk[i]
    return res


def main():
    d, n = int(sys.argv[1]), int(sys.argv[2])
    maxg = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    out = subprocess.run([GENG, '-c', '-q', f'-d{d}', f'-D{d}', str(n)], capture_output=True, text=True).stdout.split()
    N = 4 * d + 2
    psi = [0] * N
    def add(e, v):
        if e < N: psi[e] += v
    # psi = p^{2d-2} - 2p^{2d-1} + p^{2d} + 2p^{3d-2} - 2p^{3d-1} - p^{4d-3} + 2p^{4d-2}
    for e, v in [(2*d-2, 1), (2*d-1, -2), (2*d, 1), (3*d-2, 2), (3*d-1, -2), (4*d-3, -1), (4*d-2, 2)]:
        add(e, v)
    print(f'd={d} n={n}: {len(out)} connected {d}-regular graphs; checking up to {maxg}')
    print(f'Lemma C predicts lowest residual order >= min(3d-4, 2d) = {min(3*d-4, 2*d)}')
    for g6 in out[:maxg]:
        n_, E = g6_decode(g6); m = len(E)
        masks = []
        for v in range(n):
            masks.append(sum(1 << k for k, (a, b) in enumerate(E) if v in (a, b)))
        for (u, v) in E:
            masks.append(sum(1 << k for k, (a, b) in enumerate(E) if (a in (u, v)) != (b in (u, v))))
        allF = np.arange(1 << m, dtype=np.uint64)
        ok = np.ones(1 << m, dtype=bool)
        for mk in masks:
            mk = np.uint64(mk)
            ok &= (allF & mk) != mk
        # popcount
        pc = np.zeros(1 << m, dtype=np.int64)
        x = allF.copy()
        for _ in range(m):
            pc += (x & np.uint64(1)).astype(np.int64); x >>= np.uint64(1)
        a = np.bincount(pc[ok], minlength=m + 1).tolist()
        cP = poly_from_counts(a, m)
        L = log_series(cP, N)
        resid = [L[i] + (n if i == d else 0) + m * psi[i] for i in range(N)]
        low = next((i for i, r in enumerate(resid) if r != 0), None)
        # true reliability: surviving edges = complement of failed set
        sys.path.insert(0, os.path.join(ROOT, 'src'))
        import arpy
        Nv = arpy.N_vector(arpy.from_g6(g6))   # N_k = # connected spanning subgraphs with k edges
        aR = [0] * (m + 1)
        for k, Nk in enumerate(Nv):
            aR[m - k] += Nk         # k surviving edges = m-k failed
        LR = log_series(poly_from_counts(aR, m), N)
        residR = [LR[i] + (n if i == d else 0) + m * psi[i] for i in range(N)]
        lowR = next((i for i, r in enumerate(residR) if r != 0), None)
        tri = sum(1 for i in range(n) for j in range(i+1, n) for k in range(j+1, n)
                  if {(i,j),(i,k),(j,k)} <= set(E))
        print(f'{g6:12s} m={m} triangles={tri:3d} | family: lowest order {low}, coef {resid[low]} '
              f'| true R: lowest order {lowR}, coef {residR[lowR]}')


if __name__ == '__main__':
    main()
