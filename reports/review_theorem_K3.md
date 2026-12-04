# Referee report: Theorem K₃ (`theory/cubic_sharp.md`)

Reviewer stance: adversarial and independent. I re-derived every inequality from the definitions and from the already-refereed
inputs: `reports/review_theorem_S3.md` (Lemmas 0, D, W3, Y, P), `theory/sparse_regime.md` (Lemma 1, Lemma E, Theorem S, S₃
setup) and `theory/sharp_constant.md` (Theorem K). MNPS Theorem 11 is used as quoted in `sparse_regime.md`. I edited no existing
file and committed nothing.

New files:
* `experiments/review_K3_series.py` → `results/review_K3_series.txt` (exact power series and brute-force checks);
* `experiments/review_K3_integrals.py` → `results/review_K3_integrals.txt` (Lemma E for d = 3, constants, Γ-integrals);
* this report.

## Verdict: **VERIFIED** (no fatal or substantive issue; eight minor exposition items)

Parts (a), (b) and (c) and Corollaries K₃1 and K₃2 are correct as stated. Every inequality holds within the hypotheses of the
results it cites. The weight-5 bookkeeping matches on both sides:
* G side: Lemma P and Lemma Y;
* H side: Lemma C₃ with Q = V;
* G₁ side: Lemma C₃ on Q = V ∖ {u, v}, with Y_Q ≤ Y.

All residual errors are O(np⁶), O(p⁵), or T-dependent terms that are absorbed. The exact checks below found zero violations.
The items listed are clarifications. None changes a statement or a constant.

## Step-by-step verification

| # | Step (location) | Verdict | Notes |
|---|---|---|---|
| 1 | Notation: 0 ≤ ψ ≤ p⁴ on [0, 1/3]; α₃, g₂ | OK | ψ/p⁴ ∈ [0.49, 1] on (0, 1/3] (`integrals`). α₃ = 0.080786 and g₂ = 423 ≥ g₀ = 186.7. |
| 2 | Existence of H (girth ≥ g₂, expansion α₃) | OK | Fixed g₂. Bollobás–Wormald gives P(girth ≥ g₂) → c > 0, Bordenave gives λ₂ ≤ 2√2 + 0.01 whp, and a union bound combines them. e(S, Sᶜ) ≥ (3 − λ₂)\|S\|\|Sᶜ\|/n ≥ α₃\|S\| for \|S\| ≤ n/2. |
| 3 | Lemma C₃, step 1 (distinct edge sets; weights 3, 4, 5) | OK | ∂ is GF(2)-linear, F is connected and \|S\| ≤ 3 < n/2. Girth ≥ 5 means connected 3-sets are induced paths. Weights 3·3 − 2e(S). |
| 4 | Lemma C₃, step 2 (MNPS applicability) | OK | Δ(F) ≤ 4 and supports have ≤ 3 vertices, so the dependency degree M′ is absolute. All events have P ≤ p³, so ρ₄ ≤ 4(1 + M′)p³. |
| 5 | Lemma C₃, step 3 (exact part = −Y_Q) | OK | No triangles, so 3-paths of F[Q] are counted by centre: N_Q. Edge-local clusters need I_a, I_b, J_ab ∈ 𝓕_Q, so a, b ∈ Q. Lemma E uses only deg a = deg b = 3, |δ(a) ∪ δ(b)| = 5 and simplicity. Lemma E at d = 3 was re-verified symbolically: −κ₁(J) + κ₂ − κ₃ = −ψ exactly (`integrals`). |
| 6 | Lemma C₃, step 4 (W3(b) gives \|U\| ≥ 6 for non-edge-local clusters) | OK (see item 2) | Each part of W3(b)'s proof was rechecked in this setting. **Step 1 (pairs):** uses only support degrees 3 and (0.2) in F. **Step 2 (counting):** \|∂W\| = 3s − 2e holds because W ⊆ Q. Outside ends of boundary edges may have degree 2 or 4; that does not matter, since only edges are counted. **Step 3 (case analysis):** uses girth ≥ 5 of F[W], Δ(F[W]) ≤ 3 (β ≥ 2 cases), ex(s; {C₃, C₄}), and (0.2) for s = 3. The local enumeration is not needed, since that part of W3(b) is only for the \|U\| = 5 list. Connectivity of F[W] is needed and holds by the (0.3) argument (item 2). δ-terms: singletons 2w ≥ 6, clusters ≥ 5 + 3. |
| 7 | (a): Lemma P for a cubic G that may have short cycles | OK (see item 1) | Lemma P is stated for irregular G. With D = ∅ we get V_far = V, G_far = G and Y_far = Y (N = 3n). No step uses irregularity. Lemma 0 needs connectivity and 7 < n/2. Lemma D, P2–P5 and the completeness of the W3(b) enumeration need only that a 3-regular F = G[W] would be a component. Numerical check (S5) on 30 random connected cubic graphs, n = 16–20, girth 3–4, with 𝓕*_G built as in the S3 review: the lowest nonzero coefficient of order ≤ 5 of log P + Y is negative in every case and equals −#(minimum-weight kept defects). |
| 8 | (a): (L₃) union bound | OK | Trees with 4 ≤ j < g₂ have weight j + 2 and contribute ≤ 2n(3e)⁴p⁶. For j ≥ g₂: α₃g₂/2 = 17.09, so ≤ 2np₊¹⁷ ≤ n⁻³. Monotonicity in p ≤ p₊ is implicit but valid. |
| 9 | (a): integration | OK | ε ≤ C(36 ln n)²/n ≤ 1/3. e^ε − e^{−ε} ≤ 2.04ε ≤ 3ε. Γ-formula checked numerically. ∫₀^{p₊} np⁶ = O(n^{−4/3}(ln n)^{7/3}). |
| 10 | (b), large T ≥ 426 | OK | τ ≥ T/6 needs T ≤ 2\|D⁻\| (no degree 0, since G is connected) and Δ(G[D⁻]) ≤ 2. Lemma Y's 60T(p³ + p⁴ + p⁵) ≤ τp²/2 for p ≤ 1/2160, uniformly in T. On [0, p_*]: Y ≤ 2 and y = τp²/2 ≤ 1 when τ ≤ 2n^{2/3}. 6e²/(1 − e⁻¹) = 70.136 < 71 = 426/6. **T₀ = 426 is the least integer that works.** |
| 11 | (b), bounded T: independence of {I_v : v ∈ D⁻} and 𝓕*_G | OK | Edges of ∂S (S ⊆ V_far) have ends at distance ≥ 3 and ≥ 2 from D. Star edges have an end in D. The two families use disjoint edge sets, and each event disconnects. |
| 12 | (b) Case 2: Bonferroni | OK | Two degree-2 stars share ≤ 1 edge, so P(I_u ∩ I_v) ≤ p³. Then P(no I_v) ≤ 1 − kp² + C(k,2)p³ ≤ exp(−kp² + k²p³). k = T < T₀. |
| 13 | (b) Case 1 (some degree 1) | OK | P(no I_w) = 1 − p ≤ e^{−p}. Main term ≥ c n^{−2/3} on [0, p_*]. |
| 14 | (b): combining and errors | OK | e^{−ε} − e^{−x+ε+E} ≥ (1 − e^{−x}) − 3(ε + E) for ε + E ≤ 1/3 (grid check: max of violation = 0, attained at x = ε = 0). E = O(T²p³) gives O(n^{−4/3}) since T < 426. Main term: (k/(3n))(1 − n^{−36}) − O(kn^{−4/3}) − O(k²n^{−5/3}). The product step is valid: x − x²/2 ≥ 0 and a = 1.5np⁴ + 3np⁵ → 0 on (0, p₊]. |
| 15 | (c): G₁ simple, connected; girth ≥ g(H) − 1; \|∂_{G₁}S\| ≥ \|∂_H S\| − 1; degrees | OK | Same argument as Theorem K(c). Checked on 7 graphs × 12 relocations: girth(G₁) ≥ girth(H) − 1, Q all of degree 3, deg u = 2, deg v = 4. |
| 16 | (c): exceptional list ℒ and weights | OK (exact) | By hand and by computer (S3, 84 relocations in 7 graphs): \|ℒ\| = 22, with weight profile w: 2 ×1 (I_u), 3 ×1 (J_uw), 4 ×4 (I_v, J_uv, two B_{uwz}), 5 ×7, 6 ×9. So Σ_ℒ P = p² + p³ + 4p⁴ + 7p⁵ + 9p⁶ ≤ p² + p³ + 40p⁴ ≤ p² + 2p³ for p ≤ 1/40. Note y_i ≠ w (else uvw is a triangle) and z ≠ u in the v-end paths. |
| 17 | (c): Harris step | OK | ℒ-events are increasing and {no 𝓕_Q} is decreasing. Exact brute-force check (S4, Petersen and Heawood relocations, all 2^m failure sets, p ∈ {0.01, …, 0.3}): P(A ∩ no 𝓕_Q) ≤ P(A)P(no 𝓕_Q) for every A ∈ ℒ, and P(no standard event) ≥ P(no 𝓕_Q)(1 − Σ_ℒ P). |
| 18 | (c): Lemma C₃ on G₁ and Y_Q ≤ Y | OK | \|Q\| = n − 2, \|E_Q\| = 3n/2 − 5, N_Q ≤ 3\|Q\|. Only the inequality Y_Q ≤ Y is needed on this side. Exact series (S2): the p¹…p⁵ coefficients of log P(no 𝓕_Q) + Y_Q vanish in all 84 relocations. |
| 19 | (c): larger components | OK | Trees avoiding u have weight ≥ j + 2 and contribute 2n(4e)⁴p⁶. Trees containing u have weight ≥ j + 1, number ≤ (4e)^j, and contribute 2(4e)⁴p⁵. For j ≥ girth(G₁) ≥ g₂ − 1, weight ≥ α₃j − 1, and α₃(g₂ − 1)/2 − 1 = 16.05 ≥ 16. The Cp⁵ term integrates to O((ln n/n)²). |
| 20 | (c): integration | OK | e^ε − e^{−ε}(1 − a) ≤ 3ε + a. n∫₀^∞ p²e^{−np³} = 1/3 exactly, and the p³ term is O(n^{−4/3}). H upper bound: from (a), or directly from Lemma C₃ (two-sided, Q = V). |
| 21 | Corollaries | OK | K₃1: A*_reg ≥ A(H) ≥ A*_reg − o(1/n). For K₃2, k ≥ 1 in Case 2, and T ≥ 2 gives a penalty ≥ (2 − o(1))/(3n) > (1 + o(1))/(3n), which is ≥ A(H) − A(G₁). T = 1 then forces exactly one vertex of degree 2 and one of degree 4. |

## Issues

All eight are **minor**. None is fatal or substantive.

1. **(minor) Part (a), "The corrected Lemma P holds verbatim".** Lemma P (`review_theorem_S3.md`) is stated for *irregular* G,
   with n ≥ 250. Part (a) applies it to every connected cubic G, and (c) applies it to H.
   * *Why it is still correct:* with D = ∅, V_far = V and Y_far = Y. Each ingredient survives:
     * Lemma 0 needs only connectivity and 7 < n/2;
     * Lemma D is unchanged;
     * W3(a) and W3(b) are unchanged;
     * the completeness argument of the local enumeration excludes a 3-regular G[W] only because it would be a whole component of G, and that still holds.

     Exact check S5 found 0 violations on 30 cubic graphs with triangles and 4-cycles.
   * *Fix:* state explicitly: "Lemma P and its proof remain valid for connected cubic G (T = 0) with n ≥ 250."
2. **(minor) Lemma C₃, step 4.** Lemma W3(b)'s counting needs the union W of the supports to induce a connected subgraph
   (β = e − s + 1 and the case analysis). C₃ does not say why.
   * *Fix:* add the (0.3) argument. If two events of 𝓕_Q share an edge ab with a ∈ S, then a ∈ S′ or b ∈ S′, and in the latter case ab ∈ E(F[Q]). So F[W] is connected.
   * Also say that only step 3 of W3(b) (girth ≥ 5 ⇒ |U| ≥ 6) is used, not the |U| = 5 enumeration. Its inputs are: support degree 3, Δ(F[W]) ≤ 3, F connected with n > 6 (for (0.2)), and girth(F[W]) ≥ 5.
3. **(minor) Lemma C₃, "Every step uses only the degrees of support vertices … and the absence of short cycles."** It also uses
   connectivity of F (for (0.2)) and Δ(F) ≤ 4 (bounded dependency). Both are in the hypotheses.
   * *Fix:* reword.
4. **(minor) (c), list ℒ.** The list is correct, but it leaves the multiplicities implicit.
   * *Fix:* state |ℒ| = 22 and Σ_ℒ P(A) = p² + p³ + 4p⁴ + 7p⁵ + 9p⁶ exactly. Mention y₁, y₂ ≠ w, which follows from girth ≥ 4.
   * The bound p² + p³ + 40p⁴ is valid but loose.
5. **(minor) Remark 3.** "g₂ ≈ 420": the exact value is g₂ = ⌈34/α₃⌉ + 2 = 423.
   * The "n large" requirements are astronomically large, and are not merely inherited from K(3, 1/2). For example, (c) needs 4e·p₊^{α₃} ≤ p₊^{α₃/2}, i.e. p₊ ≤ (4e)^{−2/α₃} ≈ 10^{−25.7}, so n ≳ 10^{80}.
   * *Fix:* say this explicitly, as the S3 review does for Theorem S₃.
6. **(minor) (L₃) and (c), sums over j ≥ g₂.** The bounds are evaluated at p₊. Using them for every p ≤ p₊ needs
   monotonicity: the exponents α₃j and α₃j − 1 are positive.
   * *Fix:* add "(each term is increasing in p)".
7. **(minor) Undefined notation.** A*_reg(n,3) and A*_irr(n,3) are not defined in `cubic_sharp.md`. Also, 𝒢_{n,3n/2} should be said to consist of simple graphs.
   * Disconnected graphs have A = 0 and do not affect the maxima, but the definitions should be imported from `sharp_constant.md`.
8. **(minor) (b), T₀.** The margin is thin: 426/6 = 71 against 6e²/(1 − e⁻¹) = 70.14, and T₀ = 425 would fail.
   * The choice is correct, and any larger T₀ also works. It would help to state T₀ = ⌈36e²/(1 − e⁻¹)⌉ = 426, mirroring Theorem K's formula with d(d − 1) = 6.

## Answers to the specific questions

1. **Uniformity in (b).**
   * For T ≥ 426, every constant is absolute: Lemma Y's T-terms are absorbed into τp²/2 for every T.
   * For T < 426, the error constants depend on T only through E = 60T(p³ + p⁴ + p⁵) + T²p³, with T < 426.
   * The degree-1 case gives ≥ c n^{−2/3} − o(1/n) when T is bounded, and the large-T branch covers the rest.
   * Connectivity excludes degree 0.

   Uniform. ✔
2. **Low-weight bookkeeping.** G side: Lemma P with Lemma Y gives −Y + 60T(…). H side: Lemma C₃ with Q = V gives Y_Q = Y. G₁ side: Y_Q ≤ Y, and only that direction is needed. W3(b)'s |U| ≥ 6 holds in C₃'s setting (see table, row 6). Lemma E holds per edge of F[Q]. Exact series confirm that the p¹…p⁵ coefficients of log P + Y_Q vanish on 7 graphs H and 84 graphs G₁. Two of the H's have girth 5, and their G₁ have girth 4 (outside C₃'s hypothesis), but the identity still held. ✔
3. **ℒ.** 22 events; only I_u has order p², and J_uw has order p³. The Harris step was confirmed exactly. ✔
4. **Girth and expansion.** girth(G₁) ≥ g₂ − 1 = 422 ≥ 5, boundary loss ≤ 1, and α₃(g₂ − 1)/2 − 1 ≥ 16. ✔
5. **Large components.** Counting (eΔ)^j, the u-containing sets of weight ≥ j + 1 (an O(p⁵) total), and the expansion range j ≤ n/2 are all correct. ✔
6. **Integration.** All Γ-integrals check: n∫p^j e^{−np³} = (1/3)Γ((j+1)/3)n^{1−(j+1)/3}. The cutoff p₊ gives n^{−36} relative loss, and the Lemma 1 tail is ≤ n^{−3}. ✔
7. **Independence.** The edge sets are disjoint, so the events are independent. ✔
8. **Lower bound vs construction.** (b) gives ≥ (1 − o(1))/(3n), and (c) gives ≤ (1 + o(1))/(3n). The corollaries follow. ✔

## Certificates

* `results/review_K3_series.txt`:
  * S0: the truncated inclusion–exclusion series equals brute force (Petersen, Heawood).
  * S1/S2/S3: all ok, covering Petersen, Heawood, Möbius–Kantor, Pappus, Dodecahedron, Desargues and McGee, with 12 relocations each.
  * S4: Harris and the (1 − Σ_ℒ) bound hold exactly.
  * S5: 30 cubic graphs with short cycles, 0 violations of the Lemma P sign.
* `results/review_K3_integrals.txt`: Lemma E (d = 3) symbolic identity is exact; ψ bounds; T₀, α₃, g₂ arithmetic; Γ-integrals; elementary inequalities; and the ℒ sum against p² + p³ + 40p⁴.

These are corroborations at small n. The proof itself is asymptotic, and its thresholds are not explicit.

## Erratum (added by the author of `theory/cubic_sharp.md`, 2026-12-04)

Item 8 and row 10 say that T₀ = 425 would fail and that ⌈36e²/(1 − e⁻¹)⌉ = 426. Both are arithmetic slips:
* 425/6 = 70.83 > 6e²/(1 − e⁻¹) = 70.136;
* 36e²/(1 − e⁻¹) = 420.82, so the ceiling is 421.

Every T₀ ≥ 421 works. The choice T₀ = 426 in the theorem is correct, so the verdict is unaffected. The referee's text above is left
unchanged, to preserve the error history.
