# The sharp fixed-degree theorem (unified statement for every fixed d ≥ 3)

Status: **assembly of results proved elsewhere**. Each part has the status of its source: Theorems S, S₃ and K are CORRECTED AND
VERIFIED; Theorem K₃ is VERIFIED (`reports/review_theorem_K3.md`). This file adds no new mathematics. It states the combined theorem and lists every
ingredient, so that the proof can be checked as one unit. Written 2026-12-04.

*Update (final consolidation, 2026-12-04).* The single, complete proof is now `theory/fixed_degree_proof.md`. That file and
`reports/proof_consolidation.md` take precedence over the proof map below. Corrections made here: the precise error in part 4,
the description of the tail bound (step 1), the description of W3 (step 2), and the numbering of the external results, which now
matches the consolidated proof.

## Statement

𝒢_{n,m} denotes the connected simple graphs with n vertices and m edges. A(G) = ∫₀¹ R_G(p) dp, where p is the edge failure
probability. A*_reg(n,d) and A*_irr(n,d) are the maxima of A over the d-regular and the irregular members of 𝒢_{n,nd/2}.

**Theorem F (fixed degree).** Fix d ≥ 3. As n → ∞ through values with nd even:

1. **Regularity of maximizers** (strong BKK conjecture for fixed d). For n ≥ n₀(d), every maximizer of A over 𝒢_{n,nd/2} is
   d-regular.
2. **Sharp gap.** A*_reg(n,d) − A*_irr(n,d) = (1 + o(1))/(dn).
3. **Structure of the best irregular graph.** For n ≥ n₂(d), every maximizer of A over the irregular members of 𝒢_{n,nd/2} has
   exactly one vertex of degree d − 1, exactly one of degree d + 1, and all others of degree d.
4. **Near-optimality of high-girth expanders.** If H_n is d-regular with girth ≥ g_d and e(S, S^c) ≥ α_d|S| for |S| ≤ n/2 (which
   holds when λ₂(H_n) ≤ 2√(d−1) + 0.01), then A*_reg(n,d) − A(H_n) = O(n^{−1−1/d}(ln n)^{2+1/d}). For d = 3 this is
   O(n^{−4/3}(ln n)^{7/3}) *(corrected 2026-12-04: previously "η₃ = 1/3 up to a log factor")*.
5. **Matching construction.** Moving one endpoint of one edge of H_n inside a path v–u–x (G₁ = H_n − ux + vx) gives an irregular
   graph with A(G₁) = A(H_n) − (1 + o(1))/(dn).

(1) is also true for d = 2 for every n, since C_n is the unique optimum (classical). The thresholds n₀(d), n₂(d) are not explicit.

## Sources of each part

| Part | d ≥ 4 | d = 3 |
|---|---|---|
| 1 | Theorem S (`theory/sparse_regime.md` §1–3; `reports/review_theorem_S.md`) | Theorem S₃ (`theory/sparse_regime.md` §5; `reports/review_theorem_S3.md`) |
| 2 | Theorem K, Cor. K1 (`theory/sharp_constant.md`) | Theorem K₃, Cor. K₃1 (`theory/cubic_sharp.md`) |
| 3 | Cor. K2 | Cor. K₃2 |
| 4 | Theorem K(a) | Theorem K₃(a) |
| 5 | Theorem K(c) | Theorem K₃(c) |

(2) and (3) also re-prove (1), with the sharp constant in place of the constants 1/(40e²dn) and 1/(120e²n).

## Proof structure (one path through the dependencies)

1. **Tail (Lemma 1, `sparse_regime.md`).** For p ≥ p₊ = (C_d ln n/n)^{1/d}, R_G ≤ n^{−3} for every G of average degree d. This
   uses an **independent set** of ≥ n/(d(d+1)) vertices of degree ≤ d. Their isolation events have disjoint edge sets, so they are
   independent, and R_G ≤ (1 − p^d)^{n/(d(d+1))}. *(Corrected 2026-12-04: this was previously described as a union bound.)* All
   integrals are therefore over (0, p₊].
2. **Cluster expansion of low-weight cut events.** MNPS Theorem 11 is applied to the family of isolation events I_v, edge-pair
   events J_e and, for d = 3, path events B_P. The parts are:
   * Lemma E: exact edge-local cumulants, which give ψ.
   * Lemma W (d ≥ 4): non-edge-local clusters of at least two distinct events have union ≥ 3d − 4.
   * Lemma W3 (d = 3): (a) a cluster containing a kept defect A has union ≥ w(A) + 1; (b) a non-edge-local standard cluster has
     union ≥ 5, and union = 5 forces |W| ≤ 6 and a cycle of length ≤ 4. The proof is purely analytic; no exact classification
     is needed (consolidated proof, Lemma 3.2).
   * Lemma C (d ≥ 4) and Lemma C₃ (d = 3): two-sided expansion log P = −Y_Q ± O(n·p^{w_d}), with w_d ≥ 2d (w_d = min(3d − 4, 2d) = 2d for d ≥ 4, and w₃ = 6). Since
     ∫₀^∞ e^{−np^d} n p^{w} dp ≍ n^{1−(w+1)/d}, this error is o(1/n) exactly when w ≥ 2d.
3. **Upper bound for every G.**
   * d ≥ 4: Lemma C on the far part.
   * d = 3: Lemma P (defects are net penalties) plus Lemma Y (the far part misses only O(T) of Y) and Lemma D (domination).

   With the deficient-star events, which are independent of the far family, this gives log R_G ≤ −Y − (penalty) + error.
4. **Lower bound for H** (fixed high-girth expander). The same expansion is two-sided, and larger components are handled by a union
   bound: trees of size < girth have boundary ≥ (d − 2)j + 2, and sets of size ≥ girth have boundary ≥ α_d·j by expansion.
5. **Penalty.** For bounded deficiency T, Bonferroni gives P(some deficient vertex isolated) ≥ kp^{d−1} − O(k²p^{2d−3}), and
   ∫kp^{d−1}e^{−np^d} = k/(dn). For large T, the first-moment penalty τp^{d−1}/2 with τ ≥ T/(const) is ≥ 1/(dn)·(const) > 1/(dn)
   once T ≥ T₀(d). Degree ≤ d − 2 costs ≫ 1/n.
6. **Construction.** G₁ = H − ux + vx keeps girth ≥ g − 1 and boundaries ≥ |∂_H S| − 1. The far family (support avoiding u, v) is
   expanded by Lemma C/C₃. A bounded number of exceptional events touch u, v; Harris' inequality turns them into a factor
   1 − p^{d−1} − O(p^d), whose integral against e^{−np^d} is 1/(dn) + o(1/n).
7. **Corollaries.** Parts 2 and 3 follow by comparing 5 with the k ≥ 2 case of the penalty. The total surplus equals the total
   deficiency, so T = 1 forces exactly one vertex of degree d + 1.

## External results used (complete list)

| # | Result | Used for |
|---|---|---|
| X1 | Mousset, Noever, Panagiotou, Samotij, *On the probability of nonexistence in binomial subsets*, Ann. Probab. 48 (2020), Theorem 11 (cluster expansion with explicit error terms) | Lemmas C, C₃, P |
| X2 | Bollobás (1980) / Wormald (1981): the numbers of cycles of lengths 3, …, g in a random d-regular graph converge jointly to independent Poisson variables; hence P(girth ≥ g) → c(d,g) > 0 | existence of H |
| X3 | Bordenave, *A new proof of Friedman's second eigenvalue theorem and its extension to random lifts*, Ann. Sci. ÉNS (2020), Theorem 1: λ₂ ≤ 2√(d−1) + ε whp | existence of H |
| X4 | Expander mixing lemma / edge-Cheeger bound: e(S, S^c) ≥ (d − λ₂)|S||S^c|/n | boundary of large sets |
| X5 | Harris (FKG) inequality for product measures | construction (Theorem K(c), K₃(c)) |
| X6 | Counting connected subsets: a vertex lies in ≤ (eΔ)^j connected j-sets of a graph of maximum degree Δ | union bounds |
| X7 | Bonferroni inequalities | penalty (b) |
| X8 | Boesch–Li–Suffel (1991): C_n is uniformly most reliable among unicyclic graphs (d = 2 only) | context |

Internal lemmas (all CORRECTED AND VERIFIED unless stated otherwise): Lemma 1, E, W, C (`sparse_regime.md` §2); W3, P, D, Y, 0
(`reports/review_theorem_S3.md`); Lemma C₃ (`theory/cubic_sharp.md`, VERIFIED).

## What Theorem F does not cover

* d growing with n. The error terms grow with d through the dependency degree, and are not small at d ≍ log n
  (`theory/middle_regime.md` §3).
* Explicit thresholds. n₀(d) inherits MNPS's constant K(3, 1/2) and the girth needed for H.
* The weak/strong conjecture for intermediate n. These are certified only up to n ≤ 12 (`results/exhaustive_exact/`).
