# Proof status

Last updated: 2026-12-03.

Status labels:
* **PROVED**: complete proof written, with the file named.
* **PROVED\***: complete proof written, but new and long, and checked only by its author. It needs an independent referee
  before any external claim.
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
| Strong version (hence weak) for every admissible (n,d) with n ≤ 10, plus (11,8), (12,3), (12,9), (12,10). The regular maximizer is unique in each case. | **CERTIFIED** | `results/delta_table.md`, `results/exhaustive/` |
| d = 1, d = n−1 (one graph in the class) | PROVED (trivial) | — |
| d = 2, all n: C_n is the unique optimum | PROVED | §3 below |
| d = n−2 (c = 1), all n: strong version | PROVED (via Kelmans 1981) | `theory/relocation_identity.md` Thm 8 |
| d = n−1−c, fixed c ≥ 1, all n ≥ n_0'(c), restricted to graphs with δ(G) ≥ 0.9n: strong version | **PROVED** (new) | `theory/dense_regime.md` Thm D⁺ |
| d = n−1−c, fixed c ≥ 1, all n ≥ n_1(c), all graphs: strong version | **PROVED\*** (new) | `theory/dense_regime.md` Thm D\*, Cor. D\*1 |
| d = n−1−c, c ≥ 2, 13 ≤ n < n_1(c) | OPEN. n_1(c) is effective but astronomically large | — |
| Fixed d ≥ 4, all n ≥ n_0(d): strong version, with Δ(n,d) ≤ −1/(40e²dn) | **PROVED\*** (new; relies on MNPS 2020 Thm 11 and on girth/expansion of random regular graphs) | `theory/sparse_regime.md` Thm S |
| d = 3 (BKK's cubic case), all even n ≥ n_0: strong version, with Δ(n,3) ≤ −1/(120e²n) | **PROVED\*** (new; defect-charging Lemma P replaces Lemma W) | `theory/sparse_regime.md` §5, Thm S₃ |
| **Every fixed d ≥ 2, all n ≥ n_0(d)** | **PROVED\*** (Cor. S: d = 2 plus Thms S, S₃) | `theory/sparse_regime.md` |
| d and n−d both growing | OPEN. Neither Theorem S nor Theorem D\* applies | — |
| Multigraph version (loopless) | SUPPORTED for 16 pairs, including d ≥ n | `results/multigraph/` |

## 3. Elementary cases

* **d = 2.** Connected graphs with m = n are unicyclic. If the cycle has length g < n, then
  R_G = (1−p)^{n−g} R_{C_g} = (1−p)^{n−g}[(1−p)^g + g p(1−p)^{g−1}]. This is strictly less than
  (1−p)^{n−g}[(1−p)^g + n p(1−p)^{g−1}] = R_{C_n} on (0,1). Hence C_n is the unique optimum. ∎

## 4. Proved tools (new unless marked)

| Result | Status | File |
|---|---|---|
| Lemma 1 (edge addition R_{F+e} = R_F + (1−p)Π_F(u‖v)), Lemma 3 (identification), Lemma 4 (component product) | PROVED (standard) | `theory/relocation_identity.md` |
| **Theorem 5**: exact one-endpoint relocation identity ΔR = q p^r E[∏π_K · p^{c_x}(p^{b_x} − p^{a_x})] | PROVED; also checked symbolically on 12 random graphs | `theory/relocation_identity.md`, `theory/dense_regime.md` §3 |
| Theorem 6 (Kelmans transform), Corollary 7 (nested relocation strictly improves) | PROVED (6 classical) | `theory/relocation_identity.md` |
| Whitney twists preserve R and can change degrees. So no *strict* local degree-balancing theorem holds for all graphs (H1s refuted) | PROVED, with explicit examples | `theory/relocation_identity.md`, `HYPOTHESES.md` |
| Lemma F (fragmentation), Lemma Q (separated-set ratio), Lemma T (cluster sum via Cayley / tree function) | PROVED | `theory/dense_regime.md` §2 |
| Lemma M (gluing bookkeeping for low-degree clusters) | PROVED\* | `theory/dense_regime.md` §5.2 |
| Lemma W (weight ≥ 3d−4 for non-edge-local clusters of I/J events, d ≥ 4), Lemma E (edge-local cumulants), Lemma C (cluster expansion of the I/J family via MNPS) | PROVED (Lemma C: given MNPS Thm 11); Lemma C's error exponents checked by exact power series on 19 regular graphs | `theory/sparse_regime.md` §2 |
| Lemma W3 (cubic clusters: union ≤ 5 forces a cycle of length ≤ 4, or a member defect), Lemma P (every local defect is a net penalty) | PROVED (W3), PROVED\* (P). W3(b) checked by brute force on all cubic graphs with n = 10, 12, 14, 16; the sign predicted by P checked by exact series for n = 10, 12, 14 | `theory/sparse_regime.md` §5 |

## 5. Known gaps and where the proofs stop

1. **Sparse regime (fixed d).** Relocation arguments do not transfer: at fixed d every competing configuration costs Θ(1).
   "Every x" fails (H1'mmall refuted at d = 3, 4), although some good x always exists in the data.
   Theorem S instead uses a *global* comparison with a high-girth expander. The irregularity penalty is first order, at least
   p^{d−1} per deficient vertex, which integrates to ≍ 1/(dn). Non-local cluster terms integrate to o(1/n) exactly when d ≥ 4.
   For **d = 3** the weight-5 terms (3-vertex paths, triangles, and the edge-local pairs and triple) are Θ(1/n). Theorem S₃ handles them:
   every small cut with |∂S| ≤ 5 goes into G's family, and each local defect is shown to be a net penalty (Lemma P).
   Theorems S and S₃ are asymptotic: n_0(d) is not explicit. The remaining open regime is d → ∞ with n − d → ∞.
2. **Intermediate n in the dense regime.** Theorem D\* is asymptotic. Exhaustive computation closes c = 2 only up to n = 12,
   both for the maximizer and for H7 (every max→min move improves).
3. **Strictness.** Whitney twists give exact ties (H1s). Any general transformation theorem must be non-strict, or must
   assume 3-connectivity.
