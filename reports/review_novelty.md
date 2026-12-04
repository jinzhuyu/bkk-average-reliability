# Novelty audit: claims (a)–(g) against the literature

Referee: skeptical literature audit, 2026-12-03. Scope: the claims listed in `README.md`, `FINAL_REPORT.md`, `PROOF_STATUS.md`,
`RESEARCH_LOG.md` and `theory/*.md`. Method: web search, arXiv and arXiv API listings, Semantic Scholar and OpenAlex citation
APIs, and publisher and repository pages.

**What was read, and how fully.**

| Read in full or nearly so | Read only as metadata or abstract |
|---|---|
| BKK 2024 (TNO open-access copy) | Brown–Cox–Ehrenborg 2014 |
| Canale–Rela–Robledo–Romero arXiv:2012.04738 **v1 and v2** | Rela–Robledo–Romero, LOD 2019 |
| Romero's UMRG survey, *Networks* 2022 (repository copy) | Landgren–Steif |
| Rosenstock–Canale arXiv:2212.03912, pp. 1–13 | Van Mieghem–Liu |
| Brand–Cohen–Haber–Barzel arXiv:2603.01256 (HTML, first ~100k characters) | Kang 2026 (Zenodo) |
| | Romero–Safe |
| | Romero 2024 |
| | Kahl–Luttrell |
| | MNPS |
| | Danielle Cox's thesis (table of contents only: the PDF exceeds the fetch limit) |

Nothing was downloaded on purpose. The PDFs that WebFetch cached automatically were read in place.

---

## 1. Verdicts at a glance

| Claim | Verdict | One-line reason |
|---|---|---|
| (a) Fixed d ≥ 3, n ≥ n_0(d): strong conjecture, gap ≥ c/(dn) (Thms S, S₃) | **NEW** (as far as found; proof unverified) | No prior result on AR, or on any integrated reliability functional, at fixed d ≥ 3 and large n. The closest work is BKK's *heuristic* R₁/R₂ approximation, whose rigorous justification BKK call open. Brand et al. 2026 treat p → 0 and fixed corank only. |
| (b) d = n−1−c, c fixed, n large (Thm D\*); d = n−2; d = 2 | D\*: **NEW** (proof unverified). d = n−2: **KNOWN**. d = 2: **KNOWN** | d = n−2 follows from Kelmans 1981 (K_n − PM is a UMRG), and d = 2 from C_n being a UMRG (Boesch–Li–Suffel 1991). For c = 2 there is a related open conjecture: Rosenstock–Canale 2022, Conj. 2. |
| (c) Δ(n,d) = −Θ(1/n) heuristic | **PARTLY KNOWN** | The order 1/(dn) follows in two lines from BKK's own approximation R₁ = ∏(1 − q^{d_i}) (BKK §3.1–3.2). The explicit gap scaling, the isolation-model fit and the exact data are new. |
| (d) Exact one-endpoint relocation identity (Thm 5) | **CANNOT DETERMINE**; probably new as an explicit formula, but elementary | Every ingredient is classical (edge addition / deletion–contraction, identification, conditioning on components). The G/hℓ ≅ G′/hℓ trick is the standard proof of Kelmans' theorem. No explicit statement of Theorem 5 was found. |
| (e) Kelmans transform, nested relocation, Whitney-twist obstruction | **KNOWN** (Kelmans, nested relocation); **PARTLY KNOWN** (Whitney twists) | Nested relocation (Cor. 7) is exactly "swing surgery": Satyanarayana–Schoppmann–Suffel 1992; Romero 2022 survey, Corollary 1. Whitney twists preserving R are classical. The use of twists as an obstruction to *strict* degree balancing and to the strong conjecture is an elementary observation that I did not find stated. |
| (f) (7,4): optimum is the complement of C₃ ∪ C₄, not of C₇ | **PARTLY KNOWN**. The wrong claim **does** exist in print, but the right graph was already in the literature | See §3(f). Rela–Robledo–Romero (LOD 2019, LNCS 11943) claim C̄₇ is a 4-regular UMRG, and arXiv:2012.04738**v1** repeats it. Myrvold (1990 tech report), Romero's 2022 survey, arXiv:2012.04738**v2** and Rosenstock–Canale 2022 list C̄₃∪C₄ as the UMRG. The project's explicit uniform-dominance identity is a clean refutation of the 2019 claim, not a discovery of the optimum. |
| (g) Exhaustive certification for n ≤ 10, (11,8), (12,3), (12,9), (12,10) | **PARTLY KNOWN** | For 6 ≤ n ≤ 9, Rosenstock–Canale 2022 (arXiv preprint) report a regular strong UMRG for every (n, kn/2) with 3 ≤ k ≤ n−3, and a UMRG maximizes A. Several other pairs follow from proven UMRGs, and (12,3) was done by BKK (on δ ≥ 2). New as AR certifications: (10,4), (10,5), (10,6), (10,7), (11,8), (12,9), and the δ = 1 part of (12,3). The Δ table (best irregular graphs) is new. |

---

## 2. Background facts that bound all the novelty claims

1. **UMRG ⇒ AR-optimal.** If G is uniformly most reliable in 𝒢_{n,m}, then A(G) ≥ A(H) for all H, with equality iff R_H ≡ R_G. Every
   UMRG theorem for an (n, nd/2) pair therefore proves the weak BKK conjecture at that pair. It proves the strong one as well whenever
   the UMRG is regular and no irregular graph shares its reliability polynomial.
   The UMRG literature is large: Boesch 1986; Boesch–Li–Suffel 1991; Wang 1994; Myrvold 1990/1996; Romero's survey; Landgren–Steif 2024.
   **BKK do not cite it** (their reference list has no Boesch, Myrvold, Kelmans or Romero). A manuscript must connect the two.
2. **Near p = 0 (small failure probability) the statement is trivial and known.** Here 1 − R ≈ m_λ p^λ. An irregular graph has
   λ ≤ δ ≤ d − 1, whereas a d-regular graph with λ = d exists (Harary 1962). So every graph that is most reliable near p = 0 is d-regular.
   This is the λ-optimality theory of Bauer–Boesch–Suffel–Tindell 1985. Brand et al. 2026 (Thm 2.5) refine it to
   "regular graphs of maximal girth … are most reliable near zero" under a structural condition. BKK's conjecture is the *integrated*
   version, so it does not follow.
3. **Near p = 1 the analogue is an open conjecture.** Graphs most reliable near p = 1 are t-optimal (they maximize the number of spanning
   trees). Boesch conjectured that t-optimal graphs are almost regular. For m = nd/2 that means regular. Romero's 2022 survey states
   there is "neither formal proof nor counterexample".
   The project's theorems integrate over p, so they do **not** settle Boesch's t-optimal conjecture, not even asymptotically. A
   manuscript should say so, to avoid over-reading.

---

## 3. Detailed justification per claim

### (a) Fixed d ≥ 3, large n (Theorems S, S₃) — NEW (pending verification)

* **No prior proof.** No paper found proves that regular graphs are optimal, or asymptotically optimal, for A, or for R at all p, at
  fixed d ≥ 3 and n → ∞.
* **Nearest results.**
  * Brand–Cohen–Haber–Barzel, arXiv:2603.01256 (Mar 2026). For fixed *redundancy* r = m − n + 1 and large n (so d → 2), the most
    reliable graphs near p = 0 are subdivisions of cubic graphs on 2(r−1) vertices. Their Thm 2.5 covers regular graphs with no
    non-trivial small cuts, near p = 0 only. They do not mention average reliability or BKK.
  * Rosenstock–Canale 2022 and Romero 2024 (arXiv:2412.20684). These concern UMRG existence for regular graphs at small n.
* **The proof idea has a stated precursor.** The upper bound for G uses vertex-isolation events I_v and edge-pair events J_uv, which are
  BKK's R₁ and R₂ approximations (eqs. 3.13–3.14 in BKK). BKK write that the "rigorous justification of this heuristic remains an open
  problem" (§3.1). Theorem S/Lemma C is, in effect, a rigorous version of R₂ for the relevant p-window. A manuscript should present it
  that way: a strength, and honest attribution.
* **MNPS.** The proof uses Mousset–Noever–Panagiotou–Samotij (Ann. Probab. 2020; arXiv:1711.06216). I found no prior application of
  MNPS-type cluster expansions to all-terminal reliability. That novelty is plausible but not certain, because the search was keyword-based.
* **Status.** The proofs are labelled PROVED\* and have no external check. Lemma P (the d = 3 defect charging) is the riskiest step. Any
  external claim must be conditional until refereed.

### (b) Dense regime — D\* NEW (pending); d = n−2 and d = 2 KNOWN

* **d = n−2.** Kelmans 1981 (Acta Math. Acad. Sci. Hungar. 37, 77–88) showed that K_n minus a perfect matching is a UMRG. Shier 1974
  had already shown it is t-optimal. The project's own `theory/relocation_identity.md` Thm 8 marks this as classical, which is correct.
  It should not be counted as a result.
* **d = 2.** C_n is the UMRG for m = n: Boesch–Li–Suffel 1991; restated in Romero 2022 §3.4. The strict inequality is trivial.
* **c ≥ 2, n → ∞ (Theorem D\*).** No prior result found.
  * Related, but not implying D\*: t-optimality for complements of ≤ n edges (Gilbert–Myrvold 1997; Petingi–Boesch–Suffel 1998;
    Petingi–Rodriguez 2002).
  * Archer–Graves–Milan 2019 characterize UMRGs when the complement is a matching plus P₃ or C₃. That covers odd n, not integer d.
  * **Rosenstock–Canale 2022, Conjecture 2:** for e = n(n−3)/2 (c = 2), the UMRG is the complement of (k−1)C₃ ∪ C_{3+r}, where
    n = 3k + r. If true, it gives the strong BKK conjecture for c = 2 at *every* n, and it names the optimum. The manuscript should cite
    it next to H7, the coefficientwise-dominance hypothesis for c = 2.
* **Status.** Theorem D⁺ (δ ≥ 0.9n) is marked PROVED. Theorem D\* (all graphs) is PROVED\*, and Lemma M needs an independent check.

### (c) Δ(n,d) = −Θ(1/n) heuristically — PARTLY KNOWN

* BKK §3.2 already compute ∫R₁ ~ (1/d)Γ(1/d)n^{−1/d} for regular graphs. The irregular comparison follows at once.
* Move one edge so that the degrees become d−1 and d+1. R₁ then changes by the factor
  (1−q^{d−1})(1−q^{d+1})/(1−q^d)² ≈ 1 − q^{d−1}(1−q)².
* Integrating against e^{−nq^d} gives ≍ 1/(dn). By convexity of q^k in k, BKK's R₁ is maximized by the regular degree sequence.
* So the *heuristic* sign and order are a short corollary of BKK's approximation, and Kolokolnikov's Entropy 2024 paper gives the same
  isolation intuition.
* **New:** the explicit −Θ(1/n) scaling statement, the "isolation model" with the exact regular polynomial, its fit to the exact gaps
  (ratio 1.03–1.38), and the exact Δ table.

### (d) One-endpoint relocation identity (Theorem 5) — CANNOT DETERMINE (probably new as stated; elementary)

* **Standard ingredients.**
  * Lemma 1 is the deletion–contraction / edge-addition identity.
  * Lemma 3 (identification) is the standard step in proofs of Kelmans' theorem. Brown–Colbourn–Devitt 1993 and
    Satyanarayana–Schoppmann–Suffel 1992 use G/ab ≅ G′/ab.
  * Lemma 4 is conditioning on the components of G − a − b.
* **Search result.** I found no paper that states the exact formula ΔR = (1−p)p^{[hℓ∈E]}E[∏_{K≠K_x}π_K(p^{s}−p^{t−1})] for a single
  one-endpoint move.
* **Caveat.** Brown–Colbourn–Devitt 1993 (*Network transformations and bounding network reliability*, Networks 23, 1–17) and
  Satyanarayana–Schoppmann–Suffel 1992 were not read in full and may contain an equivalent formula.
* **Recommendation.** Present Theorem 5 as a lemma ("we record an exact identity"), with credit to the Kelmans/BCD technique, not as a
  headline result. Proposition 5a and the corrected small-p counterexample are fine as supporting material.

### (e) Degree-balancing transformations — KNOWN / PARTLY KNOWN

* **Theorem 6 (Kelmans transform).** Classical: Kelmans 1981; Brown–Colbourn–Devitt 1993.
* **Corollary 7 (nested relocation).** This is **exactly "swing surgery"**.
  * Romero 2022, Corollary 1, which credits it as a corollary of a more general theorem due to Kelmans.
  * Hypotheses there: N(x)∖{y} ⊆ N(y) and z ∈ N(y)∖(N(x)∪{x}).
  * Conclusion: G = H − yz + xz satisfies R_G ≥ R_H on [0,1]. Satyanarayana, Schoppmann and Suffel (Networks 22 (1992) 209–216) found it
    independently.
  * The project's extra items (the degree condition, which makes D decrease, and strictness of A) are minor additions.
* **Whitney twists.** Classical: Whitney 1933, 2-isomorphic graphs have the same cycle matroid, hence the same Tutte and reliability
  polynomials. I found no statement in the reliability literature of the specific observations:
  * a twist can change the degree sequence;
  * it therefore gives exact AR ties between regular and irregular graphs, so the strong BKK conjecture needs the optimal regular graphs
    to be "twist-rigid";
  * it also refutes strict local degree balancing.

  These are elementary but useful. Call them "observations".
* **The computational findings are new data, not theorems:** non-strict balancing holds for n ≤ 9; "every-x" fails for c ≥ 4; a good x
  always exists.

### (f) The (7,4) optimum — PARTLY KNOWN; the wrong claim does exist in print

**Wrong claim, in print.**
* Rela, Robledo, Romero, *Uniformly most-reliable graphs and antiholes*, LOD 2019, LNCS 11943, pp. 434–444,
  doi:10.1007/978-3-030-37599-7_36. According to the Springer abstract as indexed by search engines, they prove that
  "the complement of a cycle with seven nodes is a 4-regular UMRG".
  I could not open the publisher page or the full text: both the redirect and ResearchGate were blocked. The wording therefore comes from
  the indexed abstract, which two independent searches returned.
* Canale, Rela, Robledo, Romero, arXiv:2012.04738**v1** (8 Dec 2020, then titled *The complete bipartite graph K_{4,4} is uniformly
  most-reliable*), read directly. The abstract lists among confirmed UMRGs "a 4-regular graph H = C̄₇". p. 2 says the only known
  4-regular UMRGs "include K₅, the odd antihole C̄₇".

**Correct graph, also in print.**
* Myrvold 1990, Tech. Rep. DCS-120-IR, Univ. Victoria (cited, not read).
* Romero, *Uniformly optimally reliable graphs: a survey*, Networks 80 (2022) 466–481, doi:10.1002/net.22085. Fig. 8 and §3.4:
  "Another nontrivial 4-regular UMRG is K̄₃∪C₄ with seven nodes", citing Myrvold.
* arXiv:2012.04738**v2** (6 Dec 2022, retitled *Finding uniformly most reliable graphs by counting trivial cuts*, *Networks*):
  "the only 4-regular graphs include K₅, C̄₃∪C₄, and K₄,₄".
* Rosenstock–Canale arXiv:2212.03912 §3.1: the (7,14) UMRG is C̄₃∪C₄.
* None of these explicitly retracts the 2019 claim. The change between v1 and v2 is silent.

**Consequences for the project.**
* `RESEARCH_LOG.md` (2026-12-03 entry) says the C̄₇ claim came from a "garbled" search summary. **That is wrong.** The claim is in the 2019
  LOD paper and in v1 of the arXiv paper, and the search summary was accurate about them.
* `FINAL_REPORT.md` §4 calls the result a "literature correction". That is defensible only in a narrow form:
  > "The 2019 claim that C̄₇ is a UMRG (repeated in arXiv:2012.04738v1) is false. Indeed
  > R_{C̄₃∪C₄} − R_{C̄₇} = p⁶(1−p)⁶(10p²+6p+1) > 0. This agrees with Myrvold's list and with the later literature (Romero 2022;
  > arXiv:2012.04738v2; Rosenstock–Canale 2022)."
* It must **not** be presented as the discovery that C̄₃∪C₄ is optimal. That fact is older: it is a UMRG, hence the AR optimum.

### (g) Exhaustive certification — PARTLY KNOWN

**Covered by prior UMRG results** (UMRG ⇒ A-optimal):

| (n,d) | Optimal graph | Source |
|---|---|---|
| d = 2, all n | C_n | Boesch–Li–Suffel 1991 |
| d = n−2 (n = 4, 6, 8, 10, 12, …), incl. (12,10) | K_n − PM | Kelmans 1981 |
| (6,3) | K_{3,3} | Boesch et al. 1991; Wang 1994; Canale et al. 2022 |
| (8,3) | Wagner graph | Romero 2017 |
| (8,4) | K_{4,4} | Canale et al. 2022: "the only uniformly most-reliable (8,16)-graph" |
| (10,3) | Petersen graph | Rela–Robledo–Romero 2018 |
| (7,4) | C̄₃∪C₄ | Myrvold 1990 |

**Rosenstock–Canale, arXiv:2212.03912 (preprint, apparently unpublished).**
* Method: exhaustive computation over 2-connected (n, kn/2)-graphs for 6 ≤ n ≤ 9, 3 ≤ k ≤ n−3. Full N-vectors for n ≤ 8. For n = 9 they take
  the t-optimal candidate and compare its cut vector with every graph in the class.
* Claim: "A UMRG was found for every n and e considered", and all are k-regular. Examples: (7,14) C̄₃∪C₄, (8,20) C̄₃∪C₅, (9,18) a girth-3
  graph (their Fig. 1).
* Together with the proven cases above, this covers the weak and, modulo ties, the strong AR statement for every admissible pair with
  n ≤ 9. Restricting to 2-connected graphs is harmless, because non-biconnected graphs are uniformly dominated (Wang; Canale et al. 2019).
* For n = 10–14 they give only spanning-tree-maximizing *candidates*, with τ values: (10,20) 40,960; (10,25) K_{5,5} 390,625;
  (10,30) 2,116,800; (10,35) 9,219,840; (11,44) 227,127,296; (12,54) 6,198,727,824 (and others).

**Other overlaps.**
* (12,3): BKK §6 report the unique AR maximizer among the 2,189,608 graphs with δ ≥ 2. The project adds the graphs with δ = 1.
* Danielle Cox's PhD thesis (Dalhousie 2013, supervised by J. Brown) lists a figure, "the average reliability for simple graphs on
  n ≤ 8 vertices". It may already contain AR maximizers for n ≤ 8. **Not checked**: the PDF was too large to fetch.

**New as exhaustive AR certifications:** (10,4), (10,5), (10,6), (10,7), (11,8), (12,9), and the full (12,3) census. All are by
independent exact evaluators. The **Δ(n,d) table of best irregular graphs** (signature (d−1)¹ d^{n−2} (d+1)¹) does not appear anywhere I
found.

**Recommended check.**
* Confirm that the project's maximizers are isomorphic to the known UMRGs above.
* Confirm that N_{n−1} (= τ) of the project's (10,4), (10,5), (10,6), (10,7), (11,8) and (12,9) maximizers equals the Rosenstock–Canale τ
  values. Agreement would identify the AR maximizer as their t-optimal candidate. Disagreement would be notable.

---

## 4. Citation sweep: works citing BKK (doi:10.1002/net.22215), 2024–2026

Sources: Semantic Scholar API (8 citing works) and OpenAlex (W4392370783; cited_by_count 10, 9 listed), merged, plus items found by
search.

| # | Work | Relevance to the conjecture |
|---|---|---|
| 1 | P. Van Mieghem, X. Liu, *Degree-based approximations for network reliability polynomials*, J. Complex Networks 13(2) cnaf001 (2025), doi:10.1093/comnet/cnaf001 | Compares BKK's R₁ with a stochastic approximation. Its upper-bound claim was retracted in a corrigendum, arXiv:2510.06247 (K₃ counterexample). Nothing on regular optimality. |
| 2 | X. Liu, R. E. Kooij, P. Van Mieghem, *Node-reliability: Monte Carlo, Laplace, and stochastic approximations and a greedy link-augmentation strategy*, IEEE TNSM (2025/26), doi:10.1109/TNSM.2025.3607004 | Node reliability approximations. Not about the conjecture. |
| 3 | M. Hachimori, *The average expected value of a rooted graph, Monte Carlo calculation, and a power index for the voting game*, Discrete Appl. Math. (2025), doi:10.1016/j.dam.2025.06.047 | Generalizes the edge-deletion / average-value identity. Not about regular optimality. |
| 4 | F. Safaei et al., *QRP: quantum reliability polynomial…*, Quantum Inf. Process. (2024), doi:10.1007/s11128-024-04473-z | Unrelated application. |
| 5 | M. Hayashi, *A new method for approximating the failure rate of a system*, RAMS 2026, doi:10.1109/RAMS50514.2026.11424437 | Approximation method. Unrelated. |
| 6 | C. M. Rocco S., *Unifying classical network reliability and functional degradation… Hosoya and M-polynomials*, Reliab. Eng. Syst. Saf. (2026), doi:10.1016/j.ress.2026.113976 | Applied. Unrelated. |
| 7 | M. Yang et al., *Effects of network community quarantine strength on disease transmission*, Chaos (2026), doi:10.1063/5.0326554 | Unrelated. |
| 8 | S. K. Dwivedi, R. K. Katare, *A mathematical framework for structural connectivity… processor interconnection networks*, AIJFR (2026), doi:10.63363/aijfr.2026.v07i05.7874 | Unrelated. |
| 9 | V. E. Gvozdev et al., *Ensuring functional reliability of telecommunication systems based on topological resource* (in Russian), MOIT (2024), doi:10.26102/2310-6018/2024.46.3.024 | Applied. Unrelated. |
| 10 | W. Huang, *Relational differentiation of normative possibilities…* (2026), doi:10.17613/c21dz-p3r49 | Spurious or unrelated. |
| 11 | T. Kolokolnikov, *It is better to be semi-regular when you have a low degree*, Entropy 26 (2024) 1014, doi:10.3390/e26121014 (arXiv:2112.14289) | Restates the conjecture as "Conjecture 1" and gives simulation evidence (per the project's log). Motivation only. |
| 12 | S. Kang, *Cycle bundles are not within a constant of the maximum average reliability*, Zenodo preprint, 29 Nov 2026, doi:10.5281/zenodo.24648032 | Disproves a Brown–Cox–Ehrenborg-type "C-good" property of cycle bundles. Cites BKK only for the (12,18) maximum. Not about regularity. |

**Conclusion of the sweep.** No citing work proves, disproves, or substantially advances the BKK regularity conjecture. Its status as an
open problem stands. Caveat: Google Scholar was not reachable. Recent arXiv preprints that do not cite the DOI in a machine-readable way
could be missed. A final pre-submission check of Google Scholar "cited by" is recommended.

---

## 5. Reference list (relevance notes)

**Average reliability and BKK**
- J. I. Brown, T. Kolokolnikov, R. E. Kooij, *New approximations for network reliability*, Networks 84(1) (2024) 51–63, doi:10.1002/net.22215.
  Source of the conjecture (§6) and of the R₁/R₂ degree heuristics (§3). It calls their rigorous justification open. It does not cite the
  UMRG literature.
- J. I. Brown, D. Cox, R. Ehrenborg, *The average reliability of a graph*, Discrete Appl. Math. 177 (2014) 19–33,
  doi:10.1016/j.dam.2014.05.048. Defines avgRel and gives efficient bounds; cycle bundles as good graphs. Abstract only read: no
  regularity result is visible.
- D. Cox, *On Network Reliability*, PhD thesis, Dalhousie 2013 (hdl:10222/27775). Possibly tabulates AR for simple graphs with n ≤ 8.
  **Check before claiming (g) for n ≤ 8.**
- T. Kolokolnikov, Entropy 26 (2024) 1014, doi:10.3390/e26121014. Motivation, isolation intuition.
- S. Kang, Zenodo 2026, doi:10.5281/zenodo.24648032. Cycle bundles are not C-good. Not about regularity.

**UMRG theory (implies AR optimality pairwise)**
- F. T. Boesch, *On unreliability polynomials and graph connectivity in reliable network synthesis*, J. Graph Theory 10 (1986) 339–352.
  UMRG concept; t-optimal graphs conjectured almost regular (open).
- D. Bauer, F. Boesch, C. Suffel, R. Tindell, *Combinatorial optimization problems in the analysis and design of probabilistic networks*,
  Networks 15 (1985) 257–271. λ-optimality and super-λ graphs: the near-p=0 version is known.
- F. T. Boesch, X. Li, C. Suffel, *On the existence of uniformly optimally reliable networks*, Networks 21 (1991) 181–194. UMRGs for
  corank ≤ 3; C_n (gives d = 2).
- A. K. Kelmans, *On graphs with randomly deleted edges*, Acta Math. Acad. Sci. Hungar. 37 (1981) 77–88. Kelmans transformation;
  K_n − PM is a UMRG (gives d = n−2).
- D. Shier, *Maximizing the number of spanning trees in a graph with n nodes and m edges*, J. Res. NBS 78B (1974) 193–196. K_n − matching
  is t-optimal.
- C.-S. Cheng, J. Combin. Theory B 31 (1981) 240–248. Regular complete multipartite graphs are t-optimal.
- A. Satyanarayana, L. Schoppmann, C. L. Suffel, *A reliability-improving graph transformation with applications to network
  reliability*, Networks 22 (1992) 209–216. Swing surgery = the project's Cor. 7.
- J. I. Brown, C. J. Colbourn, J. S. Devitt, *Network transformations and bounding network reliability*, Networks 23 (1993) 1–17. Kelmans
  transform and its reliability monotonicity. Check for an equivalent of Theorem 5.
- G. Wang, *A proof of Boesch's conjecture*, Networks 24 (1994) 277–284. Corank-4 K_{3,3} subdivisions; corrected by Landgren–Steif.
- W. Myrvold, *Uniformly-most reliable graphs do not always exist*, Tech. Rep. DCS-120-IR, Univ. Victoria (1990); W. Myrvold, K. H.
  Cheung, L. B. Page, J. E. Perry, Networks 21 (1991) 417–419. The list of UMRGs with ≤ 8 vertices includes C̄₃∪C₄.
- W. Myrvold, *Reliable network synthesis: some recent developments*, Proc. 8th Int. Conf. Graph Theory (1996) 650–660. Survey.
- B. Gilbert, W. Myrvold, Networks 30 (1997) 97–104; L. Petingi, F. Boesch, C. Suffel, Discrete Math. 179 (1998) 155–166; L. Petingi,
  J. Rodriguez, Discrete Math. 244 (2002) 351–373. t-optimal almost-complete graphs (dense regime, p → 1).
- K. Archer, C. Graves, D. Milan, *Classes of uniformly most reliable graphs for all-terminal reliability*, Discrete Appl. Math. 267
  (2019) 12–29. Near-complete UMRGs.
- J. I. Brown, D. Cox, *Nonexistence of optimal graphs for all terminal reliability*, Networks 63 (2014) 146–153.
- G. Rela, F. Robledo, P. Romero, *Petersen graph is uniformly most-reliable*, LOD 2017, LNCS 10710 (2018) 426–435. Gives (10,3).
- P. Romero, *Building uniformly most-reliable networks by iterative augmentation*, RNDM 2017. Wagner graph, gives (8,3).
- **G. Rela, F. Robledo, P. Romero, *Uniformly most-reliable graphs and antiholes*, LOD 2019, LNCS 11943 (2019) 434–444,
  doi:10.1007/978-3-030-37599-7_36. Claims C̄₇ is a UMRG. Refuted by the project's identity (claim f).**
- **E. Canale, G. Rela, F. Robledo, P. Romero, arXiv:2012.04738. v1 (2020) repeats C̄₇; v2 (2022, *Finding uniformly most reliable graphs
  by counting trivial cuts*, Networks) lists C̄₃∪C₄. Proves K_{3,3} and K_{4,4} are UMRGs.**
- **P. Romero, *Uniformly optimally reliable graphs: A survey*, Networks 80 (2022) 466–481, doi:10.1002/net.22085. Survey; swing
  surgery as Corollary 1; C̄₃∪C₄ as a UMRG; Boesch's almost-regular t-optimal conjecture open.**
- **N. Rosenstock, E. A. Canale, *Counterexample to a Boesch's conjecture*, arXiv:2212.03912 (2022). Exhaustive UMRG search n ≤ 9 for
  regular sizes (overlaps g); Conj. 2 for c = 2 (relates to b); τ-candidates up to n = 14.**
- P. Romero, M. D. Safe, *Nonexistence of uniformly most reliable graphs of least corank*, arXiv:2303.00813 (2023). Corank-5
  nonexistence.
- P. Romero, *There are finitely many uniformly most reliable graphs of corank 5*, arXiv:2412.20684 (2024).
- L. F. Landgren, J. E. Steif, *A new framework for identifying most reliable graphs and a correction to the K_{3,3}-theorem*,
  arXiv:2407.20217 (2024). Optimal graphs for m − n ≤ 3; partial results for corank 4–5. No AR content.
- R. Brand, R. Cohen, S. Haber, B. Barzel, *On the most reliable graphs with fixed redundancy*, arXiv:2603.01256 (2026). Near-p=0
  structure; regular max-girth graphs; fixed redundancy and large n. No AR, no BKK.
- N. Kahl, K. Luttrell, *On maximum graphs in Tutte polynomial posets*, arXiv:2410.01120 (2024). Boesch–Li–Suffel optimal graphs maximize
  the Tutte polynomial.
- F. Harary, *The maximum connectivity of a graph*, PNAS 48 (1962) 1142–1146. λ = d regular graphs exist.
- H. Whitney, *2-isomorphic graphs*, Amer. J. Math. 55 (1933) 245–254. Twists preserve the cycle matroid.

**Probabilistic tools**
- F. Mousset, A. Noever, K. Panagiotou, W. Samotij, *On the probability of nonexistence in binomial subsets*, Ann. Probab. 48 (2020),
  arXiv:1711.06216. The cluster expansion used in Thms S and S₃. No prior reliability application was found.
- B. Bollobás 1980; N. Wormald 1981. Short cycles in random regular graphs. Existence of high-girth expanders (standard).
- L. Federico, R. van der Hofstad, *Critical window for connectivity in the configuration model*, CPC 26 (2017) 660–680. Cited by BKK;
  connectivity threshold of random graphs with given degrees. Relevant context for the isolation picture.

**Checked and not relevant:** Wu–Li–Luo–Lai arXiv:2611.12302 (cycle-basis bounds on reliability coefficients); Li–Niu–Wei–Xu
arXiv:2606.14995 (random regular graphs in sparse network design: matching and vertex deletions, not reliability); Romero
arXiv:2610.36120 (two-terminal UMRGs).

---

## 6. Recommended honest framing for a first manuscript

**Title and claim level.** Something like:

> "Regular graphs maximize average all-terminal reliability for fixed degree and for fixed co-degree, asymptotically."

Present everything as asymptotic results plus exact computations. **Do not** claim the conjecture.

**Can be claimed as new**, subject to an independent check of S, S₃ and D\* before submission:
1. **Theorem S / S₃** (fixed d ≥ 3, n ≥ n_0(d)): the strong BKK conjecture, with a quantitative gap Δ ≤ −c/(dn). Frame it as the first
   rigorous use of BKK's isolation heuristic (their R₁/R₂), made rigorous through the MNPS cluster expansion.
2. **Theorem D\*** (fixed c ≥ 2, n ≥ n_1(c)). Put **D⁺** first as the fully checked part. Cite Rosenstock–Canale Conj. 2 for c = 2.
3. **Exact data.**
   * AR certification for (10,4), (10,5), (10,6), (10,7), (11,8), (12,9), and the full (12,3) census.
   * The complete Δ(n,d) table and the structure of the best irregular graphs.
   * The isolation-model fit.
   * Present n ≤ 9 as an *independent confirmation*: an exact AR computation that agrees with the UMRG literature.
4. **Observations.** Whitney twists give AR ties and obstruct strict local balancing, so the strong conjecture needs twist-rigid
   optimizers. Exact counterexamples to strict and to "every-x" degree balancing.

**Must be attributed, not claimed:**
* d = 2 (Boesch–Li–Suffel) and d = n−2 (Kelmans).
* The Kelmans transform and nested relocation, i.e. swing surgery (Kelmans; Satyanarayana–Schoppmann–Suffel; Romero survey Cor. 1).
* The deletion–contraction / identification lemmas.
* Theorem 5: say "we record an exact identity, derived by the standard Kelmans argument".
* The heuristic −Θ(1/n) order (from BKK's R₁).
* The fact that near p = 0 the optimum is regular (Bauer et al.).
* The pairs already settled by UMRG theorems: (6,3), (7,4), (8,3), (8,4), (10,3), K_n − PM pairs, and n ≤ 9 via Rosenstock–Canale.

**(7,4).** Phrase it as:

> "The claim of Rela–Robledo–Romero (2019) that C̄₇ is a UMRG is false: R_{C̄₃∪C₄} − R_{C̄₇} = p⁶(1−p)⁶(10p²+6p+1) > 0. This is consistent
> with Myrvold's list and the later literature, which already identify C̄₃∪C₄."

Do not call it a correction of the optimum. Before submission, read the LOD 2019 full text to quote it exactly.

**Necessary bridge.** A paragraph connecting BKK to the UMRG literature, which BKK omit:
* UMRG ⇒ AR-optimal;
* the near-0 regime is trivially regular;
* the near-1 regime is Boesch's open almost-regular t-optimality conjecture, which these results do **not** resolve.

**Project files to fix** (I did not edit them):
* `RESEARCH_LOG.md`: the "garbled summary" lesson for (7,4) is inaccurate.
* `FINAL_REPORT.md` §4: narrow the "Literature correction" wording.
* `theory/relocation_identity.md` Cor. 7: add the swing-surgery attribution.
* `PROOF_STATUS.md`: the "new" tags on Cor. 7 and on the d = n−2 consequence should be "classical".
