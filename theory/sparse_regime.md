# Sparse regime: fixed d, n → ∞

Status legend as in `PROOF_STATUS.md`. Theorems S and S₃ are **CORRECTED AND VERIFIED** (2026-12-03). Each was refereed by an
independent adversarial agent working from this file alone (`reports/review_theorem_S.md`, `reports/review_theorem_S3.md`). The
referees found the errors listed in `FAILED_APPROACHES.md` §E. The corrections are applied below and marked
"corrected 2026-12-03". The proofs rely on the published results cited (**MNPS** below; Bollobás–Wormald cycle counts; Bordenave
2020, Thm 1). "Verified" means checked by an independent referee agent, not by a human expert or a journal.

Notation. p = edge *failure* probability. G_p is the surviving graph. For S ⊂ V, ∂S is the set of edges with exactly one end in S,
and B_S := {every edge of ∂S fails}. Write I_v := B_{{v}} (v isolated) and J_{uv} := B_{{u,v}} for uv ∈ E.
For ∅ ≠ S ≠ V, B_S implies that G_p is disconnected. For irregular G with m = nd/2 edges, T(G) := Σ_v (d − deg v)^+ = Σ_v (deg v − d)^+ ≥ 1
is the total deficiency, D := {v : deg v ≠ d}, and D⁻ := {v : deg v < d}.

## 0. Motivation: the gap is an isolation effect [empirical]

At fixed d the critical window is p ≈ n^{−1/d}: R ≈ exp(−Σ_v p^{deg v}). By majorization and convexity of x ↦ p^x, every irregular
degree sequence with sum nd satisfies Σ_v p^{deg v} − n p^d ≥ T p^{d−1}(1−p)². This is a *first-order* excess (in the dense regime the
analogous excess is second order, which is why the methods differ).
`experiments/isolation_model.py` (`results/isolation_model.md`) compares the exact gap Δ(n,d) with the model
∫ R_reg(p)(e^{−p^{d−1}(1−p)²} − 1) dp, using the exact R of the regular maximizer. Over all 19 computed pairs with d ≥ 3, exact/model
is between 1.03 and 1.38. So vertex isolation alone explains 73–97% of every gap, and the remainder has the same sign.

## 1. Main result

**Theorem S [CORRECTED AND VERIFIED — independent referee report `reports/review_theorem_S.md`, 2026-12-03].** Fix d ≥ 4. There is n_0(d) such that for every n ≥ n_0(d) with nd even, every connected irregular
G ∈ 𝒢_{n,nd/2} satisfies

    A(G) ≤ A(H) − 1/(40 e² d n)

for a fixed d-regular graph H = H_n (any d-regular graph with girth ≥ g_0(d) and edge expansion ≥ α_d, which exists for all large n).
In particular **the strong conjecture holds for (n, d) whenever d ≥ 4 is fixed and n ≥ n_0(d)**, and Δ(n,d) ≤ −c_d/n.

Together with Theorem S₃ (§5, d = 3), d = 2 and Theorem D\* (`dense_regime.md`), the conjecture holds for every fixed d and for every fixed co-degree n − 1 − d,
once n is large. Still open: d and n − d both growing, and the finite range below n_0.

**Cited tools.**
* **MNPS** = Mousset, Noever, Panagiotou, Samotij, *On the probability of nonexistence in binomial subsets*, Ann. Probab. 48 (2020)
  493–525, arXiv:1711.06216 v2, **Theorem 11** (statement checked verbatim). Let Ω be finite, let Ω_p contain each ω independently
  with probability p_ω ∈ (0,1), and let γ_1, …, γ_N ⊂ Ω with X_i = 1[γ_i ⊆ Ω_p]. For every k and ε > 0 there is K = K(k, ε) such that
  if ρ_{k+1} ≤ 1 − ε, then |log P[X = 0] + κ_1 − κ_2 + ⋯ + (−1)^{k+1}κ_k| ≤ K(δ_{1,K} + Δ_{k+1,K}). Here:
  * κ_j is the sum of joint cumulants over connected j-sets of the dependency graph (i ~ j iff γ_i ∩ γ_j ≠ ∅);
  * Δ_j is the sum over connected j-sets V of P[all X_i = 1, i ∈ V];
  * δ_j is the same sum with each term multiplied by max_{i∈V} E X_i;
  * δ_{1,K} = Σ_{j=1}^K δ_j and Δ_{k+1,K} = Σ_{j=k+1}^K Δ_j;
  * ρ_{k+1} = max over V with |V| ≤ k+1 of P[some X_i = 1, i ∈ V ∪ ∂V].
  We use k = 3, ε = 1/2, Ω = E(G), and Ω_p = the set of failed edges.
* Random d-regular graphs (d ≥ 3). For fixed g, P(girth ≥ g) → exp(−Σ_{k=3}^{g−1}(d−1)^k/(2k)) > 0 (Bollobás 1980; Wormald 1981).
  Whp λ_2 ≤ 2√(d−1) + 0.01 (Bordenave, Ann. Sci. ÉNS 2020, Thm 1: uniform simple d-regular graphs, d ≥ 3, nd even; corrected 2026-12-03 from "Friedman 2008", whose theorem is not stated for this model). Girth and λ_2 are combined by a union bound, not by conditioning. Hence e(S, S^c) ≥ (d − λ_2)|S||S^c|/n ≥ α_d|S| for |S| ≤ n/2, with α_d := (d − 2√(d−1) − 0.01)/2 > 0.
  So for all large n with nd even there is a d-regular H with girth ≥ g_0 and expansion ≥ α_d.

## 2. Lemmas

**Lemma 1 (tail).** Let p_+ := (3d(d+1) ln n / n)^{1/d}. For every connected G on n ≥ 3 vertices with average degree d and every
p ≥ p_+: R_G(p) ≤ n^{−3}.
*Proof.* If k vertices have degree ≥ d+1, then nd ≥ k(d+1) + (n−k), so k ≤ n(d−1)/d, and ≥ n/d vertices have degree ≤ d. A greedy
independent set among them has size ≥ n/(d(d+1)). Its isolation events use disjoint edge sets, so
R ≤ (1 − p^d)^{n/(d(d+1))} ≤ exp(−np^d/(d(d+1))) ≤ n^{−3}. ∎

**Lemma W (weights of non-local clusters).** Let F be a graph and Q a set of vertices all of degree d ≥ 4 in F. Consider the events
I_v (v ∈ Q) and J_{uv} (u, v ∈ Q, uv ∈ E(F)). Call a set 𝒱 of these events *edge-local* if 𝒱 ⊆ {I_u, I_v, J_{uv}} for a single edge uv.
If 𝒱 consists of **at least two distinct events**, is connected in the dependency graph and is not edge-local, then
|∪_{A∈𝒱} E_A| ≥ 3d − 4. *(Restriction made explicit 2026-12-04. Singletons are κ₁-terms and are treated exactly in Lemma C.)*
*Proof.* Since 𝒱 is connected in the dependency graph, it can be built from one event by repeatedly adding an event dependent on one already present. The support union starts with ≤ 2 vertices and, as 𝒱 is not edge-local, ends with ≥ 3 (shown below), so the following moment exists. Consider the first moment at which the union of supports ({v} for I_v,
{u,v} for J_{uv}) has ≥ 3 vertices. Before that, the support is ⊆ {u,v} with uv ∈ E, so the union of edge sets contains ∂{u,v}
or δ(u) ∪ δ(v), or the support is a single vertex u and the union is δ(u). The added event A gives:
* A = I_w, w ∉ {u,v}: ∂{u,v} ∪ δ(w) has ≥ (2d−2) + d − 2 edges, and δ(u)∪δ(v)∪δ(w) has ≥ 3d − 3.
* A = J_{uy}, y ∉ {u,v}: the union contains ∂{u,y} ∪ δ(v) (uv ∈ ∂{u,y}), which has ≥ (2d−2) + (d−2) edges.
* A = J_{xy} disjoint from {u,v}: |∂{x,y} ∪ ∂{u,v}| ≥ 2(2d−2) − 4 = 4d − 8 ≥ 3d − 4 for d ≥ 4.
* From the support {u}: A = J_{vw}, u ∉ {v,w}: |δ(u) ∪ ∂{v,w}| ≥ d + 2d − 2 − 2.
Unions only grow, so the bound persists. ∎

**Lemma E (edge-local cumulants).** For uv ∈ E with deg u = deg v = d, the events I_u, I_v, J_{uv} have probabilities p^d, p^d, p^{2d−2}.
Every intersection of two or three of them has probability p^{2d−1}. Their cumulant contributions are:
* κ_2: 3p^{2d−1} − p^{2d} − 2p^{3d−2};
* κ_3: p^{2d−1} − 2p^{3d−1} − p^{4d−3} + 2p^{4d−2}.
Hence −κ_1 + κ_2 − κ_3 restricted to J_{uv} and the edge-local pairs and triple equals −ψ(p), where

    ψ(p) := p^{2d−2}(1−p)² + 2p^{3d−2}(1−p) − p^{4d−3}(1−2p)   (> 0 for p ≤ 1/3).

(The bookkeeping was checked against brute force on the (12,3) maximizers: `experiments/check_cumulants.py`. At p = 0.05, log P(no I/J
event) = −0.001601 and −κ_1 + κ_2 − κ_3 = −0.001601.)

**Lemma C (cluster expansion of a locally d-regular family).** Let 𝓕 = {I_v : v ∈ Q} ∪ {J_e : e ∈ E_Q}, where E_Q is a set of edges with
both ends in Q, and every vertex of Q has degree d ≥ 4. Then for p ≤ p_+ and n ≥ n_1(d):

    | log P(no event of 𝓕) + |Q| p^d + |E_Q| ψ(p) | ≤ C_d n (p^{3d−4} + p^{2d}),

where E_Q must contain every edge with both ends in Q (as in both applications). (An earlier version carried a term Ξ_0 for omitted edges; it is never used and was removed.)
*Proof.* Each event depends on ≤ M := 4d² others. So ρ_4 ≤ 4(1+M)p^d ≤ 1/2 for p ≤ p_+ and n large, and MNPS (k = 3, ε = 1/2) applies.
Split κ_1, κ_2, κ_3 into edge-local parts (Lemma E) and the rest. Every non-edge-local connected set of ≤ K events has union ≥ 3d − 4
(Lemma W). Its joint cumulant is bounded by 6·p^{3d−4} (each product of moments over a partition is ≤ p^{|∪E|}), and there are
≤ (|Q| + |E_Q|)(eM)^K ≤ C n such sets. Every connected set of ≥ 4 events is non-edge-local, which bounds Δ_{4,K}. Finally
δ_1 ≤ 2np^{2d} and δ_j ≤ p^d Δ_j ≤ C n p^{3d−1} for j ≥ 2. ∎

## 3. Proof of Theorem S

Let Y(p) := n p^d + (nd/2) ψ(p), and ε_1(p) := C_d n (p^{3d−4} + p^{2d}).

**Upper bound for G.** Let V_far := {v : dist(v, D) ≥ 3} and E_far := E(G[V_far]). Every vertex of V_far and every neighbour of one has
degree d. Counting N_2[D]:

    |V ∖ V_far| ≤ |D| + d Σ_{v∈D} deg v ≤ (2 + 2d²) T,   |E ∖ E_far| ≤ d |V ∖ V_far| ≤ C_1 T,   C_1 := 2d + 2d³.

This uses three facts. A vertex at distance 2 from D is reached through a neighbour w ∉ D, which has degree d. Next,
Σ_{v∈D} deg v = d|D|, because Σ_v (deg v − d) = 0. Finally, |D| ≤ 2T. For the edge count: every vertex of V ∖ V_far outside D has degree d, so Σ_{v∉V_far} deg v = d|D| + d(|V∖V_far| − |D|) = d|V∖V_far|, and every edge outside E_far has an end outside V_far. None of this uses a bound on the maximum degree. Deficient vertices have degree ≤ d − 1, so a greedy independent set I* ⊆ D⁻ has
|I*| ≥ |D⁻|/d ≥ T/(d(d−1)), and |I*| ≥ 1. The stars of the vertices of I* are pairwise disjoint and disjoint from every edge set in
𝓕_far := {I_v : v ∈ V_far} ∪ {J_e : e ∈ E_far}, because those edges are at distance ≥ 2 from D. Hence

    R_G ≤ ∏_{v∈I*}(1 − p^{deg v}) · P(no event of 𝓕_far),
    log R_G ≤ −τ p^{d−1} − |V_far| p^d − |E_far| ψ + ε_1 ≤ −Y − τp^{d−1} + C_1 T (p^d + 4p^{2d−2}) + ε_1,

with τ := max(1, T/(d(d−1))). Here ψ ≤ 4p^{2d−2}, and Lemma C is applied with Q = V_far and E_Q = E_far.
For p ≤ p_1(d) := 1/(10 C_1 d²), the T-term is ≤ 5C_1 T p^d ≤ τ p^{d−1}/2, because τ ≥ T/d². For large n, p_+ ≤ p_1. So, for every
irregular G (no restriction on T) and every p ≤ p_+,

    log R_G ≤ −Y − (τ/2) p^{d−1} + ε_1.                                                        (U)

**Lower bound for H.** H is d-regular with girth ≥ g_0 := 5d/α_d + 1 and expansion ≥ α_d. If H_p is disconnected, some component C has
|C| ≤ n/2, is connected in H, and has ∂C failed. So

    R_H ≥ P(no event of 𝓕_H) − Σ_{S: H[S] conn., 3 ≤ |S| ≤ n/2} p^{|∂S|}.

Here 𝓕_H := {all I_v, all J_e}. For 3 ≤ |S| < g_0, S induces a tree, so |∂S| = (d−2)|S| + 2 ≥ 3d − 4. For |S| ≥ g_0, |∂S| ≥ α_d|S| ≥ 5d.
There are ≤ n(ed)^k connected k-sets. Hence the sum is ≤ C n p^{3d−4} + 2n(ed p_+^{α_d})^{g_0} ≤ C n p^{3d−4} + n^{−3}.
With Lemma C (Q = V, E_Q = E):

    R_H ≥ exp(−Y − ε_1) − C n p^{3d−4} − n^{−3}.                                               (L)

**Integration.** By Lemma 1, ∫_{p_+}^1 R_G ≤ n^{−3}. On [0, p_+], ε_1 → 0 uniformly, because n p_+^{2d} → 0 and
n p_+^{3d−4} → 0 when d ≥ 3. Put x := τp^{d−1}/2. For x ≥ 0 and 0 ≤ ε_1 ≤ 1/3 we have e^{−ε_1} ≥ 1 − ε_1 and e^{ε_1} ≤ 1 + 2ε_1, so
e^{−ε_1} − e^{ε_1−x} ≥ (1 − e^{−x}) − 3ε_1. By (U) and (L), on [0, p_+],

    R_H − R_G ≥ e^{−Y}(1 − e^{−x}) − 3 e^{−np^d} ε_1 − C n p^{3d−4} − n^{−3},

using Y ≥ np^d. The first term is ≥ 0, so we may drop it on [p_*, p_+], where p_* := n^{−1/d}. On [0, p_*], Y ≤ 2 for large n. Hence

    A(H) − A(G) ≥ ∫_0^{p_*} e^{−2} (1 − e^{−τp^{d−1}/2}) dp − 3∫_0^∞ e^{−np^d} ε_1 dp − C∫_0^{p_+} n p^{3d−4} dp − 2n^{−3}.

The first term is increasing in τ, so take τ = 1. Then x = p^{d−1}/2 ≤ 1 on [0, p_*], so 1 − e^{−x} ≥ x/2, and the first term is
≥ e^{−2}∫_0^{p_*} p^{d−1}/4 dp = 1/(4e²dn).
The second is O(n·n^{−(3d−3)/d} + n·n^{−(2d+1)/d}) = O(n^{−2+3/d} + n^{−1−1/d}).
The third is O(n p_+^{3d−3}) = O(n^{−2+3/d}(ln n)^{3−3/d}).
For d ≥ 4, −2 + 3/d ≤ −5/4. Hence A(H) − A(G) ≥ 1/(4e²dn) − o(1/n) ≥ 1/(40e²dn) for n ≥ n_0(d).

All constants depend only on d, so n_0(d) does not depend on G. ∎

*Remark (large deficiency).* When T ≥ εn the I*-factor alone suffices: A(G) = O(n^{−1/(d−1)}), whereas A(H) ≥ c n^{−1/d}. The
argument above does not need this case split.

## 4. Remarks

* The constant 1/(40e²dn) is far from sharp. Heuristically, the best irregular graph loses ∫ e^{−np^d}p^{d−1} ≈ 1/(dn). At small n the
  data (Δ·n ≈ −0.12 for d = 3, ≈ −0.06 for d = 4) carry strong finite-size factors (1−p)² with p ≈ n^{−1/d}.
* The proof is *global*: it never compares G with a relocation of G. This is consistent with H1'mmall failing at (8,3) (bad local
  moves exist), while the global gap stays of order 1/n.
* Where d ≥ 4 is used in §2–3: in Lemma W (4d − 8 ≥ 3d − 4) and in requiring every non-local term to integrate to o(1/n)
  (weight ≥ 2d ⟸ 3d − 4 ≥ 2d). For d = 3 see §5, which replaces Lemma W by the defect-charging Lemma P.

## 5. d = 3 (BKK's cubic case): Theorem S₃ [CORRECTED AND VERIFIED — referee report `reports/review_theorem_S3.md`]

**Theorem S₃ [CORRECTED AND VERIFIED].** There is n_0 such that for every even n ≥ n_0, every connected irregular G with n vertices and 3n/2 edges
satisfies A(G) ≤ A(H) − 1/(120e²n). Here H is any cubic graph with girth ≥ g_0 and edge expansion ≥ α_3, where
α_3 = (3 − 2√2 − 0.01)/2 and g_0 = 15/α_3 + 1. **So the strong conjecture holds for d = 3 and all large n.**

**Why the d ≥ 4 proof does not apply directly.** For d = 3 a weight-w term with Θ(n) instances integrates to n^{(2−w)/3}. So terms of
weight 5 are of order 1/n, the same order as the penalty. Three things change:
1. The 3-vertex-path events B_P must be in the family. In H they enter at weight 5. Their net contribution is −3np⁵ + 3np⁵ = 0: the
   −3np⁵ comes from the paths and the +3np⁵ from ψ, since ψ = p⁴ − 2p⁵ + O(p⁶).
2. Lemma W fails: in a triangle, (I_w, J_uv) has weight 5.
3. G may contain Θ(n) short cycles. Each one changes terms of weight ≤ 5. Excision cannot remove them: excising a neighbourhood costs
   Θ(p³) per vertex, which is far more than a 5-cycle's own penalty p⁵.
The fix is to put every small low-weight cut into G's family and to show that each local defect is a net penalty.

**Setup.** Let D, D⁻, T, I*, τ, V_far = {dist(·, D) ≥ 3} and E_far be as in §3. Every vertex of V_far, and every neighbour of one, has
degree 3. For connected S ⊆ V_far, |∂S| = 3|S| − 2e(S) = |S| + 2 − 2β(S), where β is the cyclomatic number.
* 𝓕_G := {B_S : S ⊆ V_far, G[S] connected, |S| ≤ 7, |∂S| ≤ 5}. The weight of A = B_S is w(A) := |∂S|.
* A support S is **standard** if G[S] is a tree. Trees with |S| ≥ 4 have |∂S| ≥ 6, so standard means: a vertex (I_v), an edge (J_uv), or
  an induced 3-vertex path (B_P). Otherwise S is a **defect**: G[S] contains a cycle.
* **Reduction.** 𝓕*_G is obtained by deleting every *defect* event B_S for which some other event of 𝓕_G has an edge set ⊊ ∂S.
  This does not change P(no event): if ∂S' ⊆ ∂S then B_S ⊆ B_{S'}. All standard events are kept.
* Bookkeeping value: Y_far := |V_far| p³ + |E_far| ψ(p) + N p⁵, where N := Σ_{y∈V_far} C(deg_{G[V_far]} y, 2) counts 2-edge paths by
  their centre. Lemma Y (corrected 2026-12-03; the earlier justification ignored N): n − |V_far| ≤ 20T, 3n/2 − |E_far| ≤ 60T and
  3n − N ≤ 108T, so for p ≤ 1/3, Y − Y_far ≤ 20Tp³ + 60Tp⁴ + 108Tp⁵ ≤ 60T(p³ + p⁴ + p⁵), where Y := np³ + (3n/2)ψ + 3np⁵.
  (Proof: `reports/review_theorem_S3.md`, Lemma Y.)

**Lemma W3.** Let 𝒱 ⊆ 𝓕*_G be connected in the dependency graph, with |𝒱| ≥ 2. Let U be the union of its edge sets and W the union of
its supports. Then:
(a) if 𝒱 contains a (kept) defect A, then |U| ≥ w(A) + 1;
(b) if every member is standard and 𝒱 is not edge-local, then |U| ≥ 5, and |U| = 5 forces G[W] to contain a cycle of length ≤ 4.
*Proof.*
(a) A is not dominated, and no two events have the same edge set (|S| ≤ 7 < n/2). So any other member adds an edge to E_A.

(b) First, every pair of distinct standard events has union ≥ 5:
* I_u, I_v share ≤ 1 edge;
* δ(v) ⊄ ∂{x,y}, since v cannot have all 3 neighbours in {x, y};
* two distinct J's share ≤ 3 edges;
* a 3-path event alone has weight 5.

Next, U ⊇ ∂W: an edge leaving W leaves the support that contains its inner end. Call x, y ∈ W *inseparable* if every support
contains both or neither. The resulting classes lie inside single supports, so they have ≤ 3 vertices and induce forests. Every edge of
G[W] joining two classes is in some ∂S_i ⊆ U. Hence

    |U| ≥ |∂W| + e(W) − (|W| − #classes) ≥ 3s − 2e + e − 2s/3 = 7s/3 − e,   with s = |W|, e = e(W) = s − 1 + β.

A cycle cannot lie inside one class, so if β ≥ 1 at least one edge joins two classes, and |U| ≥ |∂W| + 1.

Suppose now that G[W] has no cycle of length ≤ 4.
* s ≤ 2: 𝒱 is edge-local.
* s = 3: W is a path with |∂W| = 5. If |U| = 5, no internal edge is covered, so all three vertices are inseparable and 𝒱 = {B_W},
  a contradiction.
* s ≥ 4 and β = 0: |∂W| = s + 2 ≥ 6.
* β = 1: girth ≥ 5 gives s ≥ 5, so |U| ≥ s + 1 ≥ 6.
* β = 2: girth ≥ 5 gives s ≥ 7 (the smallest such theta graph has 7 vertices), so |U| ≥ s − 2 + 1 ≥ 6.
* β = 3: s ≥ 8, because ex(7; {C₃, C₄}) = 8 = s + 1. So |U| ≥ 4s/3 − 2 ≥ 6.
* β ≥ 4: s ≥ 9, because ex(8; {C₃, C₄}) = 10. Since e ≤ 3s/2, |U| ≥ 5s/6 > 6.

So |U| ≤ 5 forces a cycle of length ≤ 4 in G[W]. ∎

*Simplification (2026-12-04; `theory/fixed_degree_proof.md`, Lemma 3.2).* The bound |U| ≥ 7s/3 − e ≥ 5s/6 already gives s ≤ 6
when |U| ≤ 5. For s ≤ 6, girth ≥ 5 and maximum degree 3 force β ≤ 1: a theta subgraph needs ≥ 7 vertices, and two cyclic blocks
would be disjoint, needing ≥ 10. So the cases β ≥ 2, and with them the values ex(s; {C₃, C₄}), are not needed. Lemma P charges a
weight-5 standard cluster to a **shortest** cycle S₀ of G[W]. It is chordless, so |∂S₀| = |S₀| ∈ {3, 4}. The exact list of
weight-5 clusters (K3, K4 − e, K_{2,3} + e) and its computer enumeration are therefore supplementary checks only, not logical
dependencies.

Checked by brute force (`experiments/check_cubic_defects.py`): no violation of (b) among the 470,076 clusters of standard events with
union ≤ 5, over every cubic graph with n = 10, 12, 14 and 16.

**Lemma P (defects are net penalties).** Apply MNPS (k = 3, ε = 1/2) to 𝓕*_G. Write the terms of −κ_1 + κ_2 − κ_3 and the MNPS error
bound K(δ_{1,K} + Δ_{4,K}) as follows:
* **(i) bookkeeping:** singletons I_v, J_e and B_P, and the edge-local pairs and triple. Their sum is −Y_far plus at most 3p⁵ per
  triangle of G[V_far]. (Only a triangle makes two centred 2-paths have the same vertex set. That set is then a defect, not a
  standard event.)
* **(ii) defect singletons:** −p^{w(A)} for each kept defect A.
* **(iii) every other cluster 𝒱:** at most C p^{|U(𝒱)|}, because |κ(𝒱)| ≤ 6 p^{|U|} for |𝒱| ≤ 3, and Δ(𝒱), δ(𝒱) ≤ p^{|U|}.

Terms with |U| ≥ 6 sum to O(n p⁶): there are O(n) clusters of size ≤ K, and δ_1 over standard events is ≤ 3n p⁶.

Every other term of size ≤ C p^w (w ≤ 5) is **charged** to a kept defect A* within distance r_0 of it, with w(A*) ≤ w − 1. Such a cluster has at most 2^5 events, all of whose edge sets lie in U, so r_0 is a constant:
* a cluster containing a defect is charged to that defect (Lemma W3(a));
* a standard-only cluster with |U| = 5 is charged to the vertex set S_0 of a cycle of length ≤ 4 in G[W]. This set has w ≤ 4. If B_{S_0}
  was deleted, it is charged to the event A* of minimum weight among those with E_{A*} ⊊ ∂S_0, which is a kept defect of weight ≤ 3
  (Lemma D below);
* the 3p⁵ of a triangle (exactly 3p⁵ per triangle of G_far) is charged to the triangle, or via Lemma D;

**Lemma D (domination; replaces the earlier "domination chain", corrected 2026-12-03).** Let B_{S_0} ∈ 𝓕_G be a defect with
|S_0| ≤ 6 and w(S_0) ≤ 4 that is dominated. Let A* = B_{S*} have minimum weight among the events of 𝓕_G with E_{A*} ⊊ ∂S_0.
Then A* is a kept defect, w(A*) ≤ w(S_0) − 1, and S* ∪ S_0 is connected in G_far := G[V_far].
*Proof.*
* A* is undominated: a B with E_B ⊊ E_{A*} would contradict minimality. Strict inclusion gives w(A*) ≤ w(S_0) − 1 ≤ 3.
* If A* were standard, then w(A*) = 3, so A* = I_x and w(S_0) = 4.
  * x ∉ S_0, since δ(x) would otherwise contain an edge inside the connected set S_0.
  * So all three neighbours of x lie in S_0, and x ∈ V_far because I_x ∈ 𝓕_G.
  * Then S' = S_0 ∪ {x} ⊆ V_far is connected, with |S'| ≤ 7 and ∂S' = ∂S_0 ∖ δ(x) of weight 1, so B_{S'} ∈ 𝓕_G contradicts
    minimality.
* Hence A* is a defect, and being undominated it is kept.
* Connectivity: take ab ∈ E_{A*} ⊆ ∂S_0 with a ∈ S_0. Either a ∈ S*, or b ∈ S* ⊆ V_far.
∎
(The earlier text claimed in general that "a standard event can dominate a defect only for a 4-cycle with an apex". That is false: for
example, I_x dominates a 5-cycle with x adjacent to three of its vertices. It was only needed in the case covered by Lemma D.)

* the δ_1 term p^{2w(A)} of a defect is charged to A itself.

Each kept defect receives at most M_0 charges. *Correction (2026-12-03):* the earlier justification, "within distance r_0 in G", fails for irregular G, because a ball in G can pass through a hub of unbounded degree. Every charged object, together with the defect receiving it, is connected inside G_far = G[V_far]. That graph has maximum degree 3, and the objects have bounded size, so the count is bounded when distances are measured in G_far. Each charge is ≤ C p^{w(A*)+1}. Hence

    −κ_1 + κ_2 − κ_3 + K(δ_{1,K} + Δ_{4,K}) ≤ −Y_far − Σ_{A* kept defect} p^{w(A*)} (1 − M_0 C p) + C n p⁶ ≤ −Y_far + C n p⁶

for p ≤ 1/(M_0C). ∎

*Exact check of the sign.* `check_cubic_defects.py` computes P(no event of the family) exactly for every cubic graph with n = 10, 12
and 14 (613 graphs, supports up to (n−1)/2 vertices) and expands log P + Y. No lowest nonzero coefficient of order ≤ 5 is positive.
For all 613 graphs, the lowest order is the minimum defect weight and the coefficient equals minus the number of minimum-weight defects.
The two defect-free graphs have nothing below order 6. Examples: order 4, coefficient −6, with six weight-4 defects;
order 2, coefficient −1, with one 2-edge cut. Positive coefficients appear only above the minimum defect weight. For example, the p⁵
coefficient is +40 in a graph with weight-2 and weight-3 defects. This is exactly what the charging predicts.

**Proof of Theorem S₃.**
* **Upper bound for G.** As in §3, R_G ≤ ∏_{I*}(1 − p^{deg v}) · P(no event of 𝓕*_G). With Lemma P and Y_far ≥ Y − C_1T(p³+p⁴+p⁵),
  for p ≤ p_1:

      log R_G ≤ −Y − τp²/2 + C n p⁶.
* **Lower bound for H.** Use the family of standard events only. Every connected S with |S| ≥ 4 is a tree when |S| < g_0, so
  |∂S| = |S| + 2 ≥ 6. When |S| ≥ g_0, |∂S| ≥ α_3|S|. Lemma W3(b), with girth ≥ 5, gives |U| ≥ 6 for every non-edge-local cluster.
  Hence log P(no event) ≥ −Y − C n p⁶, and

      R_H ≥ e^{−Y − C n p⁶} − C n p⁶ − n^{−3}.
* **Integration.** Exactly as in §3, with ε_1 = C n p⁶ and ∫_0^∞ e^{−np³} n p⁶ dp = O(n^{−4/3}):

      A(H) − A(G) ≥ 1/(12e²n) − O(n^{−4/3}(ln n)^{7/3}) ≥ 1/(120e²n).   ∎

**Corollary S.** With d = 2 (§3 of `PROOF_STATUS.md`), Theorem S (d ≥ 4) and Theorem S₃: **for every fixed d ≥ 2 there is n_0(d)
such that the strong conjecture holds for all n ≥ n_0(d).**

Caveats:
* The proofs were refereed independently on 2026-12-03 (`reports/review_theorem_S.md`, `reports/review_theorem_S3.md`). The
  charging bookkeeping in Lemma P was redone in full by the referee, with Lemmas Y and D added. A human expert check is still
  advisable before publication.
* n_0(d) is not explicit. The data (n ≤ 12) are consistent with it, but do not test it.
* The regime where d and n−d both grow is not covered.
