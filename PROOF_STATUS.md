# Proof status

Last updated: 2026-12-04.

Status labels (revised 2026-12-03 after the independent review; see `reports/INDEPENDENT_VERIFICATION.md`):
* **VERIFIED**: complete proof written, and checked step by step by an independent adversarial referee (a separate agent that
  worked from the theory file alone) with no mathematical error found. Typos may have been fixed.
* **CORRECTED AND VERIFIED**: the referee found errors or gaps, a complete corrected proof was written (in the referee report
  and/or the theory file), and the corrected proof was checked. The error history is kept in `FAILED_APPROACHES.md` §E.
* **PROVED (classical)**: standard or published result, with the reference named.
* **PROOF INCOMPLETE**: a written argument with an unresolved gap.
* **DISPROVED**: a claim of ours shown false by an explicit counterexample.
* "Verified" always means verified by an independent AI referee, not by a human expert or a journal.
* The former label **PROVED\*** ("new, checked only by its author") is retired. Every result that carried it has been refereed.
* **CERTIFIED**: exhaustive exact computation, cross-checked by independent code.
* **SUPPORTED**: no counterexample within the stated computed range.
* **REFUTED**: an explicit counterexample is given.
* **OPEN**.

## 1. Scope of the BKK conjecture: simple graphs or multigraphs?

Source read in full: Brown, Kolokolnikov, Kooij, *New approximations for network reliability*,
Networks 84(1) (2024) 51–63, doi:10.1002/net.22215 (open-access copy, TU Delft repository).

* §1 sets the general model: "a finite undirected graph, possibly with multiple edges". Example 2 and eq. (2.4) use a
  multigraph.
* §6 states the conjecture with the word "graphs" and no qualifier (verbatim in `RESEARCH_SPEC.md`).
* The only evidence offered is the n = 12, m = 18 census, generated with nauty `geng`, which produces **simple** graphs.
  We reproduce its counts exactly: 19,515,361 graphs, and 2,189,608 connected graphs with δ ≥ 2.

**Conclusion.** The ambient setting allows multigraphs, but the evidence is simple-graph data. **This project's default
reading is simple graphs.** The multigraph reading is tracked separately (§2, last row).

## 2. Main conjecture: what is settled

| Case | Status | Where |
|---|---|---|
| Weak and strong versions, all admissible (n,d) | **OPEN** | — |
| Strong version (hence weak) for every admissible (n,d) with n ≤ 10, plus (11,8), (12,3), (12,9), (12,10). The regular and the best irregular maximizer are unique in each case (all ties recorded, no top-K truncation). | **CERTIFIED** (re-certified 2026-12-03 with exact integer ranking J = lcm(1..m+1)·A in overflow-checked 128-bit arithmetic; generation completeness checked against OEIS A001349 and independent geng counts) | `results/exhaustive_exact/SUMMARY.md`, `results/exhaustive_exact/*.json` |
| d = 1, d = n−1 (one graph in the class) | PROVED (trivial) | — |
| d = 2, all n: C_n is the unique optimum | PROVED (classical: C_n is a UMRG, Boesch–Li–Suffel 1991; short proof in §3) | §3 below |
| d = n−2 (c = 1), all n: strong version | PROVED (classical: follows from Kelmans 1981, K_n − PM is a UMRG) | `theory/relocation_identity.md` Thm 8 |
| d = n−1−c, fixed c ≥ 1, n ≥ n_0(c), graphs with Δ(Ḡ) ≤ c + n^{1/4} (Theorem D) | **VERIFIED** (one typo fixed) | `theory/dense_regime.md` §3; `reports/review_dense.md` §3 |
| d = n−1−c, fixed c ≥ 1, all n ≥ n_0'(c), restricted to graphs with δ(G) ≥ 0.9n: strong version (Theorem D⁺) | **CORRECTED AND VERIFIED** (Case (ii) series ratio claim was false; repaired by comparison with a_2) | `theory/dense_regime.md` §5.1; full proof `reports/review_dense.md` §5 |
| d = n−1−c, fixed c ≥ 1, all n ≥ n_1(c), all graphs: strong version (Theorem D\*) | **CORRECTED AND VERIFIED** (Lemma M union-bound 2-cycle gap; s = 1 dominance supplied) | `theory/dense_regime.md` §5.2; full proof `reports/review_dense.md` §6 |
| d = n−1−c, c ≥ 2, 13 ≤ n < n_1(c) | OPEN. n_1(c) is effective but astronomically large | — |
| Fixed d ≥ 4, all n ≥ n_0(d): strong version, with Δ(n,d) ≤ −1/(40e²dn) (Theorem S) | **CORRECTED AND VERIFIED** (relies on MNPS 2020 Thm 11, Bollobás–Wormald cycle counts, Bordenave 2020 Thm 1; corrections: citation, excision edge count, Lemma W first-moment step, Ξ_0, log exponent) | `theory/sparse_regime.md` Thm S; full proof `reports/review_theorem_S.md` §3 |
| d = 3 (BKK's cubic case), all even n ≥ n_0: strong version, with Δ(n,3) ≤ −1/(120e²n) (Theorem S₃) | **CORRECTED AND VERIFIED** (corrections: charge counting in G_far, new Lemma Y (3n − N ≤ 108T), new Lemma D replacing a false domination claim, "at most" → "exactly 3p⁵ per triangle") | `theory/sparse_regime.md` §5; full proofs of W3, P in `reports/review_theorem_S3.md` |
| **Every fixed d ≥ 2, all n ≥ n_0(d)** | **CORRECTED AND VERIFIED** (Cor. S: d = 2 plus Thms S, S₃). n_0(d) is not explicit (≈ 10^{47} or more for d = 3) | `theory/sparse_regime.md` |
| Small-p consequence of Theorem 5: "if G − h − ℓ is connected then R_{G'} − R_G = p^{deg ℓ}(1+O(p))" | **DISPROVED** (n = 8 counterexample, leading term −p). Replaced by Proposition 5a (needs λ(G−h−ℓ) ≥ s_0+1), which is VERIFIED. No proof used the false claim. | `theory/relocation_identity.md`; `experiments/check_relocation_smallp.py` |
| Fixed d ≥ 4: sharp constant n·Δ(n,d) → −1/d, and every best irregular graph has degree sequence (d−1)¹dⁿ⁻²(d+1)¹ for n ≥ n₂(d) (Theorem K, Cor. K1, K2) | **CORRECTED AND VERIFIED** (2026-12-04; exposition fixes E1–E7) | `theory/sharp_constant.md`; `reports/review_theorem_K.md` |
| d = 3: sharp constant n·Δ(n,3) → −1/3, and every best irregular graph has degree sequence (2, 3ⁿ⁻², 4) for large even n (Theorem K₃, Cor. K₃1, K₃2; former conjecture C3) | **VERIFIED** (2026-12-04; referee found no fatal or substantive issue, eight minor exposition items applied; one arithmetic slip in the referee's own remark on T₀ corrected by erratum) | `theory/cubic_sharp.md`; `reports/review_theorem_K3.md` |
| **Every fixed d ≥ 3: regular maximizers, gap (1+o(1))/(dn), best irregular graph has exactly one vertex of degree d−1 and one of degree d+1, high-girth expanders within O(n^{−1−1/d}(ln n)^{2+1/d}) (Theorem F)** | **VERIFIED** (2026-12-04; single consolidated proof, refereed: VERIFIED WITH CORRECTIONS, 9 minor items applied). W3 no longer depends on any computation. **Scope frozen.** | `theory/fixed_degree_proof.md`; `reports/review_fixed_degree_proof.md`; `reports/proof_consolidation.md` |
| d and n−d both growing | OPEN. Neither Theorem S nor Theorem D\* applies. Conjectures U and U-mid and the obstruction are in `theory/middle_regime.md` | — |
| Fixed d ≥ 3 with n_0(d) > n > 12, and c ≥ 2 with n_1(c) > n > 12 | OPEN (all thresholds are astronomical) | — |
| Multigraph version (loopless) | SUPPORTED for 16 pairs, including d ≥ n | `results/multigraph/` |

## 3. Elementary cases

* **d = 2.** Connected graphs with m = n are unicyclic. If the cycle has length g < n, then
  R_G = (1−p)^{n−g} R_{C_g} = (1−p)^{n−g}[(1−p)^g + g p(1−p)^{g−1}]. This is strictly less than
  (1−p)^{n−g}[(1−p)^g + n p(1−p)^{g−1}] = R_{C_n} on (0,1). Hence C_n is the unique optimum. ∎

## 4. Proved tools (new unless marked)

| Result | Status | File |
|---|---|---|
| Lemma 1 (edge addition R_{F+e} = R_F + (1−p)Π_F(u‖v)), Lemma 3 (identification), Lemma 4 (component product) | PROVED (standard) | `theory/relocation_identity.md` |
| **Theorem 5**: exact one-endpoint relocation identity ΔR = q p^r E[∏π_K · p^{c_x}(p^{b_x} − p^{a_x})] | **VERIFIED** (independent re-derivation; exact polynomial check 320/320 by the referee). Novelty: elementary; no explicit prior statement found | `theory/relocation_identity.md`, `theory/dense_regime.md` §3 |
| Theorem 6 (Kelmans transform), Corollary 7 (nested relocation strictly improves) | PROVED (both classical: Kelmans 1981; Cor. 7 is "swing surgery", Satyanarayana–Schoppmann–Suffel 1992) | `theory/relocation_identity.md` |
| Whitney twists preserve R and can change degrees. So no *strict* local degree-balancing theorem holds for all graphs (H1s refuted) | PROVED, with explicit examples | `theory/relocation_identity.md`, `HYPOTHESES.md` |
| Lemma F (fragmentation), Lemma Q (separated-set ratio), Lemma T (cluster sum via Cayley / tree function) | **VERIFIED** (also checked numerically, no violation; `results/review_D_lemmas.txt`) | `theory/dense_regime.md` §2 |
| Lemma M (gluing bookkeeping for low-degree clusters) | **CORRECTED AND VERIFIED** (statement true; proof's union bound repaired by excluding 2-cycles) | `theory/dense_regime.md` §5.2 |
| Lemma W (weight ≥ 3d−4 for non-edge-local clusters of I/J events, d ≥ 4), Lemma E (edge-local cumulants), Lemma C (cluster expansion of the I/J family via MNPS) | **CORRECTED AND VERIFIED** (Lemma W first-moment sentence; Ξ_0 removed from Lemma C; Lemma C given MNPS Thm 11); Lemma C's error exponents checked by exact power series on 19 regular graphs | `theory/sparse_regime.md` §2 |
| Lemma C₃ (two-sided cubic cluster expansion on a locally cubic set Q in a graph of max degree ≤ 4 and girth ≥ 5) | **VERIFIED** (2026-12-04; exact series on 7 cubic graphs and 84 relocations: p¹…p⁵ coefficients of log P + Y_Q vanish) | `theory/cubic_sharp.md` |
| Lemma W3 (cubic clusters: union ≤ 5 forces a cycle of length ≤ 4, or a member defect), Lemma P (every local defect is a net penalty) | **CORRECTED AND VERIFIED** (W3 and P; Lemmas Y and D added; full proofs in `reports/review_theorem_S3.md`). W3(b) checked by brute force on all cubic graphs with n = 10, 12, 14, 16; the sign predicted by P checked by exact series for n = 10, 12, 14 | `theory/sparse_regime.md` §5 |

## 5. Known gaps and where the proofs stop

1. **Sparse regime (fixed d).** Relocation arguments do not transfer: at fixed d every competing configuration costs Θ(1).
   "Every x" fails (H1'mmall refuted at d = 3, 4), although some good x always exists in the data.
   Theorem S instead uses a *global* comparison with a high-girth expander. The irregularity penalty is first order, at least
   p^{d−1} per deficient vertex, which integrates to ≍ 1/(dn). Non-local cluster terms integrate to o(1/n) exactly when d ≥ 4.
   For **d = 3** the weight-5 terms (3-vertex paths, triangles, and the edge-local pairs and triple) are Θ(1/n). Theorems S₃ and K₃ handle them:
   every small cut with |∂S| ≤ 5 goes into G's family, and each local defect is shown to be a net penalty (Lemma P).
   Theorems S and S₃ are asymptotic: n_0(d) is not explicit. The remaining open regime is d → ∞ with n − d → ∞.
2. **Intermediate n in the dense regime.** Theorem D\* is asymptotic. Exhaustive computation closes c = 2 only up to n = 12,
   both for the maximizer and for H7 (every max→min move improves).
3. **Strictness.** Whitney twists give exact ties (H1s). Any general transformation theorem must be non-strict, or must
   assume 3-connectivity.
