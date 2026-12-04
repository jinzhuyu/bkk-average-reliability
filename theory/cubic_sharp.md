# Sharp constant and optimal irregular degree sequence for d = 3 (Theorem K₃)

Status: **VERIFIED** (independent adversarial referee, `reports/review_theorem_K3.md`, 2026-12-04: no fatal or substantive issue;
the eight minor exposition items M1–M8 have been applied below). Written 2026-12-04. This is the cubic counterpart of Theorem K
(`theory/sharp_constant.md`). It uses the corrected S₃ machinery of `reports/review_theorem_S3.md` (Lemma 0, Lemma W3, Lemma Y,
Lemma P, Lemma D), Lemma E and Lemma 1 of `theory/sparse_regime.md`, and MNPS Theorem 11.

## Notation

* 𝒢_{n,m}: connected **simple** graphs with n vertices and m edges. A(G) = ∫₀¹R_G(p)dp. A*_reg(n,3) and A*_irr(n,3) are the
  maxima of A over the cubic and over the irregular members of 𝒢_{n,3n/2} (M7).
* d = 3, n even, m = 3n/2, p = failure probability, q = 1 − p.
* ψ(p) = p⁴(1−p)² + 2p⁷(1−p) − p⁹(1−2p), with 0 ≤ ψ ≤ p⁴ on [0, 1/3].
* Y(p) := np³ + (3n/2)ψ(p) + 3np⁵ (cubic bookkeeping), p₊ := (36 ln n/n)^{1/3}, p_* := n^{−1/3}.
* For a graph G: D = {deg ≠ 3}, D⁻ = {deg < 3}, T = Σ_v (3 − deg v)⁺, k := |D⁻|.
* For S ⊆ V, B_S = {all edges of ∂S fail}. *Standard events* are I_w = B_{{w}}, J_e = B_e (e ∈ E), and B_P for P a connected
  3-vertex set inducing a path.
* C, c denote absolute constants. o(·) is uniform over all graphs considered.
* **The fixed comparison graph H.** α₃ := (3 − 2√2 − 0.01)/2 > 0 and g₂ := ⌈34/α₃⌉ + 2. For all large even n there is a cubic H on
  n vertices with girth ≥ g₂ and e(S, S^c) ≥ α₃|S| for all |S| ≤ n/2. Existence: Bollobás–Wormald (the girth of a random cubic
  graph is ≥ g₂ with probability bounded away from 0) and Bordenave 2020, Thm 1 (λ₂ ≤ 2√2 + 0.01 whp), combined by a union bound;
  see Theorem S. Since g₂ ≥ g₀ of Theorem S₃, H is admissible in Theorem S₃.

## Theorem K₃

As even n → ∞:

(a) **Asymptotic near-optimality of H among cubic graphs.** Every connected cubic G on n vertices has
    A(G) ≤ A(H) + O(n^{−4/3}(ln n)^{7/3}). Hence A*_reg(n,3) = A(H) + o(1/n).

(b) **Sharp deficiency penalty.** Uniformly over connected irregular G ∈ 𝒢_{n,3n/2}:
  * if every deficient vertex has degree 2: A(H) − A(G) ≥ (min(k, 3) − o(1))/(3n);
  * if some vertex has degree 1: A(H) − A(G) ≥ (3 − o(1))/(3n).

(c) **Matching construction.** Let u ∈ V(H), let v, x be two distinct neighbours of u, and G₁ := H − ux + vx, with degrees
    u ↦ 2 and v ↦ 4. Then G₁ is simple and connected, and A(H) − A(G₁) ≤ 1/(3n) + O(n^{−4/3}(ln n)^{7/3}).

**Corollary K₃1.** n·(A*_reg(n,3) − A*_irr(n,3)) → 1/3.

**Corollary K₃2.** For all large even n, every maximizer of A over the irregular members of 𝒢_{n,3n/2} has degree sequence
(2, 3, …, 3, 4).

*Proof of the corollaries.* A*_reg ≥ A(H), and (a) gives A*_reg ≤ A(H) + o(1/n). By (b), A*_irr ≤ A(H) − (1 − o(1))/(3n). By
(c), A*_irr ≥ A(G₁) ≥ A(H) − (1 + o(1))/(3n). This gives K₃1.

For K₃2, let G be irregular with T ≥ 2. Either some vertex has degree 1, or all deficient vertices have degree 2 and k = T ≥ 2.
In both cases (b) gives A(G) ≤ A(H) − (2 − o(1))/(3n) < A(G₁) for large n, so G is not an irregular maximizer. Hence every
irregular maximizer has T = 1: exactly one vertex of degree 2. Since Σ_v(deg v − 3) = 0, the total surplus is 1, so there is
exactly one vertex of degree 4. ∎

## Lemma C₃ (two-sided cubic cluster expansion on a locally cubic set)

Let F be a connected graph on n vertices with maximum degree ≤ 4 and girth ≥ 5. Let Q ⊆ V be a set of vertices all of degree 3
in F. Let 𝓕_Q be the standard events of F whose support lies in Q:
* I_w for w ∈ Q;
* J_e for e ∈ E_Q := E(F[Q]);
* B_P for the 3-vertex paths P of F[Q].

Put N_Q := Σ_{y∈Q} C(deg_{F[Q]} y, 2) and Y_Q := |Q|p³ + |E_Q|ψ + N_Q p⁵. There are absolute constants C, p₃ > 0 and n₃ such
that, for n ≥ n₃ and 0 < p ≤ p₃,

    |log P(no event of 𝓕_Q) + Y_Q| ≤ C n p⁶.

*Proof.* We follow the proof of Lemma P (`reports/review_theorem_S3.md`), with G_far replaced by F and 𝓕*_G by 𝓕_Q. Every step
uses only the degrees of support vertices, which are all 3, and the absence of short cycles.

(The proof uses that every support vertex has degree 3 in F, that F is connected, has maximum degree ≤ 4 and girth ≥ 5; all are
hypotheses (M3).)

1. *Distinct edge sets* (0.2). If S ≠ S' have size ≤ 3 < n/2, then ∂S Δ ∂S' = ∂(S Δ S') ≠ ∅, because F is connected. Since F has
   girth ≥ 5, every connected 3-set of F[Q] is an induced path. The weights are |∂S| = 3, 4, 5 respectively.
2. *Bounded dependency.* F has maximum degree ≤ 4, so each event depends on at most M' (absolute) others. Also |𝓕_Q| ≤ Cn, and
   ρ₄ ≤ 4(1 + M')p³ ≤ 1/2 for p ≤ p₃. Apply MNPS Theorem 11 with k = 3, ε = 1/2 and K = K(3, 1/2). This gives the two-sided bound
   |log P + κ₁ − κ₂ + κ₃| ≤ K(δ_{1,K} + Δ_{4,K}).
3. *Exact part* (P2). Singletons give −|Q|p³ − |E_Q|p⁴ − N_Q p⁵. There are no triangles, so the C(deg, 2) centred 2-paths at y are
   distinct induced paths. Edge-local clusters exist only for edges ab ∈ E_Q, since they need I_a, I_b and J_ab ∈ 𝓕_Q. For each of
   them, Lemma E (which uses only deg a = deg b = 3) turns −p⁴ plus the κ₂, κ₃ terms of {I_a, I_b, J_ab} into −ψ. Total: −Y_Q.
4. *Everything else has exponent ≥ 6.* Let a cluster be connected in the dependency graph, with U the union of its edge sets and W
   the union of its supports. W induces a connected subgraph of F: two dependent events share an edge of their boundaries, whose
   ends lie in the two supports or join them, and each support is connected (locality (0.3)) (M2). Every vertex of W has degree 3
   in F, so |∂W| = 3|W| − 2e(F[W]) whatever the outer endpoints are. Only the girth step of W3(b) is needed, not its |U| = 5
   enumeration: a non-edge-local cluster with |U| ≤ 5 forces a cycle of length ≤ 4 in F[W], which girth ≥ 5 excludes. So
   |U| ≥ 6. Its κ- and Δ-terms
   are ≤ 6K p⁶. All δ-terms have exponent ≥ |U| + 3 ≥ 6, and δ₁ ≤ 3n p⁶. There are ≤ Cn clusters of size ≤ K.

So |log P + Y_Q| ≤ C n p⁶. ∎

Remark. For F = H and Q = V we have Y_Q = Y, and this is the H-side expansion used in Theorem S₃.

## Proof of (a)

Let G be connected and cubic. Then D = ∅, V_far = V and G_far = G. Lemma P is stated for irregular G (and n ≥ 250), but its proof
never uses irregularity: it uses only the degree-3 structure of G_far and G_far-locality. So it applies to cubic G, including G
with short cycles, with D = ∅, V_far = V and Y_far = Y (M1; checked numerically for 30 cubic graphs with triangles and 4-cycles,
`results/review_K3_series.txt`). So it gives, for p ≤ p₂ (absolute),

    log P(no event of 𝓕*_G) ≤ −Y_far + C n p⁶ = −Y + C n p⁶,

because |V_far| = n, |E_far| = 3n/2 and N = 3n. Every event of 𝓕*_G implies disconnection (|S| ≤ 7 < n), so R_G ≤ e^{−Y+Cnp⁶}
on (0, p₊] for n large, since then p₊ ≤ p₂. By Lemma 1, R_G ≤ n^{−3} on [p₊, 1].

*Lower bound for R_H.* If H_p is disconnected, a smallest component S has |S| ≤ n/2, H[S] connected and B_S occurring. For
|S| ≤ 3 this is a standard event. For 4 ≤ |S| < g₂, H[S] is a tree and |∂S| = |S| + 2 ≥ 6. For |S| ≥ g₂, |∂S| ≥ α₃|S|. A vertex
lies in ≤ (3e)^j connected j-sets. So, with Lemma C₃ (F = H, Q = V), for p ≤ p₊ and n large:

    R_H ≥ e^{−Y−Cnp⁶} − Σ_{j≥4} n(3e)^j p^{j+2} − Σ_{j≥g₂} n(3e)^j p^{α₃j} ≥ e^{−Y−Cnp⁶} − C n p⁶ − n^{−3}.     (L₃)

For the last term (each summand increases with p, so it suffices to bound it at p₊ (M6)): 3e·p₊^{α₃} ≤ p₊^{α₃/2} for n large, so the sum is ≤ 2n p₊^{α₃g₂/2} ≤ 2n p₊^{17} ≤ n^{−3}.

*Integration.* On (0, p₊], ε := Cnp⁶ ≤ C(36 ln n)²/n ≤ 1/3 and Y ≥ np³. So

    A(G) − A(H) ≤ ∫₀^{p₊} e^{−np³}(e^{ε} − e^{−ε}) dp + ∫₀^{p₊} C n p⁶ dp + 2n^{−3}
               ≤ 3C∫₀^∞ n p⁶ e^{−np³} dp + C n p₊⁷ + 2n^{−3} = O(n^{−4/3}) + O(n^{−4/3}(ln n)^{7/3}).

Here ∫₀^∞ n p^j e^{−np³} dp = (1/3)Γ((j+1)/3) n^{1−(j+1)/3}, which is O(n^{−4/3}) for j = 6. ∎

## Proof of (b)

**Large deficit (T ≥ T₀ := 426).** (Any T₀ ≥ ⌈36e²/(1 − e^{−1})⌉ = 421 works, since then τ ≥ T₀/6 > 6e²/(1 − e^{−1}) ≈ 70.14; 426
leaves a small margin. M8, with the referee's arithmetic corrected: see the erratum in `reports/review_theorem_K3.md`.) The corrected proof of S₃ gives, uniformly in G, for p ≤ p₊ and n large,
log R_G ≤ −Y − τp²/2 + Cnp⁶ with τ ≥ max(1, T/6). With (L₃) and Lemma 1, as in the proof of S₃:

    A(H) − A(G) ≥ ∫₀^{p_*} e^{−Y}(1 − e^{−τp²/2}) dp − O(n^{−4/3}(ln n)^{7/3}).

On [0, p_*], Y ≤ 1 + 1.5n^{−1/3} + 3n^{−2/3} ≤ 2, so e^{−Y} ≥ e^{−2}. Use 1 − e^{−y} ≥ (1 − e^{−1})min(y, 1).
* If τ ≤ 2n^{2/3}, the integral is ≥ e^{−2}(1 − e^{−1})τ/(6n).
* Otherwise, by monotonicity in τ, it is ≥ e^{−2}(1 − e^{−1})n^{2/3}/(3n).

τ ≥ T/6 ≥ 71 > 6e²/(1 − e^{−1}), so in both cases A(H) − A(G) ≥ 1/n − o(1/n) = (3 − o(1))/(3n).

**Bounded deficit (T < T₀).** Let V_far, E_far, 𝓕*_G be as in S₃. Every edge of a star δ(v), v ∈ D⁻, has an end in D. Every edge
of ∂S, S ⊆ V_far, has an end in S, at distance ≥ 3 from D, and its other end is at distance ≥ 2 from D. So neither end is in D.
Hence {I_v : v ∈ D⁻} and 𝓕*_G use disjoint edge sets, and

    R_G ≤ P(no I_v, v ∈ D⁻) · P(no event of 𝓕*_G).

Lemma P and Lemma Y give log P(no event of 𝓕*_G) ≤ −Y_far + Cnp⁶ ≤ −Y + 60T(p³ + p⁴ + p⁵) + Cnp⁶ for p ≤ min(p₂, 1/3).

*Case 1: some w has degree 1.* P(no I_v) ≤ 1 − p ≤ e^{−p}. Put x := p.

*Case 2: all deficient vertices have degree 2.* For u ≠ v in D⁻, |δ(u) ∪ δ(v)| ≥ 2 + 2 − 1 = 3. By Bonferroni,
P(∪ I_v) ≥ kp² − C(k,2)p³, so P(no I_v) ≤ exp(−kp² + k²p³). Put x := kp².

In both cases, with E(p) := 60T(p³ + p⁴ + p⁵) + T²p³ and ε := Cnp⁶, we get R_G ≤ exp(−Y − x + ε + E) on (0, p₊]. With (L₃),
R_H ≥ e^{−Y−ε} − Cnp⁶ − n^{−3}. For n large, ε + E ≤ 1/3 on (0, p₊], so e^{−ε} − e^{−x+ε+E} ≥ (1 − e^{−x}) − 3(ε + E). Hence

    A(H) − A(G) ≥ ∫₀^{p₊} e^{−Y}(1 − e^{−x}) dp − 3∫₀^∞ e^{−np³}(ε + E) dp − ∫₀^{p₊} C n p⁶ dp − 2n^{−3}.

*Errors.* ∫e^{−np³}np⁶ = O(n^{−4/3}). ∫e^{−np³}p³ = O(n^{−4/3}), and ∫e^{−np³}p⁴, ∫e^{−np³}p⁵ are smaller. With T < T₀ fixed,
the error terms are O(n^{−4/3}(ln n)^{7/3}).

*Main term, Case 2.* On (0, p₊]: Y ≤ np³ + 1.5np⁴ + 3np⁵, so e^{−Y} ≥ e^{−np³}(1 − 1.5np⁴ − 3np⁵). Also 1 − e^{−x} ≥ x − x²/2. So

    ∫₀^{p₊} e^{−Y}(1 − e^{−x}) ≥ ∫₀^{p₊} kp²e^{−np³} − ∫₀^∞ kp²(1.5np⁴ + 3np⁵)e^{−np³} − ∫₀^∞ (k²/2)p⁴e^{−np³}
                               = (k/(3n))(1 − n^{−36}) − O(k n^{−4/3}) − O(k² n^{−5/3}).

So A(H) − A(G) ≥ (k − o(1))/(3n).

*Main term, Case 1.* On [0, p_*], e^{−Y} ≥ e^{−2} and 1 − e^{−p} ≥ (1 − e^{−1})p, so the main term is
≥ e^{−2}(1 − e^{−1})p_*²/2 = c n^{−2/3}, which is ≫ 1/n.

Both bullets of (b) follow, for T < T₀ and for T ≥ T₀. ∎

## Proof of (c)

*G₁.* Let w be the third neighbour of u in H (besides v and x). Then x ∉ N_H(v), since u, v, x would otherwise form a triangle.
G₁ is simple. It is connected, because u and x remain joined through u–v–x. As in Theorem K(c), every cycle of G₁ through vx
has length ≥ g(H) − 1: a v–x path of H − ux has length ≥ g(H) − 2. So girth(G₁) ≥ g₂ − 1 ≥ 5. Also
|∂_{G₁}S| ≥ |∂_H S| − 1 for every S, and Δ(G₁) = 4. Degrees: u: 2 (neighbours v, w); v: 4 (neighbours u, x and its two other
H-neighbours y₁, y₂); every other vertex: 3.

*Standard events of G₁.* If (G₁)_p is disconnected, a smallest component S has |S| ≤ n/2 and G₁[S] connected, and B_S occurs.
For |S| ≤ 3, B_S is a standard event of G₁: a single vertex, an edge, or a connected 3-set, which is an induced path because the
girth is ≥ 5. Split the standard events into two families:
* 𝓕_Q, those with support in Q := V ∖ {u, v}, where all degrees are 3;
* ℒ, those whose support meets {u, v}.

The events of ℒ and their probabilities (|∂S| = Σ_{S}deg − 2e(S)):
* I_u: p² (the only event of order p²). I_v: p⁴.
* J_uv: |∂| = 2 + 4 − 2 = 4. J_uw: 2 + 3 − 2 = 3. J_vz for z ∈ {x, y₁, y₂}: 4 + 3 − 2 = 5.
* B_P with u ∈ P: P = {w,u,v}: 2+3+4−4 = 5; P = {u,w,z}: 2+3+3−4 = 4; P = {u,v,z}: 2+4+3−4 = 5.
* B_P with v ∈ P, u ∉ P: 4 + 3 + 3 − 4 = 6.

Here y₁, y₂ ≠ w (girth ≥ 5). Counting with multiplicities, |ℒ| = 22 and exactly Σ_{A∈ℒ} P(A) = p² + p³ + 4p⁴ + 7p⁵ + 9p⁶ (M4;
referee's exact count). In particular Σ_{A∈ℒ} P(A) ≤ p² + 2p³ for p ≤ 1/40. Every event is increasing in the failure set, and
{no event of 𝓕_Q} is decreasing. By Harris' inequality, P(A ∩ {no 𝓕_Q event}) ≤ P(A)·P(no 𝓕_Q event) for each A ∈ ℒ, so

    P(no standard event of G₁) ≥ P(no event of 𝓕_Q)·(1 − p² − 2p³).

Lemma C₃ applies with F = G₁ (connected, Δ = 4, girth ≥ 5) and this Q. Here Y_Q ≤ Y because |Q| ≤ n, |E_Q| ≤ 3n/2,
N_Q ≤ 3|Q| ≤ 3n and ψ ≥ 0. So P(no event of 𝓕_Q) ≥ e^{−Y−Cnp⁶}.

*Larger components, 4 ≤ |S| ≤ n/2.* A vertex lies in ≤ (4e)^j connected j-sets of G₁.
* For j = |S| < girth(G₁), G₁[S] is a tree. So |∂S| = Σ_{S}deg − 2(j − 1) ≥ 3j − [u∈S] − 2j + 2 = j + 2 − [u∈S].
  * Sets avoiding u: weight ≥ j + 2 ≥ 6, contributing ≤ Σ_{j≥4} n(4e)^j p^{j+2} ≤ 2n(4e)⁴p⁶.
  * Sets containing u: weight ≥ j + 1 ≥ 5, and there are ≤ (4e)^j of them. They contribute ≤ 2(4e)⁴p⁵.
  * Both bounds use 4ep ≤ 1/2.
* For j ≥ girth(G₁) ≥ g₂ − 1: |∂_{G₁}S| ≥ α₃j − 1. Each summand increases with p (M6). Since 4e·p₊^{α₃} ≤ p₊^{α₃/2} for n large, the sum over j ≥ g₂ − 1 is
  ≤ 2n p₊^{α₃(g₂−1)/2 − 1} ≤ 2n p₊^{16} ≤ n^{−3}.

Hence, on (0, p₊],

    R_{G₁} ≥ e^{−Y−Cnp⁶}(1 − p² − 2p³) − Cnp⁶ − Cp⁵ − n^{−3}.

*Upper bound for R_H.* By (a) applied to G = H: R_H ≤ e^{−Y+Cnp⁶} on (0, p₊], and R_H ≤ n^{−3} on [p₊, 1].

*Integration.* With ε = Cnp⁶ ≤ 1/3, we have e^{ε} − e^{−ε}(1 − a) ≤ 3ε + a. So

    A(H) − A(G₁) ≤ ∫₀^∞ e^{−np³}(3Cnp⁶ + p² + 2p³) dp + ∫₀^{p₊}(Cnp⁶ + Cp⁵) dp + 2n^{−3}
                 ≤ 1/(3n) + O(n^{−4/3}) + O(n^{−4/3}(ln n)^{7/3}) + O((ln n/n)²) = 1/(3n) + o(1/n). ∎

## Remarks

1. **Where d = 3 differs from d ≥ 4.** The weight-5 clusters are Θ(1/n) after integration, so they cannot be errors. They are
   kept exactly:
   * in Y, through the path term 3np⁵ and the p⁵ part of ψ;
   * in G, through Lemma P (defects are net penalties);
   * in H and in the far part of G₁, through Lemma C₃.

   After this, every error is O(np⁶) or O(p⁵) and integrates to o(1/n). The weight-6 clusters (O(n) of them) give
   O(n·n^{−7/3}) = O(n^{−4/3}).
2. **Exceptional events after relocation.** The only exceptional event of order below p³ is I_u (p²). J_uw is exactly of order
   p³ (u has degree 2), and all others are O(p⁴) or smaller. They enter only through Harris' inequality, as a factor
   1 − O(p²), and contribute exactly the leading 1/(3n) plus O(n^{−4/3}).
3. **Thresholds.** n₀ is not explicit. It inherits MNPS's K(3, 1/2), the constant p₂ of Lemma P, and the girth bound g₂ = 423 used
   for the existence of H. The requirement 4e·p₊^{α₃} ≤ p₊^{α₃/2} alone needs n ≳ 10^80, so n₀ is astronomical (M5).
