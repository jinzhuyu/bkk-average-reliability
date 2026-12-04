# Sharp constant and structure of the best irregular graph (fixed d ≥ 4)

Status: **CORRECTED AND VERIFIED** (2026-12-04). An independent adversarial referee agent reviewed this file
(`reports/review_theorem_K.md`) and found no error affecting any conclusion. It made four exposition corrections (E1–E4) and three
corrections to the Remarks (E5–E7), all applied below and marked "corrected 2026-12-04". It also ran exact numerical checks with 0
violations. n₂(d) is not explicit: it inherits MNPS's K(3, 1/2).
Written 2026-12-04. Builds on the corrected proof of Theorem S (`reports/review_theorem_S.md` §3), whose notation, Lemmas 1, W,
E, C and the existence of H are used verbatim.

Notation. d ≥ 4 is fixed, m = nd/2, p = failure probability, Y(p) = np^d + mψ(p), p₊ = (3d(d+1) ln n/n)^{1/d}, p_* = n^{−1/d},
ε₁(p) = C_d n(p^{3d−4} + p^{2d}) (Lemma C). For a graph G: D⁻ = {deg < d}, T = Σ_v (d − deg v)⁺, k := |D⁻|.
A*_reg, A*_irr are the maxima of A over connected d-regular and connected irregular members of 𝒢_{n,m}.
o(·) and C are uniform over all graphs; they depend on d only.

## Theorem K

Let d ≥ 4. As n → ∞ with nd even:

(a) **Asymptotic near-optimality of high-girth regular expanders.** *(Heading corrected 2026-12-04: (a) does not say that all
regular graphs have similar reliability, only that none beats H by more than o(1/n).)* A*_reg = A(H) + O(n^{−1−η_d}), η_d := min(1/d, 1 − 3/d)/2 > 0, where H is
the high-girth expander of Theorem S. In particular every d-regular graph has A ≤ A(H) + o(1/n).

(b) **Penalty per deficient vertex.** Uniformly over irregular G ∈ 𝒢_{n,m}:
  * if every deficient vertex has degree d − 1, then A(H) − A(G) ≥ (min(k, 3) − o(1))/(dn);
  * if some vertex has degree ≤ d − 2, then A(H) − A(G) ≥ (3 − o(1))/(dn). If moreover T < T₀ (a constant defined below), the
    penalty is even ≥ c_d n^{−1+1/d} − o(1/n).

(c) **Construction.** Let u ∈ V(H), v ∈ N_H(u), x ∈ N_H(u) ∖ {v}, and G₁ := H − ux + vx (degrees: u ↦ d−1, v ↦ d+1). Then G₁
is simple and connected, and A(H) − A(G₁) ≤ (1 + o(1))/(dn).

**Corollary K1 (sharp constant).** n·Δ(n,d) → −1/d. That is, κ_d = 1/d for every d ≥ 4.

**Corollary K2 (structure).** For n ≥ n₂(d), every maximizer of A over the irregular members of 𝒢_{n,m} has degree sequence
(d−1)¹ dⁿ⁻² (d+1)¹, i.e. D(G) = Σ(deg − d)² = 2.

*Proof of the corollaries.* By (a), (b) and A*_reg ≥ A(H): A*_irr − A*_reg ≤ −(1 − o(1))/(dn). By (c) and (a):
A*_irr − A*_reg ≥ A(G₁) − A(H) − o(1/n) ≥ −(1 + o(1))/(dn). This gives K1. For K2: if an irregular G has T ≥ 2, either some
vertex has degree ≤ d − 2, or every deficient vertex has degree d − 1 and k = T ≥ 2. By (b), A(G) ≤ A(H) − (2 − o(1))/(dn)
< A(G₁) for large n. So every irregular maximizer has T = 1: exactly one vertex of degree d − 1, and since Σ_v(deg v − d) = 0, a
surplus of 1, i.e. exactly one vertex of degree d + 1. ∎

## Proof of (a)

Let G be d-regular. Lemma C with F = G, Q = V gives R_G ≤ P(no I/J event of G) ≤ e^{−Y+ε₁} on (0, p₊], and Lemma 1 gives
R_G ≤ n^{−3} on [p₊, 1]. For H, (L) of the Theorem S proof gives R_H ≥ e^{−Y−ε₁} − Cnp^{3d−4} − n^{−3} on (0, p₊]. Since
Y ≥ np^d and ε₁ ≤ 1/3 there,

  A(G) − A(H) ≤ ∫₀^{p₊} e^{−np^d}(e^{ε₁} − e^{−ε₁}) dp + ∫₀^{p₊} Cnp^{3d−4} dp + 2n^{−3}
             ≤ 3∫₀^∞ e^{−np^d}ε₁ dp + Cn p₊^{3d−3} + 2n^{−3}.

With t = np^d: ∫₀^∞ n p^j e^{−np^d} dp = (1/d)Γ((j+1)/d) n^{1−(j+1)/d}. For j = 3d − 4 this is O(n^{−2+3/d}), and for j = 2d it is
O(n^{−1−1/d}). Also n p₊^{3d−3} = O(n^{−2+3/d}(ln n)³). All are O(n^{−1−2η_d}(ln n)³) because d ≥ 4. Since A*_reg ≥ A(H)
(H is d-regular), (a) follows. ∎

## Proof of (b)

**Large deficit.** Theorem S's proof gives, uniformly in G (with τ ≥ T/(d(d−1))):

  A(H) − A(G) ≥ e^{−2}∫₀^{p_*}(1 − e^{−τp^{d−1}/2}) dp − O(n^{−1−2η_d}(ln n)³).

Use 1 − e^{−y} ≥ (1 − e^{−1}) min(y, 1). If τ ≤ 2n^{(d−1)/d}, the integral is ≥ (1 − e^{−1})τ/(2dn). Otherwise, by monotonicity in τ, it
is ≥ (1 − e^{−1})n^{(d−1)/d}/(dn). Put T₀ := ⌈6e²d(d−1)/(1 − e^{−1})⌉. Then every G with T ≥ T₀ has
A(H) − A(G) ≥ 3/(dn) − o(1/n).

**Bounded deficit, T < T₀.** Let V_far = {v : dist(v, D) ≥ 3} and E_far = E(G[V_far]). From the corrected Theorem S proof
(degree-sum argument): |V ∖ V_far| ≤ (2 + 2d²)T and |E ∖ E_far| ≤ C₁T. Every edge of a star δ(v), v ∈ D⁻, has an end in D. Every
edge of a far event (δ(w) for w ∈ V_far, or ∂e for e ∈ E_far) has an end in V_far, so it has an end at distance ≥ 3 from D,
and hence neither end in D *(corrected 2026-12-04, E1: the earlier text argued only about E_far, but the edge sets of far
events leave V_far)*. So the events {I_v : v ∈ D⁻} and the far family 𝓕_far = {I_w : w ∈ V_far} ∪ {J_e : e ∈ E_far}
use disjoint edge sets. A connected surviving graph avoids all of them. Hence

  R_G ≤ P(no I_v, v ∈ D⁻) · P(no event of 𝓕_far).

By Lemma C (Q = V_far, every vertex of degree d), on (0, p₊]:

  log P(no event of 𝓕_far) ≤ −|V_far|p^d − |E_far|ψ + ε₁ ≤ −Y + C₁T(p^d + 4p^{2d−2}) + ε₁.

*Case 1: some w has deg w ≤ d − 2.* Then P(no I_v, v ∈ D⁻) ≤ 1 − p^{deg w} ≤ exp(−p^{d−2}). Put x(p) := p^{d−2}.

*Case 2: every v ∈ D⁻ has degree d − 1.* By Bonferroni, P(∪_{v∈D⁻} I_v) ≥ Σ_v P(I_v) − Σ_{u<v} P(I_u ∩ I_v) ≥ kp^{d−1} − k²p^{2d−3},
because |δ(u) ∪ δ(v)| ≥ 2(d − 1) − 1. So P(no I_v) ≤ exp(−kp^{d−1} + k²p^{2d−3}). Put x(p) := kp^{d−1}.

In both cases, on (0, p₊], with E(p) := C₁T(p^d + 4p^{2d−2}) + T²p^{2d−3} (using k ≤ T),

  R_G ≤ exp(−Y − x + ε₁ + E).

From (L) of Theorem S, R_H ≥ e^{−Y−ε₁} − Cnp^{3d−4} − n^{−3}. For n large, ε₁ + E ≤ 1/3 on (0, p₊], so
e^{−ε₁} − e^{−x+ε₁+E} ≥ (1 − e^{−x}) − 3(ε₁ + E). Together with R_H − R_G ≥ −n^{−3} on [p₊, 1] (Lemma 1):

  A(H) − A(G) ≥ ∫₀^{p₊} e^{−Y}(1 − e^{−x}) dp − 3∫₀^∞ e^{−np^d}(ε₁ + E) dp − Cn p₊^{3d−3} − 2n^{−3}.

*Error terms.* ε₁ and the np^{3d−4} term are O(n^{−1−2η_d}(ln n)³), as in (a). For E, use the same Γ-integrals:
∫e^{−np^d}p^d = O(n^{−1−1/d}), ∫e^{−np^d}p^{2d−2} = O(n^{−2+1/d}) and ∫e^{−np^d}p^{2d−3} = O(n^{−2+2/d}). Each is o(1/n) for
d ≥ 3, with T < T₀ bounded.

*Main term, Case 2.* On (0, p₊]: ψ ≤ 4p^{2d−2}, so Y ≤ np^d + 2dnp^{2d−2} and e^{−Y} ≥ e^{−np^d}(1 − 2dnp^{2d−2}). Also
1 − e^{−x} ≥ x − x²/2, hence e^{−Y}(1 − e^{−x}) ≥ e^{−np^d}(x − x²/2 − 2dnp^{2d−2}x) *(product written out, E2)*. With t = np^d and t₊ = np₊^d = 3d(d+1) ln n:

  ∫₀^{p₊} kp^{d−1}e^{−np^d} dp = (k/(dn))(1 − e^{−t₊}) = (k/(dn))(1 − n^{−3d(d+1)}),
  ∫₀^∞ kp^{d−1}·2dnp^{2d−2}e^{−np^d} dp = (2k/n)·Γ(3 − 2/d)·n^{−1+2/d} = O(k n^{−2+2/d}),
  ∫₀^∞ (k²/2)p^{2d−2}e^{−np^d} dp = O(k² n^{−2+1/d}).

So the main term is ≥ (k − o(1))/(dn) ≥ (min(k,3) − o(1))/(dn).

*Main term, Case 1.* On [0, p_*] we have np^d ≤ 1 and mψ ≤ 2dn^{−1+2/d} ≤ 1 for n large, so e^{−Y} ≥ e^{−2}. Hence the main
term is ≥ e^{−2}(1 − e^{−1})∫₀^{p_*}p^{d−2} dp = c_d n^{−(d−1)/d}, using 1 − e^{−y} ≥ (1 − e^{−1})y for y ≤ 1.

For T < T₀ this proves both bullets of (b), since c_d n^{−1+1/d} ≥ 3/(dn) for large n. For T ≥ T₀ the large-deficit branch gives
≥ 3/(dn) − o(1/n), which also covers both bullets. ∎

## Proof of (c)

*G₁ is simple and connected, with girth ≥ g(H) − 1.* x ∉ N_H(v): otherwise u, v, x would form a triangle in H, contradicting
girth ≥ 4. G₁ is connected: u and x stay connected through u–v–x. A cycle of G₁ through vx is vx plus a v–x path P of H − ux.
If P avoids u, then P together with x–u–v is a cycle of H of length |P| + 2. If P passes through u, its subpath from u to x has
length ≤ |P| − 1 and does not use the deleted edge ux, so with ux it closes a cycle of H of length ≤ |P|. In both cases
|P| ≥ g(H) − 2, so every cycle through vx has length ≥ g(H) − 1. Cycles that avoid vx are cycles of H.

*Expansion.* For S ⊆ V, |∂_{G₁}S| ≥ |∂_H S| − 1 (only ux is removed; the bound −2 used below is weaker and still valid).

*One fixed H for (a)–(c)* (E3): choose H as in Theorem S, but with girth g(H) ≥ g₁ := ⌈(5d + 2)/α_d⌉ + 2. This is possible by the same argument: Bollobás–Wormald
for any fixed girth bound, plus Bordenave 2020, Thm 1, by a union bound.

*Lower bound for R_{G₁}.* If (G₁)_p is disconnected, a smallest component C has |C| ≤ n/2 and G₁[C] connected, and B_C occurs.
|C| = 1, 2 give I- and J-events of G₁. Let Q := V ∖ {u, v}. Every vertex of Q has degree d in G₁. Let 𝓕_Q := {I_w : w ∈ Q} ∪
{J_e : e ∈ E(G₁[Q])}, and let ℒ be the remaining I/J events of G₁: I_u, I_v, and J_e for the 2d − 1 edges e meeting {u, v} (bounded by 2d + 1 below, harmlessly).
Their probabilities are p^{d−1}, p^{d+1}, and ≤ p^{2d−3} (since |∂e| ≥ (d − 1) + d − 2).

Every event is increasing in the failure set, and {no event of 𝓕_Q} is decreasing. By Harris' inequality,
P(A ∩ {no event of 𝓕_Q}) ≤ P(A)P(no event of 𝓕_Q). So

  P(no I/J event of G₁) ≥ P(no event of 𝓕_Q)(1 − p^{d−1} − p^{d+1} − (2d + 1)p^{2d−3}).

Lemma C (F = G₁, Q as above, E_Q = E(G₁[Q])) gives P(no event of 𝓕_Q) ≥ exp(−|Q|p^d − |E_Q|ψ − ε₁) ≥ e^{−Y−ε₁}, because
|Q| ≤ n, |E_Q| ≤ m and ψ ≥ 0.

*Larger components.* For 3 ≤ |S| = j < g(G₁) with G₁[S] connected, G₁[S] is a tree. So |∂S| = Σ_{w∈S}deg w − 2(j − 1)
≥ (d − 2)j + 2 − [u ∈ S] ≥ (d − 2)j + 1. There are ≤ n(e(d+1))^j connected j-sets, and ≤ (e(d+1))^j of them contain u. For
j ≥ g(G₁) ≥ g₁ − 1, |∂S| ≥ α_d j − 2 ≥ 5d. For p ≤ p₊ and n large, e(d+1)p^{d−2} ≤ 1/2 and e(d+1)p₊^{α_d} ≤ 1/2. For j ≥ g(G₁) the terms n(e(d+1))^j p^{α_d j − 2} decrease
geometrically with ratio ≤ 1/2, so their sum is ≤ 2n(e(d+1))^{j₀}p^{α_d j₀ − 2} with j₀ = g(G₁) ≥ g₁ − 1. This is in turn ≤ the
value at j₀ = g₁ − 1, since the ratio is < 1 (E4). So

  Σ_{3≤j≤n/2} Σ_S p^{|∂S|} ≤ Cnp^{3d−4} + Cp^{3d−5} + 2n(e(d+1))^{g₁}p₊^{5d} ≤ Cnp^{3d−4} + Cp^{3d−5} + n^{−3}.

Hence, on (0, p₊],

  R_{G₁} ≥ e^{−Y−ε₁}(1 − p^{d−1} − p^{d+1} − (2d+1)p^{2d−3}) − Cnp^{3d−4} − Cp^{3d−5} − n^{−3}.

*Integration.* On (0, p₊], R_H ≤ e^{−Y+ε₁} (Lemma C, Q = V). On [p₊, 1], R_H ≤ n^{−3} (Lemma 1). Using e^{−Y} ≤ e^{−np^d}:

  A(H) − A(G₁) ≤ ∫₀^∞ e^{−np^d}[3ε₁ + p^{d−1} + p^{d+1} + (2d+1)p^{2d−3}] dp + C∫₀^{p₊}(np^{3d−4} + p^{3d−5}) dp + 2n^{−3}
              ≤ 1/(dn) + O(n^{−1−2η_d}(ln n)³ + n^{−1−2/d} + n^{−2+2/d} + (ln n/n)^{3−4/d}) = (1 + o(1))/(dn). ∎

## Remarks

1. **What is sharp.** The constant 1/d is exactly ∫₀^∞ p^{d−1}e^{−np^d} dp·n: one deficient vertex is isolated with probability
   p^{d−1} instead of p^d, and the integral is dominated by p ≍ n^{−1/d}, where the regular graph is connected with probability
   ≈ e^{−np^d}. The surplus vertex contributes O(n^{−1−2/d}) *(corrected, E5: was O(n^{−1−1/d}))* and the changed edge events O(n^{−2+2/d}).
2. **Rate.** The relative o(1) terms include O(n^{−1/d}), O(n^{−1+2/d}) and O(n^{−1+3/d}(ln n)^{3−3/d}), the last being the
   largest at d = 4 *(corrected, E6)*. The constants are not explicit, so these orders are heuristics for finite n, not bounds.
   The computed values n·Δ ∈ [−0.070, −0.051] at d = 4 (`results/delta_table.md`) are far from the limit −0.25.
   * *The leading term alone converges very slowly.* M_d(n) := n∫p^{d−1}e^{−Y} equals 0.221 at n = 44 and 0.249 at n = 10⁶ for
     d = 4; for d = 3 it is 0.224 at n = 44 and 0.332 at n = 10⁸ (`results/sharp_constant_model.md`).
   * *Exact evidence at larger n* (`results/sharp_constant_numerics_d3.md`, `_d4.md`). For cubic generalized Petersen graphs H up to
     n = 44, n·(A(H) − A(G₁)) increases along each family (members with shorter girth dip below the trend): 0.118 → 0.148 (girth 5) and 0.121 → 0.160 (girth 6).
     The exact isolation integral n∫p²R_H is within 3% of M₃(n) (0.229 vs 0.224 at n = 44).
   * *Caveat.* These test graphs have small pathwidth, which is what makes the exact computation feasible. That makes them poor
     expanders: arc cuts of size 2d occur Θ(n²) times. So they are outside the hypotheses on H, and they are evidence only. The
     circulants C_n(1,3) also contain many 4-cycles. For them n·iso even decreases slightly (0.192 → 0.189), and n·gap rises
     only slowly (0.072 at n = 40). C_n(2,5) rises faster (0.085 at n = 25 → 0.097 at n = 40).
   * So the data (n ≤ 12), with n·Δ ≈ −0.12 at d = 3, are consistent with the limit −1/d. *(E7: the earlier reference to a missing
     results file is replaced.)*
3. **d = 3.** The same statement is expected (κ₃ = 1/3, T = 1 structure). The proof does not transfer verbatim: for d = 3 the
   weight-5 clusters (ε₁'s np^{3d−4} = np⁵ term) integrate to Θ(1/n). One would redo (a)–(c) inside the S₃ framework, where those
   terms are put into Y exactly. *Update 2026-12-04:* done in `theory/cubic_sharp.md` (Theorem K₃, **VERIFIED**): n·Δ(n,3) → −1/3 and
   the T = 1 structure hold for large even n.
4. **Not covered.** (c) only says the best irregular graph is at most 1/(dn) worse than H. It does not identify *which* T = 1 graph is
   best. The data (`results/irregular_structure.md`) say: the best one is the best single endpoint relocation of the regular
   maximizer, and its deficient and surplus vertices are adjacent, except at (7,4) and (10,7). Heuristically adjacency saves one
   J-event of weight 2d − 3 (an O(n^{−2+2/d}) effect).
