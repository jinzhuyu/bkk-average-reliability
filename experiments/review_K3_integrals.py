"""Referee checks for Theorem K3: Lemma E (d=3) symbolically, psi bounds, constants of part (b), Gamma integrals,
Bonferroni for degree-2 deficient vertices, the H/G1 union-bound exponents, and the sum over L.
usage: python experiments/review_K3_integrals.py  > results/review_K3_integrals.txt"""
import itertools, math
import sympy as sp
from scipy import integrate

p = sp.symbols('p', positive=True)
print('# review_K3_integrals')

# ---- Lemma E for d = 3: events I_a = {ab,a1,a2}, I_b = {ab,b1,b2}, J_ab = {a1,a2,b1,b2}
Ia, Ib, J = {'ab', 'a1', 'a2'}, {'ab', 'b1', 'b2'}, {'a1', 'a2', 'b1', 'b2'}
def P(*evs):
    U = set().union(*evs)
    return p ** len(U)
def cum(evs):
    # joint cumulant via partitions
    evs = list(evs)
    idx = list(range(len(evs)))
    tot = 0
    for part in sp.utilities.iterables.multiset_partitions(idx):
        k = len(part)
        term = (-1) ** (k - 1) * math.factorial(k - 1)
        for B in part:
            term *= P(*[evs[i] for i in B])
        tot += term
    return sp.expand(tot)
k1 = P(J)
k2 = cum([Ia, Ib]) + cum([Ia, J]) + cum([Ib, J])
k3 = cum([Ia, Ib, J])
psi = p**4*(1-p)**2 + 2*p**7*(1-p) - p**9*(1-2*p)
print('Lemma E (d=3): -k1(J) + k2 - k3 + psi =', sp.simplify(-k1 + k2 - k3 + psi))
print('psi series:', sp.series(psi, p, 0, 10))
vals = [float(psi.subs(p, x) / x**4) for x in [1e-6, 0.01, 0.1, 0.2, 0.3, 1/3]]
print('psi/p^4 at p in {1e-6,.01,.1,.2,.3,1/3}:', [round(v, 6) for v in vals], ' (need 0 <= . <= 1)')

# ---- constants in (b), large deficit
c = 6 * math.e**2 / (1 - math.exp(-1))
print(f'6e^2/(1-e^-1) = {c:.4f};  T0=426 -> T0/6 = {426/6:.3f} > it: {426/6 > c};  T=425/6 = {425/6:.3f}')
a3 = (3 - 2 * math.sqrt(2) - 0.01) / 2
g2 = math.ceil(34 / a3) + 2
print(f'alpha3 = {a3:.6f}, g2 = {g2}, alpha3*g2/2 = {a3*g2/2:.3f} (>=17), alpha3*(g2-1)/2 - 1 = {a3*(g2-1)/2-1:.3f} (>=16)')
print(f'g0 of S3 = 15/alpha3 + 1 = {15/a3+1:.2f} <= g2: {15/a3+1 <= g2}')
# threshold for 4e p+^{a3} <= p+^{a3/2}, i.e. p+ <= (4e)^{-2/a3}
pt = (4 * math.e) ** (-2 / a3)
print(f'4e p+^a3 <= p+^(a3/2) needs p+ <= (4e)^(-2/a3) = 10^{math.log10(pt):.1f};  n ~ 36 ln n / p+^3 ~ 10^{math.log10(36*math.log(1e165)/pt**3):.0f}')

# ---- Gamma integrals: int_0^inf n p^j e^{-n p^3} dp = (1/3) Gamma((j+1)/3) n^{1-(j+1)/3}
for n in [10**3, 10**6]:
    for j in [2, 3, 4, 6]:
        num = integrate.quad(lambda x: n * x**j * math.exp(-n * x**3), 0, 50 * n ** (-1/3), points=[n ** (-1/3)])[0]
        th = math.gamma((j + 1) / 3) / 3 * n ** (1 - (j + 1) / 3)
        print(f'n={n} j={j}: quad={num:.6e} formula={th:.6e}')
print('n * int p^2 e^{-np^3} = 1/3 exactly; this is the leading 1/(3n).')

# ---- Bonferroni for degree-2 vertices: |delta(u) cup delta(v)| >= 3, so P(I_u & I_v) <= p^3
print('Bonferroni: two degree-2 stars share <= 1 edge (simple graph) -> union >= 3; adjacent degree-2 pair: union = 3.')

# ---- e^{eps}-e^{-eps}(1-a) <= 3 eps + a for eps <= 1/3, a >= 0 ; e^{-eps} - e^{-x+eps+E} >= (1-e^{-x}) - 3(eps+E)
worst1 = max((math.exp(e) - math.exp(-e)) / e for e in [k / 3000 for k in range(1, 1001)])
print(f'max_(0<eps<=1/3) (e^eps - e^-eps)/eps = {worst1:.4f} (<= 3)')
worst2 = max((1 - math.exp(-x)) - 3 * (e) - (math.exp(-e) - math.exp(-x + e))
             for x in [k / 50 for k in range(0, 500)] for e in [k / 300 for k in range(0, 101)])
print(f'max over grid (x in [0,10), eps in [0,1/3]) of [(1-e^-x) - 3 eps] - [e^-eps - e^(-x+eps)] = {worst2:.4g} (<= 0 required)')

# ---- L sum vs paper bound
sL = p**2 + p**3 + 4*p**4 + 7*p**5 + 9*p**6
print('exact sum_L P(A) for G1 (from review_K3_series S3) = p^2+p^3+4p^4+7p^5+9p^6;',
      'p^2+p^3+40p^4 - sum_L >= 0 for p<=1/40:', all(float((p**2+p**3+40*p**4 - sL).subs(p, x)) >= 0 for x in [k/4000 for k in range(1, 101)]))
