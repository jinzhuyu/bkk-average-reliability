# Final proof-consolidation report: the fixed-degree theory

Date: 2026-12-04. Continues from commit 854ec8a. **The research scope is frozen.** No new open problems, enumerations or regimes
were pursued.

"Verified" means checked step by step by an independent adversarial AI referee, not by a human expert or a journal. **The full BKK
conjecture is not resolved.**

## 1. Corrections implemented

| # | Item | Resolution | Where |
|---|---|---|---|
| 1 | Remove the exact classification of weight-5 standard clusters, and all computation, from the logical dependencies of W3 | **Done.** Lemma 3.2 below | `theory/fixed_degree_proof.md` Lemma 3.2, Lemma 4.4 (C3, P5); note in `theory/sparse_regime.md` §5; addendum in `reports/review_theorem_S3.md` |
| 2 | Lemma P, step P6: 3t p⁵ counted both explicitly and as a C4 charge | **Corrected.** The exact part is −Y_far + 3t₃p⁵, and that term *is* the C4 charge total, counted once. The original conclusion was unaffected: double counting a non-negative term only weakens an upper bound | Lemma 4.4 P6; `reports/review_theorem_S3.md` addendum |
| 3 | Lemma W: restrict to clusters with ≥ 2 distinct events | **Done.** Singletons are κ₁-terms and are treated exactly | Lemma 3.1; `theory/sparse_regime.md` Lemma W |
| 4 | Cubic near-optimality error in Theorem F | **Stated precisely:** A*_reg − A(H_n) = O(n^{−1−1/d}(ln n)^{2+1/d}) for every d ≥ 3. For d = 3 this is O(n^{−4/3}(ln n)^{7/3}) | Theorem F(4), Theorem 5.2; `theory/fixed_degree_theorem.md` |
| 5 | Tail bound described as a union bound | **Corrected.** It uses an independent set of ≥ n/(d(d+1)) vertices of degree ≤ d, whose isolation events are independent | Lemma 1.3; `theory/fixed_degree_theorem.md` step 1 |
| 6 | References describing the sharp result as d ≥ 4 only | **Updated** in README, HYPOTHESES (H4b, H8, U) and PROOF_STATUS §5. Mentions of Theorem K itself correctly say d ≥ 4 | — |
| 7 | Consistency of statements, quantifiers, classes, notation and dependencies | See §1a | — |

### 1a. Consistency changes made during consolidation
* **One error function, ε(p) = n p^{2d}, for all d ≥ 3.** For d ≥ 4, Lemma C's C n(p^{3d−4} + p^{2d}) ≤ 2Cnp^{2d}, because
  3d − 4 ≥ 2d. This replaces η_d = min(1/d, 1 − 3/d)/2 of Theorem K by the uniform, and for d ≥ 5 slightly stronger, rate
  n^{−1−1/d}(ln n)^{2+1/d}.
* **One expansion statement (Proposition 3.3)** covers Lemma C (d ≥ 4) and Lemma C₃ (d = 3), in a single setting S(F, Q): F
  connected, Q-vertices of degree d, and for d = 3, F[Q] without cycles of length ≤ 4. No maximum-degree hypothesis on F is needed.
* **One comparison graph** H_n, with girth ≥ g_d = ⌈(18d+4)/α_d⌉ + 2 and edge expansion α_d. The theorems S, K and K₃ used smaller
  girths, each sufficient for them; a larger girth is available by X2 and costs nothing.
* **T₀(d) = ⌈6e²d(d−1)/(1 − e^{−1})⌉ for every d** (T₀(3) = 421; K₃ used 426, which is also valid).
* **Graph class.** 𝒢_{n,m} is always the connected **simple** graphs. "Irregular" means a member that is not d-regular.
* **Lemma P is stated for every connected G ∈ 𝒢_{n,3n/2}**, regular or not. Lemma P applies to regular cubic graphs with short
  cycles (D = ∅, V_far = V), which part (4) needs.

## 2. Verification of the W3 simplification (item 1)

**Claim (Lemma 3.2).** Setting: F connected, Q a set of degree-3 vertices. Let 𝒱 be a dependency-connected set of ≥ 2 distinct
standard events (I_v, J_e, B_P with supports in Q), with edge union U and support union W, s = |W|. Then:
* (a) |U| ≥ 5;
* (b) if 𝒱 is not edge-local and |U| ≤ 5, then |U| = 5, s ≤ 6, and F[W] contains a cycle of length 3 or 4;
* (c) under girth ≥ 5 on F[Q], |U| ≥ 6.

**Proof outline (full proof in the consolidated file).**
* (i) Any dependent pair has union ≥ 5.
* (ii) The counting bound |U| ≥ |∂W| + #(edges between inseparability classes) ≥ 7s/3 − e, with +1 if F[W] has a cycle.
* (iii) e ≤ 3s/2, so |U| ≥ 5s/6, and hence s ≤ 6.
* (iv) If F[W] has no C₃ or C₄ and s ≤ 6, then β ≤ 1. A 2-connected block with β ≥ 2 contains a theta subgraph, which needs ≥ 7
  vertices at girth ≥ 5. Two cyclic blocks would share at most one vertex, of degree ≥ 4, which is impossible, so they would be
  disjoint, needing ≥ 10 vertices.
* (v) The cases s ≤ 2 (edge-local), s = 3 (single class, contradicting distinctness), trees (|U| ≥ s + 2 ≥ 6) and β = 1
  (|U| ≥ s + 1 ≥ 6) exhaust the possibilities.

**Use in Lemma P (C3).**
* Charge to S₀, the vertex set of a *shortest* cycle of G[W]. A chord would give a shorter cycle, so G[S₀] is exactly the cycle,
  and |∂S₀| = 3|S₀| − 2|S₀| = |S₀| ∈ {3, 4} ≤ h − 1.
* B_{S₀} ∈ 𝓕_G. If it is dominated, Lemma D applies (|S₀| ≤ 4 ≤ 6, w ≤ 4).
* Charges stay bounded, because |W| ≤ 6 and W is G_far-connected.

**What is removed from the dependency chain:**
* the exact list {K₃, K₄ − e, K_{2,3} + e};
* the local enumeration over all connected F with s ≤ 10 and its "growth" completeness argument;
* the values ex(s; {C₃, C₄}) for s ≤ 8, together with their Moore-type proof and geng certificate.

**Retained as supplementary verification:** `experiments/check_cubic_defects.py`, which found no violation in 470,076 clusters, and
`results/review_S3_*`.

The independent referee's assessment of this simplification is recorded in §7.

## 3. Final theorem statements

Fix d ≥ 3. 𝒢_{n,m} = connected simple graphs, m = nd/2 with nd even, A(G) = ∫₀¹R_G(p)dp.
* α_d = (d − 2√(d−1) − 0.01)/2 and g_d = ⌈(18d+4)/α_d⌉ + 2.
* H_n is any d-regular graph with girth ≥ g_d and e(S, S^c) ≥ α_d|S| for |S| ≤ n/2. It exists for all large n.

**Theorem F.**
1. For n ≥ n₀(d), every maximizer of A over 𝒢_{n,nd/2} is d-regular (strong BKK conjecture for fixed d, large n).
2. A*_reg(n,d) − A*_irr(n,d) = (1 + o(1))/(dn). The proof gives a relative error of O(n^{−1/d}(ln n)^{2+1/d}).
3. For n ≥ n₀(d), every maximizer of A over the irregular members has degree sequence (d−1)¹ dⁿ⁻² (d+1)¹.
4. A*_reg(n,d) − A(H_n) = O(n^{−1−1/d}(ln n)^{2+1/d}), which is O(n^{−4/3}(ln n)^{7/3}) for d = 3.
5. For u ∈ V(H_n) and distinct v, x ∈ N(u), G₁ = H_n − ux + vx is irregular, with A(H_n) − A(G₁) ≤ (1 + o(1))/(dn).

**Theorem 6.1 (penalty, uniform over irregular G).**
* If every deficient vertex has degree d − 1: A(H_n) − A(G) ≥ (min(k,3) − o(1))/(dn), where k is the number of deficient vertices.
* If some vertex has degree ≤ d − 2: A(H_n) − A(G) ≥ (3 − o(1))/(dn).

**Superseded and not reproved:** Theorem S (Δ ≤ −1/(40e²dn), d ≥ 4) and Theorem S₃ (Δ ≤ −1/(120e²n)).

**Unchanged and separate (dense regime):** Theorem 5 (relocation identity) and Theorems D, D⁺, D\*.

**Unchanged:** the CERTIFIED exhaustive results (n ≤ 10 and selected n = 11, 12).

## 4. Logical dependency map

```
X1 MNPS Thm 11 ─────────────┐
§1.7 cumulant bounds ───────┤
Lemma 2.1 (E) ──────────────┼──> Prop 3.3 (two-sided expansion, S(F,Q)) ──┬──> Lemma 5.1 (far family, d ≥ 4)
Lemma 3.1 (W, d ≥ 4) ───────┤                                             ├──> Thm 5.2 (L) lower bound for H_n
Lemma 3.2 (W3 a–c, d = 3) ──┘                                             └──> Prop 7.1 (far part of G₁)
Lemma 3.2(b) + Lemma 4.1 (0) + 4.2 (D) + 4.3 (W3a) + X1 ──> Lemma 4.4 (P) ──┐
Lemma 4.5 (Y) ──────────────────────────────────────────────────────────────┴──> Lemma 5.1 (far family, d = 3)
Lemma 5.1 ──> Thm 5.2 (U): R_G ≤ e^{−Y+Cε} for regular G (incl. H_n)
X2 + X3 + X4 ──> Lemma 1.4 (existence of H_n)
Lemma 1.1 (cut events) + X6 (counting) + girth/expansion ──> union bounds in Thm 5.2 (L), Prop 7.1
Lemma 1.3 (tail, independent set) + Lemma 1.5 (integrals, I5) ──> all integrations
Thm 5.2 ──> F(4)
Lemma 5.1 + Thm 5.2(L) + X7 (Bonferroni) + independent set I* ──> Thm 6.1 (penalty)
Thm 5.2(U) + Prop 3.3 + X5 (Harris) ──> Prop 7.1 ──> F(5)
Thm 6.1 + Prop 7.1 + Thm 5.2 ──> F(2) ──> F(1);  Thm 6.1 (k ≥ 2 case) + Prop 7.1 ──> F(3)
```

No step depends on computation. The computations (exact series, brute-force cluster enumeration, Harris checks, Γ-integral
quadrature) are supplementary corroboration.

## 5. Remaining mathematical concerns
1. **External black boxes.** X1 (MNPS Thm 11) carries the whole expansion; its statement was checked verbatim at the source
   during the Theorem S review. X2 and X3 are used only for the existence of H_n.
2. **Constants are not explicit.** n₀(d) inherits K(3, 1/2) from MNPS. For d = 3 the union-bound condition alone needs
   n ≳ 10^{80}. The theorem is purely asymptotic. Small n are covered only by the exhaustive certificates (n ≤ 12).
3. **Lemma P (cubic charging) is the most intricate step.** It has now been refereed three times, as part of S₃, K₃ and the
   consolidation. A human expert check before submission is still advisable.
4. **AI refereeing only.** All verdicts are by independent AI referees, not human experts.
5. Not a concern for the theorem, but outside its scope: d growing with n, the finite-n gap, and multigraphs.

## 6. External results requiring citation

| # | Result | Used in |
|---|---|---|
| X1 | Mousset, Noever, Panagiotou, Samotij, Ann. Probab. 48 (2020) 493–525, Theorem 11 | Prop 3.3, Lemma 4.4 |
| X2 | Bollobás (1980); Wormald (1981): joint Poisson limit of short cycle counts in random d-regular graphs | Lemma 1.4 |
| X3 | Bordenave, Ann. Sci. ÉNS (2020), Theorem 1 (Friedman's second-eigenvalue theorem) | Lemma 1.4 |
| X4 | Expander mixing lemma / edge-Cheeger inequality (Alon–Milman; Hoory–Linial–Wigderson 2006) | Lemma 1.4 |
| X5 | Harris (1960) / FKG inequality | Prop 7.1 |
| X6 | Connected-subset (subtree) counting bound (eΔ)^j | Thm 5.2, Prop 7.1, Lemma 4.4 |
| X7 | Bonferroni inequalities | Thm 6.1 |
| (context) | Brown, Kolokolnikov, Kooij, Networks 84(1) (2024) 51–63 (the conjecture); Boesch–Li–Suffel 1991 (d = 2) | Introduction |

## 7. Independent referee of the consolidated proof

Report: `reports/review_fixed_degree_proof.md`. **Verdict: VERIFIED WITH CORRECTIONS.** The logical chain §0–§8 is complete and
correct. There is no fatal and no substantive issue. The referee rebuilt every lemma from its definitions and confirmed each
element new to this round:
* the simplified W3 (s ≤ 6, β ≤ 1, exhaustive case split, no classification or computation);
* the shortest-cycle charge;
* the single counting of 3t₃p⁵;
* the unified error ε = np^{2d};
* Proposition 3.3 (the dependency bound is valid even with high-degree vertices outside Q);
* the constants Λ_d, g_d and T₀(d);
* the Harris step and the ω_d, ω'_d exponents.

Nine minor issues were all applied, marked [R1]–[R9] in `theory/fixed_degree_proof.md`:

| # | Issue | Disposition |
|---|---|---|
| R1 | (I5) proof used e^y ≤ 1 + 1.2y for y up to 2/3 | Hypothesis changed to ε' + E ≤ 1/3, which every application meets |
| R2 | Remark 2 threshold understated (10^80) | Corrected: ≈ 10^103 (and ≈ 10^94 for (L)) |
| R3 | Remark 4 overstated: S, S₃ use a smaller-girth expander | Reworded: their conclusions follow; their literal inequalities would need (L) re-run with g₀ |
| R4 | Lemma 4.4: defect clusters with h ≥ 6 unassigned; the P5 count assumed h ≤ 5 | C1 restricted to h ≤ 5; defect clusters with h ≥ 6 listed in P3 |
| R5 | Prop 3.3 δ-terms cited a d = 3 lemma for d ≥ 4 | Replaced by |U| ≥ min w ≥ d |
| R6 | Lemma 3.2 step 4 wording for s = 1, s = 3 | Corrected |
| R7 | Notation collisions (p₂, M) | Renamed p_P and M_Q; p₂(d) := min(1/3, p₁, p_P) defined |
| R8 | (0.4) counts stated without derivation | Derivation added |
| R9 | Status line | Updated |

Supplementary numerical checks by the referee:
* `results/review_F_clusters.txt`: random mixed-degree graphs with Q ≠ V; 0 violations of Lemmas 3.1 and 3.2. Every one of the 2,503
  non-edge-local d = 3 clusters with |U| ≤ 5 has s ≤ 6, a short cycle, and a chordless shortest cycle with |∂S₀| = |S₀|.
* `results/review_F_inequalities.txt`: Lemma 2.1 symbolically for d = 3–8, (I5) grid, constants.

**Final status of Theorem F and its consolidated proof: VERIFIED** (by independent AI referee).

## 8. Recommended manuscript structure (fixed-degree paper; no manuscript drafted)

**Working title:** *Regular graphs maximize average reliability at fixed degree: the sharp gap and the optimal irregular graph.*

1. **Introduction.**
   * The BKK conjecture (weak and strong forms); scope: simple graphs.
   * Theorem F; what remains open.
2. **Preliminaries.** Cut events, Lemma 1.1, the tail bound (Lemma 1.3), integrals, external tools X1–X7.
3. **Cluster expansion for near-regular cut families.** Lemma 2.1 (E), Lemmas 3.1 and 3.2 (W, W3), Proposition 3.3.
4. **Cubic defects.** Lemmas 4.1–4.5 (locality, domination, W3(a), P, Y).
5. **High-girth expanders are near-optimal** (Theorem 5.2).
6. **The deficiency penalty** (Theorem 6.1).
7. **The matching relocation** (Proposition 7.1), and proof of Theorem F.
8. **Computational complement.**
   * Exhaustive exact certification for n ≤ 10, (11,8), (12,3), (12,9), (12,10).
   * The best irregular graph is one relocation from the regular optimum at all 26 pairs.
   * Slow convergence of the leading term (n·Δ ≈ −0.12 at d = 3, small n).
9. **Open problems.** Growing d (Conjecture U, U-mid), explicit thresholds, multigraphs.

Appendix: supplementary computations (cluster enumeration, exact series checks) as corroboration only.

**The dense-regime results** (Theorem 5, the relocation identity; Theorems D, D⁺, D\*) should form a **separate** paper or note.
