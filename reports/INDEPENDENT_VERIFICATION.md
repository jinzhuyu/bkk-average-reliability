# Independent verification report

Date: 2026-12-03. This report answers the review brief "Independent Mathematical and Computational Review: Required Verification
and Corrections". It is a verification report, not a manuscript.

## 0. Method, and what "independent" means here

* **Referees.** Each proof was given to a separate referee agent: Theorem S, Theorem S₃, the dense regime with Theorem 5, and
  novelty. Each agent was told to be adversarial, to rebuild every step from the definitions, to re-read the cited external theorems
  at the source, and to try to falsify each lemma with code it wrote itself. None of them edited the theory files. Each wrote a report
  (`reports/review_*.md`) and its own scripts and outputs (`experiments/review_*.py`, `results/review_*.txt`).
* **What this is not.** The referees are instances of the same AI model family as the author. Their checks are real
  re-derivations, and they found 12 genuine errors (§3), but they are not human experts and not a journal review. "VERIFIED" below
  means *verified by an independent AI referee*. A human expert check is still advisable before any external claim.
* **Computation.** The exhaustive search was rerun with a new exact integer ranking (§4). Generation completeness and the leading
  graphs were checked by independent code.
* **Status labels.**
  * VERIFIED: no mathematical error found.
  * CORRECTED AND VERIFIED: errors found, a complete corrected proof written, and the correction checked.
  * PROOF INCOMPLETE: a gap remains.
  * DISPROVED: one of our claims is false.
  * OPEN.

## 1. Verdicts

| Result | Status | Complete (corrected) proof |
|---|---|---|
| Theorem 5: exact one-endpoint relocation identity (with Lemmas 1, 3, 4) | **VERIFIED** (320/320 exact polynomial checks) | `theory/relocation_identity.md`; re-derivation in `reports/review_dense.md` §1 |
| Small-p consequence of Theorem 5 ("G−h−ℓ connected ⇒ ΔR = p^{deg ℓ}(1+O(p))") | **DISPROVED** | counterexample in `theory/relocation_identity.md`; `experiments/check_relocation_smallp.py` |
| Proposition 5a (corrected statement: needs λ(G−h−ℓ) ≥ deg ℓ − [hℓ∈E] + 1) | **VERIFIED** (proof, plus an exhaustive check for n ≤ 7: 3,568/3,568) | `theory/relocation_identity.md` |
| Theorem D (c fixed, Δ(Ḡ) ≤ c + n^{1/4}, n ≥ n_0(c)) | **VERIFIED** (one typo) | `theory/dense_regime.md` §3 |
| Theorem D⁺ (c fixed, δ ≥ 0.9n, every max→min move improves) | **CORRECTED AND VERIFIED** | `reports/review_dense.md` §5; fixes in `theory/dense_regime.md` §5.1 |
| Theorem D\* (c fixed, all graphs, n ≥ n_1(c)) with Lemma M | **CORRECTED AND VERIFIED** | `reports/review_dense.md` §6; fixes in `theory/dense_regime.md` §5.2 |
| Lemmas F, Q, T and the T-variant | **VERIFIED** (no numerical violation; Lemma Q is sharp) | `theory/dense_regime.md` §2 |
| Theorem S (fixed d ≥ 4, n ≥ n_0(d), Δ ≤ −1/(40e²dn)) with Lemmas W, E, C | **CORRECTED AND VERIFIED** | `reports/review_theorem_S.md` §3; fixes in `theory/sparse_regime.md` |
| Theorem S₃ (d = 3, even n ≥ n_0, Δ ≤ −1/(120e²n)) with Lemmas W3, P, and new Lemmas Y, D | **CORRECTED AND VERIFIED** | `reports/review_theorem_S3.md` (corrected proof of W3 and P); fixes in `theory/sparse_regime.md` §5 |
| Corollary S: strong conjecture for every fixed d ≥ 2 and n ≥ n_0(d) | **CORRECTED AND VERIFIED** (d = 2 is classical) | `theory/sparse_regime.md` |
| d = 2 and d = n−2, all n | PROVED (classical consequences of Boesch–Li–Suffel 1991 and Kelmans 1981) | `PROOF_STATUS.md` §3; `theory/relocation_identity.md` Thm 8 |
| Strong conjecture at all 26 computed pairs (n ≤ 10; (11,8), (12,3), (12,9), (12,10)) | **CERTIFIED** (exact re-certification) | `results/exhaustive_exact/SUMMARY.md` |
| Full BKK conjecture (weak or strong) | **OPEN** | — |

The full conjecture is **not** resolved. Three regimes remain open:
* the middle regime, where d → ∞ and n − d → ∞;
* every n between the computed range (n ≤ 12) and the non-explicit or astronomical thresholds n_0(d), n_0'(c), n_1(c);
* the multigraph reading.

## 2. Corrected proofs: where to find them

* **Theorem S.** `reports/review_theorem_S.md` §3 is a self-contained corrected proof. It assumes only MNPS Thm 11 (re-read
  verbatim at arXiv:1711.06216v2), the Bollobás–Wormald Poisson cycle counts, and Bordenave 2020, Thm 1 (for the uniform simple
  d-regular model, d ≥ 3).
* **Theorem S₃.** `reports/review_theorem_S3.md`, "Corrected, self-contained proof of Lemmas W3 and P", gives a full explicit
  charging argument with distances measured in G_far = G[V_far], Lemma Y (3n − N ≤ 108T), and Lemma D (one-step minimum-weight
  domination, valid for |S_0| ≤ 6).
  * W3(b) has an exhaustive local certificate: all 2,571 connected graphs with ≤ 10 vertices and Δ ≤ 3, plus a step argument that
    extends it to all graphs. It is not a numerical substitute for the universal charging proof; that proof is written out.
* **D⁺ and D\*.** `reports/review_dense.md` §§5–6 give complete corrected proofs, with explicit elementary inequalities (E1)–(E3).
  * Lemma M is reproved with 2-cycle-free assignments (§6.2).
  * The s = 1 dominance in Regime II is now proved (§6.3, Step 4).
* **The theory files** (`theory/*.md`) carry every correction in place, marked "corrected 2026-12-03". The original wrong text is
  kept, struck through or quoted, so the history stays visible.

## 3. Errors found and corrected

The full list, with causes and lessons, is in `FAILED_APPROACHES.md` §E.

| # | Where | Error | Severity | Fix |
|---|---|---|---|---|
| 1 | Theorem 5 remark | false small-p consequence (bridge in G−h−ℓ) | false statement, unused | Proposition 5a |
| 2 | Theorems S, S₃ | Friedman 2008 cited for the uniform simple model | citation | Bordenave 2020, Thm 1 |
| 3 | Theorem S | excision edge count not justified for unbounded degree | gap | degree-sum identity |
| 4 | Theorem S | Lemma W first-moment step; stray Ξ₀; (ln n)³ exponent | exposition | filled in |
| 5 | Lemma P | charges counted in G, where hubs are possible | gap | count in G_far (Δ ≤ 3) |
| 6 | Theorem S₃ setup | Y_far bound ignored N; 3n−N ≤ 60T is false | false sub-claim | Lemma Y (108T) |
| 7 | Lemma P | general domination claim false (I_x can dominate a C₅) | false sub-claim | Lemma D |
| 8 | Lemma P(i) | "at most 3p⁵" should be "exactly 3p⁵ per triangle of G_far" | imprecision | fixed |
| 9 | `check_cubic_defects.py` | does not test the defined family 𝓕*_G | test scope | `review_S3_irregular.py` |
| 10 | D⁺ Case (ii) | consecutive-ratio claim false for s ≳ 0.45n | wrong argument, true conclusion | compare with a_2 |
| 11 | Lemma M proof | union bound includes 2-cycles, so independence fails | gap | restrict to 2-cycle-free maps |
| 12 | D\* Regime II; D⁺(i); D(ii) | s = 1 dominance asserted; "(1+o(1))"; 1/q typo | gap / exposition | proved / explicit / fixed |
| 13 | `VERIFIED_RESULTS.md` | "every regular maximizer is 3-connected" (false for d = 2) | overstatement | κ ≥ 3 for d ≥ 3; λ = d always |
| 14 | (7,4) literature framing | log said the C̄₇ claim came from a garbled summary; it is in print (2019; arXiv:2012.04738v1 §3.6, read directly) | wrong history | refutation of the 2019 claim, not a new optimum |
| 15 | novelty claims | Cor. 7 = swing surgery; d = 2, n−2 classical; Θ(1/n) heuristic from BKK's R₁ | overclaim | attributions added |

No error changed the statement or a constant of any main theorem.

## 4. Re-certified computations

* **Exact objective.**
  * Formula: J(G) = L_m·A(G) = Σ_k N_k·L_m/((m+1)C(m,k)), where L_m = lcm(1..m+1).
  * Arithmetic: unsigned 128-bit (m+1 ≤ 88). Every multiply and add is overflow-checked, J ≤ L_m is asserted, the weights are
    asserted integral, and L_m is cross-checked against Python's `math.lcm`.
  * Ranking: graphs are ranked by J, as integers.
  * Code: `src/arel.cpp`, mode `xscan`; driver `experiments/run_exhaustive_exact.py`.
* **No truncation.** Every maximizer (up to 1,000 stored, all counted) and the runner-up class are recorded. Every pair has exactly
  one regular maximizer and one best irregular graph.
* **Completeness of generation.**
  * the total of the parts equals a direct geng count for each (n,m);
  * the regular count equals `geng -d d -D d`;
  * Σ_m geng counts equal OEIS A001349 for n = 2..10;
  * per-m counts equal the networkx atlas for n ≤ 7 (`results/geng_completeness.txt`).

  For n = 11, 12 the check is internal consistency of geng (two independent invocations), since no OEIS per-m count was used.
* **Independent verification of leading graphs.** Every maximizer and runner-up was recomputed with `src/arpy.py`
  (deletion–contraction, exact Fractions): identical A and N-vector. Earlier, networkx's Tutte polynomial and brute force also
  agreed on the top graphs (`tests/test_validation.py`).
* **Outcome.**
  * 26/26 pairs consistent;
  * 0 disagreements between float and exact ranking;
  * the strong conjecture holds at every pair, with exact gaps (`results/exhaustive_exact/SUMMARY.md`);
  * every result equals the earlier float-ranked runs: same values, maximizers and counts;
  * (12,3): 14,484,609 graphs, A*_reg = 1856657/5290740, A*_irr = 1444207/4232592 (BKK: 0.350925, 0.34121).
* **Structural facts, corrected.**
  * λ = d for every regular maximizer;
  * κ ≥ 3 whenever d ≥ 3;
  * κ < d at (7,4) (κ = 3) and (10,7) (κ = 6);
  * for d = 2 the maximizer is C_n (κ = 2);
  * the best irregular graph always has degree signature (d−1)¹d^{n−2}(d+1)¹.
* **New tests** (`tests/test_validation.py`):
  * `test_xscan_exact`: xscan equals the brute-force arpy ranking, ties included, on (6,9), (7,14), (8,12);
  * `test_reloc_smallp_counterexample`: leading term −p.

## 5. Remaining gaps

1. **Thresholds.**
   * Theorem S₃: n_0 is of order 10^{47}–10^{48} for the argument as written.
   * Theorem S: n_0(d) is non-explicit, because K(3,1/2) in MNPS is not explicit.
   * D⁺ and D\*: n_0'(c) and n_1(c) are about 10^{80}–10^{85} for c = 1, and far larger for c ≥ 2.
   * None of the asymptotic theorems says anything about computable n. The range 13 ≤ n < threshold is open in every regime
     except d = 2 and c = 1.
2. **Middle regime** (d → ∞, n − d → ∞): no argument applies.
3. **External inputs used as black boxes.** MNPS Thm 11 (re-read verbatim), Bordenave Thm 1 (statement checked), and
   Bollobás–Wormald. The referee of Theorem S noted that it did not re-check Friedman's memoir verbatim. That is moot, since the
   citation was replaced.
4. **Human review.** All verification is by AI referees (§0).
5. **Novelty spot-check.** The 2019 C̄₇ claim was confirmed by reading arXiv:2012.04738v1 §3.6 directly. The LOD 2019 full text,
   Myrvold 1990, Romero 2022 and Rosenstock–Canale were read by the novelty referee only, not re-read here.

## 6. Novelty assessment (`reports/review_novelty.md`, spot-checked)

* **New, as far as found:**
  * Theorems S and S₃ (fixed d ≥ 3), the first rigorous treatment of BKK's isolation heuristic;
  * Theorem D\*, with D⁺ as the cleanest part;
  * the exact Δ(n,d) table and the structure of the best irregular graphs;
  * AR certifications for (10,4)–(10,7), (11,8), (12,9), and the δ = 1 part of (12,3);
  * the Whitney-twist obstruction to *strict* local balancing, as stated;
  * the refutation of the 2019 C̄₇ UMRG claim, by the identity R_{C̄₃∪C₄} − R_{C̄₇} = p⁶(1−p)⁶(10p²+6p+1).
* **Probably new, but elementary:** Theorem 5. Present it as a recorded identity derived by the standard Kelmans argument.
* **Known, to be attributed:**
  * d = 2 (Boesch–Li–Suffel 1991) and d = n−2 (Kelmans 1981);
  * Kelmans' transform, and nested relocation, which is swing surgery (Satyanarayana–Schoppmann–Suffel 1992);
  * the order −Θ(1/n) heuristic (BKK's R₁);
  * n ≤ 9 certifications (Rosenstock–Canale 2022);
  * the identification of C̄₃∪C₄ as the (7,4) optimum (Myrvold 1990; later literature).

## 7. Recommended scope for a first manuscript (no manuscript is prepared)

* **Core.** Theorem S with S₃ (fixed d), and Theorem D⁺ with D\* (fixed co-degree), stated as asymptotic results with
  non-explicit or astronomical thresholds.
* **Exact data.** The exact computational certification, with the Δ table, presented with UMRG-literature context: UMRG ⇒
  AR-optimal, and n ≤ 9 as an independent confirmation.
* **Short note.** The (7,4) refutation.
* **Claim level.** Do not claim the conjecture.
* **Before drafting:**
  * a human expert check of Lemma P (S₃) and Lemma M (D\*);
  * a direct reading of LOD 2019;
  * an attempt to make n_0 effective, at least for d = 3.

## 8. Extensions (review item 8)

*Update 2026-12-04.* Items 1–3 below were carried out (commits 5aef54b, 68741c7, 1537928). Then the sharp fixed-degree theory
was completed:
* **Theorem K** (d ≥ 4): CORRECTED AND VERIFIED (`reports/review_theorem_K.md`).
* **Theorem K₃** (d = 3, `theory/cubic_sharp.md`): n·Δ(n,3) → −1/3, and every best irregular graph has degree sequence
  (2, 3ⁿ⁻², 4) for large even n. Referee (`reports/review_theorem_K3.md`): **VERIFIED**. There was no fatal or substantive issue.
  Eight minor exposition items were applied. The referee's numerical checks: exact series on 7 cubic graphs and 84 relocations;
  the Harris step by brute force; Lemma P's sign on 30 cubic graphs with short cycles. The referee's own remark that T₀ = 425 fails
  was an arithmetic slip, corrected by an erratum appended to the report.
* **Theorem F** (`theory/fixed_degree_theorem.md`): the unified statement for every fixed d ≥ 3, with all external results listed.
* The intermediate regime stays exploratory (`theory/middle_regime.md`).
* **Final consolidation (2026-12-04).** There is now one proof of Theorem F for every fixed d ≥ 3: `theory/fixed_degree_proof.md`.
  * Lemma W3 was simplified: no exact classification and no computational dependency remain.
  * The P6 triangle double count was removed.
  * Lemma W was restricted to clusters of ≥ 2 distinct events.
  * The error is now the uniform O(n^{−1−1/d}(ln n)^{2+1/d}).
  * Referee (`reports/review_fixed_degree_proof.md`): VERIFIED WITH CORRECTIONS (9 minor items, all applied).
  * Summary: `reports/proof_consolidation.md`.

Not started, by instruction, until verification was complete. Verification is now complete in the sense of §1. Candidates, in
order:
1. characterize the D(G) = 2 optimum, the signature observed at every pair;
2. the sharp constant κ_d in Δ(n,d) ~ −κ_d/n (data: κ_3 ≈ 0.12);
3. the intermediate regime d = Θ(log n).
