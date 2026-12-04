# Referee report: `theory/fixed_degree_proof.md` (Theorem F, consolidated proof)

Reviewer stance: adversarial and independent. Every lemma was rebuilt from its definitions. I judged the consolidated file on its
own terms: each step has to be proved in the file or cited from X1–X7. I consulted the earlier refereed sources only for the wording of
MNPS Theorem 11 (`reports/review_theorem_S.md` §1) and for provenance. I edited no existing file. New files:
`experiments/review_F_clusters.py`, `experiments/review_F_inequalities.py`, and `results/review_F_clusters.txt`,
`results/review_F_inequalities.txt`.

## Verdict: **VERIFIED WITH CORRECTIONS**

The logical chain §0–§8 is complete and correct. Every corollary of Theorem F, (1)–(5), follows with the stated quantifiers. I found
**no fatal and no substantive issue**. All 9 issues below are **minor**:
* one incomplete justification of a true inequality, (I5);
* one understated numerical threshold;
* overstatements in two remarks;
* wording, notation and clarity items.

None of them affects a statement of Theorem F.

---

## 1. Item-by-item check

| # | Item | Result | Notes |
|---|------|--------|-------|
| 1 | §0 constants α_d, g_d; statement of F | OK | α_d > 0 since (√(d−1)−1)² ≥ 0.1716 > 0.01. g_d gives α_d g_d/2 ≥ 9d+2+α_d and α_d(g_d−1)/2 ≥ 9d+2 (numerically confirmed for d = 3..8; g₃ = 720). |
| 2 | Lemma 1.1 (cut events) | OK | Smallest component, \|S\| ≤ n/2. |
| 3 | Lemma 1.3 (tail) | OK | k'(d+1) + (n−k') ≤ nd uses deg ≥ 1, which holds since G is connected. So ≥ n/d vertices have degree ≤ d, and greedy gives an independent set of size ≥ n/(d(d+1)). The disjoint stars make the I_v independent. exp(−np₊^d/(d(d+1))) = n^{−3}. This is a correct product bound, not a union bound. |
| 4 | Lemma 1.4 (H_n) | OK | X2 gives a positive limiting probability for girth ≥ g_d, and X3 holds whp, so a union bound works. X4 with \|S^c\| ≥ n/2 gives (d − λ₂)/2 ≥ α_d. |
| 5 | Lemma 1.5 (I1)–(I4) | OK | Γ-integrals checked. (I3): n p₊^{2d+1} = Θ(n^{−1−1/d}(ln n)^{2+1/d}). |
| 6 | Lemma 1.5 (I5) | **True, proof incomplete** | Issue 1. All three inequalities hold (grid check, max violation 0). The proof uses e^y ≤ 1+1.2y at y = ε'+E, which can reach 2/3, and that bound fails for y > 0.354. |
| 7 | X1 as quoted (MNPS Thm 11) | OK | Agrees with the source-checked version in `review_theorem_S.md` §1: sets, not tuples; ρ_{k+1}; δ_j uses max E X_i; error K(δ_{1,K}+Δ_{k+1,K}). With k = 3, ρ₄ ≤ \|𝒱∪∂𝒱\|·max P ≤ 4(1+M)p^{min w}. |
| 8 | §1.7 cumulant bounds | OK | Partition sums: 2 for pairs and 6 for triples. κ is only needed for \|𝒱\| ≤ 3; Δ and δ terms are bare probabilities. |
| 9 | Lemma 2.1 (E) | OK | Identity −P(J)+κ₂−κ₃ = −ψ verified symbolically for d = 3..8. 0 ≤ ψ ≤ p^{2d−2} on (0,1/3]. For d = 3, ψ ≤ p⁴ (max ψ/p⁴ = 0.9993). |
| 10 | Setting S(F,Q), (0.2), (0.3) | OK | ∂S Δ ∂S' = ∂(S Δ S') holds over GF(2), and \|S Δ S'\| ≤ 6 < n. Locality is correct, since supports lie in Q. |
| 11 | Lemma 3.1 (W, d ≥ 4) | OK | The four cases give ≥ 3d−4, 3d−3, 4d−8 ≥ 3d−4 and 3d−4. In the J_ay case, U ⊇ δ(a)∪δ(b)∪δ(y). Random check: 0 non-edge-local sets with \|U\| ≤ 3d−5 (d = 4, 5; 119k sets). |
| 12 | Lemma 3.2(a) (pairs) | OK | Every pair type is covered. δ(v) ⊄ ∂{x,y} in both subcases. |
| 13 | Lemma 3.2(b) simplified | **OK** | ∂W ⊆ U. Classes lie inside one support, which induces a tree, so there are ≥ s/3 classes and ≤ 2s/3 edges inside classes. That gives \|U\| ≥ 7s/3 − e ≥ 5s/6, so s ≤ 6. A cycle cannot lie in one class, so \|U\| ≥ \|∂W\| + 1 when β ≥ 1. β ≤ 1: a theta has ≥ a+b+c−1 ≥ 7 vertices, and two cyclic blocks would share a degree-4 vertex or have ≥ 10 vertices. The case split s ≤ 2 / s = 3 / β = 0 / β = 1 is exhaustive. No classification or computer input is needed. Random check: 2,503 non-edge-local sets with \|U\| ≤ 5, all with \|U\| = 5, s ≤ 6 and a cycle of length ≤ 4. Mixed degrees, Q ≠ V, unbounded outside degrees. |
| 14 | Prop. 3.3 (C/C₃) | OK | Dependency bound: an edge ab of an event lies in ∂S' only if a ∈ S' or b ∈ S', and S' ⊆ Q. So high-degree vertices outside Q do no harm. Exact part: the N_Q induced 3-paths. Non-edge-local \|U\| ≥ 2d by 3.1 and 3.2(c). δ ≤ p^{2d}. O(n) clusters. Two-sided. |
| 15 | Lemma 4.1 (0.1)–(0.5) | OK | (0.5) via an inclusion-minimal ∂S'. Constants in (0.4) are generous but correct. |
| 16 | Lemma 4.2 (D) | OK | Minimality excludes A* = I_x through S' = S₀∪{x} with \|∂S'\| = 1. Connectivity holds in G_far. |
| 17 | Lemma 4.3 | OK | |
| 18 | Lemma 4.4 (P), P1–P3 | OK | Exact part = −Y_far + 3t₃p⁵ (N − 3t₃ induced 3-paths in G_far). |
| 19 | P4: C1–C4 and completeness of the h ≤ 5 list | **OK** | Singletons: κ₁ terms are exact, δ-terms are C2 or P3. Clusters with a defect are C1. Standard-only clusters: edge-local κ terms are exact, there are no edge-local Δ terms, δ ≥ 8; non-edge-local ones have \|U\| = 5 (C3) or ≥ 6 (P3). Nothing is missing. |
| 20 | C3 (shortest-cycle charge) | **OK** | A shortest cycle of the induced graph G[W] is chordless in G. Every vertex of S₀ ⊆ V_far has degree 3, so \|∂S₀\| = \|S₀\| ≤ 4, and B_{S₀} ∈ 𝓕_G is a defect of weight ≤ 4 = h − 1. Lemma 4.2 applies (\|S₀\| ≤ 4 ≤ 6, w ≤ 4) and gives w(A*) ≤ 3. Random check: chordless with \|∂S₀\| = \|S₀\| in all 2,503 cases. |
| 21 | P5 / P6 (bounded charges, triangle term once) | OK | 3t₃p⁵ enters once: the exact part's surplus is exactly the sum of the C4 charges. Charges ≤ 6Kp^{w(A*)+1} and ≤ M₀ per defect, so the bracket is ≥ 1/2. See Issue 4 (clarity). |
| 22 | Lemma 4.5 (Y) | OK | Σ_{v∈D} deg v = 3\|D\|. The bounds 20T, 60T, 24T edges to the far set and 108T are correct. Brute force on 400 perturbed cubic graphs gives a maximum ratio of exactly 1.000, so the bounds are tight but valid. |
| 23 | ε(p) = np^{2d} for all d | OK | d ≥ 4: p^{3d−4} ≤ p^{2d}. d = 3: \|U\| ≥ 6. |
| 24 | Lemma 5.1 (far family, Λ_d) | OK | (2+2d²) + 4(2d+2d³) ≤ 10d+10d³ ⟺ 1+d² ≤ d(1+d²). Λ₃ = 180 from Lemma 4.5. |
| 25 | Thm 5.2 (U), (L), rate | OK | Trees: (d−2)j+2 ≥ 2d for j ≥ s_d+1, giving O(np^{2d}). Large sets: 2n p₊^{α_d g_d/2} ≤ 2n·n^{−(9d+2)/(2d)} ≤ n^{−3}, using p₊ ≤ n^{−1/(2d)} ⟺ 3d(d+1)ln n ≤ √n. The summands increase in p. Integration with (I2), (I3), (I5) gives O(n^{−1−1/d}(ln n)^{2+1/d}). |
| 26 | Thm 6.1 (penalty) | OK | Edge sets: δ(v) ⊆ edges at D, while far events avoid D, so the two families are independent. \|I*\| ≥ max(1, T/(d(d−1))). p₃ absorbs Λ_dTp^d. T₀(d) = ⌈6e²d(d−1)/(1−e^{−1})⌉, T₀(3) = 421 (36e²/(1−e^{−1}) = 420.82). Y ≤ 2 on [0, p_*]. Bounded-T Cases A and B, and the error integrals (p^d and p^{2d−3}, with 2d−3 ≥ d) are o(1/n), with constants depending on T₀. Uniform in G. |
| 27 | Prop 7.1 (construction) | OK | Girth(G₁) ≥ g_d − 1. ℒ: ω₃ = 3 (J_{uy}), ω_d = d+1 for d ≥ 4 (I_v; 2d−3 ≥ d+1). Harris gives a lower bound with the factor (1 − Σ_ℒ P). ω'₃ = 5, ω'_d = 3d−5, and ω'_d + 1 ≥ 2d. Large sets: \|∂S\| ≥ α_d j − 1, giving 2n p₊^{9d+1} ≤ n^{−3}. Integrals: 1/(dn) + o(1/n). |
| 28 | §8 corollaries | OK | (2) lower bound: T ≥ 1 ⇒ k ≥ 1 or a vertex of degree ≤ d−2. (3): T ≥ 2 ⇒ penalty ≥ (2−o(1))/(dn) > A(H) − A(G₁). T = 1 ⇒ one vertex of degree d−1 and, since the surplus is 1, one of degree d+1. Graph classes (connected, simple) are consistent throughout. |
| 29 | Remark 1 (rate) | OK | All error terms are O(n^{−1−1/d}(ln n)^{2+1/d}) or smaller: n^{−4/3} (d = 3, ω₃), k²n^{−2+1/d}, n^{−2+2/d} ≤ n^{−1−1/d}. |
| 30 | Remarks 2, 4, 5 | Minor issues | Issues 2 and 3. Remark 5 is accurate: g₂ = 423 in K₃ and g₁ = ⌈(5d+2)/α_d⌉+2 in K are smaller than g_d, and T₀ = 421 vs 426. |

---

## 2. Issues

### Issue 1 (minor): incomplete proof of (I5)
**Location:** Lemma 1.5, proof of (I5), lines 88–92.

**Reason:** The proof bounds e^{−x}e^{ε'+E} using "e^y ≤ 1 + 1.2y for 0 ≤ y ≤ 1/3". Under the stated hypotheses (ε', E ≤ 1/3
separately), y = ε' + E can reach 2/3. The bound fails for y > 0.354: e^{2/3} = 1.948 > 1.8. The inequality itself is still true; the
grid check in `results/review_F_inequalities.txt` gives a maximum violation of 0.

**Fix:** Either:
* change the hypothesis to ε' + E ≤ 1/3, which every application satisfies (Thm 6.1 Step 3 arranges Cε + E ≤ 1/3; elsewhere E = 0); or
* use e^y ≤ 1 + 1.43y on [0, 2/3], by convexity. This gives ≥ (1 − e^{−x}) − 2.43ε' − 1.43E ≥ (1 − e^{−x}) − 3(ε' + E).

### Issue 2 (minor): threshold in Remark 2 understated
**Location:** Remark 2, line 559: "For d = 3 the last alone needs n ≳ 10^{80}".

**Reason:** 10^{80} is the threshold of the older condition 4e·p₊^{α₃/2} ≤ 1 (`cubic_sharp.md`). The consolidated condition
e(d+1)p₊^{α₃/2} ≤ 1/2 needs p₊ ≤ 10^{−33.1}, that is, n ≳ 10^{103}. The condition e·d·p₊^{α₃/2} ≤ 1/2 used in (L) needs
n ≳ 10^{94}.

**Fix:** Replace "10^{80}" with "≈ 10^{103}".

### Issue 3 (minor): Remark 4 overstated
**Location:** Remark 4, line 563.

**Reason:** Theorems S and S₃ are stated against an expander H of girth g₀ = 5d/α_d + 1 (resp. 15/α₃ + 1), which is smaller than g_d.
Theorem F(2) gives the conjectural consequence directly: regular maximizers and a gap ≥ c/n. It does not give the literal inequality
A(G) ≤ A(H_{g₀}) − c/n, because Theorems 5.2(L) and 6.1 are proved only for girth ≥ g_d. The literal statement does follow after
re-running (L) with girth g₀: the large-set term becomes O(n p^{α_d g₀/2}), with α_d g₀/2 ≥ 2.5d. Integrated over [0, p₊], this is
o(1/n).

**Fix:** Either say "their conclusions (regularity of maximizers, gap ≥ c/n) follow from F(2)", or add the one-line (L) remark above.

### Issue 4 (minor, clarity): P3/C1 overlap in Lemma 4.4
**Location:** Lemma 4.4, P3 (line 312) and P4 C1 (line 319).

**Reason:** C1 says "any term of a cluster containing a defect", while P4 is headed "h ≤ 5". P5's bound "a cluster with |U| ≤ 5 has
≤ 2⁵ events" is valid only if C1 is restricted to h ≤ 5. Defect clusters with h ≥ 6 are then in P3, but P3 does not list them. Either
reading is correct, since a defect lies in ≤ (eM)^K clusters of size ≤ K, but the text is ambiguous.

**Fix:** Write "C1: terms with h ≤ 5 of clusters containing a defect" and add "terms of defect-containing clusters with h ≥ 6" to the
P3 list.

### Issue 5 (minor): unnecessary citation in Prop 3.3, Step 3
**Location:** Prop 3.3, Step 3, δ-term bullet (line 246).

**Reason:** "|U| ≥ 2d − 1 by (a) and Lemma 3.1 or 3.2" cites Lemma 3.2(a), which is a d = 3 statement, also for d ≥ 4. Only |U| ≥ d
is needed, and that holds trivially: |U| ≥ min w ≥ d, so p^{|U|+min w} ≤ p^{2d}.

**Fix:** Replace the parenthesis with "|U| ≥ min w ≥ d".

### Issue 6 (minor): degenerate cases s = 1 and s = 3 in Lemma 3.2(b)
**Location:** Lemma 3.2(b), Step 4, bullets s ≤ 2 and s = 3 (lines 211–213).

**Reason:**
* For s = 1, W = {a} forces 𝒱 = {I_a}, which contradicts |𝒱| ≥ 2. It does not make 𝒱 edge-local: a may have no Q-neighbour.
* For s = 3, all supports equal W, so all events coincide and |𝒱| = 1. This contradicts "at least two distinct events", not (0.2).

**Fix:** Reword both bullets. The logic is unaffected.

### Issue 7 (minor): notation collisions
**Location:** throughout.
* p₂ names both an absolute constant (Lemma 4.4) and p₂(d) (Lemma 5.1). The latter must also be ≤ 1/3 (Lemma 4.5, ψ bounds) and
  ≤ p₁; this is implicit.
* M is defined in both Prop 3.3 and (0.4).
* k is |D⁻| and also the MNPS order k = 3.
* e is Euler's number and also e(F[W]) in Lemma 3.2.
* E is an edge set and also the error E(p) in Thm 6.1.
* "vertex-event" (Prop 3.3, Step 1) means "event", that is, a vertex of the dependency graph.

**Fix:** Rename (e.g. p₂^P, M_P, k_D, e_W, E_T) and state p₂(d) := min(p₁, p₂^P, 1/3, …).

### Issue 8 (minor): counts in (0.4) stated without derivation
**Location:** Lemma 4.1 (0.4), line 270.

**Reason:** |𝓕_G| ≤ (3e)⁷n and M = 20(3e)⁷ are stated without derivation. They are correct: Σ_{j≤7}(3e)^j ≤ 1.14·(3e)⁷; each event
has ≤ 5 edges, each with 2 ends; and every support through an end lies in G_far. Only boundedness is used.

**Fix:** Optionally add the one-line count.

### Issue 9 (minor, cosmetic): status line
**Location:** line 3.

**Reason:** The status line reads "independent referee pending".

**Fix:** Update it to point to this report once it has been read.

---

## 3. Numerical sanity checks (supplementary, not logical dependencies)

`experiments/review_F_clusters.py 3000 7` → `results/review_F_clusters.txt`:
* **d = 3.** Random connected graphs, n = 10–16, with mixed degrees: 30% of the vertices have degree in {1, 2, 4, 5, 6}. Q is a random
  85% subset of the degree-3 vertices, so outside degrees are arbitrary.
  * Checked: 76,695 dependency-connected sets of ≥ 2 standard events with |U| ≤ 5. There were 0 violations of 3.2(a) and of (0.2).
  * 2,503 of them are non-edge-local. Every one has |U| = 5, s ≤ 6 and a cycle of length ≤ 4 in F[W].
  * The shortest cycle S₀ of F[W] is chordless in F with |∂S₀| = |S₀| every time (C3).
* **d = 4, 5.** 50,200 and 68,848 sets with |U| ≤ 3d − 5. All are edge-local, which is Lemma 3.1.

`experiments/review_F_inequalities.py` → `results/review_F_inequalities.txt`:
* Lemma 2.1 identity is exact (d = 3..8), and the ψ bounds hold.
* The three (I5) inequalities hold on the grid. The auxiliary claim e^y ≤ 1+1.2y first fails at y ≈ 0.354 (Issue 1).
* α_d, g_d, T₀(d) and the inequalities α_d g_d/2 ≥ 9d+2 and α_d(g_d−1)/2 ≥ 9d+2 hold for d = 3..8.
* The Λ_d inequality holds for d = 3..50.
* Remark 2 thresholds: 10^{103.3}, 10^{93.9} and 10^{80.8} for the three conditions (Issue 2).
* Lemma 4.5: the ratios are ≤ 1, and equal to 1 in some cases.

`results/review_S3_W3b_local.txt` confirms the "supplementary" list quoted after Lemma 3.2: K3, K4 − e (C^) and K_{2,3} + e (D]w).
The maximum span there is 5, so s ≤ 6 holds but is not tight.

## 4. Conclusion

Theorem F (1)–(5) is proved by the consolidated file, modulo the cited X1–X7. The new elements are all sound:
* the classification-free Lemma 3.2;
* the shortest-cycle charge C3, with the triangle surplus counted once;
* the unified error ε = np^{2d};
* the new girth g_d with the n^{−3} large-set bound;
* T₀(d) and the uniform penalty;
* the ω_d / ω'_d bookkeeping in Prop 7.1.

The corrections listed above are editorial or concern remarks. None changes a statement or a proof step of Theorem F.
