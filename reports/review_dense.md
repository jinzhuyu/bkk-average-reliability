# Referee report: dense regime (Theorems D, D⁺, D\*; Lemmas F, Q, T, M) and Theorem 5

Files reviewed: `theory/dense_regime.md` (all of it) and `theory/relocation_identity.md` (Lemmas 1, 3, 4, Theorem 5,
Proposition 5a). I rebuilt every step from the definitions. No other repository file was edited. New files:
`experiments/review_D_identity.py`, `experiments/review_D_lemmas.py`, `experiments/review_D_series.py`, and their outputs
`results/review_D_identity.txt`, `results/review_D_lemmas.txt`, `results/review_D_series.txt`.

Conventions, as in the files: p = edge **failure** probability, q = 1 − p, u := qn. R_G(p) = P(surviving graph connected),
A(G) = ∫_0^1 R_G dp. d = n − 1 − c, m = nd/2.

## 0. Verdicts

| Result | Status |
|---|---|
| Theorem 5 (one-endpoint relocation identity), with Lemmas 1, 3, 4 | **VERIFIED** |
| Proposition 5a (replacement for the false small-p claim) | VERIFIED (side check) |
| Theorem D (Δ(Ḡ) ≤ c + n^{1/4}) and Corollary D1 | **VERIFIED** (one harmless typo; also a special case of corrected D⁺) |
| Theorem D⁺ (δ ≥ 0.9n) and Corollary D⁺1 | **CORRECTED AND VERIFIED** (Case (ii) series argument was wrong; repaired) |
| Theorem D\* (all irregular G) and Corollary D\*1 | **CORRECTED AND VERIFIED** (Lemma M proof had a gap in the union bound; two series bounds were only asserted; all repaired) |

Bottom line. For every fixed c ≥ 1 there is an effective n_1(c) such that, for every n ≥ n_1(c) with nc even, every
irregular G ∈ 𝒢_{n,n(n−1−c)/2} admits a max→min relocation with strictly larger A. Hence every AR-maximizer is
(n−1−c)-regular. The thresholds are astronomically large: about 10^{85} for c = 1 with the constants of the text (§7). The
range 13 ≤ n < n_1(c) is still open for every c ≥ 2.

Dependence on the withdrawn claim. `dense_regime.md` never uses the false statement "G − h − ℓ connected ⇒
ΔR = p^{deg ℓ}(1 + O(p))". All proofs use identity (1) (= Theorem 5) directly. The only related text is Remark (b) of §3, a
heuristic ("gain ≈ q²p^δ") that no proof uses. Its rigorous counterpart is the positive part (2), which is proved. **OK.**

---

## 1. Theorem 5 and the lemmas it rests on: VERIFIED

Essential steps:

1. **Lemma 1** (R_{F+e} = R_F + qΠ_F(u|v)). Condition on e. If e fails, F+e is connected iff F is. If e survives, F+e is
   connected iff F is connected, or F has exactly two components separating u and v. **OK.** (Theorem 5 does not need it.)
2. **Lemma 3** (R_{G/ab} = R_G + Π_G(a|b)). G/ab is a multigraph on the same edge index set; ab, if present, becomes a loop.
   Identifying a and b lowers the number of components by one iff a and b lie in different components. So the image is
   connected iff the original is connected, or has exactly two components that separate a and b. The two events are
   disjoint. **OK.**
3. **Lemma 4** (Π_G(a|b) = p^{[ab∈E]}E∏_Kπ_K). Condition on H_0 = surviving G[W], W = V∖{a,b}. "Exactly two components
   separating a, b" ⇔ ab fails, and every component K of H_0 is joined by a surviving edge to exactly one of a, b. (A K joined
   to neither is an extra component. A K joined to both joins a and b.) The joining events use the disjoint edge sets
   E(K,{a,b}), so they are conditionally independent. P(exactly one) = (1−p^{s})p^{t} + p^{s}(1−p^{t}) = π_K. **OK.**
4. **G/hℓ = G'/hℓ.** G' = G − hx + ℓx. Both hx and ℓx map to the edge (hℓ)x, and all other edges coincide, so the multigraphs
   are equal (not just isomorphic) with the same edge index set. Hence R_{G'} − R_G = Π_G(h|ℓ) − Π_{G'}(h|ℓ). **OK.**
5. **Same H_0, one changed component.** G[W] = G'[W], because both changed edges meet {h, ℓ}. [hℓ ∈ E] is unchanged.
   For K ∌ x, (s_K, t_K) is unchanged. For K_x, (s,t) ↦ (s+1, t−1). **OK.**
6. **Algebra.** π − π' = p^s + p^t − p^{s+1} − p^{t−1} (the 2p^{s+t} terms cancel) = (1−p)(p^s − p^{t−1}). **OK.**
7. **Translation to (1) of dense_regime.md.** x ∉ A∪B∪C, so t(K_x) − 1 = a_x + c_x and s(K_x) = b_x + c_x, which gives
   p^{c_x}(p^{b_x} − p^{a_x}). |A∪C| = Δ−1−r and |B∪C| = δ−r. Irregularity with integer average d forces Δ ≥ d+1 and δ ≤ d−1,
   so |A| − |B| = Δ − δ − 1 ≥ 1. **OK.**
8. **Computation** (`review_D_identity.py`). An independent implementation (brute force R-polynomials, cross-checked against
   `src/arpy.py`) checks the exact polynomial identity on 160 random triples (h, ℓ, x) with no degree assumption, plus
   160 max→min triples (n = 6–8, m ≤ 15). **320/320 exact matches.** It also reconfirms the counterexample to the old
   small-p claim: R_{G'} − R_G = −p + p² + …
9. **Proposition 5a** (side check). P(H_0 disconnected) ≤ 2^n p^{λ'}, and on {H_0 connected} the bracket equals
   p^{s_0} − p^{t_0−1} with t_0 − 1 ≥ s_0 + 1. The proof is correct. **OK.**

## 2. Common machinery (used by D, D⁺, D\*)

* **(1), (F1), (F2), (2): OK.** π_K = P(K joined to exactly one of h, ℓ) ≤ P(joined to at least one) = 1 − p^{a+b+2c}
  ≤ q(a+b+2c) ≤ 2q|K|. |f_x| = p^{c}|p^{b} − p^{a}| ≤ 1 − p^{|a−b|} ≤ q·max(a,b). For (F2): f_x < 0 ⇔ b_x > a_x, so
  |A∖K_x| = |A| − a_x ≥ |B| + 1 − (b_x − 1) = |B∖K_x| + 2. On {H_0 connected}, Ψ = p^{|C|}(p^{|B|} − p^{|A|}) ≥ q p^{δ−r}, since
  |A| ≥ |B| + 1. (2) follows because Ψ1_{¬conn} ≥ −|Ψ|1{Ψ<0}.
* **Lemma F: OK.** P(X ≥ k/4) ≤ C(e(I),j)q^j ≤ (e·(k²/2)q/(k/4))^j = (2ekq)^j ≤ (2ekq)^{k/4}, with j = ⌈k/4⌉ and 2ekq ≤ 1.
  If X < k/4, at most 2X < k/2 vertices of I are covered by surviving internal edges. Each of the other > k/2 vertices needs
  a surviving edge to V∖I. These use disjoint edge sets, independent of the inside of I, so the probability is
  ≤ (1 − p^{n−1})^{k/2}. Consequence in §5: q_− = 0.9 ln n/n and k = ⌊n/(7.2e ln n)⌋ give 2ekq ≤ 1/4, and
  p^{n−1} ≥ e^{−(q+q²)n} ≥ n^{−0.9}/2. So R_H(p) ≤ ε_n := e·exp(−n^{0.1}/(28.8e ln n)) + 4^{−k/4} for every graph H on n
  vertices and every q ≤ q_−. **OK** (the text's constant 80 ≈ 28.8e). The §3 version, with q_− = ln n/(2n), is also OK.
* **Lemma Q: OK.** It extends verbatim from an event E_O to any nonnegative function f_O of the edges inside O, by
  independence of the three edge sets. This extension is what §§3, 5 actually use. It needs e(v, W∖O) ≥ 1 for v ∈ O, which
  holds in every application.
* **Lemma T: OK.** P(partition = 𝒫) ≤ ∏_K P(K internally connected) ≤ ∏_K |K|^{|K|−2}q^{|K|−1} (Cayley; for a singleton the
  bound is 1). The exponential formula gives q^s s! [t^s] exp(2T(t)). T(1/e) = 1, since T = te^T. Cauchy's bound with
  nonnegative coefficients gives [t^s]F ≤ F(1/e)e^s = e^{s+2}.
* **T-variant (Regime II): OK.** E∏κq|K|² ≤ q^s s![t^s]exp(Σ_k κ k^k t^k/k!). Since k^k/k! ≤ e^k, at t = 1/(2e) the inner sum
  is ≤ κΣ2^{−k} = κ. So the bound is ≤ e^{κ}(2e)^s s! q^s.
* **Computation** (`review_D_lemmas.py`, see §8): no violation of F, Q, T or the T-variant was found. Lemma T and the
  T-variant were checked in exact rational arithmetic on K_s for s ≤ 40 and by brute force on random graphs.

## 3. Theorem D (§3): VERIFIED

| # | Step | Verdict |
|---|---|---|
| D1 | identity (1), (F1), (F2), positive part (2) | OK (§2) |
| D2 | fragmented regime (3), Lemma F with q_− = ln n/(2n) | OK |
| D3 | Lemma Q (in its functional form), Lemma T | OK |
| D4 | uniform weight e(v,W∖O) ≥ n−λ−s, τ_v ≤ 2p^{n−λ−s}, and β := sup_{s<w/2} 2e·nq·p^{n−λ−s−1} ≤ e(ln n)n^{−1/6} | OK. The base is bounded **uniformly over s < w/2** (exponent ≥ n/2 − λ − 1), so Σ s(s−1)β^s and Σ sβ^s are legitimate. D has none of the D⁺ defect. |
| D5 | no giant: 2^w p^{(w/4)(w/4−λ)} ≤ 2^n n^{−n/40} | OK (the actual bound is n^{−n/32+o(n)}) |
| D6 | case (i): count ≤ (λ²/2)n^{s−2}/(s−2)!, factor p^{Δ−δ−1−s} ≤ p^{−s}, so the term is (e²λ²s(s−1)/(n²q))(2enq p^{n−λ−s−1})^s | OK, O(n^{−5/6} ln n) |
| D7 | case (ii): π_{K_g} ≤ 2p^{δ−r−s}, s ≥ 2 | OK. **Typo:** in the first display line, "e^{s+2}s!q^{s−1}/(q p^δ)" should be "e^{s+2}s!q^{s−1}/p^δ". The per-O ratio is (qp^r·2p^{δ−r−s}·e^{s+2}s!q^s)/(q²p^δ) = 2e^{s+2}s!q^{s−1}p^{−s}. The next line, (2e²/(nq))Σ sβ^s, is correct. |
| D8 | lower bound ∫Pos ≥ 4(ln n)³n^{−7} on [3ln n/n, 4ln n/n] | OK (the actual constant is ≈ 6.2) |
| D9 | conclusion and Corollary D1 (iteration; G' connected because δ > n/2 + 1; D drops by 2(Δ−δ−1) ≥ 2; class preserved) | OK |

Numerically (`review_D_series.py`, c = 1, 3) the full sums over all s < w/2, as sup over u ≥ (ln n)/2, are
η(D i) ≤ 10^{−7.6} and η(D ii) ≤ 10^{−5.0} already at n = 10^5. Full proof text: Theorem D is the special case
δ ≥ n − 1 − c − n^{1/4} (≥ 0.9n for n ≥ n_0) of the corrected Theorem D⁺ in §5. The proof given there is complete and
covers every h, ℓ, x as D requires. The §3 proof is also correct as written, up to the typo.

## 4. Theorem D⁺: the reported issue

**Confirmed.** In Case (ii), a_s := (2e²s/u)(2eu p^{0.9n−s−2})^s (this formula is correct). Then

    a_{s+1}/a_s = ((s+1)/s) · 2eu · p^{0.9n−2s−3}      (sympy-verified),

and the exponent is negative for s > 0.45n − 1.5. The text's claim "ratio ≤ 2eu e^{−0.39u} → 0" is therefore false on the
upper part of the admissible range s < w/2. Numerically, a_{s+1} > a_s already for some s ≥ 0.36n at n = 10^{13} with
u = 0.9 ln n, and for s ≥ 0.17n at n = 10^3. The maximal ln-ratio over the admissible (s,u) is of order n. The
**conclusion** Σ_s a_s = O(a_2) is still true. Two repairs work.

**Repair 1 (comparison with a_2; the proposed algebra is correct).**
s(0.9n−s−2) − 2(0.9n−4) = 0.9n(s−2) − (s²+2s−8) = (s−2)(0.9n−s−4), so

    a_s / a_2 = (s/2) · [2eu p^{0.9n−s−4}]^{s−2}      (sympy-verified).

For 2 ≤ s < w/2 ≤ n/2 we have 0.9n − s − 4 ≥ 0.4n − 4. With (E1) below, the bracket is
≤ γ := 2eu p^{0.4n−4} ≤ 2eu e^{−u(0.4−4/n)} ≤ 2eu e^{−0.39u} for n ≥ 400 and **all** q ∈ (0,1]. The function u ↦ ue^{−0.39u}
decreases on u ≥ 2.57, and u ≥ 0.9 ln n ≥ 2.57 once n ≥ 18. Hence uniformly over q ≥ q_−:

    γ ≤ γ_n := 1.8e (ln n) n^{−0.351} → 0,     Σ_{s≥2} a_s ≤ a_2 Σ_{s≥2} (s/2)γ^{s−2} = a_2 (2−γ)/(2(1−γ)²) ≤ a_2/(1−γ_n)².

a_2 = 16e⁴u p^{1.8n−8} ≤ 16e⁴e^{8q} u e^{−1.8u}. For q ≤ 1/10 this is ≤ 16e^{4.8}(0.9 ln n)n^{−1.62}. For q > 1/10 it is
≤ 16e⁴n·0.9^{1.8n−8}. The text's "(1+o(1))" should read "a constant factor e^{0.8}"; that is harmless.

**Repair 2 (uniform base, cruder).** a_s ≤ (2e²s/u)β'^s with β' := 2eu p^{0.4n−2}. Then Σ_s a_s ≤ (2e²/u)·4β'² = O(u e^{−0.8u})
= O(n^{−0.72} ln n). This also suffices.

**Numerical confirmation** (full sums over every s < w/2 for n ≤ 2·10^5, dense s-grids beyond, u from 0.9 ln n to n(1−10^{−12})):
max_u Σ_s a_s/a_2 = 1.0076 (n = 10^5) and 1.0046 (n = 2·10^5). The envelope inequality holds everywhere it can be evaluated
without cancellation. η_ii := sup_u Σ_s a_s = 10^{−4.1} (n = 10^5) and 10^{−16.7} (n = 10^{13}). For n ≤ 10^4 the series
diverges (γ > 1), consistent with an astronomically large n_0'.

**Audit of the analogous series in D⁺.** Case (i) is fine. There the text already compares with term_2:
term_s/term_2 = (s(s−1)/2)γ_s^{s−2} with γ_s = 2eqμp^{−(s+4)} ≤ 2eu p^{0.9n−s−4} ≤ γ (sympy-verified exponent −(s−2)(s+4)).
The sum is ≤ (1−γ)^{−3}·term_2, and the measured Σ/term_2 = 1.015 at n = 10^5. No other series in D⁺ uses a consecutive ratio.

## 5. Theorem D⁺: full corrected proof (CORRECTED AND VERIFIED)

**Theorem D⁺.** Fix c ≥ 1. There is an effective n_0'(c) such that, for n ≥ n_0'(c), every irregular G ∈ 𝒢_{n,m} with
δ(G) ≥ 0.9n, every h of maximum degree, every ℓ of minimum degree and every x ∈ N(h)∖N[ℓ] give A(G − hx + ℓx) > A(G).

*Elementary inequalities.* (E1) p^N ≤ e^{−qN} = e^{−uN/n} for all q ∈ [0,1], N ≥ 0, since ln(1−q) ≤ −q. (E2) For q ≤ 1/10,
p^{−N} ≤ e^{1.06qN}, since −ln(1−q)/q is increasing and equals 1.0536 at q = 0.1. (E3) For q ≤ 1/2, p^N ≥ e^{−(q+q²)N}.

*Setup.* Δ ≥ d + 1 = n − c and K := n − 1 − δ ≤ 0.1n. h, ℓ, x, r, W, w = n − 2, A, B, C, H_0, Ψ are as in (1). We have
|A| ≤ |V∖N[ℓ]| = K and |A| − |B| = Δ − δ − 1 ≥ 1. Put q_− := 0.9 ln n/n and Pos := q²p^δ P(H_0 conn). By (1) and (2),
ΔR := R_{G'} − R_G = qp^rE[Ψ] ≥ Pos − Neg with Neg := qp^rE[|Ψ|1{Ψ<0}].

**Step 1 (fragmented regime).** By Lemma F and its consequence (§2), ∫_{q≤q_−}|ΔR| dq ≤ ∫_{q≤q_−}(R_G + R_{G'}) ≤ 2q_−ε_n ≤ ε_n.

**Step 2 (weights).** Let q ≥ q_−, O ⊆ W with |O| = s < w/2, and v ∈ O. Then e_v := e(v, W∖O) ≥ deg v − 2 − (s−1) ≥ 0.4n − 1.
By (E1), p^{e_v} ≤ n^{−0.9(0.4−1/n)} ≤ 1/2 for n ≥ 100, so τ_v := p^{e_v}/(1−p^{e_v}) ≤ t_v(s) := 2p^{deg v − s − 1}.
Put μ := Σ_{v∈W}p^{deg v} ≤ np^{0.9n}, T(s) := Σ_{v∈W}t_v(s) ≤ 2μp^{−s−1}, and T_A(s) := Σ_{y∈A}t_y(s) ≤ 2|A|p^{δ−s−1}.

**Step 3 (decomposition of Neg).** Ψ < 0 forces H_0 to be disconnected. Let N_0 := {no component of H_0 has more than w/2
vertices}. Otherwise the giant K_g is unique; put O := W∖K_g and s := |O|, so 1 ≤ s < w/2. Case (i) is x ∈ K_g, case (ii)
is x ∈ O. Since |Ψ| ≤ 1, Neg ≤ q·P(N_0) + Neg_i + Neg_ii. For a fixed O the event {K_g = W∖O} is contained in
{H_0[W∖O] connected, all O–(W∖O) edges fail}. On it, the components of H_0 inside O are those of H_0[O].

**Step 4 (no giant).** Group components into U with w/4 ≤ |U| ≤ 3w/4. Every vertex has ≥ 0.9n − 2 neighbours in W, hence
≥ 0.15n − 1 ≥ 0.14n outside U. All ≥ (w/4)(0.14n) boundary edges fail. By (E1), P(N_0) ≤ 2^n p^{0.034n²} ≤ 2^n n^{−0.03n} for
q ≥ q_− and n large.

**Step 5 (case (i)).** By (F2), Ψ < 0 needs |O∩A| ≥ 2. On such configurations
|Ψ| ≤ ∏_{K⊆O}π_K · p^{c_x+a_x} ≤ ∏_{K⊆O}2q|K| · p^{Δ−1−r−s}, using (F1), |f_x| ≤ p^{a_x+c_x} when b_x > a_x, and
c_x + a_x ≥ |A∪C| − s. Lemma Q (functional form) and Lemma T give, for each O,
qp^rE[|Ψ|1{K_g=W∖O, Ψ<0}] ≤ Pos·∏_{v∈O}τ_v·e^{s+2}s!q^{s−1}p^{Δ−δ−1−s}. Each set O with |O∩A| ≥ 2 has its monomial ∏_{v∈O}t_v
appear in (T_A²/2)T^{s−2}/(s−2)! with coefficient ≥ 1, and all terms are ≥ 0. Hence

    Neg_i/Pos ≤ Σ_{s≥2} term_s,   term_s := 2e⁴q|A|² s(s−1) (2eqμ)^{s−2} p^{Δ+δ−1−2s−s²},
    term_s/term_2 = (s(s−1)/2) γ_s^{s−2},   γ_s := 2eqμ p^{−(s+4)} ≤ 2eu p^{0.9n−s−4} ≤ γ ≤ γ_n   (s < w/2),

so Neg_i/Pos ≤ term_2/(1−γ_n)³. Now term_2 = 4e⁴q|A|²p^{Δ+δ−9} ≤ 4e⁴qK²p^{2n−K−c−10}. If q ≤ 1/10: K²p^{−K} is increasing in K, so
by (E2) it is ≤ 0.01n²e^{0.106u}, and by (E1) p^{2n−c−10} ≤ e^{(c+10)/10}e^{−2u}. Hence
term_2 ≤ 0.04e^{4+(c+10)/10} n u e^{−1.894u} ≤ 0.036e^{4+(c+10)/10}(ln n)n^{−0.704}, because ue^{−1.894u} decreases for
u ≥ 0.53 and u ≥ 0.9 ln n. If q > 1/10: term_2 ≤ 4e⁴n²·0.9^{1.9n−c−10}. Either way η_i(n) := sup_{q≥q_−}Neg_i/Pos = O_c(n^{−0.7} ln n).

**Step 6 (case (ii), corrected).** Ψ < 0 needs b_x > a_x ≥ 0. So K_x ⊆ O contains a B-vertex besides x, and s ≥ 2. K_g has
≥ (δ−r) − s vertices of B∪C and ≥ (Δ−1−r) − s ≥ (δ−r) − s of A∪C, so π_{K_g} ≤ 2p^{δ−r−s}. With (F1) for K_x and for the
other components inside O, qp^r|Ψ| ≤ 2qp^{δ−s}∏_{K⊆O}2q|K|. Lemma Q, Lemma T and Σ_{O∋x,|O|=s}∏t_v ≤ t_xT^{s−1}/(s−1)!
(t_x ≤ 2p^{0.9n−s−1}, T ≤ 2np^{0.9n−s−1}) give

    Neg_ii/Pos ≤ Σ_{2≤s<w/2} a_s,   a_s := (2e²s/u)(2eu p^{0.9n−s−2})^s.

By Repair 1 (§4), a_s = a_2(s/2)[2eu p^{0.9n−s−4}]^{s−2} ≤ a_2(s/2)γ_n^{s−2}. So Neg_ii/Pos ≤ a_2/(1−γ_n)², with
a_2 ≤ 16e^{4.8}(0.9 ln n)n^{−1.62} for q ≤ 1/10 and a_2 ≤ 16e⁴n·0.9^{1.8n−8} for q > 1/10. So η_ii(n) = O(n^{−1.6} ln n).

**Step 7 (lower bound for ∫Pos).** For q ∈ [3ln n/n, 4ln n/n], a union bound over cuts of G[W] gives
P(H_0 disconnected) ≤ Σ_{1≤s≤n/3}(np^{0.9n−1−n/3})^s + 2^n p^{(n/3)(0.4n−2)} ≤ 2n^{−0.7} + 2^n n^{−0.39n} ≤ 1/2.
By (E3), p^δ ≥ p^n ≥ n^{−4}/2, so ∫_{q≥q_−}Pos ≥ ∫_{3ln n/n}^{4ln n/n} q²p^n/2 dq ≥ 4(ln n)³n^{−7}.

**Step 8 (conclusion).** On q ≥ q_−: ΔR ≥ (1 − η_i − η_ii)Pos − q·2^n n^{−0.03n}. Pos ≥ 0, so

    A(G') − A(G) ≥ (1 − η_i(n) − η_ii(n))·4(ln n)³n^{−7} − 2^n n^{−0.03n} − ε_n > 0   for n ≥ n_0'(c).

All bounds depend only on (n, c), uniformly over G in the class and over the choice of (h, ℓ, x). Nothing bounds Δ(Ḡ)
except δ ≥ 0.9n, i.e. Δ(Ḡ) ≤ 0.1n − 1. ∎

**Corollary D⁺1: OK.** G' is simple (x ∉ N(ℓ)) and connected (δ > n/2). δ(G') ≥ δ(G): ℓ gains, and h drops to Δ − 1 ≥ δ + 1.
D = Σ(deg − d)² drops by 2(Δ−δ−1) ≥ 2, so the iteration ends at a regular graph. **Theorem D** is the case
δ ≥ n−1−c−n^{1/4} (≥ 0.9n once n^{1/4} + c + 1 ≤ 0.1n).

## 6. Theorem D\* (Regime II, δ < 0.9n): audit, Lemma M, corrected proof

### 6.1 Step verdicts

| # | Step | Verdict |
|---|---|---|
| S1 | ≤ 10c low vertices (deg < 0.9n) for n ≥ 100c + 10 | OK: cn ≥ |L|(0.1n−1) |
| S2 | a high x ∈ N(h)∖N[ℓ] exists: |N(h)∖N[ℓ]| ≥ Δ−δ > 0.1n−c > 10c | OK |
| S3 | σ/ω split; clusters; Φ_low depends on ω only; unattached clusters = components of H_0 inside L' | OK |
| S4 | positive part: on 𝒞 = {σ[W_H] conn}, Ψ = Φ_low f_x, a_x − b_x ≥ Δ−δ−1−10c ≥ 0.05n, Ψ ≥ Φ_low p^{δ−r}(1−p^{0.05n}) | OK |
| S5 | Φ ≥ (qp^{10c})^{20c}, ∫Pos_II ≥ n^{−6−20c−o(1)} | OK (in fact Φ ≥ q^{20c}p^{10c}; π_{C_j} ≥ qp^{|C_j|} holds whether C_j meets h, ℓ or both) |
| S6 | (a) no giant in σ[W_H]: ≤ 2^n n^{−0.03n} | OK |
| S7 | (b) x in the giant: Ψ<0 ⇒ s > Δ−δ−1−10c ≥ 0.09n; ≤ 2(31n^{−0.35})^{0.09n} | OK |
| S8 | (c) bounds π_{K_g} ≤ 2p^{δ−r−s−10c} (also for f_x if x is glued in), π_M ≤ 2q|M|, |f_x| ≤ q|M_x|, |M| ≤ (1+10c)Σ|K| | OK. When δ − r − s − 10c < 0 the bound exceeds 1 but stays valid. The ratio to Pos_II is p^{−s−10c}, independent of δ, so it is uniform even for unbounded Δ(Ḡ). The text uses Σ_{K⊆M}|K| ≤ ∏2|K| without saying so; it is true, by induction from a+b ≤ 4ab. |
| S9 | Lemma M, statement | OK (true; numerically confirmed, §8) |
| S10 | Lemma M, proof: "every term … is a product of indicators of events on distinct (C,K) pairs … or of contradictory events" | **GAP.** In the unrestricted union bound over parent assignments there are terms with α(K) = C and α(C) = K. Both factors are the same indicator 1{T_{CK}}, its expectation is P(T_{CK}), not P(T_{CK})², and the factorisation over K and C fails for that term. Repaired below by summing only over assignments without such 2-cycles. The realised assignment comes from a rooted tree, so it never has one. |
| S11 | free-cluster comparison factor ≤ 3 + 20cu, ≤ 10c free clusters | OK (even ≤ 2 + q·e(C,O), via z/(1−e^{−z}) ≤ 1+z) |
| S12 | Lemma Q inside W_H against P(𝒞), τ_v ≤ 2p^{0.9n−10c−s−1}; T-variant | OK |
| S13 | (1/n)Σ_{s≥1}s(4eu p^{0.9n−10c−s−2})^s with "s = 1 dominates", O_c((ln n)^{10c+1}n^{−1.8}) | OK but **asserted without proof**. Supplied: b_s/b_1 = s[4eu p^{N−s−1}]^{s−1}, N = 0.9n−10c−2 (sympy-verified), and N−s−1 ≥ 0.4n−10c−3 for s < n/2. |
| S14 | conclusion and Corollary D\*1 (G' connected because deg h + deg x > n gives a common neighbour; iteration) | OK |

The ±/consecutive-ratio defect of D⁺ (ii) does **not** recur in D\*. Its only s-series (S13) has the envelope above.

### 6.2 Lemma M, corrected proof

Put Λ := |L'| ≤ 10c. Fix O ∋ x (|O| = s < |W_H|/2) on the σ-event E_O := {σ[W_H∖O] connected, all σ-edges O–(W_H∖O) fail},
and fix the σ-edges inside O, whose surviving components are 𝒦 = {K_1, …, K_j}. Also fix the ω-edges inside L' and from L' to
W_H∖O. This fixes the clusters 𝒞 and splits them into K-attached and free ones. The only remaining randomness is ω_LO,
the edges between L' and O. Each fails independently with probability p. For C ∈ 𝒞 and K ∈ 𝒦 let
T_{CK} := {some C–K edge survives} and U_C := {no C–O edge survives}. Events T_{CK} on different pairs use disjoint edge sets.

Let 𝔅 be the graph on 𝒦 ∪ 𝒞 ∪ {g} with an edge CK iff T_{CK}, and an edge Cg iff C is K-attached. The components of H_0 are
exactly the vertex unions of the components of 𝔅, with g standing for W_H∖O. Indeed: σ-edges join only inside a K or inside
W_H∖O; ω-edges join only inside a cluster, a cluster to W_H∖O, or a cluster to an O-component.
Call the component containing g the giant. For every other component M of 𝔅 that contains a K-node, put φ_M := |f_x| if x ∈ M,
and φ_M := π_M otherwise. A component with no K-node is a single free cluster C with U_C. It is unattached and contributes π_C
to Φ_low.

**Lemma M.** With κ_1 := 4(1+Λ) + 2Λ² (≤ 4(1+10c) + 200c², the text's constant),

    E_{ω_LO}[ Φ_low · ∏_{M non-giant, M∩𝒦≠∅} φ_M ] ≤ ∏_{K∈𝒦} κ_1 q|K|² · ∏_{C free}[ p^{e(C,O)}π_C + Σ_{K∈𝒦}(1 − p^{e(C,K)}) ].

*Proof.* (a) *Weights.* φ_M ≤ 2q|M|, by (F1) or by |f_x| ≤ q|M_x|. Also |M| ≤ Σ_{K∈M}|K| + Λ ≤ (1+Λ)Σ_{K∈M}|K| ≤ (1+Λ)∏_{K∈M}2|K|.
So for any K_0 ∈ M, φ_M ≤ 4(1+Λ)q|K_0|·∏_{K∈M, K≠K_0}2|K|.

(b) *Realised assignment.* In each component of 𝔅 containing g or a K-node, fix a spanning tree. Root it at g if g is
present, and otherwise at the least-indexed K-node. K-nodes are adjacent only to clusters, and free clusters only to
K-nodes. So every non-root K has a parent cluster α\*(K) with T_{α\*(K),K}, and every free cluster in such a component has
a parent α\*(C) ∈ 𝒦 with T_{C,α\*(C)}. K-attached clusters have parent g. Every other free cluster is isolated: put α\*(C) = U.
U_C then holds. α\* has no 2-cycle (α\*(K) = C and α\*(C) = K), since the parent relation of a rooted tree is acyclic.

(c) *Domination.* Let 𝒜 be the set of maps α that send each K ∈ 𝒦 to 'root' or to a cluster, and each free C to U or
to a K ∈ 𝒦, **with no pair satisfying α(K) = C and α(C) = K**. For α ∈ 𝒜 set

    X_α := ∏_{K: α(K)=root} 4(1+Λ)q|K| · ∏_{K: α(K)=C} 2|K|·1_{T_{CK}} · ∏_{C: α(C)=K} 1_{T_{CK}} · ∏_{C: α(C)=U} π_C 1_{U_C}.

By (a), Φ_low·∏φ_M ≤ X_{α\*}. Each root carries the M-weight. Non-root K's carry 2|K| ≥ 1, including those glued into the
giant, which have no φ-factor at all. All indicators equal 1 under α\*. Since α\* ∈ 𝒜 and every X_α ≥ 0,
the left side is ≤ Σ_{α∈𝒜}X_α.

(d) *Expectation of one term.* Fix α ∈ 𝒜. The pairs (α(K), K) are distinct because their K's differ. The pairs (C, α(C)) are
distinct because their C's differ. A pair in both families would be a 2-cycle, which 𝒜 excludes. If some C has α(C) = U and
also α(K) = C for some K, then U_C ∩ T_{CK} = ∅ and E X_α = 0. Otherwise every U_C involves a cluster that appears in no
T-event, so all events in X_α use pairwise disjoint edge sets and are independent. In both cases E X_α ≤ Y_α, where Y_α is
X_α with every indicator replaced by its probability.

(e) *Factorisation.* Σ_{α∈𝒜}Y_α ≤ Σ_{all α}Y_α, and the unrestricted sum factorises:

    ∏_K [4(1+Λ)q|K| + Σ_C 2|K|P(T_{CK})] · ∏_{C free}[π_C P(U_C) + Σ_K P(T_{CK})].

Here P(T_{CK}) = 1 − p^{e(C,K)} ≤ q|C||K| and Σ_C|C| ≤ Λ, so the K-factor is ≤ 4(1+Λ)q|K| + 2Λq|K|² ≤ κ_1q|K|². Also
P(U_C) = p^{e(C,O)}. ∎

(The proof in fact gives κ_1 = 4(1+Λ) + 2Λ. That would shrink e^{κ_1} below from e^{244} to e^{64} for c = 1.)

### 6.3 Regime II: full corrected proof

**Theorem D\* (δ < 0.9n).** Fix c ≥ 1. For n ≥ n_1(c), let G be irregular with δ < 0.9n, h of maximum degree, ℓ of minimum
degree, and x ∈ N(h)∖N[ℓ] with deg x ≥ 0.9n. Then A(G − hx + ℓx) > A(G).

*Setup.* Use S1 and S2. L' := low vertices of W, Λ := |L'| ≤ 10c, W_H := W∖L' ∋ x. σ := edges of G[W_H] and ω := edges of
G[W] meeting L'; they are independent. Every v ∈ W_H has σ-degree ≥ 0.9n − 2 − Λ. Clusters, unattached clusters, Φ_low and
Φ := EΦ_low are as in the text. 𝒞 := {σ[W_H] connected}. Pos_II := qp^δ(1 − p^{0.05n})P(𝒞)Φ. q_− = 0.9 ln n/n as in §5.

**Step 1 (positive part).** On 𝒞, K_x ⊇ W_H and every other component is an unattached cluster, so Ψ = Φ_low f_x. Since
A∖K_x ⊆ L', a_x − b_x ≥ |A| − Λ − |B| = Δ − δ − 1 − Λ ≥ 0.1n − 11c − 2 ≥ 0.05n. Then
f_x = p^{c_x+b_x}(1 − p^{a_x−b_x}) ≥ p^{δ−r}(1 − p^{0.05n}). By σ/ω independence, qp^rE[Ψ1_𝒞] ≥ Pos_II. So
ΔR ≥ Pos_II − qp^rE[|Ψ|1_{𝒞^c}1{Ψ<0}] in the cases (a), (b) and qp^rE[|Ψ|1_{(c)}] in case (c).

**Step 2 (∫Pos_II).** Let C_1, C_2, … be the components of G[L']. If C_j has a G-edge to W_H, let a spanning tree of C_j and one
such edge survive (probability ≥ q^{|C_j|}). Otherwise C_j has G-neighbours outside itself only in {h, ℓ}, and at least one
there, since G is connected. Let a spanning tree survive (probability ≥ q^{|C_j|−1}). Then C_j is an unattached cluster
with π_{C_j} ≥ qp^{|C_j|}. These events use disjoint edges and, on their intersection, the clusters are exactly the C_j. So
Φ ≥ q^{2Λ}p^{Λ} ≥ q^{20c}p^{10c}. On [3ln n/n, 4ln n/n], P(𝒞) ≥ 1/2 by the cut union bound of §5 Step 7 inside W_H, and
1 − p^{0.05n} ≥ 1/2. Hence ∫Pos_II ≥ (1/8)·3^{20c+1}(ln n)^{20c+2}n^{−20c−2}·min p^{n+10c} ≥ n^{−6−20c} for n large.

**Step 3 ((a), (b)).** (a) If σ[W_H] has no component larger than |W_H|/2, take a balanced union U. Each vertex has
≥ 0.15n − 2 − Λ ≥ 0.14n σ-neighbours outside U, so P ≤ 2^n n^{−0.03n} for q ≥ q_−. (b) If x lies in the giant K_g' of σ[W_H],
put O := W_H∖K_g' and s := |O|. Then a_x ≥ |A| − Λ − s and b_x ≤ |B|, so Ψ < 0 forces s > Δ−δ−1−Λ ≥ 0.09n. Each v ∈ O has
≥ 0.4n − Λ − 1 σ-edges to W_H∖O, so P(Ψ<0 in (b)) ≤ Σ_{s≥0.09n}(en/s)^s p^{s(0.4n−Λ−1)} ≤ 2(31n^{−0.35})^{0.09n}.

**Step 4 ((c): x ∉ K_g').** For fixed O ∋ x, 1 ≤ s < |W_H|/2: the component containing K_g' has ≥ |B∪C| − s − Λ vertices of B∪C
and as many of A∪C. Its factor (π_{K_g}, or f_x if x is glued in) is therefore ≤ 2p^{δ−r−s−Λ}. Every other factor is covered
by Lemma M. Its right-hand side compares with E_{ω_LO}[Φ_low] = ∏_{C free}[p^{e(C,O)}π_C + 1 − p^{e(C,O)}], computed
under the same fixed parts of ω, cluster by cluster: if e(C,O) = 0 the two factors coincide; otherwise
[p^eπ + Σ_K(1−p^{e(C,K)})]/[p^eπ + 1 − p^e] ≤ 1 + qe/(1−e^{−qe}) ≤ 2 + qe ≤ 2 + Λu. Average over the fixed parts of ω,
then apply Lemma Q inside W_H against P(𝒞) (τ_v ≤ 2p^{0.9n−Λ−s−1}) and the T-variant:

    qp^rE[|Ψ|1{(c), O}] ≤ 2qp^{δ−s−Λ}(2+Λu)^Λ Φ P(𝒞) ∏_{v∈O}τ_v e^{κ_1}(2e)^s s! q^s.

Summing over the ≤ n^{s−1}/(s−1)! sets O ∋ x of size s:

    Neg_c/Pos_II ≤ [2e^{κ_1}(2+Λu)^Λ p^{−Λ}/(1−p^{0.05n})] · (1/n)Σ_{s≥1} b_s,   b_s := s(4eu p^{N−s})^s,  N := 0.9n − Λ − 2.

Envelope: b_s/b_1 = s[4eu p^{N−s−1}]^{s−1} and N − s − 1 ≥ 0.4n − Λ − 3, so b_s ≤ b_1 sγ_c^{s−1} with
γ_c := 4eu p^{0.4n−Λ−3} ≤ 4eu e^{−0.39u} ≤ 3.6e(ln n)n^{−0.351} (n large, all q ≥ q_−). Hence Σb_s ≤ b_1/(1−γ_c)², and
b_1 = 4eu p^{0.9n−Λ−3}. Take n so large that γ_c ≤ 1/2 and 1 − p^{0.05n} ≥ 1/2 on q ≥ q_−. For q ≤ 1/10, (E2) gives p^{−2Λ−3} ≤ e^{1.06(2Λ+3)/10}, so
η_c := sup Neg_c/Pos_II ≤ C_c·(2+Λu)^Λ u e^{−0.9u}/n with C_c := 64e^{κ_1+1+1.06(2Λ+3)/10}. Since (2+Λu)^Λ ≤ (3Λu)^Λ for u ≥ 1, and
u^{Λ+1}e^{−0.9u} decreases for u ≥ (Λ+1)/0.9 ≤ 0.9 ln n, the supremum is at u = 0.9 ln n. So η_c ≤ C_c'(ln n)^{Λ+1}n^{−1.81}.
For q > 1/10: η_c ≤ C_c(2+Λn)^Λ·0.9^{0.9n−2Λ−3}, which is exponentially small.

**Step 5 (conclusion).** On q ≥ q_−: ΔR ≥ (1 − η_c)Pos_II − q[2^n n^{−0.03n} + 2(31n^{−0.35})^{0.09n}]. Integrating, and using
Pos_II ≥ 0 and Step 1 of §5 for q ≤ q_−:

    A(G') − A(G) ≥ (1 − η_c(n))·n^{−6−20c} − 2^n n^{−0.03n} − 2(31n^{−0.35})^{0.09n} − ε_n > 0   for n ≥ n_1(c).

Every constant depends on c only. δ, Δ(Ḡ) and the choice of (h, ℓ, high x) are arbitrary. ∎

**Corollary D\*1: OK.** Iterate Theorem D⁺ (δ ≥ 0.9n) or Regime II (δ < 0.9n). G' is simple. It is connected because h and x
have ≥ deg h + deg x − n ≥ (n−c) + 0.9n − n > 0 common neighbours, so removing hx does not disconnect. D drops by
2(Δ−δ−1) ≥ 2, the iteration ends at a regular graph, and an irregular maximizer would contradict strict improvement.

## 7. Series audit over the full admissible ranges (`results/review_D_series.txt`)

Ranges: all 2 ≤ s < w/2 (s ≥ 1 for D\*(c)); u from the good-regime threshold up to n(1 − 10^{−12}), i.e. q → 1, with exact
ln p = ln(1−u/n); c = 1 and 3. Full sums for n ≤ 2·10^5, dense s-grids beyond. The table gives log10 of the sup over u.

| n | D(i) | D(ii) | D⁺(i) | D⁺(ii) | ln max a_{s+1}/a_s in D⁺(ii) | D\*(c), c=1 (text constants) |
|---|---|---|---|---|---|---|
| 10^4 | −5.3 | −3.3 | +1074 | +1070 | 2.8·10^4 (claim: < 0) | +2717 |
| 10^5 | −7.7 | −5.0 | −2.2 | −4.1 | 2.8·10^5 | +12736 |
| 10^7 | −12.2 | −8.5 | −3.5 | −7.2 | 2.8·10^7 | +120.8 |
| 10^{13} | −25.8 | −19.0 | −7.5 | −16.7 | 2.8·10^{13} | +112.7 |
| 10^{70} | −156 | −121 | −47 | −108 | ≈ 1.7·10^{70} | +17.4 |
| 10^{100} | −225 | −175 | −68 | −157 | ≈ 1.3·10^{100} | −35.2 |

Readings:

* The D⁺(ii) consecutive-ratio claim fails at every n. The repaired envelope gives Σ/a_2 ≤ 1.008.
* D⁺(i): Σ/term_2 ≤ 1.015, against the text's "≤ 5".
* D\*(c): Σb_s/b_1 → 1 (1.0007 at n = 10^7), so s = 1 dominates. But the prefactor e^{κ_1} = e^{244} (c = 1) keeps η_c > 1
  until n ≈ 10^{85}. For c = 3, e^{κ_1} = e^{1924} and η_c < 1 needs n ≳ 10^{470}.
* With the sharper κ_1 = 4(1+Λ) + 2Λ of §6.2 these thresholds drop a lot, but they stay astronomical. The ε_n term alone
  needs n^{0.1} ≳ 80(6+20c)(ln n)², i.e. n ≳ 10^{80} for c = 1.
* For n ≤ 10^4 the D⁺ and D\* series diverge (γ > 1). The theorems are purely asymptotic, as the text says.

## 8. Computational falsification attempts

* `review_D_identity.py` → `results/review_D_identity.txt`: Theorem 5 / identity (1), 320/320 exact polynomial matches
  (two independent evaluators).
* `review_D_lemmas.py` → `results/review_D_lemmas.txt`. No violation was found:
  * Lemma F: 842 (graph, q, k) cases, max P(no isolated)/bound = 0.047.
  * Lemma Q (E_O = "O internally connected", 520 cases): max LHS/RHS = 1.000000000000. Equality is attained, e.g. |O| = 1
    with no internal edges, so the lemma is sharp.
  * Lemma T in exact rational arithmetic on K_s, s ≤ 40, 8 values of q: max ratio 0.0996. On random graphs: 0.073.
  * T-variant (κ = 1, 4, 44): max ratio 0.068.
  * Lemma M: 400 random instances × 13 values of p, by brute force over ω_LO, with random A/B/C labels, mixed free and
    K-attached clusters, and x glued or not glued into the giant. Max LHS/RHS = 0.10. The per-cluster comparison factor
    ≤ 2 + qe(C,O) holds (max 0.67 of the bound).
  * Note: a first floating-point version of the Lemma T check reported spurious ratios ≈ 10^{25}. The cause was catastrophic
    cancellation in P(K_k connected) = 1 − Σ…; the exact rational rerun shows no violation.
* `review_D_series.py` → `results/review_D_series.txt`: sympy confirmation of every exponent identity used, including the
  repaired a_s/a_2 formula, and the series table of §7.
* Existing exhaustive relocation data (`results/maxmin_summary*.log`, `results/maxmin/`): c = 2, n ≤ 12, all max→min moves
  strictly improving. c = 3, n = 10: all ≥ 0, with 4 ties at pendant moves. Negative max→min moves exist for c ≥ 4 at
  n = 9, 10 (58 at (10,5), 18,148 at (10,4)). This is consistent with D⁺/D\*, which need n ≫ c. No counterexample is in range.

## 9. Remaining gaps and caveats (none affects the asymptotic statements as corrected)

1. **Effective thresholds.** n_0'(c) and n_1(c) are effective but astronomical: ≈ 10^{80}–10^{85} for c = 1, with the
   Lemma F term ε_n binding next to e^{κ_1}. The finite range 13 ≤ n < n_1(c) is not covered for any c ≥ 2. Only c = 1 is
   settled for all n (Theorem 8).
2. **Text fixes needed in `dense_regime.md`** (not edited by this referee):
   * §5.1 Case (ii): replace the ratio sentence by the a_2-envelope (Repair 1).
   * §5.1 Case (i): "(1+o(1))" → explicit constant e^{(c+10)/10}.
   * §5.2: replace the last sentence of the Lemma M proof by the restricted-assignment argument (§6.2 (c)–(e)), and add the
     b_s/b_1 envelope for "dominated by s = 1".
   * §3 (ii): correct the q-power typo.
   * The status label "[proved]" for D\* is justified after these repairs. The author's caveat "checked only by its author"
     can now cite this review.
3. The constants in Lemma F's consequence and in (4) are slightly misquoted (17e vs 16e; n^{−n/40} vs n^{−n/32}). They are
   on the safe side and immaterial.
