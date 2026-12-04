"""Validation suite for the exact average-reliability evaluators.

Run:  python tests/test_validation.py      (needs bin/arel.exe and third_party/bin/geng.exe)

Checks
  1. closed forms: trees (AR = 1/n), cycles (AR = 2/(n+1)), theta/crown formula of
     Brown-Kolokolnikov-Kooij eq. (2.12), multi-edge example (2.4) is skipped (simple graphs only)
  2. arel fdp == arel vsr == python deletion-contraction == python brute force (N vectors, exact)
  3. AR formulas agree: N-form, C-form, exact integral of the q-power-basis polynomial,
     exact expectation of the edge-deletion stopping time over all m! orders (tiny graphs)
  4. spanning-tree counts N_{n-1} == Kirchhoff determinant
"""
from __future__ import annotations

import itertools
import os
import random
import subprocess
import sys
from fractions import Fraction
from math import factorial, gamma, pi, sqrt

import networkx as nx

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
import arpy  # noqa: E402

AREL = os.path.join(ROOT, "bin", "arel.exe")
GENG = os.path.join(ROOT, "third_party", "bin", "geng.exe")


def arel_eval(g6s, method="fdp"):
    out = subprocess.run([AREL, "eval", "--method", method], input="\n".join(g6s) + "\n",
                         capture_output=True, text=True, check=True).stdout
    res = []
    for line in out.strip().splitlines():
        parts = line.split()
        res.append((parts[0], int(parts[1]), int(parts[2]), [int(x) for x in parts[6].split(",")]))
    return res


def geng(args):
    out = subprocess.run([GENG, "-q"] + args, capture_output=True, text=True, check=True).stdout
    return out.split()


def kirchhoff(G):
    import sympy
    L = nx.laplacian_matrix(G).toarray().tolist()
    M = sympy.Matrix(L)[1:, 1:]
    return int(M.det())


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def test_closed_forms():
    # trees: only N_{n-1}=1 nonzero -> AR = (n-1)!0!/n! = 1/n
    for n in range(2, 11):
        T = nx.random_labeled_tree(n, seed=n) if hasattr(nx, "random_labeled_tree") else nx.random_tree(n, seed=n)
        (g6, nn, m, N), = arel_eval([arpy.to_g6(T)])
        check(arpy.AR_exact(N) == Fraction(1, n), f"tree n={n}")
    # cycles: AR = 2/(n+1)
    for n in range(3, 25):
        (g6, nn, m, N), = arel_eval([arpy.to_g6(nx.cycle_graph(n))])
        check(arpy.AR_exact(N) == Fraction(2, n + 1), f"cycle n={n}")
    # crown graph Cr_{N+2} = K_{N,2} plus edge between the two hubs: psi = Gamma(N+2)/Gamma(N+3/2) (1-2^{-N-1}) sqrt(pi)
    for Nn in range(2, 14):
        G = nx.complete_bipartite_graph(Nn, 2)
        G.add_edge(Nn, Nn + 1)
        (g6, nn, m, N), = arel_eval([arpy.to_g6(G)])
        psi = float((m + 1) * arpy.AR_exact(N))
        pred = gamma(Nn + 2) / gamma(Nn + 1.5) * (1 - 2.0 ** (-Nn - 1)) * sqrt(pi)
        check(abs(psi - pred) < 1e-9 * pred, f"crown N={Nn}: {psi} vs {pred}")
    print("closed forms OK")


def test_cross_methods():
    random.seed(1)
    pool = []
    for n in range(4, 10):
        gs = geng(["-c", str(n)])
        pool += random.sample(gs, min(len(gs), 60))
    # some regular graphs
    pool += geng(["-c", "-d3", "-D3", "10"]) + geng(["-c", "-d4", "-D4", "9"]) + geng(["-c", "-d3", "-D3", "12"])[:20]
    fdp = arel_eval(pool, "fdp")
    vsr = arel_eval(pool, "vsr")
    for (g6, n, m, N1), (_, _, _, N2) in zip(fdp, vsr):
        check(N1 == N2, f"fdp/vsr mismatch {g6}")
        G = arpy.from_g6(g6)
        if m <= 22:
            N3 = arpy.N_vector(G)
            check(N1 == N3, f"fdp/py-dc mismatch {g6}: {N1} {N3}")
        if m <= 14:
            N4 = arpy.N_vector_bruteforce(G)
            check(N1 == N4, f"fdp/py-bf mismatch {g6}")
        check(N1[n - 1] == kirchhoff(G), f"tree count {g6}")
    print(f"cross-method OK on {len(pool)} graphs")


def test_ar_forms():
    random.seed(2)
    pool = random.sample(geng(["-c", "7"]), 40) + geng(["-c", "-d3", "-D3", "8"])
    import sympy
    q = sympy.symbols("q")
    for g6, n, m, N in arel_eval(pool):
        G = arpy.from_g6(g6)
        a = arpy.AR_exact(N)
        check(a == arpy.AR_from_C(G), f"C-form {g6}")
        c = arpy.reliability_poly_q(N)
        integ = sum(Fraction(cj, j + 1) for j, cj in enumerate(c))
        check(a == integ, f"q-basis integral {g6}")
        Rq = sum(cj * q ** j for j, cj in enumerate(c))
        check(sympy.Rational(a.numerator, a.denominator) == sympy.integrate(Rq, (q, 0, 1)), f"sympy integral {g6}")
    # exact edge-deletion process expectation over all m! orders for tiny graphs
    tiny = [nx.complete_graph(4), nx.cycle_graph(5), nx.complete_bipartite_graph(2, 3), nx.wheel_graph(5)]
    for G in tiny:
        G = nx.convert_node_labels_to_integers(G)
        E = list(G.edges())
        m = len(E)
        tot = 0
        for perm in itertools.permutations(range(m)):
            H = G.copy()
            for t, i in enumerate(perm, 1):
                H.remove_edge(*E[i])
                if not nx.is_connected(H):
                    tot += t
                    break
        ET = Fraction(tot, factorial(m))
        (g6, n, mm, N), = arel_eval([arpy.to_g6(G)])
        check(ET == (m + 1) * arpy.AR_exact(N), f"edge deletion process {arpy.to_g6(G)}: {ET} vs {(m+1)*arpy.AR_exact(N)}")
    print("AR representations OK")


def tutte_AR(G):
    """Independent AR via networkx's existing Tutte-polynomial implementation:
    for connected G, R_G(p) = p^(m-n+1) (1-p)^(n-1) T_G(1, 1/p), p = edge failure probability.
    Expanding T(1,y) = sum t_j y^j gives R = sum_j t_j p^(m-n+1-j) (1-p)^(n-1), and
    int_0^1 p^a (1-p)^b dp = a! b! / (a+b+1)!."""
    import sympy
    x, y = sympy.symbols("x y")
    T = nx.tutte_polynomial(G)
    T1 = sympy.Poly(sympy.expand(T.subs(x, 1)), y)
    n, m = G.number_of_nodes(), G.number_of_edges()
    tot = Fraction(0)
    for (j,), coef in T1.terms():
        a, b = m - n + 1 - j, n - 1
        assert a >= 0
        tot += Fraction(int(coef)) * Fraction(factorial(a) * factorial(b), factorial(a + b + 1))
    return tot


def test_tutte():
    random.seed(3)
    pool = random.sample(geng(["-c", "7"]), 60) + random.sample(geng(["-c", "8", "10:14"]), 40) \
        + geng(["-c", "-d3", "-D3", "8"]) + geng(["-c", "-d3", "-D3", "10"])[:6] + geng(["-c", "-d4", "-D4", "8"])
    for g6, n, m, N in arel_eval(pool):
        G = arpy.from_g6(g6)
        check(tutte_AR(G) == arpy.AR_exact(N), f"Tutte mismatch {g6}")
    print(f"networkx Tutte-polynomial cross-check OK on {len(pool)} graphs")


def test_xscan_exact():
    """arel xscan: exact integer ranking equals brute-force ranking by arpy over all connected graphs, every tie recorded."""
    import json, math
    for n, m in [(6, 9), (7, 14), (8, 12)]:
        gs = geng(["-c", str(n), f"{m}:{m}"])
        out = subprocess.run([AREL, "xscan", "--tag", "test"], input="\n".join(gs) + "\n",
                             capture_output=True, text=True, check=True).stdout
        X = json.loads(out)
        L = math.lcm(*range(1, m + 2))
        check(int(X["L"]) == L and X["count"] == len(gs) and X["float_disagreements"] == 0, f"xscan header ({n},{m})")
        vals = {}
        for g6 in gs:
            G = arpy.from_g6(g6)
            A = arpy.AR_exact(arpy.N_vector(G))
            reg = len({dg for _, dg in G.degree()}) == 1
            vals.setdefault(reg, []).append((A, g6))
        for reg, key in [(True, "regular"), (False, "irregular")]:
            best = max(a for a, _ in vals[reg])
            arg = sorted(g for a, g in vals[reg] if a == best)
            check(Fraction(int(X[key]["best"]), L) == best, f"xscan {key} value ({n},{m})")
            check(X[key]["n_best"] == len(arg) and sorted(e["g6"] for e in X[key]["argmax"]) == arg, f"xscan {key} argmax/ties ({n},{m})")
    print("xscan exact ranking == arpy brute-force ranking (all ties) OK")


def test_reloc_smallp_counterexample():
    """The false small-p consequence of Theorem 5: relocation 02 -> 12 gives R_G' - R_G = -p + O(p^2) (bridge 45 of G-h-l); the false claim predicted +p^2."""
    E = [(0, 2), (0, 5), (0, 6), (0, 7), (1, 3), (1, 4), (2, 3), (3, 4), (2, 4), (4, 5), (5, 6), (6, 7)]
    E2 = [e for e in E if e != (0, 2)] + [(1, 2)]
    def coeffs(EE):
        G = nx.Graph(EE); N = arpy.N_vector(G); m = len(EE)
        from math import comb
        c = [0] * (m + 1)
        for k, Nk in enumerate(N):
            for j in range(k + 1):
                c[m - k + j] += Nk * comb(k, j) * (-1) ** j
        return c
    d = [a - b for a, b in zip(coeffs(E2), coeffs(E))]
    low = next(i for i, x in enumerate(d) if x)
    # deg h = 4, deg l = 2 (h,l not adjacent): the false claim predicted +p^2; the true leading term is negative
    check(low <= 2 and d[low] < 0, f"small-p counterexample: leading term {d[low]} p^{low}")
    print(f"small-p counterexample confirmed: R_G' - R_G = {d[low]} p^{low} + ...")


if __name__ == "__main__":
    test_closed_forms()
    test_ar_forms()
    test_tutte()
    test_cross_methods()
    test_xscan_exact()
    test_reloc_smallp_counterexample()
    print("ALL VALIDATION TESTS PASSED")
