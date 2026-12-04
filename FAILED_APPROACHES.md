# Failed approaches and rejected hypotheses

Each entry gives what was tried, why it fails, and the lesson. Counterexamples have exact certificates in `results/`.

## A. Refuted hypotheses (explicit counterexamples)

1. **Strict degree-balancing (H1s): every irregular G has a relocation with A(H) > A(G).** False.
   `GCQrUo` (n = 8, m = 12) and 5 graphs at (10,3) have M(G) = 0. The best relocation is a Whitney twist at a 2-separation, which
   preserves the cycle matroid and hence R(p) exactly, while making the graph cubic.
   *Lesson:* a strict local transformation theorem must assume 3-connectivity, or settle for "≥".
2. **Every pair works (H1'all): for every (h,ℓ) with deg h ≥ deg ℓ + 2 some x improves.** False: `G?Bc~o` (8,12).
3. **Averaging (H2): Σ_x [A(G−hx+ℓx) − A(G)] ≥ 0 for each fixed pair.** False: `G?`vRg` (8,12).
4. **Every x for max→min (H1'mmall).** False in the sparse case: (8,3) has 301 negative moves, e.g. `G?B@~s`.
   It holds at every computed pair with c = n−1−d ≤ 3.
5. **Coefficientwise dominance outside max→min.** ΔN_k can be negative (fewer spanning trees) while ΔA > 0.
   Example: n = 7, F = Ḡ = {01,02,12,13,23,26,45}, (h,ℓ,x) = (4,1,2), ΔN_6 = −5. So a proof via N_k-dominance cannot work for
   general relocations.

## B. Proof strategies that did not work

1. **Global comparison of G against an arbitrary regular graph (dense regime).** The irregularity gain is second order: in the critical
   window q ≈ ln n/n, Σ_v p^{deg v} − n p^d ≈ p^d q² D/2, so ∫ ≈ D (ln n)²/n⁴ relative to the main term. Structural differences between
   the complements F (which edges of F share endpoints) enter at relative order q·e_F(S), which is comparable or larger.
   *Fix used instead:* compare G with a *single relocation* G' (Theorem 5). There the structural terms cancel exactly, and only the
   local difference p^{b_x} − p^{a_x} survives.
   (Remark: when δ < 0.9n the gain is first order, ≈ n^{−0.9} relative, so a global comparison might work there. Theorem D\* handles this
   case via the relocation instead.)
2. **Janson's inequality for P(no isolated vertex).** The dependency graph of the isolation events is essentially complete in dense
   graphs. The correction term Δ_J ≈ μ² is Θ(1) in the window, so the bound is too weak.
3. **Chebyshev / Stein–Chen Poisson approximation.** The total-variation error is Σ_{uv∈E} p^{deg u+deg v−1} ≈ μ², which is Θ(1) in the
   window. Too coarse for a second-order comparison.
4. **Inclusion–exclusion over subsets of the complement:** R_{K_n−F} = p^{−|F|} Σ_{T⊆F} (−q)^{|T|} Φ_{λ(T)}. The terms alternate in sign
   with growing magnitude. No usable truncation was found.
5. **Coefficientwise injection for H7 (c = 2).** We tried to prove N_k(G') ≥ N_k(G) by injecting the connected spanning subgraphs of G
   into those of G' with a w↔y vertex-swap pairing, and also by switching arguments. Neither closed: the swap pairing does not give an
   injection. The detailed failure cases were not preserved. H7 remains SUPPORTED (n ≤ 10) but unproved.
6. **Using growth of |Δ(n,d)| as evidence for local transformations.** Rejected on methodological grounds (user instruction, and
   (8,3) shows why): a large global gap coexists with many locally *bad* moves (301 negative max→min moves at (8,3)).

## C. Errors made and corrected

1. **(7,4) optimum.** A search-engine summary said the complement of C7 is the UMRG. The primary source (Canale–Rela–Robledo–Romero,
   arXiv:2012.04738) and our computation both give the complement of C3 ∪ C4. *Lesson:* check primary texts.
   **Second-order error (found in review, 2026-12-03):** the lesson was applied to the wrong version. **v1** of arXiv:2012.04738
   *does* state the complement of C7 is the known 4-regular UMRG, citing Rela et al. 2019; only v2 and later sources list
   C3 ∪ C4. *Lesson:* record which version of a preprint was read.
2. **Entropy paper.** A subagent claimed it does not restate the AR conjecture. It does (Conjecture 1); verified directly.
3. **Theorem D, first draft.** The bound p^{−1} ≤ e^{2q} gave p^{n−λ−s−1} ≤ e^{−u(1−2(λ+s+1)/n)}, which fails for s near n/2.
   Fixed by splitting at q = 1/10.
4. **Theorem D\*, first draft.** It had (a) q² instead of q in the Regime II positive term, and (b) no accounting for O-components glued
   together, or glued into the giant, through low-degree clusters. Fixed by Lemma M.
5. **(8,4) attribution.** The log said max→min every-x fails at (8,4) for 111 graphs. That count came from the all-pairs run;
   max→min holds there.

## D. Sparse regime (fixed d): approaches that did not work

1. **Janson's inequality for the isolation + edge-pair family.** Its second-order term counts 3p^{2d−1} per edge. The true net
   (κ₂ − κ₃) is 2p^{2d−1}, so Janson is off by p^{2d−1} per edge. After integration the error is ≈ 1/(2n), larger than the penalty
   1/(dn) of a single deficient vertex. *Fix:* the MNPS cluster expansion to third order (Lemma C).
2. **Lemma W at d = 3.** The bound "non-edge-local clusters have weight ≥ 3d − 4" uses 4d − 8 ≥ 3d − 4. At d = 3 that is 4 < 5, and
   triangles give weight-5 clusters such as (I_w, J_uv). *Fix:* the defect-charging Lemma P.
3. **Excising short cycles at d = 3.** Removing the events near a short cycle costs Θ(p³) per excised vertex. That exceeds a 5-cycle's
   own penalty p⁵ and is comparable to a triangle's p³. With Θ(n) short cycles it destroys the comparison. *Fix:* keep everything and
   charge (Lemma P).
4. **Omitting 3-vertex-path events at d = 3.** In H they cancel against the edge-local terms (−3np⁵ + 3np⁵ = 0). Dropping them from G's
   family loses 3np⁵, which integrates to ≈ 1/n, three times the T = 1 penalty 1/(3n).

## E. Errors found in the independent review (2026-12-03)

Each item below was found by an independent adversarial referee agent, or by the review brief, and has been corrected. Nothing is
deleted from the original texts. Corrections are marked "corrected 2026-12-03" in place. Reports: `reports/review_*.md`. Summary:
`reports/INDEPENDENT_VERIFICATION.md`.

1. **False small-p consequence of Theorem 5** (`theory/relocation_identity.md`). Claimed: "if G − h − ℓ is connected and
   deg h ≥ deg ℓ + 2, then R_{G'} − R_G = p^{deg ℓ}(1 + O(p)) > 0". **DISPROVED.** For n = 8, m = 12,
   E = {02,05,06,07,13,14,23,34,24,45,56,67}, h = 0, ℓ = 1, x = 2, we get R_{G'} − R_G = −p(1−p)⁷(4p²+3p+1)(6p²+3p+1) < 0 on (0,1).
   Cause: G − h − ℓ is connected but has a bridge (45). Replaced by Proposition 5a, which adds the hypothesis
   λ(G−h−ℓ) ≥ deg ℓ − [hℓ∈E] + 1, with proof and an exhaustive check for n ≤ 7. No proof used the false claim; the referee
   confirmed this for the dense regime. *Lesson:* a statement about the leading term needs the whole expectation, including the
   disconnected configurations of H_0, not just the connected one.
2. **Wrong citation, Theorem S** (H-side expansion). Friedman 2008 was cited for the uniform simple d-regular model. The direct
   reference is Bordenave 2020 (Ann. Sci. ÉNS), Thm 1. The S₃ text had the same citation and was fixed too.
3. **Excision edge count, Theorem S.** The bound |E∖E_far| ≤ d|V∖V_far| was not justified for graphs of unbounded maximum degree.
   Fixed via Σ_{v∉V_far} deg v = d|V∖V_far|.
4. **Lemma W first-moment step, Lemma C's Ξ₀, log exponent (Theorem S).** These were exposition gaps and cosmetic constants:
   (ln n)³ → (ln n)^{3−3/d}. All are fixed.
5. **Charge counting in Lemma P (S₃).** "Bounded degree ⇒ bounded charges within distance r_0" is false in G, which may contain hubs of
   unbounded degree. Fixed by measuring all distances in G_far = G[V_far], which has maximum degree 3.
6. **Y_far bound (S₃).** The justification ignored the path count N, and 3n − N ≤ 60T is false: T = 1 with a tree-like N₂[D] gives
   108. Replaced by Lemma Y (3n − N ≤ 108T). The inequality used, with C = 60, still holds for p ≤ 0.9.
7. **False domination claim (S₃, Lemma P).** "A standard event can dominate a defect only when it has weight ≥ 4 (4-cycle with
   three boundary edges to one vertex)" is false in general. I_x can dominate a 5-cycle with x adjacent to three of its vertices.
   It was replaced by Lemma D, a one-step minimum-weight argument valid for |S_0| ≤ 6.
8. **"At most 3p⁵ per triangle" should read "exactly 3p⁵ per triangle of G_far"** (S₃). Harmless.
9. **Numerical check did not test the defined family (S₃).** `experiments/check_cubic_defects.py` reduces to a full antichain, also
   deleting dominated *standard* events, and caps |S| at (n−1)/2. Its P values are right, but it does not test the bookkeeping of
   𝓕*_G. `experiments/review_S3_irregular.py` does, on 80 irregular graphs.
10. **D⁺ Case (ii) series** (`theory/dense_regime.md` §5.1). Claimed: "the ratio of consecutive terms is ≤ 2eu e^{−0.39u} → 0".
    **False:** a_{s+1}/a_s = ((s+1)/s)·2eu·p^{0.9n−2s−3} > 1 for s ≳ 0.45n. Repaired by comparing every term with a_2:
    a_s/a_2 = (s/2)[2eu p^{0.9n−s−4}]^{s−2}. *Lesson:* a ratio test needs a bound uniform over the whole index range; when the
    base depends on s, compare with a fixed term.
11. **Lemma M proof (D\*).** The unrestricted union bound over parent assignments contains 2-cycles α(K) = C, α(C) = K, for which
    "independent events on distinct pairs" fails. Repaired by summing only over 2-cycle-free assignments, which contain the realised
    rooted-tree assignment. The statement was true, and checked numerically on 400 random instances.
12. **Asserted, not proved (D\*).** "The s-sum is dominated by s = 1" is now proved (b_s/b_1 envelope). The constant
    "(1+o(1))" in D⁺ Case (i) is now explicit, and a 1/q typo in Theorem D Case (ii) is fixed.
13. **Descriptive overstatement.** "Every regular maximizer is 3-connected" is false for d = 2 (C_n). The corrected statement is
    κ ≥ 3 for d ≥ 3 and λ = d always. κ < d occurs at (7,4) and (10,7).
14. **Literature framing of (7,4)** (second-order error; see §C.1). The C̄₇ claim *is* in print (Rela–Robledo–Romero 2019;
    arXiv:2012.04738v1 §3.6). The correct graph, the complement of C₃ ∪ C₄, was already listed in later literature. Our contribution
    is the refutation of the 2019 claim, not a new optimum.
15. **Novelty overstatements.** Corollary 7 (nested relocation) is classical "swing surgery" (Satyanarayana–Schoppmann–Suffel
    1992). d = 2 and d = n−2 are consequences of known UMRG results (Boesch–Li–Suffel 1991; Kelmans 1981). The Θ(1/n) heuristic
    follows from BKK's own product approximation. The exhaustive certification for 6 ≤ n ≤ 9 overlaps Rosenstock–Canale 2022.
