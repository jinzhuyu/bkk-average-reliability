# The fixed-degree theorem: consolidated proof

Status: **VERIFIED** (2026-12-04). Independent adversarial referee: `reports/review_fixed_degree_proof.md`, verdict VERIFIED WITH
CORRECTIONS. It found no fatal or substantive issue. Its nine minor items R1–R9 are applied below and marked [R1]–[R9]. See also
`reports/proof_consolidation.md`. Written 2026-12-04.

This file gives one complete proof of Theorem F, for every fixed d ≥ 3. It replaces, as the reference proof, the separate arguments
in `theory/sparse_regime.md` (Theorems S, S₃), `theory/sharp_constant.md` (Theorem K), `theory/cubic_sharp.md` (Theorem K₃) and
`reports/review_theorem_S3.md` (Lemmas 0, D, W3, Y, P). Those files are kept unchanged as the refereed record.

What is new relative to them:
* **Lemma 3.2 (W3) is simplified.** It has no exact local classification and no computational input. The weight-5 charge uses a
  shortest cycle.
* **The triangle term in Lemma 4.4 (P) is counted once.**
* **One error function, ε(p) = C n p^{2d}, serves every d ≥ 3.** For d ≥ 4 this uses p^{3d−4} ≤ p^{2d}.
* The weaker theorems S and S₃ are not reproved: Theorem F supersedes them.

Every statement is proved here or cited precisely from the external results X1–X7 of §1.6.

---

## 0. Statement

Fix d ≥ 3. 𝒢_{n,m} denotes the set of **connected simple** graphs with n vertices and m edges. Throughout, m = nd/2 with nd even.
Each edge fails independently with probability p ∈ [0, 1]. R_G(p) is the probability that the surviving graph G_p is connected,
and A(G) := ∫₀¹ R_G(p) dp. Write A*_reg(n,d) and A*_irr(n,d) for the maxima of A over the d-regular and over the irregular members
of 𝒢_{n,nd/2}. Both classes are non-empty for large n (Lemma 1.4 and §7).

Constants: α_d := (d − 2√(d−1) − 0.01)/2 > 0, since d − 2√(d−1) = (√(d−1) − 1)² ≥ (√2 − 1)². Also g_d := ⌈(18d + 4)/α_d⌉ + 2.
H_n denotes any d-regular graph on n vertices with girth ≥ g_d and e(S, V∖S) ≥ α_d|S| for all |S| ≤ n/2.

**Theorem F.** Fix d ≥ 3. There are n₀(d) and, for n → ∞ with nd even, the following hold.
1. **(Regularity.)** For n ≥ n₀(d), every maximizer of A over 𝒢_{n,nd/2} is d-regular.
2. **(Sharp gap.)** A*_reg(n,d) − A*_irr(n,d) = (1 + o(1))/(dn).
3. **(Optimal irregular degree sequence.)** For n ≥ n₀(d), every maximizer of A over the irregular members of 𝒢_{n,nd/2} has
   exactly one vertex of degree d − 1, exactly one vertex of degree d + 1, and n − 2 vertices of degree d.
4. **(Near-optimality of high-girth expanders.)** H_n exists for all large n with nd even, and
   A*_reg(n,d) − A(H_n) = O(n^{−1−1/d}(ln n)^{2+1/d}). For d = 3 this is O(n^{−4/3}(ln n)^{7/3}).
5. **(Matching construction.)** Let u ∈ V(H_n), and let v, x be distinct neighbours of u. Then G₁ := H_n − ux + vx is an irregular
   member of 𝒢_{n,nd/2} with A(H_n) − A(G₁) ≤ (1 + o(1))/(dn).

All o(·), O(·) and n₀(d) depend on d only. n₀(d) is not explicit.

---

## 1. Tail control, cut events, external tools

**1.1 Notation.**
* δ(v) is the set of edges at v.
* For S ⊆ V, ∂S = ∂_G S is the set of edges with exactly one end in S.
* B_S is the event that every edge of ∂S fails, so P(B_S) = p^{|∂S|}. Its *edge set* is E(B_S) := ∂S, its *weight* is
  w(B_S) := |∂S|, and its *support* is S.
* I_v := B_{{v}} and J_e := B_{{a,b}} for e = ab ∈ E. For d = 3, B_P for a 3-vertex set P inducing a path.
* All these events are increasing in the set of failed edges.
* D := {v : deg v ≠ d}, D⁻ := {v : deg v < d}, T := Σ_v (d − deg v)⁺ (the *deficiency*), k := |D⁻|.
* Since Σ_v(deg v − d) = 0, the total surplus Σ_v(deg v − d)⁺ also equals T, and |D| ≤ 2T.
* p₊ := (3d(d+1) ln n / n)^{1/d} and p_* := n^{−1/d}.
* ψ(p) := p^{2d−2}(1−p)² + 2p^{3d−2}(1−p) − p^{4d−3}(1−2p).
* Y(p) := np^d + (nd/2)ψ(p) + 𝟙[d=3]·3np⁵.
* ε(p) := n p^{2d}. C, C', c denote constants depending only on d, possibly different at each occurrence.

**Lemma 1.1 (cut events).** For G connected on n vertices, G_p is disconnected if and only if B_S occurs for some S with
1 ≤ |S| ≤ n/2 and G[S] connected.
*Proof.* If G_p is disconnected, let S be the vertex set of a smallest component. Then |S| ≤ n/2. G_p[S] is connected, so G[S] is.
Every edge of ∂S failed. Conversely, B_S with ∅ ≠ S ≠ V isolates S from the rest. ∎

**Lemma 1.2 (counting; X6).** In a graph of maximum degree ≤ Δ, a vertex lies in at most (eΔ)^j connected vertex sets of size j.

**Lemma 1.3 (tail).** For every connected G with n ≥ 3 vertices and average degree d, and every p ≥ p₊: R_G(p) ≤ n^{−3}.
*Proof.*
1. Let k' be the number of vertices of degree ≥ d + 1. Then nd ≥ k'(d+1) + (n − k'), so at least n/d vertices have degree ≤ d.
2. The subgraph they induce has maximum degree ≤ d. So a greedy **independent set** I among them has |I| ≥ n/(d(d+1)).
3. The stars δ(v), v ∈ I, are pairwise disjoint. So the events I_v, v ∈ I, are independent, and each has probability ≥ p^d. Any
   one of them disconnects G.
4. Hence R_G ≤ (1 − p^d)^{|I|} ≤ exp(−np^d/(d(d+1))) ≤ exp(−3 ln n) for p ≥ p₊. ∎

(This is not a union bound. It uses the independence of the isolation events of an independent set of low-degree vertices.)

**Lemma 1.4 (comparison graph; X2, X3, X4).** For all large n with nd even, H_n exists. It is connected.
*Proof.*
* Let H be a uniformly random simple d-regular graph on n vertices. By X2, P(girth ≥ g_d) → c(d, g_d) > 0. By X3,
  P(λ₂(H) ≤ 2√(d−1) + 0.01) → 1. So both hold with probability ≥ c/2 for large n, and some H has both properties.
* By X4, e(S, S^c) ≥ (d − λ₂)|S||S^c|/n ≥ α_d|S| for |S| ≤ n/2. Connectivity follows. ∎

**Lemma 1.5 (integrals).** For j ≥ 0: ∫₀^∞ p^j e^{−np^d} dp = (1/d)Γ((j+1)/d) n^{−(j+1)/d} (substitute t = np^d). In particular:
* (I1) ∫₀^{p₊} p^{d−1}e^{−np^d} dp = (1/(dn))(1 − n^{−3d(d+1)});
* (I2) ∫₀^∞ ε(p)e^{−np^d} dp = O(n^{−1−1/d});
* (I3) ∫₀^{p₊} ε(p) dp = n p₊^{2d+1}/(2d+1) = O(n^{−1−1/d}(ln n)^{2+1/d});
* (I4) ∫₀^∞ p^j e^{−np^d} dp = o(1/n) for every j ≥ d, and ∫₀^{p₊} p^j dp = o(1/n) for j ≥ d;
* (I5) for ε', E ≥ 0 with **ε' + E ≤ 1/3**, x ≥ 0 and 0 ≤ a ≤ 1 [R1]:
  e^{ε'} − e^{−ε'} ≤ 3ε',  e^{−ε'} − e^{−x+ε'+E} ≥ (1 − e^{−x}) − 3(ε' + E),  and e^{ε'} − e^{−ε'}(1 − a) ≤ 3ε' + a.

*Proof of (I5).* Use e^{−y} ≥ 1 − y, and e^y ≤ 1 + 1.2y for 0 ≤ y ≤ 1/3 (convexity, e^{1/3} < 1.4), applied with y = ε' + E ≤ 1/3. Every
application below satisfies this. Then
e^{−ε'} − e^{−x}e^{ε'+E} ≥ 1 − ε' − e^{−x} − 1.2(ε' + E). Also e^{ε'} − e^{−ε'} = 2 sinh ε' ≤ 2.04ε'. ∎

**1.6 External results (complete list).**
* **X1 (MNPS).** Mousset, Noever, Panagiotou, Samotij, *On the probability of nonexistence in binomial subsets*, Ann. Probab. 48
  (2020) 493–525, **Theorem 11**. The setting:
  * Ω is finite; each ω ∈ Ω lies in Ω_p independently. γ_1, …, γ_N ⊆ Ω, X_i = 𝟙[γ_i ⊆ Ω_p], and i ~ j iff γ_i ∩ γ_j ≠ ∅.
  * κ_j is the sum, over dependency-connected j-sets 𝒱, of the joint cumulant κ(X_i : i ∈ 𝒱).
  * Δ_j is the sum of P(X_i = 1 ∀i ∈ 𝒱) over the same sets, and δ_j is the same sum with each term multiplied by
    max_{i∈𝒱} E X_i.
  * δ_{1,K} := Σ_{j≤K} δ_j and Δ_{k+1,K} := Σ_{k+1≤j≤K} Δ_j. ρ_{k+1} := max_{|𝒱|≤k+1} P(∃ i ∈ 𝒱 ∪ ∂𝒱 : X_i = 1).

  For every k and ε > 0 there is K = K(k, ε) such that ρ_{k+1} ≤ 1 − ε implies
  |log P(X = 0) + κ_1 − κ_2 + ⋯ + (−1)^{k+1}κ_k| ≤ K(δ_{1,K} + Δ_{k+1,K}).

  We use k = 3, ε = 1/2, Ω = E(G) and Ω_p = the set of failed edges.
* **X2 (girth of random regular graphs).** Bollobás 1980; Wormald 1981. For fixed d ≥ 3 and g, the numbers of cycles of
  lengths 3, …, g − 1 in a uniform random d-regular graph converge jointly to independent Poisson variables. Hence
  P(girth ≥ g) → exp(−Σ_{k=3}^{g−1}(d−1)^k/(2k)) > 0.
* **X3 (spectral gap).** Bordenave, *A new proof of Friedman's second eigenvalue theorem and its extension to random lifts*,
  Ann. Sci. ÉNS (2020), **Theorem 1**: for uniform simple d-regular graphs, d ≥ 3, max(λ₂, |λ_n|) ≤ 2√(d−1) + ε whp.
* **X4 (expander mixing / edge Cheeger).** For a d-regular graph, e(S, S^c) ≥ (d − λ₂)|S||S^c|/n (e.g. Alon–Milman; Hoory–Linial–
  Wigderson, Bull. AMS 2006, §2).
* **X5 (Harris).** Harris 1960; Fortuin–Kasteleyn–Ginibre: for product measure on {0,1}^E, if A is increasing and B is decreasing,
  then P(A ∩ B) ≤ P(A)P(B).
* **X6 (counting connected sets).** A vertex of a graph of maximum degree Δ lies in ≤ (e(Δ−1))^{j−1} ≤ (eΔ)^j connected j-sets
  (e.g. Bollobás, *The Art of Mathematics*, Problem 45; via the count of subtrees of the infinite Δ-ary tree).
* **X7 (Bonferroni).** P(∪A_i) ≥ Σ P(A_i) − Σ_{i<j} P(A_i ∩ A_j).

**1.7 Cumulant bounds used throughout.** For a dependency-connected set 𝒱 of events B_S, write U = U(𝒱) for the union of their
edge sets and W = W(𝒱) for the union of their supports.
* P(all events of 𝒱) = p^{|U|}.
* The joint cumulant is Σ_π (|π|−1)!(−1)^{|π|−1} ∏_{B∈π} p^{|U_B|}. Since Σ_B |U_B| ≥ |U|, each product is ≤ p^{|U|}. The sum of
  the absolute coefficients is 2 for |𝒱| = 2 and 6 for |𝒱| = 3. Hence |κ(𝒱)| ≤ 6p^{|U|}.
* The δ-term of 𝒱 is ≤ p^{|U| + min_{A∈𝒱} w(A)}.

---

## 2. Edge-local cumulants

**Lemma 2.1 (Lemma E).** Let ab ∈ E with deg a = deg b = d. The events I_a, I_b, J_ab have probabilities p^d, p^d, p^{2d−2}. Each
intersection of two or three of them is the event that δ(a) ∪ δ(b) fails, which has 2d − 1 edges. Then:
* the κ₂-contribution of the three dependent pairs is 3p^{2d−1} − p^{2d} − 2p^{3d−2};
* the κ₃-contribution of the triple is p^{2d−1} − 2p^{3d−1} − p^{4d−3} + 2p^{4d−2};
* hence −P(J_ab) + κ₂ − κ₃ = −ψ(p).

Moreover 0 ≤ ψ ≤ 4p^{2d−2} for 0 ≤ p ≤ 1/3, and ψ ≤ p⁴ when d = 3.
*Proof.*
* κ(X,Y) = E[XY] − EX·EY gives (p^{2d−1} − p^{2d}) + 2(p^{2d−1} − p^{3d−2}).
* κ(X,Y,Z) = E[XYZ] − Σ E[XY]E[Z] + 2EX·EY·EZ = p^{2d−1} − (p^{4d−3} + 2p^{3d−1}) + 2p^{4d−2}.
* Summing: −p^{2d−2} + 2p^{2d−1} − p^{2d} − 2p^{3d−2} + 2p^{3d−1} + p^{4d−3} − 2p^{4d−2} = −ψ.
* ψ ≥ p^{2d−2}[(2/3)² − p^{2d−1}] > 0, and ψ ≤ p^{2d−2} + 2p^{3d−2} + p^{4d−3} ≤ 4p^{2d−2}.
* For d = 3: ψ − p⁴ ≤ p⁴(−2p + p² + 2p³ + p⁵) < 0. ∎

---

## 3. Cluster-weight lemmas and the two-sided expansion

**Setting S(F, Q).**
* F is a connected simple graph on n ≥ 15 vertices, and Q ⊆ V(F) is a set of vertices each of degree d in F.
* The *standard events on Q* are:
  * I_v (v ∈ Q) and J_e (e ∈ E_Q := E(F[Q]));
  * if d = 3, also B_P for every 3-set P ⊆ Q such that F[P] is a path.
* (0.2) Distinct standard events have distinct edge sets: for S ≠ S' of size ≤ 3 < n/2, ∂S Δ ∂S' = ∂(S Δ S') ≠ ∅, since F is
  connected.
* (0.3) *Locality.* If B_S, B_{S'} share an edge ab with a ∈ S, then a ∈ S' or b ∈ S'. In the second case a, b ∈ Q, so ab ∈ E_Q.
  Hence the support union W of a dependency-connected set is connected in F[Q].
* A set 𝒱 of standard events is *edge-local* if 𝒱 ⊆ {I_a, I_b, J_ab} for one edge ab ∈ E_Q.

**Lemma 3.1 (Lemma W; d ≥ 4).** In S(F, Q) with d ≥ 4, let 𝒱 be a dependency-connected set of **at least two distinct** standard
events that is not edge-local. Then |U(𝒱)| ≥ 3d − 4.
*Proof.*
1. Order 𝒱 so that each event depends on an earlier one. The support union starts with ≤ 2 vertices. It ends with ≥ 3, because a
   union inside {a, b} with ab ∈ E_Q would make 𝒱 edge-local, and two dependent I's are adjacent. Consider the first step at which
   it reaches ≥ 3 vertices.
2. Before that step, either the support is {a} and the events so far are {I_a}, or the support is {a, b}, ab ∈ E_Q, and the events
   so far include J_ab or both I_a and I_b. In the latter case U ⊇ ∂{a,b}, which has 2d − 2 edges.
3. The added event A gives:
   * A = I_w, w ∉ {a,b}: |∂{a,b} ∪ δ(w)| ≥ (2d − 2) + (d − 2).
   * A = J_ay, y ∉ {a,b}: U ⊇ δ(a) ∪ δ(b) ∪ δ(y), which has ≥ 3d − 3 edges (ab ∈ ∂{a,y} and ay ∈ ∂{a,b}).
   * A = J_xy, {x,y} ∩ {a,b} = ∅: |∂{x,y} ∪ ∂{a,b}| ≥ 2(2d − 2) − 4 ≥ 3d − 4.
   * From the support {a}, A = J_xy with a ∉ {x,y}: |δ(a) ∪ ∂{x,y}| ≥ d + (2d − 2) − 2.

   Unions only grow. ∎

**Lemma 3.2 (Lemma W3, simplified; d = 3).** In S(F, Q) with d = 3, let 𝒱 be a dependency-connected set of at least two distinct
standard events. Let s := |W(𝒱)|, e := e(F[W]) and β := e − s + 1.
* (a) |U| ≥ 5.
* (b) If 𝒱 is not edge-local and |U| ≤ 5, then |U| = 5, s ≤ 6, and F[W] contains a cycle of length 3 or 4.
* (c) Hence, if F[Q] has no cycle of length ≤ 4, every non-edge-local 𝒱 has |U| ≥ 6.

*Proof.*
1. **Pairs (a).** Two distinct dependent standard events A ≠ B have |E_A ∪ E_B| ≥ 5:
   * a B_P alone has weight 5;
   * I_a, I_b (dependent means adjacent) give |δ(a) ∪ δ(b)| = 5;
   * two J's have distinct 4-sets by (0.2);
   * δ(v) ⊄ ∂{x,y}: if v ∉ {x,y}, the three neighbours of v cannot all lie in {x,y}; if v = x, then xy ∈ δ(v) ∖ ∂{x,y}.

   A dependency-connected 𝒱 with ≥ 2 events contains a dependent pair, so |U| ≥ 5.
2. **Counting.**
   * ∂W ⊆ U: an edge leaving W leaves the support containing its inner end.
   * Every vertex of W lies in Q and has degree 3 in F, so |∂W| = 3s − 2e.
   * Call x, y ∈ W *inseparable* if every support of 𝒱 contains both or neither. Each class lies inside one support (≤ 3 vertices,
     inducing a tree), so it induces a forest, and there are ≥ s/3 classes.
   * An edge of F[W] joining two classes lies in ∂S_i for a support S_i containing exactly one of its ends. So it is in U but not
     in ∂W. At most Σ_classes(|class| − 1) ≤ 2s/3 edges of F[W] lie inside classes. Hence

         |U| ≥ |∂W| + (e − 2s/3) = 7s/3 − e,   and   |U| ≥ |∂W| + 1 if β ≥ 1,

     because a cycle cannot lie inside one class.
3. **s ≤ 6.** F[W] has maximum degree ≤ 3, so e ≤ 3s/2 and |U| ≥ 7s/3 − 3s/2 = 5s/6. With |U| ≤ 5 this gives s ≤ 6.
4. **A short cycle.** Suppose |U| = 5, 𝒱 is not edge-local, and F[W] has no cycle of length ≤ 4.
   * *β ≤ 1.* If β ≥ 2, either some block of F[W] has cyclomatic number ≥ 2, or two blocks contain cycles.
     * In the first case the block is 2-connected and not a cycle, so it contains a theta subgraph: three internally disjoint
       paths of lengths a ≤ b ≤ c between two vertices. Girth ≥ 5 gives a + b ≥ 5, so b ≥ 3 and c ≥ 3, and the theta has
       a + b + c − 1 ≥ 7 vertices.
     * In the second case two cycles of length ≥ 5 in different blocks share at most one vertex. That vertex would have degree ≥ 4,
       so they are disjoint and s ≥ 10.

     Both contradict s ≤ 6.
   * *s = 1:* every event of 𝒱 is I_a, so |𝒱| = 1, contradicting |𝒱| ≥ 2. *s = 2:* W = {a, b} with ab ∈ E_Q (W is connected
     by (0.3)), so 𝒱 is edge-local. Excluded [R6].
   * *s = 3:* F[W] is a path and |∂W| = 5 = |U|. No edge of F[W] joins two classes, and F[W] is connected, so all of W is one
     class. Every support then equals W, so 𝒱 = {B_W}, contradicting the assumption of at least two distinct events [R6].
   * *4 ≤ s ≤ 6, β = 0:* |U| ≥ |∂W| = s + 2 ≥ 6.
   * *β = 1:* the cycle has length ≥ 5, so s ≥ 5, and |U| ≥ |∂W| + 1 = s + 1 ≥ 6.

   Every case contradicts |U| = 5. (b) follows, and (c) follows from (a) and (b). ∎

*Supplementary verification, not a logical dependency.* `experiments/check_cubic_defects.py` found no violation among 470,076
standard clusters with |U| ≤ 5 (all cubic graphs, n = 10–16). `results/review_S3_*` contain the exact list of such clusters
(K3, K4 − e, K_{2,3} + e). The list is not needed above.

**Proposition 3.3 (two-sided expansion on a locally d-regular set; Lemmas C and C₃).** Assume S(F, Q). If d = 3, assume also that
F[Q] has no cycle of length ≤ 4. Let 𝓕_Q be the set of standard events on Q, N_Q := Σ_{y∈Q} C(deg_{F[Q]} y, 2) and

    Y_Q := |Q|p^d + |E_Q|ψ(p) + 𝟙[d=3]·N_Q p⁵.

There are C, p₁ > 0 depending only on d such that, for 0 < p ≤ p₁,

    |log P(no event of 𝓕_Q) + Y_Q| ≤ C n p^{2d}.

*Proof.*
1. *Bounded dependency.* Supports are connected subsets of F[Q] of size ≤ 3, and F[Q] has maximum degree ≤ d. So each vertex lies
   in ≤ C supports (X6). An event has ≤ 3d edges, and each edge has 2 ends. By (0.3) each event depends on ≤ M_Q := 6dC others, and
   |𝓕_Q| ≤ Cn. Hence ρ₄ ≤ 4(1 + M_Q)p^d ≤ 1/2 for p ≤ p₁. Apply X1 with k = 3, ε = 1/2, K = K(3, 1/2). An event lies in
   ≤ (eM)^j dependency-connected j-sets.
2. *Exact part.*
   * The singletons give −|Q|p^d − |E_Q|p^{2d−2} and, for d = 3, −N_Q p⁵. For d = 3 the connected 3-subsets of F[Q] are exactly
     the induced paths, since there are no triangles, and each has exactly one centre, so there are N_Q of them.
   * The edge-local pairs and triples of each ab ∈ E_Q turn −p^{2d−2} into −ψ (Lemma 2.1, which uses only deg a = deg b = d).
   * The total is −Y_Q.
3. *All other terms are O(p^{2d}) each.*
   * Non-edge-local κ- and Δ-terms (|𝒱| ≥ 2) have |U| ≥ 3d − 4 ≥ 2d for d ≥ 4 (Lemma 3.1), and |U| ≥ 6 = 2d for d = 3
     (Lemma 3.2(c)). By §1.7 each is ≤ 6p^{2d}.
   * Every set of ≥ 4 events is non-edge-local.
   * δ-terms: singletons give (E X_i)² ≤ p^{2d}. A cluster of size ≥ 2 gives ≤ p^{|U| + min w} ≤ p^{2d}, because |U| ≥ min w ≥ d
     (every weight is ≥ d) [R5].
   * There are ≤ C n clusters of size ≤ K.

   So the remainder is ≤ C n p^{2d}. ∎

---

## 4. Cubic defect charging (d = 3)

In this section d = 3 and G ∈ 𝒢_{n,3n/2} is arbitrary: regular or not, possibly with short cycles. Assume n ≥ 250.
* V_far := {v : dist_G(v, D) ≥ 3} (so V_far = V if D = ∅), G_far := G[V_far], E_far := E(G_far).
* 𝓕_G := {B_S : S ⊆ V_far, G[S] connected, |S| ≤ 7, |∂S| ≤ 5}.
* B_S is *standard* if G[S] is a tree, and a *defect* otherwise.
* 𝓕*_G := 𝓕_G minus every defect B_S for which some B_{S'} ∈ 𝓕_G has ∂S' ⊊ ∂S (a *dominated* defect).
* N := Σ_{y∈V_far} C(deg_{G_far} y, 2) and Y_far := |V_far|p³ + |E_far|ψ + Np⁵.

**Lemma 4.1 (Lemma 0).**
* (0.1) Every vertex of V_far, and every neighbour of one, has degree 3. For S ⊆ V_far with G[S] connected,
  |∂S| = 3|S| − 2e(S) = |S| + 2 − 2β(S). So the standard events of 𝓕_G are exactly the standard events on Q = V_far in S(G, V_far),
  with weights 3, 4, 5. Trees with |S| ≥ 4 have weight ≥ 6.
* (0.2) Events of 𝓕_G have pairwise distinct edge sets (|S| ≤ 7 < n/2, G connected).
* (0.3) *G_far-locality.* If B_S, B_{S'} ∈ 𝓕_G share an edge ab with a ∈ S, then a ∈ S', or b ∈ S' ⊆ V_far and ab ∈ E_far. So the
  support union W of a dependency-connected set is connected in G_far.
* (0.4) G_far has maximum degree 3. By X6 a vertex lies in ≤ Σ_{j≤7}(3e)^j ≤ 2(3e)⁷ connected sets of size ≤ 7 of G_far, so
  |𝓕_G| ≤ 2(3e)⁷n. By (0.3), an event depending on B_S has a support containing an end of one of the ≤ 5 edges of ∂S. These
  have ≤ 10 ends, each in ≤ 2(3e)⁷ supports. So each event depends on ≤ M := 20(3e)⁷ others [R8].
* (0.5) P(no event of 𝓕*_G) = P(no event of 𝓕_G). If B_S ∈ 𝓕_G, choose B_{S'} ∈ 𝓕_G with ∂S' ⊆ ∂S inclusion-minimal. It is
  undominated, hence in 𝓕*_G, and B_S ⊆ B_{S'}.
* Every event of 𝓕_G implies that G_p is disconnected (Lemma 1.1, since |S| ≤ 7 < n).

**Lemma 4.2 (Lemma D, domination).** Let B_{S_0} ∈ 𝓕_G be a dominated defect with |S_0| ≤ 6 and w(S_0) ≤ 4. Let A* = B_{S*} have
minimum weight among the events of 𝓕_G with E_{A*} ⊊ ∂S_0. Then A* ∈ 𝓕*_G is a defect, w(A*) ≤ w(S_0) − 1, and S* ∪ S_0 is
connected in G_far.
*Proof.*
1. A* is undominated: an event B with E_B ⊊ E_{A*} would have smaller weight.
2. w(A*) ≤ w(S_0) − 1 ≤ 3.
3. If A* were standard, then w(A*) = 3 and A* = I_x, so w(S_0) = 4.
   * x ∉ S_0, since δ(x) would otherwise contain an edge inside the connected set S_0, which has ≥ 3 vertices.
   * So all three neighbours of x lie in S_0, and x ∈ V_far.
   * Then S' := S_0 ∪ {x} ⊆ V_far is connected, |S'| ≤ 7, and |∂S'| = w(S_0) − 3 = 1. So B_{S'} ∈ 𝓕_G with E ⊊ ∂S_0 and smaller
     weight, contradicting minimality.
4. Connectivity: take ab ∈ E_{A*} ⊆ ∂S_0 with a ∈ S_0. Then a ∈ S*, or b ∈ S* ⊆ V_far. ∎

**Lemma 4.3 (Lemma W3(a)).** If 𝒱 ⊆ 𝓕*_G is dependency-connected, |𝒱| ≥ 2, and contains a defect A, then |U(𝒱)| ≥ w(A) + 1.
*Proof.* Take B ∈ 𝒱 ∖ {A}. If E_B ⊆ E_A, then E_B ⊊ E_A by (0.2), so A would be dominated. ∎

**Lemma 4.4 (Lemma P, defects are net penalties).** There are absolute constants p_P > 0 and C such that for every G as above and
0 < p ≤ p₂:

    log P(no event of 𝓕*_G) ≤ −Y_far − ½ Σ_{A ∈ 𝓕*_G defect} p^{w(A)} + C n p⁶ ≤ −Y_far + C n p⁶.

*Proof.*
**P1.** Every event has weight ≥ 1: weight 0 would make S a component. So ρ₄ ≤ 4(1 + M)p ≤ 1/2 for p ≤ 1/(8(M+1)). Apply X1
(k = 3, ε = 1/2, K = K(3, 1/2)):

    log P ≤ −κ₁ + κ₂ − κ₃ + K(δ_{1,K} + Δ_{4,K}),

with all sums over dependency-connected subsets of 𝓕*_G of size ≤ K. Each term t has |t| ≤ 6p^{h(t)}, where h = |U| for κ- and
Δ-terms and h = |U| + min w for δ-terms (§1.7).

**P2 (exact part).** Let t₃ be the number of triangles of G_far.
* Singletons of standard events give −|V_far|p³ − |E_far|p⁴ − (N − 3t₃)p⁵. Of the N centred 2-paths of G_far, exactly the 3t₃
  lying in triangles do not span induced paths.
* The edge-local pairs and triples (edges of E_far) contribute by Lemma 2.1. All of I_a, I_b, J_ab lie in 𝓕*_G, since standard
  events are never removed.
* So the exact part equals **−Y_far + 3t₃p⁵**. Defect singletons give −Σ_A p^{w(A)}.

**P3 (h ≥ 6).** All remaining terms with h ≥ 6 total ≤ C n p⁶, because there are ≤ C n clusters of size ≤ K (by (0.4)). This class
contains:
* the δ-terms of standard singletons (h = 6);
* the δ-terms of all standard-only clusters of size ≥ 2 (h ≥ 5 + 3);
* the κ- and Δ-terms of standard-only non-edge-local clusters with |U| ≥ 6;
* every term with h ≥ 6 of a cluster containing a defect [R4].

**P4 (h ≤ 5: complete list, with charges).** Each term below is *charged* to a defect A* ∈ 𝓕*_G with w(A*) ≤ h − 1:
* **C1.** Any term with h ≤ 5 of a cluster (|𝒱| ≥ 2) containing a defect A [R4]. Charge to A: h ≥ |U| ≥ w(A) + 1 (Lemma 4.3).
* **C2.** δ-terms p^{2w(A)} of defect singletons with 2w(A) ≤ 5. Charge to A.
* **C3.** κ- and Δ-terms of standard-only, non-edge-local clusters with |U| ≤ 5.
  * By Lemma 3.2(b) applied in S(G, V_far) (valid by (0.1)–(0.3)), |U| = 5, |W| ≤ 6, and G[W] contains a cycle of length ≤ 4.
  * Let S_0 be the vertex set of a **shortest** cycle of G[W], so |S_0| ∈ {3, 4}. A chord would give a shorter cycle, and G[W] is
    an induced subgraph, so G[S_0] is exactly that cycle. Hence |∂S_0| = 3|S_0| − 2|S_0| = |S_0| ≤ 4.
  * Also S_0 ⊆ W ⊆ V_far is connected with |S_0| ≤ 7, so B_{S_0} ∈ 𝓕_G is a defect of weight ≤ 4 = h − 1.
  * Charge to B_{S_0} if it is kept. Otherwise charge to the A* of Lemma 4.2, which applies since |S_0| ≤ 4 and w ≤ 4, and has
    w(A*) ≤ 3.
* **C4.** The surplus +3p⁵ of each triangle of G_far (the term +3t₃p⁵ of P2). The triangle's vertex set S_0 gives a defect of
  weight 3. Charge 3p⁵ to it if kept, or else to the A* of Lemma 4.2. Then w(A*) ≤ 3 ≤ 5 − 1.

*Completeness.*
* Singletons are in P2 (standard), P2 (defect) or C2/P3 (δ-terms).
* Clusters with ≥ 2 events either contain a defect (C1) or are standard-only.
* Standard-only clusters are either edge-local, with κ-terms in P2 and δ-terms in P3, since there are no edge-local Δ-terms of
  size ≥ 4, or non-edge-local with |U| ≥ 5, which falls in C3 (|U| = 5) or P3 (|U| ≥ 6).

**P5 (bounded charges).** In each category, the charged object and the support S* of its receiving defect lie in a G_far-connected
set of ≤ R := 7·2⁵ + 7 vertices:
* C1: S* ⊆ W. A cluster with |U| ≤ 5 has ≤ 2⁵ events, since their edge sets are distinct subsets of U.
* C3: W is G_far-connected with |W| ≤ 6, S_0 ⊆ W, and S* ∪ S_0 is G_far-connected (Lemma 4.2).
* C4: the triangle and S* are as in C3.
* C2: trivial.

G_far has maximum degree 3, so a vertex lies in a bounded number of G_far-connected sets of size ≤ R (X6). Each such set carries a
bounded number of clusters and triangles. Hence every defect receives at most M₀ charges (absolute), and each charge is
≤ 6K p^{w(A*)+1}. (Distances are measured in G_far; G itself may contain vertices of unbounded degree.)

**P6 (conclusion; the triangle term counted once).** The exact part P2 contributes −Y_far + 3t₃p⁵. The term +3t₃p⁵ **is** the sum
of the C4 charges, so it is not counted again. Write Σ_{C1–C3} for the remaining charges. Then

    log P ≤ −Y_far − Σ_A p^{w(A)} + Σ_{C1–C3} + 3t₃p⁵ + C n p⁶
          = −Y_far − Σ_A p^{w(A)} + Σ_{C1–C4} + C n p⁶
          ≤ −Y_far − Σ_A p^{w(A)}(1 − 6K M₀ p) + C n p⁶.

For p ≤ p_P := min(1/(8(M+1)), 1/(12KM₀)), the bracket is ≥ ½ [R7: renamed from p₂]. ∎

**Lemma 4.5 (Lemma Y).** For 0 ≤ p ≤ 1/3: 0 ≤ Y − Y_far ≤ 20Tp³ + 60Tp⁴ + 108Tp⁵ ≤ 180Tp³.
*Proof.*
* |D| ≤ 2T and Σ_{v∈D} deg v = 3|D|. Vertices at distance 1 or 2 from D number ≤ Σ_{v∈D} deg v + 2Σ_{v∈D} deg v = 9|D|, since
  their degrees are 3. So |V ∖ V_far| ≤ 10|D| ≤ 20T.
* |E ∖ E_far| ≤ Σ_{v∉V_far} deg v = 3|V∖V_far| ≤ 60T.
* A far vertex with k neighbours outside V_far loses 3 − C(3−k, 2) ≤ 2k centred paths. There are ≤ 24T edges from V_far to its
  complement, so 3n − N ≤ 3·20T + 2·24T = 108T.
* Since 0 ≤ ψ ≤ p⁴, Y − Y_far ≤ 20Tp³ + 60Tp⁴ + 108Tp⁵. ∎

---

## 5. Far-family bound for every d, and near-optimality of H_n

**Definition (far family).** For G ∈ 𝒢_{n,nd/2}:
* d ≥ 4: V_far := {v : dist(v, D) ≥ 3} and 𝓕^far_G := {I_w : w ∈ V_far} ∪ {J_e : e ∈ E(G[V_far])}, the standard events on
  Q = V_far.
* d = 3: 𝓕^far_G := 𝓕*_G of §4.

**Lemma 5.1 (far-family bound).** Let Λ₃ := 180 and Λ_d := 10d + 10d³ (d ≥ 4). Let p₂(d) := min(1/3, p₁, p_P), with p₁ from
Proposition 3.3 and p_P from Lemma 4.4 (d = 3 only) [R7]. There is C such that for every G ∈ 𝒢_{n,nd/2} (n ≥ n₁(d)) and
0 < p ≤ p₂(d):
* (i) every event of 𝓕^far_G implies that G_p is disconnected;
* (ii) every edge of every event of 𝓕^far_G has no end in D;
* (iii) log P(no event of 𝓕^far_G) ≤ −Y + Λ_d T p^d + C n p^{2d}.

*Proof.*
* (i) Lemma 1.1.
* (ii) Each such edge lies in ∂S with S ⊆ V_far. So it has an end at distance ≥ 3 from D, and its other end is at distance ≥ 2.
* (iii), d = 3: Lemmas 4.4 and 4.5.
* (iii), d ≥ 4: Proposition 3.3 with F = G and Q = V_far, whose vertices have degree d (V_far is at distance ≥ 3 from D). This
  gives log P ≤ −|V_far|p^d − |E_far|ψ + C n p^{2d}.
  * As in Lemma 4.5, |V ∖ V_far| ≤ |D| + dΣ_{v∈D} deg v ≤ (1 + d²)|D| ≤ (2 + 2d²)T.
  * |E ∖ E_far| ≤ d|V ∖ V_far| ≤ (2d + 2d³)T.
  * With ψ ≤ 4p^{2d−2} ≤ 4p^d: Y − |V_far|p^d − |E_far|ψ ≤ (2+2d²)Tp^d + 4(2d+2d³)Tp^d ≤ Λ_d T p^d. ∎

**Theorem 5.2 (near-optimality; Theorem F(4)).** For n large, uniformly on 0 < p ≤ p₊:
* (U) every d-regular G ∈ 𝒢_{n,nd/2} has R_G ≤ exp(−Y + Cε(p));
* (L) R_{H_n} ≥ exp(−Y − Cε(p)) − Cε(p) − n^{−3}.

Consequently, for every d-regular G, A(G) − A(H_n) ≤ O(n^{−1−1/d}(ln n)^{2+1/d}).

*Proof.*
* **(U).** Here D = ∅ and T = 0. Use Lemma 5.1(i) and (iii), with p₊ ≤ p₂(d) for n large.
* **(L).**
  1. Let s_d := 2 for d ≥ 4 and s₃ := 3. H := H_n has girth ≥ g_d ≥ 5. So for 1 ≤ |S| ≤ s_d with H[S] connected, B_S is a standard
     event on Q = V(H).
  2. Proposition 3.3 with F = H and Q = V (F[Q] = H has no cycle of length ≤ 4; Y_Q = Y, because N_Q = 3n for d = 3) gives
     P(no standard event) ≥ e^{−Y−Cε}.
  3. By Lemma 1.1, R_H ≥ P(no standard event) − Σ P(B_S), the sum running over connected S with s_d < |S| ≤ n/2.
     * For |S| = j < g_d, H[S] is a tree, so |∂S| = (d − 2)j + 2. This is ≥ 2d for j ≥ s_d + 1 (3d − 4 ≥ 2d for d ≥ 4; 6 for
       d = 3). By X6 there are ≤ n(ed)^j such sets. With ed·p^{d−2} ≤ 1/2 the total is ≤ C n p^{2d}.
     * For |S| = j ≥ g_d, |∂S| ≥ α_d j. For p ≤ p₊ and n large, ed·p^{α_d/2} ≤ 1/2, so the total is
       ≤ Σ_{j≥g_d} n p^{α_d j/2} ≤ 2n p₊^{α_d g_d/2}. Each summand increases in p, so evaluating at p₊ is legitimate.
     * α_d g_d/2 ≥ 9d + 2 and p₊ ≤ n^{−1/(2d)} for n large, so this is ≤ 2n·n^{−4.5} ≤ n^{−3}.
* **Integration.** On (0, p₊], ε ≤ (3d(d+1) ln n)²/n → 0, so Cε ≤ 1/3. Also Y ≥ np^d (ψ ≥ 0). On [p₊, 1], R_G ≤ n^{−3} by
  Lemma 1.3. By (I5), (I2) and (I3):

      A(G) − A(H) ≤ ∫₀^{p₊} e^{−np^d}·3Cε dp + ∫₀^{p₊} Cε dp + 2n^{−3} = O(n^{−1−1/d}(ln n)^{2+1/d}).

  Since A*_reg ≥ A(H_n), this is Theorem F(4). ∎

---

## 6. Uniform deficiency penalty

**Theorem 6.1 (penalty).** Uniformly over irregular G ∈ 𝒢_{n,nd/2}, as n → ∞:
* (i) if every deficient vertex has degree d − 1, then A(H_n) − A(G) ≥ (min(k, 3) − o(1))/(dn);
* (ii) if some vertex has degree ≤ d − 2, then A(H_n) − A(G) ≥ (3 − o(1))/(dn).

*Proof.* Set H := H_n, and let T₀(d) := ⌈6e²d(d−1)/(1 − e^{−1})⌉ (T₀(3) = 421; any larger value also works).

**Step 1 (factorization).** The events I_v, v ∈ D⁻, have edge sets meeting D. The far events have edge sets avoiding D
(Lemma 5.1(ii)). So the two families depend on disjoint sets of edges, and both kinds of event disconnect G_p. Hence for all p:

    R_G ≤ P(no I_v, v ∈ D⁻)·P(no event of 𝓕^far_G).

By Lemma 5.1(iii), on (0, p₊] (n large): log P(no far event) ≤ −Y + Λ_d T p^d + Cε.

**Step 2 (large deficiency, T ≥ T₀).**
* G[D⁻] has maximum degree ≤ d − 1, so it has an independent set I* with |I*| ≥ |D⁻|/d. Since deg ≥ 1 (G connected),
  T ≤ (d − 1)|D⁻|, and so |I*| ≥ τ := max(1, T/(d(d−1))).
* The stars of I* are disjoint, so P(no I_v, v ∈ D⁻) ≤ ∏_{v∈I*}(1 − p^{deg v}) ≤ exp(−τp^{d−1}).
* For p ≤ p₃(d) := 1/(2Λ_d d(d−1)) we have Λ_d T p^d ≤ τp^{d−1}/2. So on (0, p₊], for n large:

      log R_G ≤ −Y − τp^{d−1}/2 + Cε.

* With (L), (I5) (x = τp^{d−1}/2), Y ≥ np^d and Lemma 1.3:

      A(H) − A(G) ≥ ∫₀^{p₊} e^{−Y}(1 − e^{−τp^{d−1}/2}) dp − O(n^{−1−1/d}(ln n)^{2+1/d}).

* The integrand is ≥ 0, so restrict it to [0, p_*]. There Y ≤ 1 + 2dn·p_*^{2d−2} + 3n p_*⁵𝟙[d=3] ≤ 2 for n large, so
  e^{−Y} ≥ e^{−2}. Use 1 − e^{−y} ≥ (1 − e^{−1})min(y, 1):
  * If τ ≤ 2n^{(d−1)/d}, then y ≤ 1 on [0, p_*], and the integral is ≥ e^{−2}(1 − e^{−1})τ/(2dn) ≥ 3/(dn), because
    τ ≥ T₀/(d(d−1)) ≥ 6e²/(1 − e^{−1}).
  * Otherwise, by monotonicity in τ, it is ≥ e^{−2}(1 − e^{−1})n^{(d−1)/d}/(dn) ≥ 3/(dn) for n large.

  So A(H) − A(G) ≥ (3 − o(1))/(dn), covering (i) and (ii) when T ≥ T₀.

**Step 3 (bounded deficiency, T < T₀).** Then k ≤ T < T₀ is bounded.
* *Case A (some w has deg w ≤ d − 2).* P(no I_v) ≤ 1 − p^{deg w} ≤ exp(−p^{d−2}). Put x := p^{d−2}.
* *Case B (all deficient vertices have degree d − 1).* For u ≠ v in D⁻, |δ(u) ∪ δ(v)| ≥ 2(d − 1) − 1. By X7,
  P(∪ I_v) ≥ kp^{d−1} − C(k,2)p^{2d−3}, so P(no I_v) ≤ exp(−kp^{d−1} + k²p^{2d−3}). Put x := kp^{d−1}.

In both cases, with E(p) := Λ_d T p^d + T²p^{2d−3}: R_G ≤ exp(−Y − x + Cε + E) on (0, p₊]. For n large, Cε + E ≤ 1/3 there. By
(L), (I5) and Lemma 1.3:

    A(H) − A(G) ≥ ∫₀^{p₊} e^{−Y}(1 − e^{−x}) dp − 3∫₀^∞ e^{−np^d}(Cε + E) dp − ∫₀^{p₊} Cε dp − 2n^{−3}.

* *Errors.* By (I2), (I3) and (I4) (p^d, p^{2d−3} with 2d − 3 ≥ d), these are o(1/n), with constants depending on T₀ only.
* *Main term, Case B.*
  * On (0, p₊], ψ ≤ 4p^{2d−2}, so Y ≤ np^d + c_d n p^{d+1} (for d = 3, 1.5np⁴ + 3np⁵ ≤ 5np⁴).
  * Also n p₊^{d+1} → 0 and x ≤ kp₊^{d−1} → 0. Hence e^{−Y}(1 − e^{−x}) ≥ e^{−np^d}(x − x²/2 − c_d n p^{d+1}x).
  * By (I1) and Lemma 1.5:

        ∫₀^{p₊} kp^{d−1}e^{−np^d} = (k/(dn))(1 − n^{−3d(d+1)}),
        ∫ (k²/2)p^{2d−2}e^{−np^d} = O(k²n^{−2+1/d}),
        ∫ c_d n k p^{2d} e^{−np^d} = O(k n^{−1−1/d}).

  * So A(H) − A(G) ≥ (k − o(1))/(dn).
* *Main term, Case A.* On [0, p_*], e^{−Y} ≥ e^{−2} and x ≤ 1. So the main term is ≥ e^{−2}(1 − e^{−1})∫₀^{p_*}p^{d−2} dp
  = c n^{−(d−1)/d}, which is ≫ 3/(dn).

Steps 2 and 3 give (i) and (ii). ∎

---

## 7. Matching irregular construction

**Proposition 7.1 (Theorem F(5)).** Let H := H_n, u ∈ V(H), v, x ∈ N_H(u) distinct, and G₁ := H − ux + vx. Then G₁ ∈ 𝒢_{n,nd/2} is
irregular (deg u = d − 1, deg v = d + 1), and

    A(H) − A(G₁) ≤ 1/(dn) + o(1/n).

*Proof.*
1. **Structure.**
   * x ∉ N_H(v), since u, v, x would otherwise form a triangle. So G₁ is simple. It is connected, via u–v–x.
   * A cycle of G₁ through vx consists of vx and a v–x path P of H − ux.
     * If P avoids u, then P + x–u–v is a cycle of H.
     * Otherwise, the u–x subpath of P plus ux is a cycle of H of length ≤ |P|.

     Either way |P| ≥ g_d − 2. So girth(G₁) ≥ g_d − 1 ≥ 5.
   * |∂_{G₁}S| ≥ |∂_H S| − 1 for all S. Δ(G₁) = d + 1.
   * Q := V ∖ {u, v} consists of vertices of degree d in G₁ (x lost u and gained v).
2. **Standard events.** Let s_d be as in §5. By Lemma 1.1, R_{G₁} ≥ P(no B_S with |S| ≤ s_d, G₁[S] connected) − Σ_{|S| > s_d}.
   Split the first family into 𝓕_Q (standard events on Q in S(G₁, Q)) and ℒ (supports meeting {u, v}).
   * Since girth(G₁) ≥ 5, every connected 3-set is an induced path.
   * |ℒ| ≤ C, since the supports are connected sets of size ≤ 3 through u or v.
   * P(I_u) = p^{d−1}. Every other A ∈ ℒ has weight ≥ ω_d, where ω₃ := 3 and ω_d := d + 1 for d ≥ 4. Indeed:
     * I_v has weight d + 1;
     * J_e with e meeting {u, v} has weight ≥ (d − 1) + d − 2 = 2d − 3;
     * for d = 3, a 3-path through u or v has weight ≥ 2 + 3 + 3 − 4 = 4.

     For d = 3 the exact sum is Σ_ℒ P = p² + p³ + 4p⁴ + 7p⁵ + 9p⁶ (`reports/review_theorem_K3.md`). Only the bound is used here.
   * Every event is increasing, and {no event of 𝓕_Q} is decreasing. By X5,
     P(A ∩ no 𝓕_Q) ≤ P(A)P(no 𝓕_Q), so

         P(no standard event of G₁) ≥ P(no event of 𝓕_Q)·(1 − p^{d−1} − C p^{ω_d}).

   * Proposition 3.3 (F = G₁, Q; for d = 3, G₁[Q] has girth ≥ 5) gives P(no event of 𝓕_Q) ≥ e^{−Y_Q − Cε} ≥ e^{−Y − Cε}. Here
     Y_Q ≤ Y, because |Q| ≤ n, |E_Q| ≤ nd/2, N_Q ≤ 3n and ψ ≥ 0.
3. **Larger components, s_d < |S| = j ≤ n/2.** There are ≤ n(e(d+1))^j connected j-sets, and ≤ (e(d+1))^j of them contain u (X6).
   * j < g_d − 1: G₁[S] is a tree, and |∂S| ≥ dj − 𝟙[u∈S] − 2(j−1) = (d−2)j + 2 − 𝟙[u∈S].
     * Sets avoiding u have weight ≥ 2d (as in §5) and total ≤ C n p^{2d}.
     * Sets containing u have weight ≥ (d−2)(s_d+1) + 1 =: ω'_d (ω'₃ = 5, ω'_d = 3d − 5), and total ≤ C p^{ω'_d}.
   * j ≥ g_d − 1: |∂S| ≥ α_d j − 1. With e(d+1)p^{α_d/2} ≤ 1/2, the total is ≤ 2n p₊^{α_d(g_d−1)/2 − 1} ≤ 2n p₊^{9d+1} ≤ n^{−3}.
     (Each summand increases in p, and α_d(g_d − 1)/2 ≥ 9d + 2.)

   Hence, on (0, p₊]:

       R_{G₁} ≥ e^{−Y−Cε}(1 − p^{d−1} − Cp^{ω_d}) − Cε − Cp^{ω'_d} − n^{−3}.

4. **Integration.** By Theorem 5.2(U) (H is regular), R_H ≤ e^{−Y+Cε} on (0, p₊], and R_H ≤ n^{−3} on [p₊, 1]. By (I5) with
   a = p^{d−1} + Cp^{ω_d}, and e^{−Y} ≤ e^{−np^d}:

       A(H) − A(G₁) ≤ ∫₀^∞ e^{−np^d}(3Cε + p^{d−1} + Cp^{ω_d}) dp + ∫₀^{p₊}(Cε + Cp^{ω'_d}) dp + 2n^{−3}.

   * ∫₀^∞ p^{d−1}e^{−np^d} = 1/(dn).
   * The ω_d-term is O(n^{−(ω_d+1)/d}): n^{−4/3} for d = 3, and n^{−1−2/d} for d ≥ 4.
   * ∫₀^{p₊} p^{ω'_d} = O(p₊^{ω'_d+1}) = O((ln n/n)²), since ω'_d + 1 ≥ 2d.
   * The ε-terms are as in (I2) and (I3).

   All error terms are o(1/n). ∎

---

## 8. The sharp gap and the optimal irregular degree sequence

*Proof of Theorem F.*
* **(4)** is Theorem 5.2, with H_n from Lemma 1.4.
* **(5)** is Proposition 7.1.
* **(2), lower bound for the gap.** By Theorem 6.1, every irregular G has A(G) ≤ A(H_n) − (1 − o(1))/(dn), using min(k, 3) ≥ 1
  (an irregular G has T ≥ 1). Since A*_reg ≥ A(H_n), A*_reg − A*_irr ≥ (1 − o(1))/(dn).
* **(2), upper bound.** By Proposition 7.1 and Theorem 5.2, A*_irr ≥ A(G₁) ≥ A(H_n) − (1 + o(1))/(dn) ≥ A*_reg − (1 + o(1))/(dn).
* **(1).** By (2), A*_irr < A*_reg for n ≥ n₀(d). So no irregular graph is a maximizer over 𝒢_{n,nd/2}.
* **(3).** Let G be irregular with T ≥ 2. Then either some vertex has degree ≤ d − 2, or all deficient vertices have degree d − 1
  and k = T ≥ 2. By Theorem 6.1, A(G) ≤ A(H_n) − (2 − o(1))/(dn) < A(G₁) for n ≥ n₀(d). So G is not an irregular maximizer, and
  every irregular maximizer has T = 1: one vertex of degree d − 1 and all other deficits zero. The total surplus equals T = 1, so
  there is exactly one vertex of degree d + 1. ∎

**Remarks.**
1. **Rate.** Collecting the error terms, the proof gives A*_reg − A*_irr = (1 + O(n^{−1/d}(ln n)^{2+1/d}))/(dn). The constants are
   not explicit.
2. **Thresholds.** n₀(d) inherits K(3, 1/2) from X1, the constants p₁, p_P, M₀, and the condition e(d+1)p₊^{α_d/2} ≤ 1/2.
   * For d = 3 the last alone needs n ≈ 10^{103}, and the corresponding condition in (L) needs n ≈ 10^{94}, since α₃ ≈ 0.081
     [R2; the earlier 10^{80} came from a different condition].
   * The theorem says nothing about computationally accessible n. Those are covered, for n ≤ 12, by the exhaustive
     certification in `results/exhaustive_exact/`.
3. **d = 2** is classical: C_n is the unique graph in its class that is optimal.
4. **Superseded results.** The conclusions of Theorems S and S₃ (regular maximizers; a gap ≥ c/n) follow from Theorem F(1)–(2).
   Their literal inequalities, which compare against an expander of the smaller girth g₀, are not reproved here [R3]. They would
   follow by re-running (L) with girth g₀, since the large-set term then still integrates to o(1/n).
5. **Relation to the refereed sources.** The choice g_d is larger than the girths used in Theorems S, K and K₃. Any fixed girth is
   available by X2, and requiring a larger girth costs nothing. Likewise T₀(3) = 421 here, against 426 in K₃; both satisfy the one
   inequality required.
