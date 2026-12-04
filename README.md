# Average network reliability: the Brown–Kolokolnikov–Kooij conjecture

Research workspace for the conjecture of Brown, Kolokolnikov and Kooij (Networks 84(1):51–63, 2024, doi 10.1002/net.22215).

For a connected simple graph G with n vertices and m = nd/2 edges (d an integer), edges fail independently with probability p, and
A(G) = ∫₀¹ R_G(p) dp is the average all-terminal reliability.
**Weak conjecture:** max over 𝒢_{n,m} of A equals max over d-regular graphs. **Strong conjecture:** every maximizer is regular.

## Where things stand (2026-12-03)

* **Certified by exhaustive exact computation** (re-certified 2026-12-03 with exact integer ranking, `results/exhaustive_exact/`): the strong conjecture for every admissible (n,d) with n ≤ 10, and for (11,8), (12,3),
  (12,9), (12,10). BKK's (12,3) values are reproduced exactly. See `VERIFIED_RESULTS.md` and `graphs/certificates.md`.
* **Proved:**
  * d = 2 and d = n−2, for all n;
  * a new exact relocation identity (Theorem 5);
  * for every fixed co-degree c = n−1−d and n ≥ n_0'(c), the strong conjecture on the class δ(G) ≥ 0.9n (Theorem D⁺);
  * the strong conjecture for d = n−1−c and all n ≥ n_1(c), all graphs (Theorem D\*). This is a new, long proof.
  * the strong conjecture for every fixed d ≥ 3, including BKK's cubic case, and all n ≥ n_0(d), with Δ(n,d) ≤ −1/(40e²dn)
    (Theorems S and S₃). This is a new proof, relying on the cluster expansion of Mousset–Noever–Panagiotou–Samotij (2020).
  * **Independent review (2026-12-03):** independent adversarial AI referees reviewed every new proof. Their verdicts: Theorem 5
    and Theorem D are VERIFIED; D⁺, D\*, S and S₃ are CORRECTED AND VERIFIED; one side claim is DISPROVED (the small-p remark on
    Theorem 5). See `reports/INDEPENDENT_VERIFICATION.md`. The referees are AI, not human experts, and all thresholds are
    astronomical or non-explicit.
  * See `PROOF_STATUS.md`, `theory/dense_regime.md` and `theory/sparse_regime.md`.
* **Sharp constant (2026-12-04):** for every fixed d ≥ 3, n·Δ(n,d) → −1/d, and for large n the best irregular graph has exactly one
  vertex of degree d−1 and one of degree d+1 (Theorem K, refereed: CORRECTED AND VERIFIED). For d = 3 the same holds (Theorem K₃, refereed: VERIFIED); unified statement Theorem F in
  `theory/fixed_degree_theorem.md`. Growing d remains conjectural.
* **Open:** the regime where d and n−d both grow, and every finite n between the computed range and the (non-explicit) n_0.
* **Degree-balancing strategy:** at every computed pair (n ≤ 9, and n = 10 for d ∈ {2,3,7,8}), every irregular graph has a
  degree-balancing relocation that does not decrease A. A max→min move with a good x always exists at all 15 pairs tested,
  including every n = 10 pair with 3 ≤ d ≤ 7 (over 30 million moves). Strict improvement fails because of Whitney-twist ties. See `HYPOTHESES.md` and `FAILED_APPROACHES.md`.

## Layout

| Path | Contents |
|---|---|
| `RESEARCH_SPEC.md` | the problem, with the corrected conjecture statement |
| `RESEARCH_PLAN.md` | plan and priorities |
| `RESEARCH_LOG.md` | chronological log, updated after each major step |
| `HYPOTHESES.md` | hypothesis registry with status |
| `PROOF_STATUS.md` | what is proved, certified, open; simple vs multigraph scope |
| `VERIFIED_RESULTS.md` | Δ(n,d) table, relocation and multigraph results, validation |
| `FAILED_APPROACHES.md` | refuted hypotheses, failed proof strategies, corrected errors |
| `FINAL_REPORT.md` | summary report |
| `reports/INDEPENDENT_VERIFICATION.md` | independent-review summary: verdicts, errors and corrections, re-certification, novelty, manuscript scope |
| `reports/review_*.md` | referee reports: Theorem S, Theorem S₃, Theorem K, Theorem K₃, dense regime with Theorem 5, novelty |
| `theory/relocation_identity.md` | Lemmas 1–4, Theorem 5 (relocation identity), Kelmans, nested relocation, d = n−2, Whitney twists |
| `theory/dense_regime.md` | Theorems D, D⁺, D\* (dense regime) with Lemmas F, Q, T, M |
| `theory/sharp_constant.md` | Theorem K (fixed d ≥ 4): n·Δ → −1/d; best irregular graph has signature (d−1)¹dⁿ⁻²(d+1)¹ for large n |
| `theory/cubic_sharp.md` | Theorem K₃ (d = 3): n·Δ → −1/3; best irregular graph has degree sequence (2, 3ⁿ⁻², 4); Lemma C₃ |
| `theory/fixed_degree_proof.md` | **Consolidated, refereed proof of Theorem F for every fixed d ≥ 3 (reference proof)** |
| `reports/proof_consolidation.md` | final consolidation report: corrections, statements, dependency map, citations, manuscript structure |
| `theory/fixed_degree_theorem.md` | Theorem F: unified fixed-d ≥ 3 statement, proof structure, complete list of external results |
| `reports/paper_outline.md` | theorem-oriented paper outline (no manuscript) |
| `theory/middle_regime.md` | exploratory: unified isolation prediction, d ≈ α ln n, why the proofs stop |
| `theory/sparse_regime.md` | Theorem S (fixed d ≥ 4) with Lemmas 1, W, E, C; Theorem S₃ (d = 3) with Lemmas W3, P |
| `src/arel.cpp` | exact AR engine (frontier DP, vertex-subset recursion, brute force); modes eval, scan, xscan (exact integer ranking), reloc, pairs |
| `src/arpy.py` | independent Python deletion–contraction (exact Fractions) |
| `src/multiar.cpp` | exact AR for multigraphs |
| `tests/test_validation.py` | validation suite |
| `experiments/` | drivers: exhaustive scans, relocation tests, every-x max→min test, multigraphs, table and certificate export |
| `results/` | raw JSON results and logs |
| `graphs/` | certificates for the maximizers |
| `third_party/bin` | nauty 2.9.3 (`geng`, `multig`), built from source. Not tracked in git: see Dependencies |

## Dependencies

* Python 3.10 with `networkx` (3.4.2 used) and `numpy`.
* A C++17 compiler (MSYS2 mingw64 `g++` was used) for `src/arel.cpp` and `src/multiar.cpp`.
* nauty 2.9.3 (https://pallini.di.uniroma1.it or https://users.cecs.anu.edu.au/~bdm/nauty). Build it from source and put `geng` and
  `multig` in `third_party/bin/`. Neither nauty nor the compiled binaries (`bin/`, `third_party/`) are tracked in git.

## Reproducing

```sh
./build.sh                                     # g++ (MSYS2 mingw64); builds bin/arel.exe
python tests/test_validation.py                # validation
python experiments/run_exhaustive.py 10 4      # exhaustive scan of one (n,d) (float ranking, top-K)
python experiments/run_exhaustive_exact.py 10 4 --parts 16 --workers 6   # exact integer ranking, all ties, completeness checks
python experiments/summarize_exhaustive_exact.py   # results/exhaustive_exact/SUMMARY.md
python experiments/check_geng_counts.py         # generation completeness vs OEIS A001349
python experiments/check_relocation_smallp.py   # counterexample to the old small-p claim; Proposition 5a check (n <= 7)
python experiments/irregular_structure.py      # best irregular graph vs relocations of the regular maximizer
python experiments/sharp_constant_model.py      # convergence of the Theorem K leading term
python experiments/sharp_constant_numerics.py d3   # exact n*(A(H)-A(G1)) on larger graphs (also d4)
python experiments/middle_regime_model.py       # unified isolation prediction, d = alpha ln n
python experiments/review_D_series.py           # referee checks (also review_D_*, review_S_*, review_S3_*)
python experiments/build_table.py > results/delta_table.md
python experiments/maxmin_all_x.py 10 6 --parts 8 --workers 6
python experiments/export_certificates.py      # certificates + independent recheck
python experiments/isolation_model.py           # sparse-regime isolation model vs exact gaps
python experiments/check_lemmaC.py 4 9 16       # exact series check of Lemma C
python experiments/check_cubic_defects.py 12     # d = 3: Lemma W3(b) and the sign predicted by Lemma P
sh experiments/run_multigraph.sh 6 3
```
