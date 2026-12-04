"""Referee check (dense regime review): the series estimates in Theorems D, D+ and D* of theory/dense_regime.md,
over the FULL admissible ranges of s (up to w/2) and of u = qn (from the good-regime threshold up to q -> 1).

Part 1 (sympy): the exponent algebra of every series, including the repaired comparison
        a_s / a_2 = (s/2) [2 e u p^{0.9n-s-4}]^{s-2}  for  a_s = (2e^2 s/u) (2 e u p^{0.9n-s-2})^s   (D+ case (ii)).
Part 2 (numerics, log-space, exact ln p = ln(1 - u/n)):
  * D+ (ii): the claimed consecutive-ratio bound  a_{s+1}/a_s <= 2 e u e^{-0.39u}  is tested and FAILS for s near n/2;
    the repaired envelope  sum_s a_s <= a_2 * sum_s (s/2) gamma^{s-2},  gamma = 2 e u p^{0.4n-4}, is tested.
  * D+ (i), D (i), D (ii), D* (c): full sums vs. the bounds stated in the text.
Full sums over every s for n <= 2*10^5; for larger n, s on a dense grid (all s <= 2000 plus a geometric grid to w/2).

    python experiments/review_D_series.py > results/review_D_series.txt
"""
import math
import numpy as np
import sympy as sp

def part1():
    n, s, u, p, D, d, c = sp.symbols('n s u p Delta delta c', positive=True)
    e = sp.E
    # D+ (ii)
    a = lambda S: (2 * e**2 * S / u) * (2 * e * u * p**(sp.Rational(9, 10) * n - S - 2))**S
    lhs = sp.powsimp(sp.expand_power_base(a(s) / a(2), force=True), force=True)
    rhs = (s / 2) * (2 * e * u * p**(sp.Rational(9, 10) * n - s - 4))**(s - 2)
    ok1 = sp.simplify(sp.expand_log(sp.log(lhs) - sp.log(rhs), force=True)) == 0
    # consecutive ratio
    rat = sp.simplify(sp.expand_log(sp.log(a(s + 1) / a(s)), force=True))
    ratc = sp.expand_log(sp.log((s + 1) / s * 2 * e * u * p**(sp.Rational(9, 10) * n - 2 * s - 3)), force=True)
    ok2 = sp.simplify(rat - ratc) == 0
    # D+ (i): exponent and term_s/term_2
    ex = (D - d - 1 - s) + 2 * (d - s - 1) - (s + 1) * (s - 2)
    ok3 = sp.expand(ex - (D + d - 1 - 2 * s - s**2)) == 0
    ok4 = sp.expand((D + d - 1 - 2 * s - s**2) - (D + d - 9) + (s - 2) * (s + 4)) == 0
    # D+ (ii) per-O exponent: t_x T^{s-1} p^{-s}
    ok5 = sp.expand(sp.Rational(9, 10) * n * s - (s + 1) - (s + 1) * (s - 1) - s - s * (sp.Rational(9, 10) * n - s - 2)) == 0
    # D* (c): a_s/a_1 exponent with N = 0.9n - 10c - 2
    N = sp.Rational(9, 10) * n - 10 * c - 2
    ok6 = sp.expand(s * (N - s) - (N - 1) - (s - 1) * (N - s - 1)) == 0
    # D (i)/(ii): exponent s(n-lam-s) - s = s(n-lam-s-1)  (trivial) ; D (i) a_s exponent with p^{Delta-delta-1-s} <= p^{-s}
    print('Part 1 (sympy):')
    print('  D+(ii) a_s/a_2 = (s/2)[2eu p^{0.9n-s-4}]^{s-2}            :', ok1)
    print('  D+(ii) a_{s+1}/a_s = ((s+1)/s) 2eu p^{0.9n-2s-3}            :', ok2)
    print('  D+(i)  exponent  = Delta+delta-1-2s-s^2                      :', ok3)
    print('  D+(i)  term_s/term_2 exponent = -(s-2)(s+4)                  :', ok4)
    print('  D+(ii) per-O exponent = s(0.9n-s-2)                          :', ok5)
    print('  D*(c)  a_s/a_1 exponent = (s-1)(N-s-1), N = 0.9n-10c-2       :', ok6)

def s_grid(smax):
    if smax <= 200000:
        smax = int(smax)
        return np.arange(1, smax + 1, dtype=np.float64)
    g = np.unique(np.concatenate([np.arange(1, 2001), np.round(np.geomspace(2000.0, float(smax), 4000)), [float(smax) - 1, float(smax)]]))
    return g.astype(np.float64)

def logsumexp(x):
    m = np.max(x); return m + math.log(np.sum(np.exp(x - m)))

def E(x):
    """exp that saturates (returns a float or inf) so that bad regimes at small n are reported, not crashed."""
    return math.exp(x) if x < 700 else float('inf')

def part2(c=1):
    L10 = 1 / math.log(10)
    print(chr(10) + 'Part 2 (numerics), c =', c, ' -- all eta / sum columns are log10 values (so "< 0" means "< 1")')
    hdr = ('n', 'max ln ratio(ii)', 'first s: a_{s+1}>a_s', 'log10 max S_ii/a_2', 'max env.viol', 'log10 eta_ii',
           'log10 eta_i(D+)', 'log10 S_i/term2', 'log10 eta(D i)', 'log10 eta(D ii)', 'log10 S_c/a_1', 'log10 eta_c')
    print(' | '.join(hdr))
    for n in [10**3, 10**4, 10**5, 2 * 10**5, 10**7, 10**10, 10**13, 10**20, 10**40, 10**70, 10**100]:
        n = float(n); w = n - 2; smax = float(math.ceil(w / 2) - 1)
        S = s_grid(smax); full = len(S) == smax
        umin = 0.9 * math.log(n)
        us = np.unique(np.concatenate([np.geomspace(umin, n * (1 - 1e-12), 80), [umin, n / 10, n * 0.5]]))
        ninf = -np.inf
        res = dict(maxratio=ninf, firstbad=None, Sii=ninf, env=ninf, etaii=ninf, etai=ninf, Si=ninf, etaDi=ninf, etaDii=ninf,
                   Sc=ninf, etac=ninf)
        lam = c + 3 + n ** 0.25
        for u in us:
            q = u / n; lp = math.log1p(-q)  # ln p
            s2 = S[S >= 2]
            # ---- D+ (ii): ln a_s, s >= 2
            la = np.log(2 * math.e**2 * s2 / u) + s2 * (math.log(2 * math.e * u) + (0.9 * n - s2 - 2) * lp)
            la2 = math.log(2 * math.e**2 * 2 / u) + 2 * (math.log(2 * math.e * u) + (0.9 * n - 4) * lp)
            lr = np.log((s2 + 1) / s2) + math.log(2 * math.e * u) + (0.9 * n - 2 * s2 - 3) * lp
            lr = lr[s2 < smax]
            res['maxratio'] = max(res['maxratio'], float(np.max(lr)))
            bad = s2[:len(lr)][lr > 0]
            if len(bad) and (res['firstbad'] is None or bad[0] < res['firstbad']): res['firstbad'] = bad[0]
            if full: res['Sii'] = max(res['Sii'], (logsumexp(la) - la2) * L10)
            lg = math.log(2 * math.e * u) + (0.4 * n - 4) * lp
            env = np.log(s2 / 2) + (s2 - 2) * lg
            if full:  # direct difference is only numerically meaningful when n*|ln p| is moderate (no cancellation)
                res['env'] = max(res['env'], float(np.max(la - la2 - env)))  # must be <= 0 (identity + monotonicity)
            res['etaii'] = max(res['etaii'], logsumexp(la) * L10)
            # ---- D+ (i): worst case |A| = K = 0.1n, delta = n-1-K, Delta = n-c, mu = n p^{0.9n}
            K = 0.1 * n; dl = n - 1 - K; Dl = n - c
            lmu = math.log(n) + 0.9 * n * lp
            lt = (math.log(2 * math.e**4 * q * K * K) + np.log(s2 * (s2 - 1)) + (s2 - 2) * (math.log(2 * math.e * q) + lmu)
                  + (Dl + dl - 1 - 2 * s2 - s2 * s2) * lp)
            lt2 = math.log(2 * math.e**4 * q * K * K * 2) + (Dl + dl - 9) * lp
            res['etai'] = max(res['etai'], logsumexp(lt) * L10)
            if full: res['Si'] = max(res['Si'], (logsumexp(lt) - lt2) * L10)
            # ---- Theorem D (sec. 3): good regime u >= ln n / 2; bases b_s = 2 e u p^{n-lam-s-1}
            if u >= 0.5 * math.log(n):
                lb = math.log(2 * math.e * u) + (n - lam - s2 - 1) * lp
                res['etaDi'] = max(res['etaDi'], logsumexp(math.log(math.e**2 * lam**2 / (n * u)) + np.log(s2 * (s2 - 1)) + s2 * lb) * L10)
                res['etaDii'] = max(res['etaDii'], logsumexp(math.log(2 * math.e**2 / u) + np.log(s2) + s2 * lb) * L10)
            # ---- D* (c): prefactor * (1/n) sum_{s>=1} s (4 e u p^{0.9n-10c-s-2})^s
            lc = np.log(S) + S * (math.log(4 * math.e * u) + (0.9 * n - 10 * c - S - 2) * lp)
            kap1 = 4 * (1 + 10 * c) + 200 * c * c
            pre = math.log(2) + kap1 + 10 * c * math.log(3 + 20 * c * u) - 10 * c * lp - math.log(-math.expm1(0.05 * n * lp)) - math.log(n)
            if full: res['Sc'] = max(res['Sc'], (logsumexp(lc) - lc[0]) * L10)
            res['etac'] = max(res['etac'], (pre + logsumexp(lc)) * L10)
        fb = res['firstbad']
        fmt = lambda v: 'n/a' if v == -np.inf else f'{v:.3f}'
        print(f"{n:.0e} | {res['maxratio']:.3g} | {('%.4g (=%.4f n)' % (fb, fb / n)) if fb else 'none'} | {fmt(res['Sii'])} | "
              f"{fmt(res['env']) if res['env'] == -np.inf else ('%.1e' % res['env'])} | {fmt(res['etaii'])} | {fmt(res['etai'])} | {fmt(res['Si'])} | {fmt(res['etaDi'])} | "
              f"{fmt(res['etaDii'])} | {fmt(res['Sc'])} | {fmt(res['etac'])}")
    print('Columns: max ln ratio(ii) = max over u,s of ln(a_{s+1}/a_s) in D+ (ii) [text claims ratio <= 2eu e^{-0.39u} < 1];' + chr(10) +
          '  first s = smallest s (over all u >= 0.9 ln n) with a_{s+1} > a_s;  S_ii/a_2, S_i/term2, S_c/a_1 = full-sum ratios (n/a when' + chr(10) +
          '  only a grid of s is used); env.viol = max_s,u [ln(a_s/a_2) - ln((s/2)gamma^{s-2})], gamma = 2eu p^{0.4n-4} (must be <= 0);' + chr(10) +
          '  eta_* = the series bounds for Neg/Pos summed over all s, sup over u (grid sums are lower bounds of the full sum, but' + chr(10) +
          '  the envelope makes the s = 2 (resp. s = 1) term dominant, so they are accurate).')

if __name__ == '__main__':
    part1()
    part2(c=1)
    part2(c=3)
