# Dense regime: d = n − 1 − c with c fixed, n → ∞

Status legend: **[proved]**: complete proof below. **[sketch]**: argument given, but some steps still need a full
write-up. **[empirical]**: computational evidence only.

**Review status (2026-12-03).** An independent referee agent reviewed this file (`reports/review_dense.md`). Verdicts: Theorem D
**VERIFIED** (one typo). Theorems D⁺ and D\* **CORRECTED AND VERIFIED**. The corrections:
* D⁺ Case (ii): the consecutive-ratio claim was false and is replaced by comparison with a_2.
* D⁺ Case (i): explicit constants.
* Lemma M: the union bound had a 2-cycle gap and is replaced by the restricted-assignment argument.
* Regime II: the s = 1 dominance is now proved.
Each is applied below and marked "corrected 2026-12-03". Complete corrected proofs of D⁺ and D\* are in §§5–6 of the report.
"Verified" means checked by an independent referee agent, not by a human expert.

Conventions as in `relocation_identity.md`: p = edge failure probability, q = 1 − p. R_G(p) is all-terminal reliability.
A(G) = ∫_0^1 R_G. G ∈ 𝒢_{n,m} is connected and simple with m = n(n−1−c)/2, so the complement F = Ḡ has cn/2 edges, and G is
regular iff F is c-regular.

## 0. Main result

**Theorem D [proved; VERIFIED 2026-12-03].** Fix an integer c ≥ 1. There is an effective n_0(c) such that for every n ≥ n_0(c) with nc even, the
following holds. Let G ∈ 𝒢_{n,m} be irregular with Δ(Ḡ) ≤ c + n^{1/4}, i.e. min degree δ(G) ≥ n − 1 − c − n^{1/4}. Let h be a
vertex of maximum degree, ℓ a vertex of minimum degree, and x any vertex of N(h)∖N[ℓ]. Then G' = G − hx + ℓx satisfies
A(G') > A(G).

**Corollary D1 [proved].** For n ≥ n_0(c), every irregular G ∈ 𝒢_{n,m} with Δ(Ḡ) ≤ c + n^{1/4} satisfies A(G) < A*_reg(n, n−1−c).
So, on the class of graphs whose complement has max degree ≤ c + n^{1/4}, the **strong** conjecture holds for
d = n − 1 − c and all n ≥ n_0(c).

*Proof of D1.* Iterate Theorem D. The move G → G' stays in 𝒢_{n,m}: G' is connected because δ(G) > n/2 + 1 for large n, so
every pair of vertices has ≥ 2 common neighbours. It keeps the class: δ does not decrease, and h ends at degree ≥ d.
It lowers D = Σ(deg − d)² by 2(Δ − δ − 1) ≥ 2 and strictly increases A. After finitely many steps a regular graph H is
reached with A(H) > A(G). ∎

Scope. §5 extends this in two steps. Theorem D⁺ (proved) covers every irregular G with δ(G) ≥ 0.9n, and any x works.
Theorem D\* (proved, longer, see the caveats in §5) covers **all** irregular G, by choosing x of high degree when
δ < 0.9n. Corollary D\*1: for every fixed c ≥ 1, the strong conjecture holds for d = n − 1 − c and all n ≥ n_1(c).
Theorem 8 (`relocation_identity.md`) settles c = 1 for every n, uniformly in p.

## 1. The exact identity used

Fix h, ℓ, x as in Theorem D. Put W = V∖{h, ℓ}, w = n − 2, r = [hℓ ∈ E], and in G* = G − hx:

* A = N_G(h) ∩ W ∖ N(ℓ) ∖ {x} (h-private), B = N(ℓ) ∩ W ∖ N(h) (ℓ-private), C = N(h) ∩ N(ℓ) ∩ W.
* x ∉ A ∪ B ∪ C, |A ∪ C| = Δ − 1 − r, |B ∪ C| = δ − r, so |A| − |B| = Δ − δ − 1 ≥ 1.

Let H_0 be the random surviving subgraph of G[W]. For a component K of H_0 write a_K = |A∩K|, b_K = |B∩K|, c_K = |C∩K|, and let
K_x be the component containing x. Theorem 5 of `relocation_identity.md` reads

    ΔR := R_{G'} − R_G = q p^r E[Ψ],   Ψ = ∏_{K ≠ K_x} π_K · p^{c_x}(p^{b_x} − p^{a_x}),
    π_K = p^{a_K+c_K} + p^{b_K+c_K} − 2 p^{a_K+b_K+2c_K}  ∈ [0, 1].                                    (1)

(π_K is the probability that K is joined to exactly one of h, ℓ.) Two elementary facts:

* (F1) π_K ≤ 1 − p^{a_K+b_K+2c_K} ≤ 2q|K|, and |p^{c}(p^{b} − p^{a})| ≤ 1 − p^{|a−b|} ≤ q·max(a,b).
* (F2) If Ψ < 0 then b_x > a_x. Since |A| ≥ |B| + 1, this forces |A ∖ K_x| ≥ |B ∖ K_x| + 2 ≥ 2. In particular, at least two
  h-private vertices lie outside K_x.

**Positive part.** When H_0 is connected, K_x = W and Ψ = p^{|C|}(p^{|B|} − p^{|A|}) ≥ q p^{δ−r}. So

    ΔR ≥ Pos(p) − Neg(p),   Pos := q² p^{δ} P(H_0 connected),   Neg := q p^r E[|Ψ| 1{Ψ<0}].          (2)

## 2. Three lemmas

**Lemma F (fragmentation) [proved].** For every graph on n vertices, every integer 1 ≤ k ≤ n, and every p with 2ekq ≤ 1:
R(p) ≤ P(no isolated vertex) ≤ (1 − p^{n−1})^{k/2} + (2ekq)^{k/4}.

*Proof.* Fix a k-set I. Let X be the number of surviving edges inside I. Then X ~ Bin(e(I), q) with e(I) ≤ k²/2, so
P(X ≥ k/4) ≤ C(e(I), ⌈k/4⌉) q^{⌈k/4⌉} ≤ (2ekq)^{k/4}. If X < k/4, more than k/2 vertices of I have no surviving edge inside I.
Each must then have a surviving edge to V∖I. These edge sets are disjoint and independent of the edges inside I, and each
event has probability ≤ 1 − p^{n−1}. ∎

*Consequence (fragmented regime).* Let q_− := ln n/(2n) and k = ⌊n/(4e ln n)⌋. Then 2ekq ≤ 1/4 for q ≤ q_−, and
p^{n−1} ≥ e^{−qn−q²n} ≥ n^{−1/2}/2. So for every graph on n vertices and every p with q ≤ q_−,
R(p) ≤ exp(−n^{1/2}/(17e ln n)) + 4^{−k/4} ≤ 2exp(−n^{1/3}) for n large. Since R is decreasing in p:

    ∫_{q ≤ q_−} |ΔR| dp ≤ ∫_{q ≤ q_−} (R_G + R_{G'}) dp ≤ 4 exp(−n^{1/3}).                              (3)

**Lemma Q (ratio bound for a separated set) [proved].** Let O ⊂ W and let E_O be an event depending only on edges inside O.
Then

    P(H_0[W∖O] connected, all O–(W∖O) edges fail, E_O) ≤ P(H_0 connected) · ∏_{v∈O} τ_v · P(E_O),
    τ_v := p^{e(v,W∖O)} / (1 − p^{e(v,W∖O)}).

*Proof.* The left side equals P(H_0[W∖O] conn) · p^{e(O,W∖O)} · P(E_O), because the three events depend on disjoint edge sets.
Also, P(H_0 conn) ≥ P(H_0[W∖O] conn) · ∏_{v∈O}(1 − p^{e(v,W∖O)}): it is enough that W∖O is internally connected and every v ∈ O
keeps an edge to W∖O, and these events again use disjoint edge sets. Finally, e(O,W∖O) = Σ_{v∈O} e(v,W∖O). ∎

**Lemma T (cluster sum) [proved].** For any graph on s vertices and any q: E[∏_{K component} 2q|K|] ≤ e^{s+2} s! q^s.

*Proof.* A partition 𝒫 of the vertex set is the component partition only if every part is internally connected. These are
independent events, and P(K connected) ≤ |K|^{|K|−2} q^{|K|−1} (union bound over Cayley's spanning trees). So the expectation
is at most Σ_𝒫 ∏_{K∈𝒫} 2|K|^{|K|−1} q^{|K|} = q^s s! [t^s] exp(2T(t)), where T(t) = Σ_k k^{k−1}t^k/k! is the tree function.
T converges at t_0 = 1/e with T(1/e) = 1. Hence [t^s] exp(2T) ≤ e^{2}·e^{s}. ∎

## 3. Proof of Theorem D

Let λ := c + 3 + n^{1/4}. For v ∈ W and any O ⊂ W with |O| = s and v ∈ O:
e(v, W∖O) ≥ deg_G(v) − 2 − (s−1) ≥ n − λ − s. Also |A| ≤ n − 1 − δ ≤ c + n^{1/4} ≤ λ.

**Good regime q ≥ q_−.** Write u := qn ≥ (ln n)/2. For q ≤ 1/10, −ln p ≤ q(1+q) ≤ 1.1q. For s < w/2 and λ ≤ n/10
this gives p^{n−λ−s−1} ≤ e^{−u + 1.1u(λ+s+1)/n} ≤ e^{−u(0.45 − 1.1λ/n)} ≤ e^{−u/3} ≤ n^{−1/6}, hence τ_v ≤ 2p^{n−λ−s}.
For q > 1/10, p^{n−λ−s−1} ≤ 0.9^{n/3}, and every bound below holds with room to spare. Set

    β := sup_{s < w/2} 2e·nq·p^{n−λ−s−1} ≤ max(2e·u e^{−u/3}, 2e n 0.9^{n/3}) ≤ e (ln n) n^{−1/6}
    (n large; u e^{−u/3} decreases for u ≥ 3).

The identity (1) was also checked symbolically by brute force over all H_0, against exact R-polynomials, on 12 random
graphs (n = 6, 7), including cases where G' is disconnected. All 12 agree.

*No giant.* If no component of H_0 has more than w/2 vertices, components can be grouped into a set U with w/4 ≤ |U| ≤ 3w/4
whose boundary edges all fail. Each vertex of U has ≥ (w − λ) − 3w/4 neighbours outside U, so

    P(no giant) ≤ 2^w p^{(w/4)(w/4−λ)} ≤ 2^n n^{−n/40}   for q ≥ q_− and n large.                         (4)

*Giant K_g present.* Put O := W ∖ K_g, so |O| = s < w/2.

(i) x ∈ K_g, i.e. K_x = K_g. By (F2), Ψ < 0 needs |O ∩ A| ≥ 2. On such configurations
|Ψ| ≤ ∏_{K⊆O} π_K · p^{c_x+a_x} ≤ ∏_{K⊆O} 2q|K| · p^{Δ−1−r−s}, using (F1) and c_x + a_x ≥ |A∪C| − s.
Apply Lemma Q (for O fixed) and Lemma T (inside O), then sum over the ≤ λ² n^{s−2}/(s−2)! sets O with |O| = s and
|O ∩ A| ≥ 2. This gives

    Neg_i / Pos ≤ Σ_{s≥2} λ² n^{s−2}/(s−2)! · (2p^{n−λ−s})^s · e^{s+2} s! q^{s−1} p^{Δ−δ−1−s}
               ≤ (e² λ² /(n² q)) Σ_{s≥2} s(s−1) β^s ≤ 4e² λ² β² /(n u) = O(n^{−5/6} ln n).

(ii) x ∉ K_g. Then Ψ < 0 needs b_x ≥ 1, so x ∈ O and s ≥ 2. Here π_{K_g} ≤ 2p^{min(s_g, t_g)} ≤ 2p^{δ−r−s}, because K_g contains
≥ (δ − r) − s vertices of B ∪ C and ≥ (Δ − 1 − r) − s ≥ (δ − r) − s vertices of A ∪ C. With (F1) for K_x and for the other components
inside O,

    Neg_ii / Pos ≤ Σ_{s≥2} n^{s−1}/(s−1)! · (2p^{n−λ−s})^s · 2p^{δ−s} · e^{s+2} s! q^{s−1} / p^{δ}
                ≤ (2e²/(nq)) Σ_{s≥2} s β^s ≤ 8e² β² / u = O(n^{−1/3} ln n).

Hence, for all p with q ≥ q_−, Neg(p) ≤ η_n Pos(p) + q·P(no giant), where η_n → 0 uniformly over the class.

**Lower bound for ∫ Pos.** For q ∈ [3 ln n/n, 4 ln n/n], P(H_0 disconnected) ≤ Σ_{1≤s≤w/2} (n p^{n−λ−s−1})^s ≤ 1/2.
Indeed n p^{2n/3} ≤ n^{−1+o(1)} for s ≤ n/3, and the terms with s > n/3 are ≤ p^{n²/7}. So

    ∫_{q≥q_−} Pos ≥ ∫_{3ln n/n}^{4ln n/n} q² p^{n} / 2 dq ≥ 4 (ln n)³ n^{−7}   (n large).

**Conclusion.** By (2), (3) and (4):
A(G') − A(G) = ∫ΔR ≥ (1 − η_n)∫_{q≥q_−}Pos − 2^n n^{−n/40} − 4e^{−n^{1/3}} > 0 for n ≥ n_0(c). Every bound used depends
only on n and c, uniformly over the class and over the choice of h, ℓ, x. ∎

*Remarks.* (a) The constants make n_0(c) effective but astronomically large (≈ 10^{13} from the β² bound). For c = 2 the
gap is not closed by computation, which stops at n = 12; see §4. (b) The proof shows where AR prefers regularity:
in the critical window q ≈ ln n/n, the relocation lowers the isolation probability of the min-degree vertex,
a gain ≈ q² p^{δ}. Every competing configuration needs two further vertices to be separated, which costs
≈ (nq p^{n})² ≪ 1. Integrated, the gain is of order (ln n)²/n⁴ per move, but it dominates.

## 4. Data on the same moves at small n [empirical]

`experiments/maxmin_all_x.py`, exact big-integer arithmetic:

* c = 1 (n = 8) and c = 2 (n = 6, 7, 8, 9): every max→min move with every x is strictly improving, and even coefficientwise
  dominant (ΔN_k ≥ 0 ∀k). This is hypothesis H7.
* c = 3: at n = 8 (d = 4) every max→min move with every x is non-negative (14,501 moves, 9 ties); 102 moves are not coefficientwise
  dominant. At n = 10 (d = 6): all 1,780,610 max→min moves are ≥ 0. The 4 ties are pendant-edge (bridge) moves with x of degree 1,
  which D\* (x of high degree) excludes. 162 moves are not coefficientwise dominant.
  Over *all* pairs (h, ℓ) with deg h ≥ deg ℓ + 2, 111 of the 1284 graphs at (8,4) have some bad x, e.g. `G?bn^w`, where ℓ has degree 4 but δ = 1.
* c = 4, n = 8 (d = 3): 301 negative max→min moves (e.g. `G?B@~s`). This is consistent with D⁺ needing n large relative to c.
* (10,7) (c = 2): all 40,447 max→min moves strictly improving and coefficientwise dominant. (12,9) (c = 2): all 671,086 max→min moves over 39,233 irregular graphs are strictly improving and coefficientwise dominant.

## 5. All irregular graphs: Theorems D⁺ and D\*

Two thresholds change from §3. The fragmented regime becomes q ≤ q_− := 0.9 ln n/n, and u := qn ≥ 0.9 ln n on the
complementary good regime. Lemma F with k = ⌊n/(7.2e ln n)⌋ gives 2ekq ≤ 1/4 and p^{n−1} ≥ n^{−0.9}/2. So for every graph,
R ≤ exp(−n^{0.1}/(80 ln n)) + 4^{−k/4} on q ≤ q_−. That is super-polynomially small, and (3) holds in this form.
Call a vertex **high** if deg ≥ 0.9n and **low** otherwise. Σ_v (n−1−deg v) = cn, so for n ≥ 100c + 10 there are ≤ 10c
low vertices. For q ≤ 1/10, −ln p ≤ 1.1q. For q > 1/10, every bound below holds with exponential room, and this is not
repeated.

### 5.1 Theorem D⁺ (Regime I: δ ≥ 0.9n) [proved; CORRECTED AND VERIFIED 2026-12-03]

**Theorem D⁺.** Fix c ≥ 1. For n ≥ n_0'(c), every irregular G ∈ 𝒢_{n,m} with δ(G) ≥ 0.9n satisfies A(G − hx + ℓx) > A(G).
This holds for every h of maximum degree, every ℓ of minimum degree, and every x ∈ N(h)∖N[ℓ].
**Corollary D⁺1.** For n ≥ n_0'(c), the strong conjecture holds on the class {δ(G) ≥ 0.9n}: every irregular member has
A(G) < A*_reg. The class is closed under max→min relocations, because δ never decreases. Theorem D is the special case
δ ≥ n − 1 − c − n^{1/4}.

*Proof.* The skeleton of §3 is unchanged. Only the uniform weight τ_v ≤ 2p^{n−λ−s} is replaced by per-vertex weights.
For O ⊂ W with |O| = s < w/2 and v ∈ O: e(v, W∖O) ≥ deg v − s − 1 ≥ 0.4n − 1, so p^{e} ≤ 1/2 and
τ_v ≤ t_v(s) := 2p^{deg v − s − 1}. Put T(s) := Σ_{v∈W} t_v(s) ≤ 2μp^{−s−1} with μ := Σ_v p^{deg v} ≤ n p^{0.9n}.
Put T_A(s) := Σ_{y∈A} t_y(s) ≤ 2|A|p^{δ−s−1}. Also |A| ≤ K := n − 1 − δ ≤ 0.1n, and Δ ≥ n − 1 − c.

*Case (i)* (x in the giant, |O ∩ A| ≥ 2). The sets O of size s with |O∩A| ≥ 2 satisfy
Σ_O ∏_{v∈O} t_v ≤ (T_A²/2)·T^{s−2}/(s−2)!. Each such monomial appears with coefficient ≥ 1, and all terms are ≥ 0. With Lemma T:

    Neg_i/Pos ≤ Σ_{s≥2} p^{Δ−δ−1−s} q^{s−1} e^{s+2} (s(s−1)/2) T_A² T^{s−2}
             ≤ Σ_{s≥2} 2e⁴ q|A|² s(s−1) (2eqμ)^{s−2} p^{Δ+δ−1−2s−s²}.

The s = 2 term is 4e⁴ q|A|² p^{Δ+δ−9} ≤ 4e⁴ q K² p^{2n−K−c−10} ≤ 0.036e^{4+(c+10)/10} (ln n) n^{−0.704} for q ≤ 1/10
(corrected 2026-12-03: the factor "(1+o(1))" is the explicit constant e^{(c+10)/10}, from (E1)–(E2) of the report, §5),
using u ≥ 0.9 ln n, p^{−K} ≤ e^{0.106u}, and the fact that u e^{−1.894u} decreases. Every term is compared with the s = 2 term,
never with its predecessor: term_s/term_2 = (s(s−1)/2)·γ_s^{s−2}, with γ_s := 2eqμ p^{−(s+4)} ≤ 2eu p^{0.4n−4} ≤ 2eu e^{−0.39u}
≤ γ_n := 1.8e(ln n)n^{−0.351} → 0, uniformly over s < w/2 and q ≥ q_−. So the whole sum is ≤ term_2/(1−γ_n)³.

*Case (ii)* (x ∉ giant, so x ∈ O and s ≥ 2). As in §3, q p^r|Ψ| ≤ 2q p^{δ−s} ∏_{K⊆O} 2q|K|, and
Σ_{O∋x} ∏ t_v ≤ t_x T^{s−1}/(s−1)!. So

    Neg_ii/Pos ≤ Σ_{s≥2} (2e²s/(nq)) (2e nq p^{0.9n−s−2})^s,

whose s = 2 term is a_2 ≤ 16e^{4.8}(0.9 ln n) n^{−1.62} for q ≤ 1/10, and ≤ 16e⁴n·0.9^{1.8n−8} for q > 1/10.

**Corrected 2026-12-03.** The original text said "the ratio of consecutive terms is ≤ 2eu e^{−0.39u} → 0". **This is false.**
With a_s := (2e²s/u)(2eu p^{0.9n−s−2})^s one has a_{s+1}/a_s = ((s+1)/s)·2eu·p^{0.9n−2s−3}. The exponent is negative for
s > 0.45n − 1.5, so the ratio exceeds 1 on the upper part of the range s < w/2, and numerically already for s ≥ 0.17n at n = 10³.
The conclusion survives, because every term is compared with a_2 instead. Since s(0.9n−s−2) − 2(0.9n−4) = (s−2)(0.9n−s−4),

    a_s / a_2 = (s/2) · [2eu p^{0.9n−s−4}]^{s−2},

and for 2 ≤ s < n/2 the bracket is ≤ γ := 2eu p^{0.4n−4} ≤ 2eu e^{−0.39u} ≤ γ_n = 1.8e(ln n)n^{−0.351} (n ≥ 400, u ≥ 0.9 ln n).
Hence Σ_s a_s ≤ a_2 Σ_{s≥2}(s/2)γ_n^{s−2} ≤ a_2/(1−γ_n)² = O(n^{−1.6} ln n). The identity is checked with sympy, and the full sums
over all s < w/2 and all q are evaluated numerically: Σa_s/a_2 ≤ 1.008 (`experiments/review_D_series.py`).

*No giant.* Every vertex of W has ≥ 0.9n − 2 neighbours in W. A union U of components with w/4 ≤ |U| ≤ 3w/4 has each
vertex with ≥ 0.14n neighbours outside U. So P(no giant) ≤ 2^n p^{(n/4−1)·0.14n} ≤ 2^n n^{−0.03n}.

*Lower bound.* For q ∈ [3ln n/n, 4ln n/n], P(H_0 disconnected) ≤ Σ_{s≤n/3}(n p^{0.57n−2})^s + 2^n p^{(n/3)(0.4n−2)} ≤ 1/2.
So ∫Pos ≥ 4(ln n)³ n^{−7} as in §3.

*Conclusion.* ∫ΔR ≥ (1 − O(n^{−0.7} ln n))∫Pos − 2^n n^{−0.03n} − exp(−n^{0.1}/(80 ln n)) > 0. ∎

### 5.2 Theorem D\* (all irregular graphs) [proved; new and long, see caveats]

**Theorem D\*.** Fix c ≥ 1. For n ≥ n_1(c) with nc even, every irregular G ∈ 𝒢_{n,m} has a max→min relocation
G' = G − hx + ℓx with A(G') > A(G). If δ ≥ 0.9n, any x ∈ N(h)∖N[ℓ] works (D⁺). Otherwise any **high**
x ∈ N(h)∖N[ℓ] works, and one exists.

**Corollary D\*1 (strong conjecture for fixed co-degree).** For every fixed c ≥ 1 and n ≥ n_1(c) with nc even, every
AR-maximizer in 𝒢_{n, n(n−1−c)/2} is (n−1−c)-regular. Hence Δ(n, n−1−c) < 0.

*Proof of D\*1.* Iterate D\*. G' is simple because x ∉ N(ℓ). G' is connected: in G − hx, h and x keep a common neighbour,
since deg h + deg x ≥ (n−1−c) + 0.9n > n. Irregularity gives Δ ≥ d + 1 and δ ≤ d − 1, so D = Σ(deg − d)² drops by
2(Δ − δ − 1) ≥ 2. Each step strictly increases A, and the iteration ends at a regular graph. ∎

*Proof of D\* when δ < 0.9n (Regime II).* Now ℓ is low. Let L' be the set of low vertices in W (|L'| ≤ 10c), and
W_H := W ∖ L'. Then |N(h)∖N[ℓ]| ≥ Δ − δ ≥ 0.1n − c − 1 > 10c, so a high x ∈ N(h)∖N[ℓ] exists; fix one. Then x ∈ W_H.
Split the edges of G[W] into σ (inside W_H) and ω (all edges touching L'). These are independent. Inside ω, a
**cluster** is a component of the surviving graph on L'. A cluster is **unattached** if it has no surviving edge to W_H.
Unattached clusters are exactly the components of H_0 consisting only of low vertices that never meet W_H. Define
Φ_low(ω) := ∏_{unattached clusters C} π_C and Φ := E[Φ_low]. Φ_low depends on ω alone, so it is the same function in
every configuration below.

*Positive part.* On {H_0[W_H] connected} =: 𝒞, K_x contains W_H, every other component is an unattached cluster,
a_x ≥ |A| − 10c and b_x ≤ |B|. Hence a_x − b_x ≥ Δ − δ − 1 − 10c ≥ 0.05n, and Ψ ≥ Φ_low · p^{δ−r}(1 − p^{0.05n}) ≥ 0. So

    E[Ψ1_𝒞] ≥ Pos_II/(q p^r),   Pos_II := q p^{δ}(1 − p^{0.05n}) P(𝒞) Φ.

*Lower bound for ∫Pos_II.* Consider the components C_j of G[L']. If C_j has a G-edge to W_H, take the event that a
spanning tree of C_j and one such edge survive (prob ≥ q^{|C_j|}); then C_j is attached. Otherwise, by connectivity of G,
C_j has G-neighbours only in {h, ℓ}. A spanning tree surviving (prob ≥ q^{|C_j|−1}) then makes C_j an unattached cluster,
and π_{C_j} ≥ q p^{|C_j|}. The edge sets are disjoint, so Φ ≥ (q p^{10c})^{20c}. On q ∈ [3ln n/n, 4ln n/n] we have
P(𝒞) ≥ 1/2 (W_H has internal min degree ≥ 0.9n − 10c − 2) and 1 − p^{0.05n} ≥ 1/2. Hence ∫Pos_II ≥ n^{−6−20c−o(1)}.
This is only polynomially small, while every absolute error term below is super-polynomially small.

*Negative configurations,* outside 𝒞:
(a) H_0[W_H] has no component larger than |W_H|/2. Each vertex of W_H has ≥ 0.14n σ-neighbours outside any balanced U,
so the probability is ≤ 2^n n^{−0.03n}.
(b) The giant K_g' of H_0[W_H] contains x. Let O := W_H ∖ K_g' and s := |O|. Then a_x ≥ |A| − 10c − s and b_x ≤ |B|, so Ψ < 0
forces s > Δ − δ − 1 − 10c ≥ 0.09n. The probability is ≤ Σ_{s≥0.09n} C(n,s) p^{s(0.4n−10c−2)} ≤ 2(31 n^{−0.35})^{0.09n}.
(c) x ∈ O. This is the only case where a ratio bound against Pos_II is needed. Fix O ∋ x and the σ-edges inside O, with
components 𝒦 = {K_1, …, K_j} of σ[O]. Also fix the ω-edges inside L' and from L' to K_g'. This fixes the clusters, and
which of them are **K-attached** (they join the giant component K_g of H_0) or **free**.
The only remaining randomness is ω_LO, the edges between L' and O.
Every free cluster C has a random set 𝒦_C ⊆ 𝒦 of O-components it touches. P(C touches K) = 1 − p^{e(C,K)} ≤ 10c·q|K|,
and these events are independent over the pairs (C,K). The components of H_0 meeting O are the sets M obtained by gluing
O-components through touching free clusters. Bounds:
* π_{K_g} ≤ 2p^{δ−r−s−10c}, since K_g contains ≥ |B∪C| − s − 10c vertices of B∪C and as many of A∪C.
* π_M ≤ min(1, 2q|M|) and |f_x| ≤ min(1, q|M_x|).
* |M| ≤ (1+10c)·Σ_{K⊆M}|K| ≤ (1+10c)·∏_{K⊆M} 2|K|.

**Lemma M (gluing bookkeeping).** With everything except ω_LO fixed,

    E_{ω_LO}[ Φ_low · ∏_{M} π_M (with |f_x| for M_x) ] ≤ ∏_{K∈𝒦} κ_1 q|K|² · ∏_{C free} [ p^{e(C,O)}π_C + Σ_{K∈𝒦}(1 − p^{e(C,K)}) ],

where κ_1 := 4(1+10c) + 200c².

(A K-attached cluster can also touch O-components and glue them into the giant, possibly including x's. Such glued
O-components get no π-factor; they are charged to the touch event instead. If x is glued in, the giant becomes K_x, and
|f_x| ≤ p^{c_x+min(a_x,b_x)} ≤ p^{δ−r−s−10c} replaces π_{K_g}, so the giant's bound below is unchanged.)

*Proof.* In each M with t ≥ 2 O-components, the bipartite touch graph between clusters and O-components is connected.
Choose a spanning tree rooted at one O-component of M. Give each other O-component its parent cluster, and each cluster in M
its parent O-component. O-components glued into the giant form a tree rooted at the giant. There each O-component
gets a parent cluster, free or K-attached, and each free cluster gets a parent O-component.
The giant needs no q-factor. Bound π_M by 2(1+10c)q·∏2|K|. The root then carries 4(1+10c)q|K|, and each child K carries 2|K|
times the indicator that its parent cluster touches it. Union-bound over all assignments: each K is a root, or a child of
one of ≤ 10c clusters; each free C is untouched (factor p^{e(C,O)}π_C), or touched with a chosen parent K (indicator of
touching K). ~~Every term of the resulting sum is a product of indicators of events on distinct (C,K) pairs, which are
independent, or of contradictory events, which have probability 0.~~

**Corrected 2026-12-03 (gap found in review).** The struck sentence is false for the unrestricted union bound: it contains
assignments with α(K) = C and α(C) = K. There both factors are the same indicator 1{T_{CK}}, with expectation P(T_{CK}), not
P(T_{CK})², and the factorisation fails. Repair: sum only over the set 𝒜 of assignments with **no such 2-cycle**. The realised
assignment comes from a rooted spanning tree, so it lies in 𝒜, and the domination by Σ_{α∈𝒜} X_α is still valid. For α ∈ 𝒜, the
pairs (α(K),K) are distinct, the pairs (C,α(C)) are distinct, and no pair lies in both families. A cluster C with α(C) = U that is
also some K's parent gives U_C ∩ T_{CK} = ∅ and contributes 0. Otherwise all events in X_α use pairwise disjoint edge sets, so
E X_α equals the product of the probabilities. Finally Σ_{α∈𝒜} ≤ Σ_{all α} of these products, and the unrestricted sum
factorises over K and over C. That gives the bound, because 2|K|·10cq|K| ≤ 20c q|K|². ∎ The full write-up is in
`reports/review_dense.md` §6.2. The proof in fact gives the smaller constant κ_1 = 4(1+Λ) + 2Λ.

The positive configuration has the same law of ω. In it, a free cluster is unattached iff it touches no vertex of O, so
E_{ω_LO}[Φ_low] = ∏_{C free}[p^{e(C,O)}π_C + 1 − p^{e(C,O)}]. Also 1 − p^{e} ≥ min(1, qe)/2 and
Σ_K(1 − p^{e(C,K)}) ≤ q e(C,O) ≤ 10c u. So each free cluster costs a factor ≤ 3 + 20cu, and there are ≤ 10c of them.
Average over the fixed parts of ω. Then apply Lemma Q inside W_H, relative to P(𝒞), with
τ_v ≤ t_v := 2p^{0.9n−10c−s−1}, and the variant of Lemma T for weights κ_1 q|K|²: since k^k/k! ≤ e^k, evaluating at
t = 1/(2e) gives E[∏ κ_1 q|K|²] ≤ e^{κ_1}(2e)^s s! q^s. This yields

    Neg_c / Pos_II ≤ (2e^{κ_1}(3+20cu)^{10c} p^{−10c} / (1 − p^{0.05n})) · (1/n) Σ_{s≥1} s (4eu p^{0.9n−10c−s−2})^s
                   = O_c( (ln n)^{10c+1} n^{−1.8} )   uniformly in q ≥ q_−.

The bound holds because u^{10c+1} e^{−0.9u} decreases for large u and the s-sum is dominated by s = 1. For q > 1/10 the
factor p^{0.9n} is exponentially small. *(Proof of the s = 1 dominance, added 2026-12-03; it was previously only asserted.)*
With b_s := s(4eu p^{N−s})^s and N := 0.9n − 10c − 2: b_s/b_1 = s[4eu p^{N−s−1}]^{s−1}, and N − s − 1 ≥ 0.4n − 10c − 3 for
s < n/2. So b_s ≤ b_1 sγ_c^{s−1} with γ_c := 4eu p^{0.4n−10c−3} ≤ 3.6e(ln n)n^{−0.351}, and Σb_s ≤ b_1/(1−γ_c)².

*Conclusion (Regime II).* ΔR ≥ (1 − O_c(n^{−1.8}(ln n)^{10c+1}))Pos_II − q·[(a) + (b)] on q ≥ q_−. Integrate and use the
fragmented-regime bound: ∫ΔR ≥ (1/2)n^{−6−20c−o(1)} − (super-polynomially small) > 0 for n ≥ n_1(c). ∎

*Caveats.* (1) n_0'(c) and n_1(c) are effective but astronomically large, and were not optimised. (2) This is a new proof. It was refereed independently on 2026-12-03 (`reports/review_dense.md`), with the corrections
marked above. The thresholds are ≈ 10^{80}–10^{85} for c = 1 with the present constants. A human expert check is still
advisable before any external claim. The identity (1) underneath it is proved in `relocation_identity.md` and was checked symbolically (§3).
(3) Nothing here touches fixed d. The sparse regime is treated separately in `sparse_regime.md` (Theorem S, d ≥ 4).
(4) Exhaustive computation covers c = 2 up to n = 12, both for the maximizer and for H7 (all moves coefficientwise dominant). The range 13 ≤ n < n_1(c) is open for every c ≥ 2.
