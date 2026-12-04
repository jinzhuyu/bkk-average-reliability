# Referee report: Theorem S (`theory/sparse_regime.md`, §1–§3)

Reviewer stance: adversarial. Every step below was rebuilt from the definitions. I did not take any claim in the file on trust.
The cited theorem (MNPS, Thm 11) was checked against the arXiv text (v2, via arxiv.org/abs/1711.06216 and the ar5iv rendering).
Numerical falsification attempts are in `experiments/review_S_lemmaW.py` and `experiments/review_S_series.py`, with outputs in
`results/review_S_lemmaW.txt` and `results/review_S_series.txt`.

## Status: **CORRECTED AND VERIFIED**

The argument of §1–§3 is mathematically sound. I found **no error that affects the conclusion**. The corrections are:

* **(C1) Citation.** "Whp λ₂ ≤ 2√(d−1)+0.01 (Friedman 2008)" is cited for the *uniform simple* d-regular graph with any d ≥ 4 and
  nd even. Friedman's memoir (to my knowledge; not re-checked verbatim) proves the theorem for the permutation model (d even) and some
  related models, not directly for the uniform simple model. To transfer it you need contiguity results, which the file does not cite. The correct direct reference is
  C. Bordenave, *A new proof of Friedman's second eigenvalue theorem and its extension to random lifts*, Ann. Sci. ÉNS (2020),
  Theorem 1. That theorem is stated for G uniform on simple d-regular graphs, for every d ≥ 3 with nd even. With this reference, step 5 below is complete.
* **(C2) Exposition gaps, all filled below.**
  * The proof of |E∖E_far| ≤ d|V∖V_far| for graphs with unbounded maximum degree is not written out. It needs the identity
    Σ_{v∉V_far} deg v = d|V∖V_far|.
  * Lemma W does not say why the "first moment with ≥ 3 support vertices" exists.
  * Lemma C carries an unused term Ξ₀, which can be dropped.
* **(C3) Constants.** These are cosmetic. "(ln n)³" in the third integral should be (ln n)^{3−3/d}. That is harmless, because it is only an upper bound.

Everything else checks out. That includes the MNPS application (sets rather than tuples, the ρ₄ hypothesis, K = K(3, 1/2), δ_{1,K} and
Δ_{4,K}), the exact cumulants and ψ, Lemma W, uniformity over G with unbounded maximum degree, all values of T including V_far = ∅,
and the integration. A complete self-contained corrected proof is in §3 of this report.

---

## 1. The cited theorem (MNPS Theorem 11), checked against the source

From arXiv:1711.06216v2 (Mousset, Noever, Panagiotou, Samotij):

* **Setting.** Γ = (Ω, 𝒳) is a (finite) hypergraph and **p** ∈ (0,1)^Ω. Ω_**p** contains each ω independently with probability p_ω.
  The edges are γ₁,…,γ_N, X_i = 1[γ_i ⊆ Ω_**p**], and X = ΣX_i. The paper excludes p_ω ∈ {0,1}.
* **Dependency graph G_Γ.** Vertex set [N], with i ∼ j iff i ≠ j and γ_i ∩ γ_j ≠ ∅. A set V ⊆ [N] is *connected* if G_Γ[V] is connected.
  𝒞_k is the family of connected k-element **subsets**.
* **Cumulants and moments.** For a set A of variables, Δ(A) = E[∏A] and κ(A) = Σ_{π∈Π(A)} (|π|−1)!(−1)^{|π|−1} ∏_{P∈π} Δ(P).
  δ(A) = Δ(A)·max_{X∈A} E X.
  Then κ_k = Σ_{V∈𝒞_k} κ({X_i}_{i∈V}), Δ_k = Σ_{V∈𝒞_k} Δ(·), δ_k = Σ_{V∈𝒞_k} δ(·), δ_{1,K} = Σ_{i=1}^K δ_i and Δ_{k+1,K} = Σ_{i=k+1}^K Δ_i.
  All these sums run over **unordered sets**, not over tuples or multisets. In particular δ₁ = Σ_i (E X_i)².
* **ρ_k.** ρ_k = max over V ⊆ [N] with 1 ≤ |V| ≤ k of P[X_i = 1 for some i ∈ V ∪ ∂V], where ∂V = N_{G_Γ}(V)∖V.
* **Theorem 11.** For every k ∈ ℕ and ε > 0 there is K = K(k,ε) such that the following holds for every hypergraph Γ and every
  **p** ∈ (0,1)^Ω: if ρ_{k+1} ≤ 1 − ε, then
  |log P[X=0] + κ₁ − κ₂ + ⋯ + (−1)^{k+1}κ_k| ≤ K(δ_{1,K} + Δ_{k+1,K}).

The paraphrase in `sparse_regime.md` §1 agrees with this on every point: sets, connectivity, ρ, δ, the truncation at K, and the fact
that K depends only on (k, ε). The only standing hypotheses are finiteness and p_ω ∈ (0,1). Both hold here, with Ω = E(G), every
p_ω = p ∈ (0,1), and γ = the edge sets of the events. The edge sets of the I/J events are pairwise distinct when d ≥ 3:
* δ(u) = δ(v) would need degree 1;
* δ(v) ≠ ∂{u,v}, because uv ∈ δ(v) but uv ∉ ∂{u,v};
* ∂{u,v} = ∂{u,y} with v ≠ y would force deg u ≤ 2;
* ∂{u,v} = ∂{x,y} with {u,v} ∩ {x,y} = ∅ would force every edge at u to go to {x,y}, so deg u ≤ 3 < d, a contradiction.

So 𝒳 is a genuine hypergraph, a set of distinct edges. (Duplicates would in any case only need merging.)

## 2. Step-by-step verdicts

| # | Step | Verdict |
|---|------|---------|
| 1 | MNPS statement and definitions as used | OK (§1 above) |
| 2 | Lemma 1 (tail bound R_G ≤ n⁻³ for p ≥ p₊), arbitrary maximum degree | OK |
| 3 | Lemma W (non-edge-local clusters have edge union ≥ 3d−4, d ≥ 4) | OK. Minor exposition gap (C2), filled. No counterexample found numerically |
| 4 | Lemma E (edge-local probabilities, κ₂ and κ₃ contributions, ψ) | OK, re-derived by hand and confirmed by exact series |
| 5 | Lemma C (cluster expansion via MNPS: dependency degree, ρ₄, cluster counts, δ, Δ) | OK. Ξ₀ unused (C2) |
| 6 | Excision: V_far, E_far, Σ_{v∈D} deg v = d\|D\|, \|V∖V_far\| ≤ (2+2d²)T, \|E∖E_far\| ≤ C₁T, with unbounded maximum degree | OK. Missing line supplied (C2) |
| 7 | I*: \|I*\| ≥ τ, stars disjoint from each other and from all far edge sets, so independence holds | OK |
| 8 | Upper bound (U) for every T ≥ 1, including V_far = ∅ | OK |
| 9 | Existence of H (girth ≥ g₀, expansion ≥ α_d) for every large n with nd even | OK after the citation correction (C1) |
| 10 | Lower bound (L) for H: smallest-component argument, tree count, expansion sum | OK |
| 11 | Integration: ε₁ → 0 uniformly, the e^{−ε} inequality, Y ≤ 2 on [0,p_*], 1 − e^{−x} ≥ x/2, orders n^{−2+3/d}, n^{−1−1/d} | OK. (ln n) exponent cosmetic (C3) |
| 12 | Conclusion: uniform n₀(d), so the strong conjecture holds for (n, d), n ≥ n₀(d) | OK |
| 13 | §0 majorization claim Σ p^{deg v} − np^d ≥ T p^{d−1}(1−p)² (motivation only, not used) | OK (convexity: slopes of chords) |

Detailed justifications follow, item by item. The numbering follows the task list (items 1–8 of the brief).

### Item 1 — Lemma W, adversarial check

**Proof check.** Order the events of a connected 𝒱 so that each event depends on an earlier one. The union of supports grows by at
most 2 vertices per step.

*Existence of the "first moment".* Suppose every support lies in a set {u,v}. Then 𝒱 ⊆ {I_u, I_v, J_uv}. If uv ∉ E there is no J_uv, and
{I_u, I_v} is not connected, because I_u and I_v depend iff uv ∈ E. So 𝒱 would be edge-local. Hence a non-edge-local connected 𝒱
reaches a prefix 𝒫 + A whose support has ≥ 3 vertices, while 𝒫 has support ⊆ {u,v} with uv ∈ E, or support {u}.

The edge union of 𝒫 contains ∂{u,v} (if J_uv ∈ 𝒫), or δ(u) ∪ δ(v) (if I_u, I_v ∈ 𝒫), or δ(u) (if 𝒫 = {I_u}). All support vertices lie in Q,
so they have degree exactly d. The degrees of vertices outside Q are never used. The cases are:

* A = I_w, w ∉ {u,v}. δ(w) meets ∂{u,v} only in wu, wv, so |∂{u,v} ∪ δ(w)| ≥ (2d−2) + (d−2) = 3d−4.
  Likewise |δ(u) ∪ δ(v) ∪ δ(w)| ≥ (2d−1) + (d−2).
* A = J_uy, y ∉ {u,v}. Then ∂{u,y} ∋ uv, and δ(v)∖{uv} ⊆ ∂{u,v}, so the union contains ∂{u,y} ∪ δ(v).
  δ(v) ∩ ∂{u,y} ⊆ {vu, vy}, so the union has ≥ (2d−2) + (d−2) edges.
  (Case δ(u) ∪ δ(v): this also contains δ(v).) J_vy is symmetric.
* A = J_xy with {x,y} ∩ {u,v} = ∅. ∂{x,y} ∩ ∂{u,v} consists of edges between {x,y} and {u,v}, which number ≤ 4, so the union is ≥ 4d−8.
  With δ(u) ∪ δ(v) instead, the bound is ≥ 4d−7. Then 4d−8 ≥ 3d−4 ⇔ d ≥ 4.
* 𝒫 = {I_u}. Every new support vertex count ≥ 3 needs A = J_vw with u ∉ {v,w}. Then |δ(u) ∪ ∂{v,w}| ≥ d + (2d−2) − 2.

Edge unions are monotone in 𝒱, so the bound persists. **OK.** The bound is attained by:
* (I_w, J_uv) with uvw a triangle;
* (J_uv, J_xy) in K₅, union 8 = 4d−8 = 3d−4 at d = 4.

Remark (useful reduction): by the argument above, every connected non-edge-local 𝒱 contains a connected non-edge-local 𝒱' with
|𝒱'| ≤ 3. Take the ≤ 2 events of 𝒫 needed to keep {u,v} and the parent of A, plus A. So it suffices to test sizes 2 and 3.

**Numerical attack** (`experiments/review_S_lemmaW.py`). It enumerates all connected event sets up to size 4 (ESU enumeration,
validated against brute force on the Petersen graph). Q = all vertices of degree exactly d, and E_Q = all edges of F[Q]. Tested:
* every connected 4-regular graph on 5–11 vertices, 5-regular on 6, 8, 10 vertices, and 6-regular on 7–10 vertices (geng);
* every connected graph with n = 7, m = 14 and with n = 8, m = 16. These are exactly the irregular competitors with average degree 4,
  and they include vertices of degree up to n−1 next to Q-vertices.
* every connected graph with n = 9, m = 18 (sizes ≤ 3), and n = 8, m = 20 (average degree 5, sizes ≤ 3);
* random d-regular and random G(n, nd/2) graphs for d = 4..7, plus K_{d+1}.

Results: see `results/review_S_lemmaW.txt` and §4 below. **No violation.** The minimum union is exactly 3d−4 in every class where it
can be reached.

### Item 2 — Lemma E and ψ

For an edge uv with deg u = deg v = d:
* |δ(u)| = |δ(v)| = d and |∂{u,v}| = 2d−2.
* δ(u) ∪ δ(v) = ∂{u,v} ∪ {uv} has 2d−1 edges. Any two or three of the three edge sets have union δ(u) ∪ δ(v).

Hence:
* κ(I_u,I_v) = p^{2d−1} − p^{2d}, and κ(I_u,J) = κ(I_v,J) = p^{2d−1} − p^{3d−2}. The sum is 3p^{2d−1} − p^{2d} − 2p^{3d−2}. ✓
* κ(I_u,I_v,J) = p^{2d−1} − p^{2d−1}p^{2d−2} − 2p^{2d−1}p^{d} + 2p^{d}p^{d}p^{2d−2}
  = p^{2d−1} − p^{4d−3} − 2p^{3d−1} + 2p^{4d−2}. ✓
* −p^{2d−2} + κ₂ − κ₃ = −p^{2d−2} + 2p^{2d−1} − p^{2d} − 2p^{3d−2} + 2p^{3d−1} + p^{4d−3} − 2p^{4d−2} = −ψ(p). ✓

Also ψ(p)/p^{2d−2} = (1−p)² + 2p^d(1−p) − p^{2d−1}(1−2p) ≥ 4/9 − 3^{−7} > 0 for p ≤ 1/3, and ψ ≤ 4p^{2d−2}.

**Exact confirmation** (`experiments/review_S_series.py`). P(no event) is computed exactly as an integer polynomial, and log P is
expanded as a rational power series. The residual log P + |Q|p^d + |E_Q|ψ vanishes identically below order min(3d−4, 2d) in every
graph tested. Its lowest order is exactly min(3d−4, 2d) wherever a cluster of that weight or a δ₁ term exists. The tested graphs include
irregular graphs with Q = {deg = d}. See §4.

### Item 3 — Uniformity over arbitrary irregular G (unbounded maximum degree)

* **Lemma 1.** Uses only m = nd/2 and minimum degree ≥ 1. The number k of vertices with degree ≥ d+1 satisfies
  k(d+1) + (n−k) ≤ nd, so ≥ n/d vertices have degree ≤ d. A greedy independent set among them has ≥ n/(d(d+1)) vertices, whose stars
  are pairwise disjoint. No maximum-degree assumption. **OK.**
* **Dependency degree.** Only Q-vertices (degree d) host events. I_v depends on:
  * I_w for w ∈ N(v) ∩ Q, at most d;
  * J_xy with {x,y} ∩ N[v] ≠ ∅, x, y ∈ Q, at most (d+1)d.

  J_uv depends exactly on events whose support meets N[u] ∪ N[v], which has ≤ 2d vertices. Each support vertex is in Q, so there are
  ≤ 2d I's and ≤ 2d·d J's. So M := 4d² bounds every dependency degree, **independently of Δ(G)**. **OK.**
* **Cluster counts.** At most N(eM)^{j−1} connected j-sets, with N = |Q| + |E_Q| ≤ n + dn/2. **OK.**
* **ρ₄** ≤ 4(1+M)p^d → 0 uniformly on [0, p₊]. **OK.**
* **Excision.** Σ_v (deg v − d) = 0 and the summand vanishes off D, so Σ_{v∈D} deg v = d|D|, **whatever the maximum degree**.
  * Distance-1 vertices: ≤ Σ_{v∈D} deg v = d|D|.
  * Each distance-2 vertex is a neighbour of some distance-1 vertex w (w ∉ D, so deg w = d, and at least one of w's d edges goes to D), so there are ≤ (d−1)·d|D| of them.
  * So |V∖V_far| ≤ (1+d²)|D| ≤ (2+2d²)T, using |D| ≤ Σ|deg v − d| = 2T.
  * D ⊆ V∖V_far, and every vertex of V∖V_far outside D has degree d, so Σ_{v∉V_far} deg v = d|D| + d(|V∖V_far| − |D|) = d|V∖V_far|.
    Every edge outside E(G[V_far]) has an end outside V_far, so |E∖E_far| ≤ d|V∖V_far| ≤ (2d+2d³)T = C₁T.
  * This step is missing in the file but true. **OK (C2).**

### Item 4 — MNPS applicability

k = 3, ε = 1/2, K = K(3, 1/2) is an absolute constant. Hypothesis ρ₄ ≤ 1/2: by the bound above, for p ≤ p₊ and n ≥ n₁(d).
* |κ(𝒱)| ≤ 2p^{|U|} for pairs and ≤ 6p^{|U|} for triples, where U = ∪E_A. Each partition product is ≤ p^{|U|}, because the block
  unions cover U, and Σ_π (|π|−1)! = 1+3+2 = 6 for three elements.
* Δ(𝒱) = p^{|U|}.
* δ₁ = |Q|p^{2d} + |E_Q|p^{4d−4} ≤ 2np^{2d}.
* For j ≥ 2, δ_j ≤ p^d Δ_j and Δ_j ≤ C n p^{2d−1}, because every connected pair has |U| ≥ 2d−1.

**OK.**

### Item 5 — Existence of H

In the uniform model 𝒢_{n,d} (nd even, n → ∞), the short-cycle counts are asymptotically independent Poisson with means (d−1)^k/(2k)
(Bollobás 1980; Wormald 1981). So P(girth ≥ g₀) → c(d, g₀) > 0. By Bordenave's Theorem 1 (uniform simple model, d ≥ 3, nd even),
P(max(λ₂, |λ_n|) ≥ 2√(d−1) + 0.01) → 0. Hence P(both) ≥ c − o(1) > 0 for all n ≥ n₂(d) with nd even, so H exists. No conditioning
is involved: this is just a union bound, so there is no legitimacy problem.

Edge expansion: e(S, S^c) ≥ (d − λ₂)|S||S^c|/n is the standard expander-mixing / Rayleigh-quotient bound with λ₂ the second largest
eigenvalue. So α_d = (d − 2√(d−1) − 0.01)/2 > 0, which also holds for d = 3. **OK after (C1).**

An alternative citation for the (weaker but sufficient) constant expansion is Bollobás (1988, Europ. J. Combin.), on the
isoperimetric number of random regular graphs. I did not check that one verbatim.

### Item 6 — Integration bounds

* ε₁(p) = C n(p^{3d−4} + p^{2d}) is increasing, and ε₁(p₊) = O(n^{1−(3d−4)/d} polylog + n^{−1} ln² n) → 0, using (3d−4)/d > 1.
* For 0 ≤ ε ≤ 1/3 and x ≥ 0: e^{−ε} ≥ 1−ε, and e^{ε} ≤ 1+2ε (true up to ε ≈ 1.25). So e^{−ε} − e^{ε−x} ≥ 1 − ε − e^{−x} − 2εe^{−x} ≥ 1 − e^{−x} − 3ε. ✓
* On [0, p_*] with p_* = n^{−1/d}: Y ≤ 1 + 2dn·p_*^{2d−2} = 1 + 2dn^{−1+2/d} ≤ 2. ✓
* x = τp^{d−1}/2. The first integral is monotone in τ, so τ = 1 is the worst case. Then x ≤ 1/2, 1 − e^{−x} ≥ x/2, and
  e^{−2}∫_0^{p_*} p^{d−1}/4 dp = 1/(4e²dn). ✓
* ∫_0^∞ e^{−np^d} p^a dp = Γ((a+1)/d)/(d n^{(a+1)/d}). So 3∫e^{−np^d}ε₁ = O(n^{−2+3/d} + n^{−1−1/d}). ✓
* C∫_0^{p₊} n p^{3d−4} = O(n p₊^{3d−3}) = O(n^{−2+3/d}(ln n)^{3−3/d}). ✓
* For d ≥ 4 the exponents −2+3/d ≤ −5/4 and −1−1/d ≤ −5/4, so all errors are o(1/n). ✓

### Item 7 — All values of T

τ = max(1, T/(d(d−1))) ≤ |I*| always: |I*| ≥ ⌈|D⁻|/d⌉ ≥ 1 and |D⁻| ≥ T/(d−1). The absorption 5C₁Tp^d ≤ τp^{d−1}/2 needs only
p ≤ τ/(10C₁T), and τ/T ≥ 1/d² for every T.

If V_far = ∅ (for example T ≥ n/(2+2d²)), Lemma C is vacuous (P(no event of ∅) = 1). The bound still reads
log R_G ≤ −τp^{d−1} ≤ −Y − τp^{d−1} + (n p^d + m ψ), and n ≤ (2+2d²)T, m ≤ C₁T. **OK.**

### Item 8 — Hidden restrictions on the competitor class

* I* ⊆ D⁻ is independent, so its stars are pairwise disjoint.
* Every edge incident to D has both ends at distance ≤ 1 from D. Every edge in an event of 𝓕_far is incident to V_far (distance ≥ 3).
  So the edge sets are disjoint, the events are independent, and R_G ≤ ∏_{I*}(1 − p^{deg v})·P(no far event) holds.
* All events (I_v, J_uv with n ≥ 3) imply disconnection.
* p^{deg v} ≥ p^{d−1} because 1 ≤ deg v ≤ d−1.
* Simplicity of G is used: it gives |δ(v)| = deg v and ≤ 1 edge between two vertices. It is part of the problem.

No restriction. **OK.**

---

## 3. Complete corrected proof of Theorem S (self-contained modulo MNPS Thm 11, Bollobás–Wormald, Bordenave)

**Notation.**
* G is a connected simple graph on n ≥ 3 vertices with m = nd/2 edges, and d ≥ 4 is fixed. Each edge fails independently with
  probability p ∈ (0,1). R_G(p) = P(the surviving graph is connected), and A(G) = ∫₀¹ R_G.
* For S ⊆ V, ∂S is the set of edges with exactly one end in S, and B_S = {all of ∂S fails}. Write I_v = B_{{v}}, J_uv = B_{{u,v}}
  (uv ∈ E), δ(v) = ∂{v}.
* For ∅ ≠ S ≠ V, B_S implies disconnection.
* D = {deg ≠ d}, D⁻ = {deg < d}, T = Σ(d − deg v)⁺ = Σ(deg v − d)⁺.
* p₊ = (3d(d+1) ln n/n)^{1/d}, p_* = n^{−1/d}, ψ as in Lemma E, Y(p) = np^d + mψ(p).

Below, C denotes constants depending only on d.

**Lemma 1.** For every such G and every p ≥ p₊, R_G(p) ≤ n⁻³.
*Proof.* If k vertices have degree ≥ d+1, then nd ≥ k(d+1) + (n−k), so at least n/d vertices have degree ≤ d. Greedily choose an
independent set I among them. Each choice removes ≤ d+1 candidates, so |I| ≥ n/(d(d+1)). The stars δ(v), v ∈ I, are pairwise
disjoint, so R_G ≤ P(no I_v, v ∈ I) = ∏_{v∈I}(1 − p^{deg v}) ≤ exp(−|I|p^d) ≤ exp(−np^d/(d(d+1))) ≤ n⁻³. ∎

**Lemma W.** Let F be a simple graph and Q a set of vertices of degree d ≥ 4 in F. Consider the events I_v (v ∈ Q) and J_uv
(u, v ∈ Q, uv ∈ E(F)), with edge sets E_A = δ(v) or ∂{u,v}. If 𝒱 is connected in the dependency graph (A ∼ A' iff E_A ∩ E_A' ≠ ∅)
and 𝒱 ⊄ {I_u, I_v, J_uv} for every edge uv, then |∪_{A∈𝒱}E_A| ≥ 3d − 4.
*Proof.* As in item 1 of §2 above, including the existence argument for the first prefix whose support has ≥ 3 vertices. ∎

**Lemma E.** As in item 2 of §2: for an edge uv with both ends of degree d, the sum of −P(J_uv) and the cumulants of the four
connected sets {I_u,I_v}, {I_u,J_uv}, {I_v,J_uv}, {I_u,I_v,J_uv}, with signs +κ₂ and −κ₃, equals −ψ(p), where

  ψ(p) = p^{2d−2}(1−p)² + 2p^{3d−2}(1−p) − p^{4d−3}(1−2p).

Moreover 0 < ψ ≤ 4p^{2d−2} on (0, 1/3]. ∎

**Lemma C.** Let Q ⊆ V(F) with every vertex of Q of degree d ≥ 4 in F, and |Q| ≤ n. Let E_Q be the set of all edges of F[Q], and
𝓕 = {I_v : v ∈ Q} ∪ {J_e : e ∈ E_Q}. There are n₁(d) and C_d such that for n ≥ n₁ and 0 < p ≤ p₊:

  |log P(no event of 𝓕) + |Q|p^d + |E_Q|ψ(p)| ≤ ε₁(p) := C_d n(p^{3d−4} + p^{2d}).

*Proof.*
1. **Setup.** Take Ω = E(F), p_ω = p, and 𝒳 = {E_A : A ∈ 𝓕} (pairwise distinct, §1). Then X = 0 is exactly "no event of 𝓕".
2. **Dependency degree.** At most M = 4d² (item 3). Hence ρ₄ ≤ 4(1+M)p₊^d ≤ 1/2 for n ≥ n₁. Apply MNPS Theorem 11 with k = 3,
   ε = 1/2, and K = K(3, 1/2).
3. **Edge-local terms.** Every connected set of ≥ 2 events either is edge-local, and then belongs to a unique edge of E_Q (both
   ends are in Q, and E_Q contains every edge of F[Q]), or is not edge-local.
   * The singletons contribute −|Q|p^d − Σ_{e∈E_Q}p^{2d−2}.
   * With the edge-local sets of size 2 and 3, Lemma E turns the total edge-local contribution to −κ₁ + κ₂ − κ₃ into −|Q|p^d − |E_Q|ψ.
4. **Non-edge-local terms.** Every non-edge-local connected set 𝒱 has |U(𝒱)| ≥ 3d−4 (Lemma W). Its cumulant is ≤ 6p^{3d−4} in
   absolute value (|𝒱| ≤ 3), and its moment is ≤ p^{3d−4}. There are ≤ N(eM)^{K} ≤ Cn connected sets of size ≤ K. So the
   non-edge-local parts of κ₂, κ₃ and all of Δ_{4,K} (every connected set of ≥ 4 events is non-edge-local) are ≤ Cnp^{3d−4}.
5. **δ terms.** δ₁ = |Q|p^{2d} + |E_Q|p^{4d−4} ≤ 2np^{2d}, and δ_j ≤ p^d Δ_j ≤ Cnp^{3d−1} for 2 ≤ j ≤ K.

Collecting terms proves the lemma. ∎

**Existence of H.** Let α_d = (d − 2√(d−1) − 0.01)/2 > 0 and g₀ = 5d/α_d + 1. For all n ≥ n₂(d) with nd even, there is a d-regular
H on n vertices with girth ≥ g₀ and e(S, S^c) ≥ α_d|S| for all |S| ≤ n/2 (item 5).

**Upper bound for G (irregular).**
* Let V_far = {v : dist(v, D) ≥ 3} and E_far = E(G[V_far]). Every vertex of V_far has degree d.
* By item 3, |V∖V_far| ≤ (2+2d²)T and |E∖E_far| ≤ C₁T with C₁ = 2d + 2d³.
* Let I* be a greedy independent subset of D⁻ (nonempty, since G is irregular with average degree d). Then |I*| ≥ τ := max(1, T/(d(d−1))).
* By item 8, the events I_v (v ∈ I*) and the events of 𝓕_far := {I_v : v ∈ V_far} ∪ {J_e : e ∈ E_far} live on pairwise disjoint edge sets
  (between the two groups), and every one of them implies disconnection. Therefore, for 0 < p ≤ p₊, by Lemma C with Q = V_far:

  log R_G ≤ Σ_{v∈I*} log(1 − p^{deg v}) + log P(no event of 𝓕_far)
      ≤ −τp^{d−1} − |V_far|p^d − |E_far|ψ + ε₁
      = −Y − τp^{d−1} + (n − |V_far|)p^d + (m − |E_far|)ψ + ε₁
      ≤ −Y − τp^{d−1} + C₁T(p^d + 4p^{2d−2}) + ε₁
      ≤ −Y − τp^{d−1}/2 + ε₁                                                                     (U)

* The last step holds whenever p ≤ 1/(10C₁d²). There 5C₁Tp^d ≤ τp^{d−1}/2, because τ ≥ T/d². This holds on [0, p₊] for n large.
* (U) holds for every T ≥ 1, including V_far = ∅.

**Lower bound for H.**
* If H_p is disconnected, a smallest component C has |C| ≤ n/2, H[C] is connected, and B_C occurs. |C| = 1 gives some I_v, and
  |C| = 2 gives some J_e. Hence, with 𝓕_H = {all I_v, all J_e},

  R_H ≥ P(no event of 𝓕_H) − Σ_{3≤k≤n/2} Σ_{|S|=k, H[S] connected} p^{|∂S|}.

* For 3 ≤ k < g₀, H[S] is a tree, so |∂S| = (d−2)k + 2 ≥ 3d−4.
* For k ≥ g₀, |∂S| ≥ α_d k, and α_d g₀ ≥ 5d.
* The number of connected k-sets is ≤ n(ed)^k.

So, for p ≤ p₊ and n large (so that edp₊^{α_d} ≤ 1/2), the double sum is ≤ Cnp^{3d−4} + 2n(ed)^{g₀}p₊^{5d} ≤ Cnp^{3d−4} + n⁻³.
With Lemma C (Q = V, E_Q = E, so log P(no event) ≥ −Y − ε₁):

  R_H ≥ e^{−Y−ε₁} − Cnp^{3d−4} − n⁻³   on (0, p₊].                                               (L)

**Integration.**
* On [p₊, 1], R_H − R_G ≥ −R_G ≥ −n⁻³ (Lemma 1).
* On (0, p₊], ε₁ ≤ 1/3 for n large. With x = τp^{d−1}/2 and Y ≥ np^d (ψ ≥ 0), (U) and (L) give

  R_H − R_G ≥ e^{−Y}(e^{−ε₁} − e^{ε₁−x}) − Cnp^{3d−4} − n⁻³ ≥ e^{−Y}(1 − e^{−x}) − 3e^{−np^d}ε₁ − Cnp^{3d−4} − n⁻³.

* The first term is ≥ 0, so discard it on [p_*, p₊]. On [0, p_*], Y ≤ 2. Therefore

  A(H) − A(G) ≥ e^{−2}∫₀^{p_*}(1 − e^{−p^{d−1}/2})dp − 3∫₀^∞ e^{−np^d}ε₁ dp − C∫₀^{p₊}np^{3d−4}dp − 2n⁻³
        ≥ 1/(4e²dn) − O(n^{−2+3/d}(ln n)^{3−3/d} + n^{−1−1/d}) ≥ 1/(40e²dn)

for n ≥ n₀(d). All constants depend only on d, so n₀(d) is uniform over G.

Since there are finitely many graphs and every irregular G loses to H, every maximizer of A over connected 𝒢_{n,nd/2} is regular. ∎

### Simplifications adopted

* Ξ₀ is removed from Lemma C, since only E_Q = all edges of F[Q] is ever used.
* For Lemma W it suffices to check clusters of size ≤ 3 (§2, item 1, remark). This also makes it easy to verify mechanically.
* Lemma 1 is not needed for H.

A simplification that does **not** work: replacing MNPS by Janson (upper bound for G) together with Harris (lower bound for H).
The pair covariances 3p^{2d−1} per edge then enter with the wrong sign. They integrate to about (3nd/2)·∫e^{−np^d}p^{2d−1}dp ≈ 3/(2n),
which exceeds the gain ≈ 1/(2dn). So the third-order (κ₃) bookkeeping of MNPS really is needed to get an O(1/n) gap with the
correct sign.

## 4. Numerical results

**Lemma W** (`experiments/review_S_lemmaW.py d KMAX`). Q = {deg = d}, E_Q = E(F[Q]), and all connected event sets of size ≤ KMAX
are enumerated. A violation means a non-edge-local set with union < 3d−4.

| graphs | d | KMAX | graphs with Q ≠ ∅ | non-edge-local clusters | violations | min union |
|---|---|---|---|---|---|---|
| all connected 4-regular, n = 5..11 | 4 | 4 | 350 | 12,435,143 | 0 | 8 = 3d−4 |
| all connected 5-regular, n = 6, 8, 10 | 5 | 4 | 64 | 3,564,620 | 0 | 11 = 3d−4 |
| all connected 6-regular, n = 7..10 | 6 | 4 | 27 | 2,463,981 | 0 | 14 = 3d−4 |
| all connected (n, m) = (8, 16), irregular included | 4 | 4 | 1,214 | 206,645 | 0 | 8 |
| all connected (7, 14) | 4 | 4 | 60 | 20,721 | 0 | 8 |
| all connected (9, 18) | 4 | 3 | 31,871 | 1,064,506 | 0 | 8 |
| all connected (8, 20) | 5 | 3 | 207 | 27,224 | 0 | 11 |
| random d-regular and random G(n, nd/2), n ≤ d+13, plus K_{d+1} | 4 | 4 | 105 | 2,555,727 | 0 | 8 |
| same | 5 | 4 | 54 | 4,568,934 | 0 | 11 |
| random 6-regular and G(n, 3n), n ≤ 19, plus K₇ (sizes ≤ 3 suffice, §2 item 1) | 6 | 3 | 52 | 629,294 | 0 | 14 |
| random 7-regular and G(n, 7n/2), n ≤ 20, plus K₈ | 7 | 3 | 29 | 646,717 | 0 | 17 |

(The KMAX = 4 random run for d = 6, 7 was too slow and was stopped. It was rerun with KMAX = 3, which is sufficient by the reduction
remark. Outputs: `results/review_S_lemmaW_d6.txt` and `results/review_S_lemmaW_d7.txt`.)

The minimum is always attained by (I_w, J_uv) with uvw a triangle, as the proof predicts. The irregular classes include vertices
of degree up to n−1 adjacent to Q-vertices. The bound is insensitive to them.

**Lemmas E + W + C, exact series** (`experiments/review_S_series.py d`). The residual r(p) = log P(no event) + |Q|p^d + |E_Q|ψ(p)
is computed exactly to order min(3d−4, 2d) + 2. Lemma C predicts that r vanishes below order min(3d−4, 2d).

| graphs | d | graphs tested | predicted lowest order ≥ | violations |
|---|---|---|---|---|
| all connected 4-regular, n = 5..10 | 4 | 26 + 59 | 8 | 0 |
| all connected (7, 14) and (8, 16) | 4 | 60 + 1,214 | 8 | 0 |
| first 1,500 connected (9, 18) | 4 | 1,500 | 8 | 0 |
| 5-regular n = 6, 8; all connected (8, 20) with Q ≠ ∅ (first 600 generated) | 5 | 4 + 207 | 10 | 0 |
| 6-regular n = 7, 8 | 6 | 2 | 12 | 0 |

A sharper consistency check: for d = 5 and d = 6 the weight-(3d−4) clusters lie above order 2d. MNPS then predicts that the
lowest residual coefficient is exactly −|Q|/2, the p^{2d} term of Σ log(1 − p^d), with δ₁ ≍ |Q|p^{2d}. The observed coefficients
are −3 (K₆, n = 6), −4 (5-regular, n = 8), −7/2 (K₇) and −4 (6-regular, n = 8), which matches exactly. This confirms that
every term of orders 2d−2 and 2d−1 is accounted for: the κ₁ term of J, the three edge-local covariances, and the absence of non-local terms.

Full outputs: `results/review_S_lemmaW.txt` and `results/review_S_series.txt`.

## 5. Remaining gaps

* None in the logical chain of §1–§3. The cited external results are used within their stated hypotheses: MNPS Thm 11 checked
  verbatim, Bordenave Thm 1 statement checked, and the Bollobás/Wormald Poisson cycle counts are standard.
* n₀(d) is not explicit. K(3, 1/2) from MNPS is not explicit either, so the theorem says nothing about any specific n. The finite range
  n < n₀(d) remains open, as the file already says.
* §5 (Theorem S₃, d = 3) was **not** reviewed here.
