"""Referee arithmetic / inequality checks for theory/fixed_degree_proof.md.

 1. Lemma 2.1 identity  -P(J) + kappa2 - kappa3 = -psi  (sympy, symbolic d via several d), psi bounds.
 2. (I5) three inequalities on a grid, and the proof's auxiliary claim e^y <= 1 + 1.2 y (checked on [0, 2/3]).
 3. alpha_d, g_d, alpha_d g_d / 2 >= 9d+2, alpha_d (g_d - 1)/2 >= 9d+2, T0(d).
 4. Lambda_d inequality (2+2d^2) + 4(2d+2d^3) <= 10d + 10d^3.
 5. Thresholds: smallest p (and n) with e(d+1) p^{alpha/2} <= 1/2 and e d p^{alpha/2} <= 1/2, d = 3 (Remark 2).
 6. Lemma 4.5 local counting by brute force on random graphs with |D| small: |V\\Vfar| <= 20T, |E\\Efar| <= 60T, 3n-N <= 108T.
"""
import math, random
import sympy as sp
import networkx as nx

out = []
P = sp.symbols('p', positive=True)

# 1. Lemma 2.1
for d in range(3, 9):
    pa, pb, pj = P**d, P**d, P**(2*d - 2)
    pab = P**(2*d - 1)
    k2 = (pab - pa*pb) + 2*(pab - pa*pj)
    k3 = pab - (pab*pj + pab*pb + pab*pa) + 2*pa*pb*pj
    psi = P**(2*d-2)*(1-P)**2 + 2*P**(3*d-2)*(1-P) - P**(4*d-3)*(1-2*P)
    ok = sp.expand(-pj + k2 - k3 + psi) == 0
    f = sp.lambdify(P, psi)
    grid = [i/3000 for i in range(1, 1001)]
    lo = min(f(x) for x in grid); hi = max(f(x)/(4*x**(2*d-2)) for x in grid)
    extra = ''
    if d == 3:
        extra = ' max psi/p^4 on (0,1/3] = %.6f' % max(f(x)/x**4 for x in grid)
    out.append('Lemma 2.1 d=%d identity %s; min psi on (0,1/3] = %.3e (>=0: %s); max psi/(4p^{2d-2}) = %.4f%s'
               % (d, ok, lo, lo >= 0, hi, extra))

# 2. (I5)
worst = [-1e9, -1e9, -1e9]
N = 60
for i in range(N + 1):
    ep = i/(3*N)
    for j in range(N + 1):
        E = j/(3*N)
        for x in [k/10 for k in range(0, 101)] + [20, 50]:
            for a in [k/20 for k in range(21)]:
                v1 = (math.exp(ep) - math.exp(-ep)) - 3*ep
                v2 = ((1 - math.exp(-x)) - 3*(ep + E)) - (math.exp(-ep) - math.exp(-x + ep + E))
                v3 = (math.exp(ep) - math.exp(-ep)*(1 - a)) - (3*ep + a)
                worst = [max(worst[0], v1), max(worst[1], v2), max(worst[2], v3)]
out.append('(I5) max violations (should be <= 0): %s' % ['%.3e' % w for w in worst])
yy = [k/3000 for k in range(0, 2001)]
bad = [y for y in yy if math.exp(y) > 1 + 1.2*y + 1e-15]
out.append('(I5) proof claim e^y <= 1+1.2y: holds on [0,1/3]: %s; first failure y = %s (proof applies it to y = eps\'+E <= 2/3)'
           % (all(math.exp(y) <= 1 + 1.2*y for y in yy if y <= 1/3), bad[0] if bad else None))
out.append('(I5) e^{2/3} = %.4f vs 1+1.2*(2/3) = %.4f; (e^{2/3}-1)/(2/3) = %.4f' % (math.exp(2/3), 1.8, (math.exp(2/3)-1)*1.5))

# 3. constants
for d in range(3, 9):
    al = (d - 2*math.sqrt(d-1) - 0.01)/2
    g = math.ceil((18*d + 4)/al) + 2
    T0 = math.ceil(6*math.e**2*d*(d-1)/(1 - math.exp(-1)))
    out.append('d=%d alpha=%.6f g_d=%d alpha*g/2=%.3f (>= %d: %s) alpha*(g-1)/2=%.3f (>= %d: %s) T0=%d'
               % (d, al, g, al*g/2, 9*d+2, al*g/2 >= 9*d+2, al*(g-1)/2, 9*d+2, al*(g-1)/2 >= 9*d+2, T0))
# T0(3)
x = 36*math.e**2/(1 - math.exp(-1))
out.append('T0(3): 36e^2/(1-1/e) = %.4f -> ceil %d' % (x, math.ceil(x)))

# 4. Lambda_d
out.append('Lambda_d inequality holds for d=3..50: %s' % all((2+2*d*d) + 4*(2*d+2*d**3) <= 10*d + 10*d**3 for d in range(3, 51)))

# 5. thresholds (d = 3)
d = 3
al = (d - 2*math.sqrt(d-1) - 0.01)/2
for name, c in [('e(d+1) p^{a/2} <= 1/2 (Prop 7.1)', math.e*(d+1)*2), ('e d p^{a/2} <= 1/2 (Thm 5.2 L)', math.e*d*2),
                ('4e p^{a/2} <= 1 (cubic_sharp)', 4*math.e)]:
    log10p = -math.log10(c)/(al/2)
    # p_+^3 = 36 ln n / n  -> solve n
    target = 3*log10p  # log10 of 36 ln n / n
    lo, hi = 1.0, 400.0
    for _ in range(200):
        mid = (lo + hi)/2
        n_ln = mid*math.log(10)
        val = math.log10(36*n_ln) - mid
        if val > target: lo = mid
        else: hi = mid
    out.append('threshold %-36s p_+ <= 10^%.2f  =>  n >= 10^%.1f' % (name, log10p, hi))

# 6. Lemma 4.5 brute force
rng = random.Random(3)
worst = 0.0
cnt = 0
for t in range(400):
    n = rng.randint(60, 140)
    if n % 2: n += 1
    G = nx.random_regular_graph(3, n, seed=rng.randrange(10**9))
    # perturb: move a few edge ends to create deficiency/surplus while staying connected and simple
    for _ in range(rng.randint(1, 4)):
        u = rng.choice(list(G.nodes)); nb = list(G[u])
        if len(nb) < 2: continue
        x = rng.choice(nb); v = rng.choice([y for y in G.nodes if y != x and not G.has_edge(x, y)])
        G.remove_edge(u, x); G.add_edge(v, x)
    if not nx.is_connected(G): continue
    D = [v for v in G if G.degree(v) != 3]
    T = sum(max(0, 3 - G.degree(v)) for v in G)
    if T == 0: continue
    dist = nx.multi_source_dijkstra_path_length(G, D)
    Vfar = {v for v in G if dist[v] >= 3}
    Efar = G.subgraph(Vfar).number_of_edges()
    Nn = sum(math.comb(G.subgraph(Vfar).degree(y), 2) for y in Vfar)
    r = max((n - len(Vfar))/(20*T), (1.5*n - Efar)/(60*T), (3*n - Nn)/(108*T))
    worst = max(worst, r); cnt += 1
out.append('Lemma 4.5: %d perturbed cubic graphs, max ratio of (|V-Vfar|/20T, |E-Efar|/60T, (3n-N)/108T) = %.3f (<= 1 required)'
           % (cnt, worst))

print('\n'.join(out))
