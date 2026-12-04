# Referee report: Theorem K and Corollaries K1, K2 (`theory/sharp_constant.md`)

Reviewer stance: adversarial. I rebuilt every step from the definitions. I relied on the refereed corrected proof of Theorem S
(`reports/review_theorem_S.md` §3: Lemmas 1, W, E, C, existence of H, bounds (U) and (L)) **only as stated there**, and checked
each use against its hypotheses. Numerical falsification attempts:

* `experiments/review_K_construction.py` → `results/review_K_construction.txt` (part (c), exact enumeration over all failure sets);
* `experiments/review_K_penalty.py` → `results/review_K_penalty.txt` (part (b) exact checks, the excision on random large
  graphs, and the scalar inequalities and Γ-integrals by quadrature).

## Verdict: **CORRECTED AND VERIFIED**

Theorem K (a)–(c) and Corollaries K1, K2 are correct for every fixed d ≥ 4 and n ≥ n₂(d) with nd even. All o(1) terms depend
only on d (through C_d, n₁(d), C₁ = 2d + 2d³, T₀(d), α_d, g₁(d)). None depends on G, on T, or on the choice of u, v, x.
I found **no error that affects any conclusion**. The corrections are exposition gaps (E1–E4) and errors in the non-load-bearing
Remarks (E5–E7).

## 1. Step table

| # | Step | Verdict |
|---|------|---------|
| a1 | R_G ≤ e^{−Y+ε₁} for d-regular G: Lemma C with F = G, Q = V (all degrees d, E_Q = E, \|Q\| = n) | OK |
| a2 | R_G ≤ n⁻³ on [p₊,1] (Lemma 1), (L) for H, e^{ε} − e^{−ε} ≤ 3ε for ε ≤ 1/3 | OK (checked on a grid) |
| a3 | Integrals: Γ((j+1)/d)/(d n^{(j+1)/d}); j = 3d−4 → n^{−2+3/d}, j = 2d → n^{−1−1/d}; n p₊^{3d−3} = O(n^{−2+3/d}(ln n)^{3−3/d}) | OK (quadrature) |
| a4 | All errors are O(n^{−1−2η_d}(ln n)³) ⊆ O(n^{−1−η_d}), η_d = min(1/d, 1−3/d)/2; A*_reg ≥ A(H) closes (a) | OK |
| b1 | Large deficit: (U) with τ = max(1, T/(d(d−1))) ≤ \|I*\|; monotonicity in τ; 1−e^{−y} ≥ (1−e^{−1})min(y,1); the two branches τ ≤ 2n^{(d−1)/d} and τ > 2n^{(d−1)/d} | OK |
| b2 | T₀ = ⌈6e²d(d−1)/(1−e^{−1})⌉ gives e^{−2}(1−e^{−1})τ/2 ≥ 3; the other branch gives ≫ 3/(dn) | OK |
| b3 | Edge-disjointness of {δ(v): v ∈ D⁻} from the far family, hence independence and R_G ≤ P(no I_v, v∈D⁻)·P(no far event) | OK, but justification as written is incomplete (E1) |
| b4 | Lemma C with Q = V_far (all degrees d since dist(·, D) ≥ 3, E_Q = E(G[V_far]) = E_far); (n−\|V_far\|) ≤ (2+2d²)T ≤ C₁T, (m−\|E_far\|) ≤ C₁T; ψ ≤ 4p^{2d−2} | OK |
| b5 | Case 1: P(no I_v) ≤ 1 − p^{deg w} ≤ exp(−p^{d−2}) | OK (exact check, 0 violations) |
| b6 | Case 2: Bonferroni, P(I_u∩I_v) = p^{\|δ(u)∪δ(v)\|}, \|δ(u)∪δ(v)\| = 2(d−1) − [uv∈E] ≥ 2d−3; P(no I_v) ≤ exp(−kp^{d−1} + k²p^{2d−3}) | OK (exact check; the minimum 2d−3 is attained) |
| b7 | e^{−ε₁} − e^{−x+ε₁+E} ≥ (1−e^{−x}) − 3(ε₁+E) when 0 ≤ ε₁ ≤ ε₁+E ≤ 1/3; ε₁ + E ≤ 1/3 on (0,p₊] needs T bounded (T < T₀) | OK |
| b8 | Error integrals for E: O(n^{−1−1/d}), O(n^{−2+1/d}), O(n^{−2+2/d}), times T₀² | OK |
| b9 | Case 2 main term: e^{−Y}(1−e^{−x}) ≥ e^{−np^d}(x − x²/2 − 2dnp^{2d−2}x) and the three integrals | OK; the product step is not written out (E2) |
| b10 | Case 1 main term: Y ≤ 2 on [0,p_*], x = p^{d−2} ≤ 1, c_d = e^{−2}(1−e^{−1})/(d−1) | OK |
| b11 | Case 1 for all T: T ≥ T₀ via b1–b2, T < T₀ via b10 (c_d n^{−1+1/d} ≫ 3/(dn)); Case 2 with T ≥ T₀: k = T ≥ 3, so min(k,3) = 3 | OK |
| c1 | G₁ simple (vx ∈ E(H) would give a triangle), degrees (u: d−1, v: d+1, x: d), connected (u–v–x), m unchanged | OK |
| c2 | Girth(G₁) ≥ g(H) − 1 (both cases of the v–x path P) | OK (checked exactly) |
| c3 | \|∂_{G₁}S\| ≥ \|∂_H S\| − 2 | OK; in fact −1 (cosmetic) |
| c4 | Existence of H with girth ≥ g₁ and the same expansion (Bollobás–Wormald for fixed g₁, Bordenave, union bound); g₁ ≥ g₀ so (L) still holds | OK (E3) |
| c5 | Smallest-component argument for G₁; \|C\| = 1, 2 give I/J events of G₁ | OK |
| c6 | Harris: 𝓛-events increasing in the failure set, {no event of 𝓕_Q} decreasing, so P(A∩B) ≤ P(A)P(B) | OK (direction correct; exact check, 0 violations) |
| c7 | Probabilities in 𝓛: P(I_u) = p^{d−1}, P(I_v) = p^{d+1}, P(J_e) ≤ p^{2d−3}; count of edges meeting {u,v} is 2d−1 ≤ 2d+1 | OK |
| c8 | Lemma C with F = G₁, Q = V∖{u,v}: every Q-vertex (x included) has degree d in G₁, E_Q = E(G₁[Q]), \|Q\| ≤ n, p ≤ p₊, n ≥ n₁; ψ ≥ 0 gives ≥ e^{−Y−ε₁} | OK (exact series: residual order ≥ 3d−4 = 8 for d = 4) |
| c9 | Large components: tree bound (d−2)j + 2 − [u∈S]; counts n(e(d+1))^j and (e(d+1))^j; expansion branch ≥ α_d j − 2 ≥ 5d | OK; the tail sum is stated with g₁ in place of g(G₁) (E4) |
| c10 | Integration: e^{−Y+ε₁} − e^{−Y−ε₁}(1−L) ≤ e^{−np^d}(3ε₁ + L); ∫p^{d−1}e^{−np^d} = 1/(dn) exactly; other terms O(n^{−1−2/d}), O(n^{−2+2/d}), O((ln n/n)^{3−4/d}) | OK |
| K1 | Upper: (b) and A*_reg ≥ A(H), uniform over irregular G. Lower: (c) and (a) with the same H | OK |
| K2 | T ≥ 2 ⇒ penalty ≥ (2 − o(1))/(dn) in both cases ⇒ A(G) < A(G₁); T = 1 ⇒ (d−1)¹ dⁿ⁻² (d+1)¹ | OK |

## 2. Detailed checks of the points raised in the brief

### Part (a)
For d-regular G, Lemma C applies with F = G and Q = V. On (0,p₊]:
* R_G ≤ P(no I/J event) ≤ e^{−Y+ε₁}.
* R_H ≥ e^{−Y−ε₁} − Cnp^{3d−4} − n⁻³ by (L).

So R_G − R_H ≤ e^{−Y}(e^{ε₁} − e^{−ε₁}) + Cnp^{3d−4} + n⁻³ ≤ 3ε₁e^{−np^d} + Cnp^{3d−4} + n⁻³.

On [p₊,1], R_G − R_H ≤ R_G ≤ n⁻³ by Lemma 1. Integrating:

* ∫e^{−np^d}·n p^{3d−4} = Γ(3−3/d)/d · n^{−2+3/d};
* ∫e^{−np^d}·n p^{2d} = Γ(2+1/d)/d · n^{−1−1/d};
* C n p₊^{3d−3} = O(n^{−2+3/d}(ln n)^{3−3/d}).

With 2η_d = min(1/d, 1−3/d), every term is O(n^{−1−2η_d}(ln n)³) = O(n^{−1−η_d}). Since A*_reg ≥ A(H), (a) holds as stated.
The bound A*_reg ≤ A(H) + o(1/n) holds for every H satisfying (L), which (K1) needs.

### Part (b)
* **Independence.** The far events have edge sets δ(w) with w ∈ V_far, and ∂{a,b} with a, b ∈ V_far. Every such edge has one end
  in V_far (distance ≥ 3 from D), so both of its ends are at distance ≥ 2 from D. Every edge of δ(v), v ∈ D⁻, has the end v ∈ D.
  The two groups are therefore edge-disjoint, so {no I_v, v∈D⁻} and {no far event} are independent. The file states this
  conclusion correctly, but its reason is incomplete (E1).
  Checked combinatorially on 358 random perturbed d-regular graphs (d = 4, 5, 6; n = 60–300; hubs of large degree included),
  together with the excision bounds. 0 violations.
* **Lemma C hypotheses.** Q = V_far has all degrees d. E_Q must be *all* edges of G[V_far], and it is: E_far := E(G[V_far]).
  Uniformity in Δ(G) is part of Lemma C (dependency degree ≤ 4d²).
* **Bonferroni.** Correct. In Case 2, P(I_u ∩ I_v) = p^{|δ(u)∪δ(v)|} = p^{2d−2−[uv∈E]} ≤ p^{2d−3}. There are k(k−1)/2 ≤ k² pairs,
  and 1 − a ≤ e^{−a} for every real a.
  Exact check over all connected (7,14), (8,16), (8,20) graphs and all connected (9,18) graphs with Δ ≤ 6 (28,235 irregular
  graphs; 11 values of p in (0,1)): 0 violations of either case bound. The minimum of |δ(u) ∪ δ(v)| is exactly 2d−3.
* **The e^{−ε} inequality** needs ε₁ + E ≤ 1/3 on (0,p₊]. That is why it is used only for T < T₀. It holds because
  E(p₊) = O(T₀ ln n/n + T₀²p₊^{2d−3}). Grid-checked.
* **Large-deficit branch.** Theorem S's chain (U)+(L) yields
  A(H) − A(G) ≥ e^{−2}∫₀^{p_*}(1 − e^{−τp^{d−1}/2})dp − O(n^{−1−2η_d}(ln n)³).
  * The absorption in (U) holds for every T, uniformly, because τ/T ≥ 1/d².
  * The bound is valid for every τ' ≤ |I*|, hence monotone. Here τ = max(1, T/(d(d−1))), and |I*| ≥ |D⁻|/d ≥ T/(d(d−1)).
  * min(τ p^{d−1}/2, 1) integrates to τ/(2dn) exactly when τ ≤ 2n^{(d−1)/d}. Beyond that point, monotonicity gives
    n^{(d−1)/d}/(dn).
  * With T₀ as defined, τ ≥ T₀/(d(d−1)) ≥ 6e²/(1−e^{−1}), so e^{−2}(1−e^{−1})τ/2 ≥ 3.
  * Correct, and the error does not depend on T.
* **Case 1 for all T.** T ≥ T₀ is covered by the large-deficit branch (≥ 3/(dn) − o(1/n)). T < T₀ is covered by the main term
  c_d n^{−1+1/d}, which dominates 3/(dn). Note that a vertex of degree ≤ d−2 forces T ≥ 2, consistent with K2.
* **Uniformity.** In Case 2 the o(1) is O(k n^{−1+2/d} + k² n^{−1+1/d} + n^{−2η_d}(ln n)³) with k = T < T₀(d), so it depends only
  on d.

### Part (c)
* **Girth.** Take a cycle through vx, closed by a v–x path P in H − ux.
  * If P avoids u, then P + xu + uv is a cycle of H, so |P| ≥ g−2.
  * If P passes through u, the u→x subpath has length ≥ 2 (it avoids ux), so it closes a cycle of H of length ≤ |P|, and
    |P| ≥ g.

  Cycles avoiding vx are cycles of H − ux. Hence g(G₁) ≥ g(H) − 1. Verified exactly in every tested instance.
* **Harris direction.** The I/J events are up-sets in the failure configuration, and B = {no event of 𝓕_Q} is a down-set.
  Harris (FKG for product measure) gives P(A ∩ B) ≤ P(A)P(B). So
  P(no I/J) = P(B) − P(B ∩ ∪𝓛) ≥ P(B)(1 − Σ_{A∈𝓛}P(A)).
  This is the correct direction. The exact check found P(A∩B) ≤ P(A)P(B) at every grid point. The smallest relative slack
  1 − P(A∩B)/(P(A)P(B)) was ≈ 2·10⁻⁹ (at p = 10⁻³), so the inequality is nearly tight but never violated.
* **Lemma C with Q = V∖{u,v}.**
  * Every Q-vertex has degree d in G₁. This includes x, which loses ux and gains vx, and the vertices adjacent to u or v.
  * E_Q = E(G₁[Q]) is all edges of F[Q].
  * The dependency-degree bound uses only Q-degrees.

  The exact series residual log P(B) + |Q|p^d + |E_Q|ψ has lowest order exactly 3d−4 = 8 (d = 4) in every tested triple, as
  Lemma C predicts.
* **Cut-event count.**
  * Trees: |∂S| = Σdeg − 2(j−1) ≥ (d−2)j + 2 − [u∈S].
  * Counts: ≤ n(e(d+1))^{j−1} connected j-sets (maximum degree d+1), and ≤ (e(d+1))^{j−1} of them contain u.
  * Expansion branch: |∂_{G₁}S| ≥ α_d j − 1 ≥ α_d j − 2 ≥ 5d for j ≥ g(G₁) ≥ g₁ − 1.

  The tail sum starting at j₀ = g(G₁) is ≤ 2np^{−2}(e(d+1)p^{α_d})^{j₀} ≤ 2np^{−2}(e(d+1)p^{α_d})^{g₁−1} ≤ 2n(e(d+1))^{g₁}p^{5d},
  because the ratio is ≤ 1/2. See E4: the file skips the step that replaces g(G₁), which may be larger than g₁, by g₁.
  The exact union-bound check R_{G₁} ≥ P(no I/J) − Σ_S p^{|∂S|} holds in every instance.
* **Final integral.** ∫₀^∞ p^{d−1}e^{−np^d}dp = 1/(dn) exactly. The other terms are o(1/n) for d ≥ 4, which gives
  (1 + o(1))/(dn). Correct.

### Corollaries
* **K1.** Upper bound: for every irregular G, (b) gives A(G) ≤ A(H) − (1 − o(1))/(dn) ≤ A*_reg − (1 − o(1))/(dn), uniformly.
  Lower bound: A*_irr ≥ A(G₁) ≥ A(H) − (1 + o(1))/(dn) ≥ A*_reg − (1 + o(1))/(dn), using (a) for the same H as in (c). This needs
  only that H satisfies (L); see E3. Hence n·Δ(n,d) → −1/d. ✓
* **K2.** Suppose T ≥ 2. Either a vertex has degree ≤ d−2, giving penalty ≥ (3 − o(1))/(dn); or all deficient vertices have
  degree d−1 and k = T ≥ 2, giving ≥ (2 − o(1))/(dn). In both cases A(G) ≤ A(H) − (2 − o(1))/(dn) < A(H) − (1 + o(1))/(dn) ≤ A(G₁)
  for n ≥ n₂(d), uniformly. So a maximizer has T = 1. Since Σ(deg − d)⁺ = T = 1, this means exactly one vertex of degree d−1 and
  exactly one of degree d+1. ✓
* **Hidden dependence of o(1) on G or T.** None. Every constant comes from Lemma C (C_d, n₁), Lemma 1, the excision (C₁),
  T₀(d), α_d and g₁(d). T enters only through T < T₀(d) or through the T-free bound (U).

## 3. Errors found and corrections

* **E1 (exposition, part (b), independence).** The file says: "Every edge of E_far has both ends in V_far. So the events … use
  disjoint edge sets." The far events are I_w (edge set δ(w)) and J_e (edge set ∂e), and these edge sets are **not** contained
  in E_far: an edge of δ(w) or ∂e may leave V_far.
  *Correction:* every edge in the edge set of a far event has an endpoint in V_far, so neither of its ends is in D (distance ≥ 2).
  Every edge of δ(v), v ∈ D⁻, has the end v ∈ D. The conclusion stands.
* **E2 (exposition, part (b), Case 2 main term).** The product step is implicit. It should read: since 0 ≤ 1 − e^{−x} ≤ x and
  e^{−Y} ≥ e^{−np^d}(1 − a) with a = 2dnp^{2d−2},
  e^{−Y}(1 − e^{−x}) ≥ e^{−np^d}[(x − x²/2) − ax].
  This also holds when 1 − a < 0, because the left side is ≥ 0. The three displayed integrals are then exactly right.
* **E3 (exposition, choice of H).** (a) and (b) are stated for "the H of Theorem S" (girth ≥ g₀), while (c) uses an H with girth
  ≥ g₁. Since g₁ = ⌈(5d+2)/α_d⌉ + 2 ≥ g₀ = 5d/α_d + 1, the girth-g₁ graph satisfies every requirement of Theorem S, including (L).
  *Correction:* fix this H once for all of (a)–(c). K1 combines (a) and (c), so it needs one common H.
* **E4 (exposition, part (c), tail sum).** The bound 2n(e(d+1))^{g₁}p₊^{5d} is stated for the sum over j ≥ g(G₁). But g(G₁) is
  not bounded above by g₁.
  *Correction:* the sum over j ≥ j₀ is ≤ 2np^{−2}(e(d+1)p^{α_d})^{j₀}. Since e(d+1)p^{α_d} ≤ 1/2 and j₀ ≥ g₁ − 1, this is
  ≤ 2n(e(d+1))^{g₁−1}p^{α_d(g₁−1)−2} ≤ 2n(e(d+1))^{g₁}p^{5d}.
  Two cosmetic points in the same part: |∂_{G₁}S| ≥ |∂_H S| − 1 (not −2), and exactly 2d − 1 edges meet {u,v} (not ≤ 2d+1).
  Both bounds as stated are still valid upper and lower bounds.
* **E5 (Remark 1).** "The surplus vertex … contribute only O(n^{−1−1/d})" should read O(n^{−1−2/d}), since
  ∫p^{d+1}e^{−np^d} ≍ n^{−(d+2)/d}. The O(n^{−1−1/d}) term comes from δ₁ inside ε₁. Not load-bearing.
* **E6 (Remark 2, rate).** The claim "the o(1) terms are O(n^{−1/d}) and O(n^{−1+2/d})" omits the relative error
  O(n^{−1+3/d}(ln n)^{3−3/d}). That term comes from the weight-(3d−4) clusters in ε₁ and from the tree term Cnp^{3d−4}, and for
  d = 4 it is the largest one. Moreover, every o(1) carries a non-explicit constant (C_d depends on MNPS's K(3, 1/2)). So the
  numerical values "≈ 0.56 and 0.32" at n = 10 are exponent heuristics, not bounds. The qualitative point, that n ≤ 12 data
  cannot show the limit, stands. The quoted range n·Δ ∈ [−0.070, −0.051] at d = 4 agrees with `results/delta_table.md`
  (n = 6..10: −0.0545, −0.0509, −0.0695, −0.0585, −0.0678).
* **E7 (dangling reference).** Remark 2 cites `results/sharp_constant_numerics.md`, which does not exist in the repository.

## 4. Numerical results

**Part (c), exact** (`results/review_K_construction.txt`). Each case was tested over all 2^m failure sets. The checks:
* (i) G₁ simple, connected, with the right degrees; girth(G₁) ≥ girth(H) − 1; |∂_{G₁}S| ≥ |∂_H S| − 1 for every S.
* (ii) Harris P(A∩B) ≤ P(A)P(B) for every A ∈ 𝓛, at nine rational p ∈ (0,1).
* (iii) P(A) ≤ the claimed powers, and P(no I/J) ≥ P(B)(1 − ΣP(A)).
* (iv) R_{G₁} ≥ P(no I/J) − Σ_S p^{|∂S|}.
* (v) the Lemma C residual order for (G₁, V∖{u,v}).

| H (d = 4) | triples (u,v,x) | violations of (i)–(iv) | Lemma C residual lowest order (v) |
|---|---|---|---|
| all 6 connected 4-regular graphs, n = 8 (vx ∉ E) | 144 | 0 | 8 = 3d−4 in all |
| all 16 connected 4-regular graphs, n = 9 | 96 | 0 | 8 in all |
| first 10 connected 4-regular graphs, n = 10 (run stopped for time) | 20 | 0 | (not reported, partial run) |
| both triangle-free (girth 4) 4-regular graphs, n = 10 | 2 | 0 | 8 |

The smallest relative Harris slack 1 − P(A∩B)/(P(A)P(B)) over all instances and grid points is ≈ 2·10⁻⁹, at p = 10⁻³.
The inequality is nearly tight there because the two events barely interact at small p, but it is never reversed.
The n = 11 girth-4 run and the full n = 10 run did not fit the time budget.

**Part (b), exact and combinatorial** (`results/review_K_penalty.txt`):

| test | instances | violations |
|---|---|---|
| Case 1 / Case 2 bounds on P(no I_v, v∈D⁻), all connected (7,14), d = 4 | 62 irregular graphs × 11 p | 0 |
| same, all connected (8,16), d = 4 | 1,284 | 0 |
| same, all connected (8,20), d = 5 | 217 | 0 |
| same, all connected (9,18) with Δ ≤ 6, d = 4 | 26,672 | 0 |
| min \|δ(u)∪δ(v)\| over deficient pairs (Case 2) | — | = 2d−3 exactly (tight) |
| excision + edge-disjointness on random perturbed d-regular graphs, d = 4..6, n ≤ 300 | 358 | 0 |
| scalar inequalities (e^{−ε} − e^{−x+ε} ≥ 1−e^{−x}−3ε; e^{ε}−e^{−ε} ≤ 3ε; concavity; 1−e^{−y} ≥ y − y²/2) | grids | 0 |
| Γ-integral formulas and the (b) main-term integrals, d = 4, 5, 7, n = 10⁴ | 30 | 0 (agreement to 7 digits) |

No numerical test of the asymptotic constant itself is feasible: the exact data stop at n ≤ 12, and E6 explains why
those n say nothing about the limit.

## 5. Remaining gaps

* None in the logical chain of Theorem K and K1, K2, given the refereed Theorem S toolkit and the external results it cites
  (MNPS Thm 11, Bollobás–Wormald Poisson cycle counts for fixed girth g₁, Bordenave 2020 Thm 1).
* n₂(d) is non-explicit (it inherits K(3,1/2) from MNPS). K2 says nothing about any specific n. In particular it does not
  explain the exact data for n ≤ 12, although those data agree with it (`results/delta_table.md`: every best irregular graph
  has signature (d−1)¹dⁿ⁻²(d+1)¹).
* Remark 3 (d = 3) and Remark 4 (which T = 1 graph is best) are outside the theorem and were not reviewed as claims.
