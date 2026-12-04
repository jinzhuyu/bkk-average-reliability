# Paper outline (theorem-oriented; not a manuscript)

*Superseded 2026-12-04 by `reports/proof_consolidation.md` §8. The recommended first paper covers the fixed-degree theory only
(Theorem F, with the proof in `theory/fixed_degree_proof.md`). The dense-regime results (§5 below) form a separate contribution.*

Written 2026-12-04. No manuscript text is to be drafted until the proofs have had a final review (project constraint). This is a
plan of contents only. Every theorem cited carries the status recorded in `PROOF_STATUS.md`. "Verified" there means checked by an
independent AI referee, not by human experts.

**Working title.** *Regular graphs maximize average reliability for fixed degree: the sharp gap and the best irregular graph.*

## 1. Introduction
* The BKK conjecture (Networks 84 (2024) 51–63): weak and strong forms. Scope: simple graphs, and why.
* Main results, informally:
  * Theorem F (fixed d ≥ 3): regular maximizers for large n; gap (1 + o(1))/(dn); the best irregular graph has degree
    sequence (d−1)¹dⁿ⁻²(d+1)¹.
  * Theorem D\* (fixed co-degree c): the strong conjecture for large n.
  * Exhaustive certification for n ≤ 10 and selected n = 11, 12.
* What remains open: d and n − d both growing (Conjecture U), and the finite-n gap between the certified range and the thresholds.

## 2. Preliminaries
* A(G), reliability polynomial, cut events B_S, isolation events.
* Tail bound (Lemma 1). External tools X1–X8 (list in `theory/fixed_degree_theorem.md`).

## 3. Cluster expansion for cut events of near-regular graphs
* Lemma E (edge-local cumulants, the function ψ).
* Lemma W (d ≥ 4) and Lemma W3 (d = 3): weights of non-local clusters.
* Lemma C / C₃: two-sided expansion on a locally regular set.
* Lemma P with Lemmas D and Y (d = 3: local defects are net penalties).

## 4. The fixed-degree theorem
* 4.1 Near-optimality of high-girth expanders (Theorem K(a) / K₃(a)).
* 4.2 The deficiency penalty, bounded and large deficiency (K(b) / K₃(b)).
* 4.3 The matching relocation construction (K(c) / K₃(c)).
* 4.4 Proof of Theorem F. Remark that Theorems S, S₃ (non-sharp constants) are superseded for the sign but kept for the explicit
  constant.

## 5. Fixed co-degree (dense regime)
* Exact one-endpoint relocation identity (Theorem 5) and Proposition 5a.
* Theorems D, D⁺, D\*.

## 6. Computations
* Exhaustive exact certification (n ≤ 10, (11,8), (12,3), (12,9), (12,10)); exact integer ranking; uniqueness of maximizers.
* Structure of the best irregular graphs in the certified range (one relocation from H*), consistent with Theorem F(3).
* Counterexamples to natural local strengthenings (strict degree balancing, "every x", coefficientwise dominance), and the
  disproved small-p claim.

## 7. Open problems
* Conjecture U (Δ ~ −∫q²p^{d−1}e^{−Y}) and U-mid (d = α ln n). The obstruction: the expansions are absolute, and a differential
  one is needed.
* Effective thresholds n₀(d); multigraph version.

## Appendices
* A. Full proofs of W3, P, D, Y (from `reports/review_theorem_S3.md`).
* B. Error history: what the referees corrected (`FAILED_APPROACHES.md` §E, `reports/INDEPENDENT_VERIFICATION.md`).
* C. Code and certificates (repository link, test suite).

## Recommended scope
Theorem K₃ passed review (VERIFIED, 2026-12-04), so the first branch applies.
If Theorem K₃ passes review: §§1–4 and 6 form a self-contained paper on fixed degree. §5 (dense regime) could be a companion
note, or a section of the same paper if length allows. If K₃ does not pass, the paper states Theorem F for d ≥ 4. It then states the
cubic case with the non-sharp constant of Theorem S₃, and lists the cubic sharp constant as Conjecture C3.
