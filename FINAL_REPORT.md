# Final report: the Brown–Kolokolnikov–Kooij average-reliability conjecture

Date: 2026-12-03 (revised after the independent review). This report summarizes the current state. Details, proofs and data are
in the files cited. Status labels follow `PROOF_STATUS.md`.
* **VERIFIED** / **CORRECTED AND VERIFIED** mean checked step by step by an independent adversarial AI referee, with any errors
  corrected. They do not mean checked by a human expert or a journal.
* The review, its 15 corrections and its re-certified computations are summarized in `reports/INDEPENDENT_VERIFICATION.md`.
* **The full BKK conjecture is not resolved.**

## 1. Problem

G is a connected simple graph with n vertices and m = nd/2 edges (d an integer). Edges fail independently with probability p, and
A(G) = ∫₀¹ R_G(p) dp.
* **Weak conjecture** (BKK 2024, Networks 84:51–63): max over 𝒢_{n,m} of A equals the max over d-regular graphs.
* **Strong conjecture:** every maximizer is regular.

Let Δ(n,d) = A*_irr − A*_reg. Scope: simple graphs. BKK's setting allows multigraphs, but their evidence is simple-graph data; the
multigraph version is tested separately (`PROOF_STATUS.md` §1).

## 2. Results at a glance

| Statement | Status |
|---|---|
| Strong conjecture for every admissible (n,d) with n ≤ 10, and for (11,8), (12,3), (12,9), (12,10). Maximizers are unique | **CERTIFIED** (re-certified with exact integer ranking J = lcm(1..m+1)·A, all ties recorded; leading graphs rechecked independently) |
| d = 2, all n; d = n−2, all n | PROVED (classical consequences of Boesch–Li–Suffel 1991 and Kelmans 1981) |
| Exact one-endpoint relocation identity (Theorem 5) | **VERIFIED** |
| Small-p consequence of Theorem 5 as first stated | **DISPROVED**; replaced by Proposition 5a (VERIFIED) |
| Fixed co-degree c = n−1−d: Theorem D (Δ(Ḡ) ≤ c + n^{1/4}); D⁺ (δ ≥ 0.9n); D\* (all graphs, n ≥ n_1(c)) | D **VERIFIED**; D⁺, D\* **CORRECTED AND VERIFIED** |
| Fixed d ≥ 4, n ≥ n_0(d): Δ(n,d) ≤ −1/(40e²dn) (Theorem S) | **CORRECTED AND VERIFIED** |
| d = 3, even n ≥ n_0: Δ(n,3) ≤ −1/(120e²n) (Theorem S₃) | **CORRECTED AND VERIFIED** |
| ⇒ For every fixed d, and for every fixed n−1−d, the strong conjecture holds for all n beyond a threshold (astronomical or non-explicit) | **CORRECTED AND VERIFIED** (from the rows above) |
| Multigraph version, 16 small pairs including d ≥ n | SUPPORTED |
| Some degree-balancing relocation never decreases A | SUPPORTED (n ≤ 9; n = 10 for d ∈ {2,3,7,8}) |
| c = 2: every max→min relocation is coefficientwise dominant (H7) | SUPPORTED (n ≤ 12) |
| Strict degree balancing; every pair; averaging; every x for max→min; coefficientwise dominance in general | REFUTED (explicit counterexamples) |
| Fixed d ≥ 4: sharp constant n·Δ(n,d) → −1/d; best irregular graph has signature (d−1)¹dⁿ⁻²(d+1)¹ for large n (Theorem K) | **CORRECTED AND VERIFIED** (2026-12-04) |
| d = 3: n·Δ(n,3) → −1/3; best irregular graph has degree sequence (2, 3ⁿ⁻², 4) for large even n (Theorem K₃) | **VERIFIED** (2026-12-04) |
| ⇒ Theorem F: for every fixed d ≥ 3, regular maximizers, gap (1+o(1))/(dn), and exactly one vertex each of degree d∓1 in the best irregular graph | **VERIFIED** (single consolidated proof `theory/fixed_degree_proof.md`, refereed 2026-12-04; final report `reports/proof_consolidation.md`) |
| Unified prediction Δ ≈ −∫q²p^{d−1}e^{−Y} for all 3 ≤ d ≤ n−2, incl. d ≈ α ln n | **OPEN** (conjectures U, U-mid; strong numerical support) |
| d → ∞ and n−d → ∞ together; finite n between the computed range and n_0 | **OPEN** |

## 3. New mathematics

**Relocation identity** (`theory/relocation_identity.md`, Theorem 5). Moving one endpoint of an edge hx to ℓx changes R by
q p^r E[∏_K π_K · p^{c_x}(p^{b_x} − p^{a_x})], an exact formula over the components K of the rest. Consequences:
* nested relocations strictly improve A (this is classical "swing surgery", Satyanarayana–Schoppmann–Suffel 1992);
* Kelmans' theorem gives d = n−2 (classical);
* Whitney twists show that a *strict* local balancing theorem is false.

**Dense regime** (`theory/dense_regime.md`). For d = n−1−c the gain from relocation comes from isolating the minimum-degree vertex in
the window q ≈ ln n/n. Competing configurations need further separations, which cost (nqp^n)². Proof ingredients:
* Lemma F: fragmentation;
* Lemma Q: separated sets;
* Lemma T: cluster sums via Cayley's formula.

Together they give Theorem D (bounded complement degree) and D⁺ (δ ≥ 0.9n). Theorem D\* covers all graphs: it chooses x of high
degree, and Lemma M controls the gluing of low-degree clusters.

**Sparse regime** (`theory/sparse_regime.md`). At fixed d the irregularity penalty is *first order*: a deficient vertex is isolated
with probability p^{d−1} instead of p^d.

The proof is a global comparison of G with a high-girth expander H, not a relocation argument.
* **Upper bound for G.**
  * Excise the neighbourhood of the irregular vertices, at cost O(T p^d).
  * Keep an independent set of deficient vertices, which gives the penalty.
  * Expand the rest with the Mousset–Noever–Panagiotou–Samotij cluster expansion (Ann. Probab. 2020, Thm 11) to third order.
* **Lower bound for H.** The same expansion, plus a union bound that uses girth and expansion.
* **d ≥ 4.** All non-local clusters weigh ≥ 3d−4 (Lemma W) and integrate to o(1/n).
* **d = 3.** Weight-5 terms are of the same order as the penalty, so every small cut with |∂S| ≤ 5 goes into the family. Lemma P shows
  that every local defect (triangle, 4-cycle, …) is a *net penalty*, by charging each positive correction to a nearby defect of
  smaller weight. Lemma W3 supplies the combinatorics: a cubic cluster of weight ≤ 5 forces a cycle of length ≤ 4.
* **Why the data look as they do.** The isolation model reproduces every exact gap with d ≥ 3 within a factor 1.03–1.38, and
  n·Δ ≈ −0.12 for d = 3.

## 4. Computation (`VERIFIED_RESULTS.md`)

**Δ(n,d) table.** Exhaustive over all connected graphs for 26 pairs, up to 14.5 million graphs for (12,3). BKK's (12,3) values are
reproduced exactly (A = 1856657/5290740). The best irregular graph always has degree signature (d−1)¹ d^{n−2} (d+1)¹. Certificates
for all 61 maximizers were rechecked independently (`graphs/certificates.md`). On 2026-12-03 all 26 pairs were re-certified with
exact integer ranking, every tie recorded and generation completeness checked: every value and maximizer is unchanged
(`results/exhaustive_exact/SUMMARY.md`). Every regular maximizer has λ = d and, for d ≥ 3, κ ≥ 3; κ < d at (7,4) and (10,7).

**Literature.** The (7,4) optimum is the complement of C₃ ∪ C₄. It uniformly dominates the complement of C₇, which refutes the
claim of Rela–Robledo–Romero (2019; repeated in arXiv:2012.04738v1) that the latter is a UMRG. The correct optimum was already
listed in later literature.

**Relocations.** Max→min with every x has been checked at 15 pairs (over 30 million moves):
* No negative move for c ≤ 3, including (12,9): 671,086 moves.
* Negative moves at every pair with c ≥ 4: (8,3), (9,4), (10,5) (only 58 of 13.6 million), (10,4) and (10,3). Even there, every irregular
  graph has a good x.

**Validation of the sparse-regime lemmas.**
* Lemma C: exact power series for 4- and 5-regular graphs. Both predicted error terms occur and nothing else.
* Lemma W3: brute force over all cubic graphs with n = 10, 12, 14, 16 (470,076 clusters), no violation.
* Lemma P's sign: exact series for every cubic graph with n = 10, 12, 14 (613 graphs).

**Entropy paper (motivation only).** The ordering in its edge-deletion experiment is reproduced: 493 ± 8.5 deletions for 6-regular
graphs vs 305 ± 9 for (4,12)-semiregular. Its numbers (460, 325) differ by about 3 standard errors. Ours match the isolation
prediction (494, 309).

## 5. What did not work (`FAILED_APPROACHES.md`)

* Local degree balancing as a proof strategy: refuted in its strong forms.
* Janson and Stein–Chen bounds: too coarse at second order.
* Lemma W at d = 3.
* Excising short cycles at d = 3.
* Inferring local properties from global gaps.

## 6. Open problems and what to check first

1. **Independent verification.** Done by AI referees on 2026-12-03 (`reports/INDEPENDENT_VERIFICATION.md`). 15 errors were found
   and corrected, and none changed a main statement. A human expert check of Lemma P (S₃) and Lemma M (D\*) remains advisable.
2. **The middle regime**, d → ∞ with n−d → ∞, e.g. d = n/2. Neither the isolation-window argument (dense) nor the fixed-d cluster
   expansion applies uniformly. A natural target is d = Θ(log n), where both mechanisms meet.
3. **Explicit n_0.** Effective constants that would close a range such as d = 3, n ≥ 14, by combining with computation. Currently the
   constants are far too large.
4. **Sharp constant.** Settled for every fixed d ≥ 3 (Theorem K for d ≥ 4, Theorem K₃ for d = 3: κ_d = 1/d; the small-n value 0.12 at
   d = 3 is a slow-convergence artefact). Open for growing d (Conjecture U-mid).
5. **A local (relocation) proof at fixed d** (H6). The data say a good x always exists, but every-x fails.

Lean formalization and a manuscript remain on hold, by instruction. A recommended first-manuscript scope is in
`reports/INDEPENDENT_VERIFICATION.md` §7, refined by the theorem-oriented outline `reports/paper_outline.md` (2026-12-04).

## 7. Reproducing

See `README.md` § Reproducing. Every number in this report comes from a script in `experiments/` and a file in `results/`.
