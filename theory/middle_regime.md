# Middle regime and a unified prediction (exploratory)

Status: **OPEN**. This file contains a heuristic prediction, numerical evidence, and an analysis of where the proofs stop. Nothing
here is proved, apart from what is quoted from Theorem K (`theory/sharp_constant.md`). Written 2026-12-04.

## 1. The prediction

Move one endpoint of an edge so that two degree-d vertices become degrees d − 1 and d + 1. The expected number of isolated vertices
changes by

  p^{d−1} + p^{d+1} − 2p^d = q²p^{d−1}     (q = 1 − p).

If disconnection near the threshold is driven by isolated vertices, which are nearly independent there, this suggests

  **Conjecture U.** Δ(n,d) = −(1 + o(1))·P(n,d), uniformly in 3 ≤ d ≤ n − 2, where
  P(n,d) := ∫₀¹ q²p^{d−1}e^{−Y(p)} dp and Y = np^d + (nd/2)ψ(p) (ψ as in Lemma E).

Two different kinds of statement must be kept apart *(clarified 2026-12-04)*:
* **Asymptotics of the model integral P(n,d).** These are calculus facts. With t = np^d, P = (1/(dn))∫₀^n q²e^{−t−(nd/2)ψ}dt,
  where p = (t/n)^{1/d} and q = 1 − p. Dominated convergence gives:
  * fixed d: n·d·P → 1;
  * d = α ln n: p → e^{−1/α} for fixed t, and (nd/2)ψ ≤ (nd/2)p^{2d−2} → 0, so n·d·P → (1 − e^{−1/α})²;
  * d = n − 1 − c: q = (ln n − ln t)/d·(1 + o(1)), so n·d·P·d²/(ln n)² → 1.
    More precisely n·d·P ≈ ((ln n + γ)² + π²/6)/d², which explains the ratio 1.21 to (1 − n^{−1/d})² seen at n = 1000.
  These limits are justified (sketch; routine).
* **The equivalence Δ(n,d) ~ −P(n,d).** This is conjectural (Conjecture U). It is a theorem only for fixed d ≥ 4 (Theorem K).

Consequences *if* Conjecture U holds:
* **Fixed d:** κ_d = 1/d. Proved for every d ≥ 3 (Theorem K for d ≥ 4; Theorem K₃ for d = 3, `theory/cubic_sharp.md`).
* **d = α ln n:** n·d·Δ → −(1 − e^{−1/α})². The window is p ≈ n^{−1/d} = e^{−1/α}, so q is bounded away from 0 and 1 there.
  (Conjecture U-mid.)
* **Dense, d = n − 1 − c:** q ≈ ln n/n in the window, so |Δ| ≍ (ln n)²/n⁴. The q² factor is the "gain ≈ q²p^δ" of Theorem D's
  heuristic, and Theorem D proves the sign but not the constant.
  * *Corrected 2026-12-04.* The previous text said the J-term (nd/2)ψ is of the same order as np^d here. **That is wrong.** In the
    window, p^{2d−2} ≈ n^{−2} and ψ ≈ p^{2d−2}q², so (nd/2)ψ ≈ q²/2 = O((ln n/n)²) = o(1). The q² in ψ had been dropped. In the
    dense regime too, Y = np^d(1 + o(1)).
  * The departure of P from (1 − n^{−1/d})² (factor 1.2–1.5) comes from the variation of q across the window (the ln t term
    above), not from ψ.

## 2. Evidence (`results/middle_regime_model.md`)

* **Exact gaps.** Over all 19 certified pairs with d ≥ 3, Δ/(−P) ∈ [1.01, 1.38]; it is 1.04 at (12,3) and 1.08 at (12,10).
  (This is essentially the isolation model of `results/isolation_model.md`, with e^{−Y} in place of the exact R_reg.)
* **d = α ln n**, evaluating P up to n = 10¹²:
  * α = 0.5: n·d·P = 0.750 vs (1 − e^{−2})² = 0.748;
  * α = 1: 0.403 vs 0.400;
  * α = 2: 0.161 vs 0.155.

  The deviations come from rounding d to an integer.
* **d = n − 2:** n·d·P is within a factor 1.2–1.5 of (1 − n^{−1/d})², and it scales like (ln n/n)².

## 3. Why the current proofs do not reach d → ∞ with n − d → ∞

* **Sparse side (Theorem S/K).** The proof compares two *separate* expansions, log R_G ≤ −Y − (penalty) + ε₁ and
  log R_H ≥ −Y − ε₁. The error is ε₁ = C_d n(p^{3d−4} + p^{2d}), and it integrates to ≍ C_d n^{−1−1/d}/d. Relative to the penalty
  ≍ q*²/(dn), that is C_d n^{−1/d}/q*². For d = α ln n we have n^{−1/d} = e^{−1/α}, a constant, so the error is not small. In
  addition, C_d grows with d through the dependency degree M = 4d², at least like (eM)^{K(3,1/2)}.
  * The p^{2d} part is the δ₁ = Σ(EX_i)² term of MNPS, i.e. the second-order term of Σ log(1 − p^d). It is the *same* in G and H
    away from the defect. A proof for d ≍ log n therefore has to compare G and H **differentially** (the local change only), not
    through two absolute expansions with additive errors.
* **Dense side (Theorems D/D⁺/D\*).** The arguments need δ ≥ 0.9n (Regime I) or at most 10c low vertices (Regime II). Both use
  c = n − 1 − d bounded.
* **Natural next step.** A differential version of the cluster expansion: write log R_G − log R_H as a sum of cumulants of clusters
  that touch the changed edges. Then bound only those, using Lemma W-type weights uniformly in d (Lemma W's weight bound 3d − 4
  holds for every d ≥ 4). (The d = 3 sharp constant has since been proved by absolute expansions, Theorem K₃, because d is fixed there.)

## 4. Registry

* C3: κ₃ = 1/3, and T = 1 structure for d = 3. **VERIFIED** 2026-12-04 (Theorem K₃).
* U: Conjecture U. OPEN.
* U-mid: n·d·Δ → −(1 − e^{−1/α})² for d ~ α ln n. OPEN.

All three are recorded in `HYPOTHESES.md`.
