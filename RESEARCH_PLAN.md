# Research plan

Last revised 2026-12-03, after the user's refinements (messages 2 and 3). Computation and analysis inform each other. Analytical
results for infinite families take priority over more finite verification.

## Phase status

| Phase | Goal | Status |
|---|---|---|
| I | Literature: BKK, the Entropy paper, 2025–26 arXiv, simple vs multigraph scope | Done, except a deeper read of arXiv:2603.01256 and a citation sweep |
| II | Exact, independently validated AR engines | Done (`VERIFIED_RESULTS.md` §1) |
| III | Milestone 1: exhaustive Δ(n,d) for n ≤ 10, (12,3) reproduction, extras | Done |
| IV | Degree-balancing test: M(G), feasibility, counterexamples, mechanism | Done for n ≤ 9 and four pairs at n = 10. Every-x max→min: done at 15 pairs, including all of n = 10 for d = 3–7 and (12,9) |
| V | Exact ΔA identity for a relocation | Done (Theorem 5) |
| VI | Infinite families | Dense regime: D VERIFIED; D⁺, D\* CORRECTED AND VERIFIED. Sparse regime: every fixed d CORRECTED AND VERIFIED (Theorems S, S₃); see `reports/INDEPENDENT_VERIFICATION.md` |
| VII | Multigraph version | Supported for 16 pairs |

## Next steps, in priority order

1. **Independent check of Theorem D\*** (Regime II, Lemma M). Write it up as a self-contained note. Also check numerically: Monte-Carlo
   evaluation of the positive and negative parts of identity (1) on dense graphs with n ≈ 30–60, to confirm the predicted sign and orders.
2. **Sparse regime.** Theorem S settles fixed d ≥ 4 asymptotically. Remaining:
   * **d = 3** is done as Theorem S₃ (§5), via the defect-charging Lemma P.
   * An independent check of Theorems S and S₃: Lemma W, Lemma P's charging, and the MNPS hypotheses (ρ_4 ≤ 1/2, uniformity of K).
   * **The middle regime** (d → ∞ and n − d → ∞) is now the main open case. Theorem S's constants blow up with d, and Theorem D\*
     needs c fixed.
   * A matching lower bound Δ(n,d) ≥ −C/n, which together with Theorem S would give Δ = −Θ(1/n) (H8).
3. **Intermediate dense n.** Decide whether the explicit constants in D⁺ can be pushed to a checkable range for c = 2. Currently
   n_0'(2) is astronomically large, while computation stops at n = 12.
4. **H7 (coefficientwise dominance for c = 2).** Look for a proof by a different injection.
5. **Literature:** a full read of arXiv:2603.01256 (Brand–Cohen–Haber–Barzel) and of works citing net.22215.

Lean formalization and a manuscript stay on hold until a result is externally checked (user instruction).
