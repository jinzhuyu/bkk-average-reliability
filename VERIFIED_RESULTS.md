# Verified results

Last updated: 2026-12-03. Only results backed by exact computation, independently cross-checked, or by a written proof.
Proof status (VERIFIED / CORRECTED AND VERIFIED / OPEN, …) is in `PROOF_STATUS.md`. Conjectural material is in `HYPOTHESES.md`.

## 1. Exact evaluators and their validation

| Tool | Method | Arithmetic |
|---|---|---|
| `src/arel.cpp` `fdp` | frontier / partition DP over a vertex order | exact int128 N-vectors |
| `src/arel.cpp` `vsr` / `vsrm` | vertex-subset recursion Rel_S = 1 − Σ_{v0∈T⊊S} p^{e(T,S∖T)} Rel_T | exact int128 / mod 2^61−1 (exact since N_k < 2^61−1 for m ≤ 60) |
| `src/arel.cpp` `bf` | brute force over all edge subsets | exact, m ≤ 26 |
| `src/arpy.py` | memoized multigraph deletion–contraction (independent code base, Python) | exact Fractions |
| networkx 3.4.2 `tutte_polynomial` | existing third-party Tutte implementation, R from T(1, 1/p) | exact (sympy) |
| `src/multiar.cpp` | vertex-subset recursion with edge multiplicities | exact int128, m ≤ 30 |

Checks passed (`tests/test_validation.py`):
* closed forms: trees (A = 1/n), cycles (A = 2/(n+1)), BKK crown formula (2.12);
* the N-form, C-form, exact integral of the polynomial, and the exact edge-deletion expectation over all m! orders agree;
* N_{n−1} equals the Kirchhoff tree count;
* fdp, vsr, bf and arpy agree on 322 random graphs and on **all** 11,117 connected graphs with n ≤ 8;
* networkx Tutte agrees on the top graphs of (12,3) and (7,4);
* multiar agrees with brute force on 102 multigraphs.

A = S/(m+1)! with S = Σ_k N_k k!(m−k)!, so comparisons between graphs with the same m are exact integer comparisons.

## 2. Milestone 1: Δ(n,d) = A*_irr − A*_reg, exhaustive over all connected simple graphs

**Exact re-certification (2026-12-03, review item 2).** All 26 pairs were rerun with `arel xscan`
(`experiments/run_exhaustive_exact.py`). Every graph is ranked by the exact integer J(G) = L_m·A(G), where L_m = lcm(1..m+1) and
J = Σ_k N_k·L_m/((m+1)C(m,k)). The arithmetic is unsigned 128-bit with every multiply and add overflow-checked, J ≤ L_m is
asserted, and L_m is cross-checked against Python's math.lcm. **All** maximizers and all runner-ups are recorded, with no top-K
truncation. Every maximizer and runner-up is recomputed independently with `src/arpy.py`: exact A and identical N-vector.
Completeness checks:
* the total of the per-part counts equals a direct geng count for each (n,m);
* the regular count equals `geng -d d -D d`;
* Σ_m of geng's counts equals OEIS A001349 for n ≤ 10 (`results/geng_completeness.txt`);
* per-m counts match the networkx atlas for n ≤ 7.

Results (`results/exhaustive_exact/SUMMARY.md` and per-pair JSON):
* 26/26 pairs are consistent, with 0 disagreements between float and exact ranking;
* the regular maximizer and the best irregular graph are each unique at every pair;
* the strong conjecture holds at every pair, with exact gaps listed;
* every value and maximizer agrees with the earlier float-ranked runs;
* (12,3): 14,484,609 graphs, regular A* = 1856657/5290740, irregular A* = 1444207/4232592, exact gap −68531/7054320.

Tests: `tests/test_validation.py::test_xscan_exact` compares xscan with brute-force arpy ranking, ties included, on three pairs.

Full table with the top irregular graphs per pair: `results/delta_table.md`. Certificates (maximizer g6, exact A, N-vector),
each independently recomputed by arpy deletion–contraction: `graphs/certificates.{md,csv}`.

| (n,d) | #connected graphs | A*_reg | A*_irr | Δ | Δ/A*_reg |
|---|---|---|---|---|---|
| (4,2) | 2 | 0.4000000000 | 0.3500000000 | −5.00e−2 | −12.50% |
| (5,2) | 5 | 0.3333333333 | 0.3000000000 | −3.33e−2 | −10.00% |
| (6,2) | 13 | 0.2857142857 | 0.2619047619 | −2.38e−2 | −8.33% |
| (6,3) | 20 | 0.4571428571 | 0.4376984127 | −1.94e−2 | −4.25% |
| (6,4) | 5 | 0.5548451548 | 0.5457625708 | −9.08e−3 | −1.64% |
| (7,2) | 33 | 0.2500000000 | 0.2321428571 | −1.79e−2 | −7.14% |
| (7,4) | 64 | 0.5308580309 | 0.5235930736 | −7.27e−3 | −1.37% |
| (8,2) | 89 | 0.2222222222 | 0.2083333333 | −1.39e−2 | −6.25% |
| (8,3) | 1,169 | 0.4065268065 | 0.3929681430 | −1.36e−2 | −3.34% |
| (8,4) | 1,290 | 0.5148968678 | 0.5062136393 | −8.68e−3 | −1.69% |
| (8,5) | 220 | 0.5865406738 | 0.5822770109 | −4.26e−3 | −0.73% |
| (8,6) | 11 | 0.6412095375 | 0.6382541645 | −2.96e−3 | −0.46% |
| (9,2) | 240 | 0.2000000000 | 0.1888888889 | −1.11e−2 | −5.56% |
| (9,4) | 33,366 | 0.4977755131 | 0.4912702408 | −6.51e−3 | −1.31% |
| (9,6) | 770 | 0.6288241554 | 0.6259421028 | −2.88e−3 | −0.46% |
| (10,2) | 657 | 0.1818181818 | 0.1727272727 | −9.09e−3 | −5.00% |
| (10,3) | 112,618 | 0.3751248751 | 0.3632950383 | −1.18e−2 | −3.15% |
| (10,4) | 1,032,754 | 0.4852648212 | 0.4784887584 | −6.78e−3 | −1.40% |
| (10,5) | 1,057,896 | 0.5625361051 | 0.5580759134 | −4.46e−3 | −0.79% |
| (10,6) | 136,370 | 0.6179563340 | 0.6154958818 | −2.46e−3 | −0.40% |
| (10,7) | 2,768 | 0.6618035992 | 0.6600760821 | −1.73e−3 | −0.26% |
| (10,8) | 26 | 0.6967063455 | 0.6954330757 | −1.27e−3 | −0.18% |
| (11,8) | 10,249 | 0.6887319174 | 0.6875532065 | −1.18e−3 | −0.17% |
| (12,3) | 14,484,609 | 0.3509257684 | 0.3412110121 | −9.71e−3 | −2.77% |
| (12,9) | 39,242 | 0.7111246111 | 0.7102596001 | −8.65e−4 | −0.12% |
| (12,10) | 68 | 0.7356119796 | 0.7349646281 | −6.47e−4 | −0.09% |

Pairs with a single graph (d = 1 or d = n−1) are trivial and omitted. (n,d) with nd odd, e.g. (11,3), is inadmissible.
**In every row both maximizers are unique, so the strong conjecture is certified for every listed pair.**

Reproduction of BKK (2024): (12,3) optimum `K?ABEagE`gH_` with A = 1856657/5290740 = 0.3509257684 (paper: 0.350925), best
non-cubic graph A = 0.3412110121 (paper: 0.34121). The paper's census counts are reproduced exactly (`PROOF_STATUS.md` §1).

Descriptive observations (not used as evidence of any local property):
* the best irregular graph always has degree signature (d−1)¹ d^{n−2} (d+1)¹;
* every regular maximizer with d ≥ 3 is 3-connected, and λ = d for every regular maximizer. Vertex connectivity can be below d:
  (7,4) has κ = 3 and (10,7) has κ = 6. For d = 2 the maximizer is C_n, with κ = 2. *(Corrected 2026-12-03. The earlier text said
  "every regular maximizer is 3-connected", which is false for d = 2. Source: `results/exhaustive_exact/SUMMARY.md`.)*
* (7,4): the optimum is the complement of C3 ∪ C4, which uniformly dominates the complement of C7, with R difference
  p⁶(1−p)⁶(10p²+6p+1). The complement of C7 was claimed to be a UMRG by Rela–Robledo–Romero (LOD 2019), and arXiv:2012.04738v1
  (§3.6, read directly) repeats the claim. The identity refutes that claim. The complement of C3 ∪ C4 was *already* listed as the
  4-regular UMRG on 7 vertices in other literature: Myrvold 1990, Romero 2022, arXiv:2012.04738v2 and Rosenstock–Canale, per
  `reports/review_novelty.md`; not all were read directly. So this is a refutation of a published claim, not a new optimum.
  *(Corrected 2026-12-03.)*

## 3. Degree-balancing relocation (exact signs)

D(G) = Σ(deg − d)². M(G) = max over feasible relocations H = G − e + f (H connected and simple, D(H) < D(G)) of A(H) − A(G).
`results/reloc/`, `results/reloc_summary.log`.

* Every irregular graph had a feasible relocation. **M(G) ≥ 0 for every irregular graph** at all integer-d pairs with n ≤ 9, and at
  n = 10 for d ∈ {2, 3, 7, 8}. M(G) = 0 occurs exactly for `GCQrUo` (8,3) and 5 graphs at (10,3). In each case the best relocation is a
  Whitney twist, with identical N-vectors.
* Max→min relocations with every x (`results/maxmin/`; exact Python big integers, any m):

| (n,d) | c | irregular graphs | moves | negative | ties | not coefficientwise |
|---|---|---|---|---|---|---|
| (6,3) | 2 | 18 | 146 | 0 | 0 | 0 |
| (6,4) | 1 | 4 | 34 | 0 | 0 | 0 |
| (7,4) | 2 | 62 | 579 | 0 | 0 | 0 |
| (8,3) | 4 | 1,164 | 13,311 | **301** | 335 | 568 |
| (9,4) | 4 | 33,350 | 401,253 | **401** | 411 | 4,390 |
| (8,4) | 3 | 1,284 | 14,501 | 0 | 9 | 102 |
| (8,5) | 2 | 217 | 2,509 | 0 | 0 | 0 |
| (8,6) | 1 | 10 | 125 | 0 | 0 | 0 |
| (9,6) | 2 | 766 | 10,064 | 0 | 0 | 0 |
| (10,3) | 6 | 112,599 | 1,539,387 | **40,521** | 55,308 | 71,937 |
| (10,4) | 5 | 1,032,695 | 13,315,650 | **18,148** | 19,152 | 155,383 |
| (10,5) | 4 | 1,057,836 | 13,583,007 | **58** | 444 | 27,773 |
| (10,6) | 3 | 136,349 | 1,780,610 | 0 | 4 | 162 |
| (10,7) | 2 | 2,763 | 40,447 | 0 | 0 | 0 |
| (12,9) | 2 | 39,233 | 671,086 | 0 | 0 | 0 |

"moves" counts only moves that keep the graph connected. Disconnecting moves are excluded: 1 at (9,4), 806 at (10,3), 30 at (10,4), none elsewhere.
At every pair, including (8,3), (9,4), (10,3), (10,4) and (10,5), **every irregular graph has at least one x giving a non-decreasing max→min move**.

## 4. Sparse-regime checks (fixed d)

* **Isolation model** (`results/isolation_model.md`): exact Δ / model Δ ∈ [1.03, 1.38] over all 19 pairs with d ≥ 3. The model is
  ∫ R_reg(e^{−p^{d−1}(1−p)²} − 1), the excess isolation of one degree-(d−1) vertex.
* **Cumulant bookkeeping** (`experiments/check_cumulants.py`): for the (12,3) maximizers, R ≤ P(no I/J event) at every p tested.
  At p = 0.05, −κ1+κ2−κ3 equals log P_fam to 6 digits (−0.001601).
* **Lemma C, exact power series** (`experiments/check_lemmaC.py`). The lowest order of log P_fam + np^d + mψ(p) is:
  * exactly 8 = 3d−4 = 2d for all 16 checked 4-regular graphs (n = 8, 9, 10);
  * exactly 10 = 2d for the three 5-regular graphs on 8 vertices.
  The leading coefficient is −n/2, plus 3 per triangle when d = 4. This matches the two error terms of Lemma C exactly.
* **d = 3, Lemmas W3 and P** (`experiments/check_cubic_defects.py`, `results/cubic_defects_*.txt`):
  * W3(b), by brute force over every cluster of standard events with edge union ≤ 5, in all cubic graphs with n = 10, 12, 14 and 16
    (19 + 85 + 509 + 4,060 graphs; 470,076 clusters): no violation. No non-edge-local standard cluster has union ≤ 4.
  * Exact series of log P_fam + Y for every cubic graph with n = 10, 12 and 14 (613 graphs). No lowest nonzero coefficient of order
    ≤ 5 is positive. For all 613 graphs, either the lowest order equals the minimum defect weight and the coefficient equals minus the
    number of minimum-weight defects (611 graphs), or the graph has no defect in the family and nothing below order 6 (2 graphs).
* **Entropy-paper experiment** (`results/entropy_experiment.txt`): 6-regular graphs give 493 ± 8.5 deletions to the first
  disconnection, and (4,12)-semiregular graphs give 305 ± 9. The paper says ≈ 460 and ≈ 325. The isolation prediction is 494 and 309.

## 5. Multigraph version

`src/multiar.cpp` with nauty `multig`, `results/multigraph/`. All connected loopless multigraphs with m = nd/2 for
(4,2), (4,3), (5,2), (5,4), (6,2), (6,3), (6,4), (6,5), (7,2), (7,4), (8,2), (8,3), and, with d ≥ n, (3,4), (4,4), (4,5), (5,6).
The maximizer is unique and regular in every case. It is simple whenever d ≤ n−1.

## 6. Proved statements

See `PROOF_STATUS.md` §2 and §4. In brief:
* d = 2 for all n;
* d = n−2 for all n (via Kelmans);
* d = n−1−c for fixed c, n ≥ n_0'(c), on the class δ ≥ 0.9n (Theorem D⁺);
* the same for all graphs (Theorem D\*, CORRECTED AND VERIFIED);
* fixed d ≥ 3, n ≥ n_0(d): every irregular graph is beaten by a d-regular graph of large girth and good expansion, by at least
  1/(40e²dn) (Theorem S for d ≥ 4, Theorem S₃ for d = 3; CORRECTED AND VERIFIED, `theory/sparse_regime.md`);
* sharp form, every fixed d ≥ 3: n·Δ(n,d) → −1/d, and the best irregular graph has degree sequence (d−1)¹dⁿ⁻²(d+1)¹ for large n
  (Theorem K, d ≥ 4, CORRECTED AND VERIFIED; Theorem K₃, d = 3, VERIFIED 2026-12-04; combined as Theorem F);
* the relocation identity (Theorem 5), checked symbolically on 12 graphs.

## Structure of the best irregular graph (2026-12-04, `results/irregular_structure.md`)

`experiments/irregular_structure.py`. Exact; every relocation evaluated with arel fdp and spot-checked with arpy.
* At all 26 pairs, the best irregular graph G is one endpoint relocation away from the regular maximizer H*. It is the best of all
  non-isomorphic relocations H* − bx + ax (a = surplus vertex, b = deficient vertex; direction corrected 2026-12-04).
* The surplus vertex a and the deficient vertex b are adjacent in G at 24/26 pairs. The exceptions, (7,4) and (10,7), are exactly
  the pairs whose regular maximizer has vertex connectivity κ < d.

## Larger-n evidence for the sharp constant (2026-12-04)

* `results/sharp_constant_numerics_d3.md`, `_d4.md` give exact n·(A(H) − A(G₁)) for generalized Petersen (d = 3, n ≤ 44) and
  circulant (d = 4, n ≤ 40) graphs. They increase toward 1/d, slowly. The test graphs have small pathwidth, so they are poor
  expanders; this is evidence, not a test of Theorem K's hypotheses.
* `results/sharp_constant_model.md`: the leading term M_d(n) converges like n^{−1/d}. For d = 3 it reaches 0.332 only at n = 10⁸.
