# Hypothesis registry

Status values: OPEN (untested), SUPPORTED (no counterexample in the stated range), REFUTED (explicit
counterexample), PROVED, PARTIAL (proved under extra conditions). Proof labels VERIFIED / CORRECTED AND VERIFIED are as in
`PROOF_STATUS.md` (2026-12-03 review). The old label PROVED\* is retired: every result that carried it has been refereed.
Notation: d = 2m/n integer; D(G) = Σ_v (deg v − d)²; a *relocation* is H = G − e + f (e ∈ E, f ∉ E) with H
connected and simple. A *degree-balancing* relocation has D(H) < D(G). "Shared" relocations have the
form hx → ℓx. c := n − 1 − d (the complement F = Ḡ is c-regular iff G is regular).

| ID | Statement | Evidence | Status |
|---|---|---|---|
| H0 | Main conjecture, weak / strong | Exhaustive: Δ(n,d) < 0 for every admissible pair with n ≤ 10, plus (11,8), (12,3), (12,9), (12,10). Both maximizers are unique in every case; re-certified with exact integer ranking, all ties recorded (`results/exhaustive_exact/SUMMARY.md`). Asymptotically: every fixed d (Theorems S, S₃; d = 2 proved) and every fixed co-degree (Theorem D\*) | OPEN in general; CERTIFIED for the finite pairs; CORRECTED AND VERIFIED for fixed d or fixed n−1−d and n ≥ n_0 (astronomical, non-explicit for fixed d) |
| H0m | Multigraph version | All loopless multigraphs for 16 small pairs, including d ≥ n: the maximizer is unique and regular, and simple when d ≤ n−1 | SUPPORTED (small n) |
| H1 | Every connected irregular G with integer d has a degree-balancing relocation with A(H) ≥ A(G) (M(G) ≥ 0) | Exhaustive n ≤ 9 (all integer d), n = 10 for d ∈ {2,3,7,8} | SUPPORTED |
| H1s | Strict version: M(G) > 0 | `GCQrUo` (n=8) and 5 graphs at (10,3) have M(G) = 0 exactly. Every case is a Whitney-twist tie with a cubic graph | REFUTED |
| H1' | Shared version: some pair (h,ℓ) with deg h ≥ deg ℓ + 2 and x ∈ N(h)∖N[ℓ] has A(G−hx+ℓx) ≥ A(G) | n ≤ 9 all integer d; n = 10, d ∈ {2,3,7,8}: holds for all graphs | SUPPORTED |
| H1'mm | Same, with h of maximum degree and ℓ of minimum degree | n ≤ 8: holds for all graphs. Every-x runs also give it at (9,4) (33,350 graphs), (10,3) (112,599), (10,4) (1,032,695) and (10,5) (1,057,836), and at every c ≤ 3 pair run, since there every move is good | SUPPORTED (n ≤ 8, plus (9,4), (9,6), (10,3), (10,4), (10,5), (10,6), (10,7), (12,9)) |
| H1'all | Every pair (h,ℓ) with deg h ≥ deg ℓ + 2 has a good x | `G?Bc~o` (n=8, m=12) | REFUTED |
| H1'mmall | Every max→min relocation (every x) is non-decreasing | Holds at every computed pair with c ≤ 3: c = 1 (6,4), (8,6); c = 2 (6,3), (7,4), (8,5), (9,6), (10,7), (12,9); c = 3 (8,4), (10,6) (1,780,610 moves, 4 bridge ties). Fails at (8,3) (c = 4, d = 3: 301 negative moves, e.g. `G?B@~s`, h of degree 6, ℓ of degree 2), (9,4) (c = 4: 401 negative), (10,5) (c = 4: 58 negative of 13.6 million), (10,4) (c = 5: 18,148 negative) and (10,3) (c = 6: 40,521 negative) | REFUTED in general; SUPPORTED for c ≤ 3 |
| H2 | Averaging: for a fixed pair (h,ℓ), Σ_x [A(G−hx+ℓx) − A(G)] ≥ 0 | `G?`vRg` (n=8, m=12) | REFUTED |
| H3 | Twist rigidity: every AR-optimal regular graph has no degree-changing 2-separation twist | Every computed regular optimum with d ≥ 3 is 3-connected; for d = 2 it is C_n, whose twists are cycles (corrected 2026-12-03) | SUPPORTED (finite) |
| H4 | Uniqueness of the regular maximizer and of the best irregular graph | All computed pairs | SUPPORTED (finite) |
| H4b | The best irregular graph has degree signature (d−1)¹ d^{n−2} (d+1)¹ | All computed pairs. For fixed d ≥ 4 and n ≥ n₂(d): Corollary K2 (`theory/sharp_constant.md`) | **PROVED for every fixed d ≥ 3, n large** (Cor. K2: d ≥ 4, CORRECTED AND VERIFIED; Cor. K₃2: d = 3, VERIFIED; unified as Theorem F(3), `theory/fixed_degree_proof.md`); SUPPORTED (finite) otherwise |
| H4c | The best irregular graph is the best single endpoint relocation H* − bx + ax of the regular maximizer H* (a: surplus, b: deficient vertex; direction corrected 2026-12-04), and usually a ~ b | All 26 pairs (`results/irregular_structure.md`); a ≁ b only at (7,4), (10,7), the two pairs whose regular maximizer has κ < d | SUPPORTED (finite) |
| H5 | Dense regime: for fixed c ≥ 1 and n ≥ n_0(c), every irregular G with d = n−1−c has a strictly improving degree-balancing relocation | c = 1: every n (Theorem 8). Every c, δ ≥ 0.9n: any max→min move, any x (Theorem D⁺). Every c, all graphs: a max→min move with x of degree ≥ 0.9n (Theorem D\*). All in `theory/dense_regime.md` | CORRECTED AND VERIFIED (D⁺, D\*; `reports/review_dense.md`) |
| H6 | Sparse asymptotics: for fixed d ≥ 3 and n ≥ n_0(d), some max-degree → min-degree relocation strictly increases A | Data: some good x always exists ((8,3), (9,4), (10,3)). The conjecture itself at fixed d is now CORRECTED AND VERIFIED by a *global* argument (Theorems S, S₃), which says nothing about this local statement | OPEN |
| H7 | c = 2 (d = n−3): every max→min relocation (any x) satisfies N_k(G') ≥ N_k(G) for all k | n = 6–10 and 12: all moves, e.g. 40,447 at n = 10 and 671,086 at n = 12, all strictly improving. Theorem D⁺ gives the A-version (not the coefficientwise one) for n ≥ n_0'(2) | SUPPORTED (n ≤ 12) |
| H8 | Fixed d: Δ(n,d) = −Θ(1/n), with the gap explained by excess isolation of deficient vertices | Isolation model matches all 19 exact gaps with d ≥ 3 to within a factor 1.03–1.38 (`results/isolation_model.md`); n·Δ ≈ −0.12 (d = 3), −0.05 to −0.07 (d = 4). Theorems S and S₃ give Δ ≤ −1/(40e²dn) for every d ≥ 3 | **PROVED for every fixed d ≥ 3** with the sharp constant n·Δ(n,d) → −1/d (Theorem K / Cor. K1 for d ≥ 4; Theorem K₃ for d = 3; Theorem F(2)). The small-n value n·Δ ≈ −0.12 at d = 3 is consistent with −1/3 because convergence is ~n^{−1/d} (`results/sharp_constant_model.md`) |
| C3 | d = 3: n·Δ(n,3) → −1/3, and for large n the best irregular cubic-class graph has signature 2¹3^{n−2}4¹ | Theorem K₃ (`theory/cubic_sharp.md`): Parts A–C in the S₃ framework, with new Lemma C₃; exact GP(n/2,k) computations up to n = 44 increase toward 1/3 (`results/sharp_constant_numerics_d3.md`) | **VERIFIED** (2026-12-04, `reports/review_theorem_K3.md`) |
| U | Δ(n,d) = −(1+o(1))∫₀¹q²p^{d−1}e^{−Y}dp uniformly in 3 ≤ d ≤ n−2 | Ratio to exact gaps 1.01–1.38 on all 19 pairs with d ≥ 3; agrees with Theorems K and K₃ (every fixed d ≥ 3) (`theory/middle_regime.md`) | OPEN |
| U-mid | d ~ α ln n: n·d·Δ(n,d) → −(1 − e^{−1/α})² | Model evaluation to n = 10¹² (`results/middle_regime_model.md`); no exact data in this regime | OPEN |

## Notes on refuted hypotheses
* **H1s.** In `GCQrUo` the pair {2,7} is a 2-vertex separation (two diamonds glued at vertex 7, joined
  through the path 5–2–6). The twist exchanges the roles of 2 and 7 in one side and gives a cubic
  graph. Twists preserve the cycle matroid, so R is identical. The 5 graphs at (10,3) with M = 0 have equal N-vectors to their cubic
  relocations: the same mechanism. *Lesson:* no strict-improvement transformation theorem can hold in general.
  Strictness must use 3-connectivity or similar.
* **H1'all / H2 / H1'mmall.** In sparse graphs the good x must be chosen with care. For max→min pairs and c ≤ 3, any x works in all
  computed cases. With non-extremal pairs, every-x fails already at (8,4): `G?bn^w` with h of degree 6 and ℓ of degree 4, while δ = 1.
  *Correction (2026-12-03):* an earlier entry attributed the `G?bn^w` failure to max→min. It comes from the all-pairs run.
