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
