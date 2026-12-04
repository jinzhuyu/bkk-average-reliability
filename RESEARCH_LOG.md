# Research log (chronological)

## 2026-12-02/03 — Session 1

### Environment
* Windows 10, 8 logical cores, 16 GB RAM. MSYS2 mingw64 g++ 15.2, Python 3.10 (networkx 3.4.2, sympy 1.13, numpy, scipy).
* Toolchain note: in Git-Bash, `/c/msys64/mingw64/bin` must come first in PATH (another gcc runtime DLL set on
  PATH breaks `cc1`). Use `./build.sh`. Use `/c/Python310/python` explicitly (an msys Python 3.14 without networkx
  shadows it once msys is on PATH).
* nauty 2.9.3 downloaded with the user's approval from users.cecs.anu.edu.au/~bdm/nauty (nauty2_9_3.tar.gz,
  5.5 MB). Configured with MSYS sh, built with mingw32-make (`shortg` fails on Windows and is not needed).
  Binaries are in `third_party/bin`. Sanity check: `geng -c 10` gives 11,716,571 graphs (OEIS A001349).

### Literature (Phase I, partial)
* Read BKK 2024 in full (TU Delft open-access PDF). Conjecture in §6. Evidence: n=12, m=18 census, min degree 2,
  2,189,608 graphs. The best AR is unique, 0.350925 (cubic). The first 28 graphs are cubic, and the best non-cubic
  graph has AR 0.34121 and girth 5.
* Kolokolnikov, Entropy 26 (2024) 1014: about **algebraic connectivity**. Semi-regular random graphs beat regular
  ones for d ≤ 7. Its Conjecture 1 ("the most reliable graph is d-regular") is supported only by a 500-vertex
  edge-deletion simulation. Treat it as motivation only.
* Searches: no publication found that proves or disproves the BKK conjecture. Related:
  Landgren–Steif arXiv:2407.20217 (optimal graphs for m−n ≤ 3; correction to the K_{3,3} theorem);
  Romero–Safe arXiv:2303.00813 (UMRG nonexistence, corank 5);
  Rosenstock–Canale arXiv:2212.03912 (Boesch conjecture counterexample);
  Brand–Cohen–Haber–Barzel arXiv:2603.01256 (most reliable graphs as p→0; cubic UMRG candidates for m−n ≤ 19).
  A deeper read of 2603.01256 and a search for works citing net.22215 are pending.
* Scope (simple vs multigraph): see PROOF_STATUS.md §1. Simple graphs are the default.

### Exact evaluators (Phase II/III)
* `src/arel.cpp` has four exact routines for the connected-spanning-subgraph vector N:
  frontier/partition DP (`fdp`), vertex-subset recursion in exact int128 (`vsr`), the same recursion mod 2^61−1
  (`vsrm`, exact because N_k < C(m,k) < 2^61−1 for m ≤ 60), and brute force (`bf`, m ≤ 26).
  `auto` picks vsrm when the greedy vertex order has max frontier > 6, otherwise fdp.
* `src/arpy.py` is an independent Python implementation: multigraph deletion–contraction with memoization,
  brute force, and exact Fractions.
* `tests/test_validation.py` passes. It checks closed forms (trees 1/n, cycles 2/(n+1), the BKK crown-graph formula
  (2.12)), the C-form, exact integration of the q-basis polynomial (sympy), the exact edge-deletion expectation over
  all m! orders, Kirchhoff tree counts, and cross-method N-vector equality on 322 graphs.
  Also: all connected graphs with n ≤ 8 (11,117 graphs) give identical N from fdp, vsr and brute force (m ≤ 22).
* Speed (n=10, m=15): fdp ≈ 70 µs/graph, vsrm ≈ 125 µs/graph. For dense n=10, m=35: vsrm ≈ 0.33 ms, fdp ≈ 6 ms.

### Exhaustive scans (Milestone 1, in progress)
`experiments/run_exhaustive.py N D` runs geng res/mod parts in parallel into `arel scan`. Leading candidates are
recomputed by `vsr` (independent algorithm) and certified with exact Fractions. Output goes to
`results/exhaustive/n{N}_m{M}.json`, with one-line summaries in `results/exhaustive/summary.log`.
Results so far: Δ < 0 (regular strictly best, unique regular maximizer, unique best irregular) for
(6,3), (6,4), (7,4), (8,3), (8,4), (8,5), (8,6), (9,4), (9,6), (10,3), (10,4), (10,7), (10,8).
Running: (10,5), (10,6), (11,8), (12,9), (12,10), (12,3).

### User corrections received 2026-12-03
Conjecture formula fixed (RESEARCH_SPEC.md). Milestone 1 has priority. Use an existing Tutte implementation as an
independent check: networkx 3.4.2 `tutte_polynomial` is already installed and is used; SageMath and HPR `tutte`
are not installed. Paused until Milestone 1 is done: the degree-balancing relocation hypothesis (Strategy A).

### 2026-12-03 — Relocation test (Strategy A), first results
* `arel reloc` enumerates, for each irregular G, every H = G − e + f (e ∈ E, f ∉ E, H connected and simple,
  D(H) < D(G), D = Σ(deg−d)²). It reports M(G) = max_H A(H) − A(G). The sign is exact (u128 integers S = A·(m+1)!) when m ≤ 33.
* n ≤ 8, all pairs with integer d (m = 4,5,6,8,9,12,14,16,20,24): **M(G) ≥ 0 for every irregular graph**, and every graph
  has a feasible relocation. There is exactly one graph with M(G) = 0 and no strict improvement: `GCQrUo` (n=8, m=12,
  degrees 2,3⁶,4).
* Mechanism: {2,7} is a 2-vertex separation of `GCQrUo`. Its four feasible relocations each give a cubic graph that is
  the **Whitney twist** of G at {2,7}, with an identical N-vector (256,336,198,65,12,1). Twisting preserves the cycle
  matroid, hence R_G, while it can change the degree sequence.
  ⇒ The strict relocation hypothesis is false. The non-strict version survives n ≤ 8.
  ⇒ AR is a cycle-matroid invariant, but regularity is not. If some AR-optimal regular graph had a degree-changing
  2-separation twist, the **strong** conjecture would fail by a tie. (Logged as hypothesis H3 in HYPOTHESES.md.)

### 2026-12-03 — Entropy paper verified directly (user refinement 1)
Kolokolnikov, *Entropy* 2024 ("It is better to be semi-regular…"). Text extracted via the in-app browser (MDPI blocks
fetch agents). The paper's main subject is algebraic connectivity. Its reliability discussion explicitly restates
the AR conjecture as **Conjecture 1**: "For a given average degree d, the most reliable graph is a d-regular graph"
(citing Brown–Cox–Ehrenborg 2014 and BKK). The illustrative experiment: random 6-regular graph, 500 vertices / 1500 edges,
on average ≈ 460 random edge deletions before disconnection (100 runs; every disconnection isolated a vertex),
versus ≈ 325 for a random (4,12) semi-regular bipartite graph on 500 vertices. Consistent with the conjecture.
The heuristic matches ours: the first disconnection is almost always an isolated min-degree vertex. arXiv v2
(Jan 2022) lacks this section. An earlier subagent report that "the paper does not restate the conjecture" was wrong.

### 2026-12-03 — Milestone-1 table complete for n ≤ 10, plus (11,8) and (12,10)
`results/delta_table.md` (built by `experiments/build_table.py`). Every admissible pair: Δ < 0, the regular
maximizer is unique, and the best irregular graph is unique. Absolute gaps shrink with d: (10,3) −1.18e−2 (−3.15%),
(10,8) −1.27e−3, (12,10) −6.5e−4 (−0.09%). Patterns, which are *descriptive only* (no local property is inferred
from them):
* The best irregular graph always has degree signature (d−1)^1 d^{n−2} (d+1)^1 (D = 2), and visually equals
  the regular optimum with one edge moved.
* Often every regular graph beats every irregular graph ((8,4), (8,5), (8,6), (9,6), (10,6)…), but not always:
  (8,3) 4/5, (9,4) 14/16, (10,3) 11/19.
* Every regular maximizer is 3-connected (κ ≥ 3), hence twist-rigid (H3 supported). [**Corrected 2026-12-03:** true only for
  d ≥ 3. For d = 2 the maximizer is C_n (κ = 2); its 2-separation twists are again cycles, so H3 is unaffected.] λ = d always. κ < d only for
  (7,4) (κ = 3) and (10,7) (κ = 6).

### 2026-12-03 — (7,4): the optimum is the complement of C3 ∪ C4, not of C7
The AR-maximizer `FFzvO` is the complement of C3 ∪ C4 (K_{3,4} plus a perfect matching on the 4-side), A = 9565/18018.
The complement of C7 has A = 35/66 = 0.530303 < 0.530858. Exact N-vectors (arpy deletion–contraction, brute force and networkx
Tutte agree): they differ only in N_6, N_7, N_8 = (1200, 2460, 2668) vs (1183, 2452, 2667). Hence
R_{C̄3∪C̄4} − R_{C̄7} = p⁶(1−p)⁶(10p² + 6p + 1) > 0 on (0,1): **uniform dominance**, so C̄7 is not a UMRG.
Tree counts by Laplacian spectra: τ(K_n − H) = (1/n)Π(n − μ_i(H)). This gives 1200 and 1183 = 91²/7 (from P(t) = t³+t²−2t−1).
Literature: a web-search summary claimed that Rela–Robledo–Romero (2019) proved C̄7 is a UMRG. The primary text of
Canale–Rela–Robledo–Romero, arXiv:2012.04738, instead lists "C3∪C4 (complement)" as the known 4-regular UMRG. So the
summary was garbled, and our optimum agrees with the known UMRG. Lesson: never trust search-engine summaries of
theorems; check the primary text.
[**Corrected 2026-12-03 (novelty review):** the paragraph above is wrong about the literature. arXiv:2012.04738**v1**, §3.6
(read directly on 2026-12-03), states that the only non-trivial known 4-regular UMRG is the complement of C7, and cites Rela et
al. (2019). The search summary was therefore *accurate* about the 2019 claim. The listing of the complement of C3 ∪ C4 is from
**v2** and other later sources. Our uniform-dominance identity refutes the 2019 claim, while the correct optimum was already in the
literature.]

### 2026-12-03 — Relocation test extended (n = 9; n = 10, d = 2)
Exact sign (m ≤ 33): n = 9 d = 2 (239 irregular), d = 4 (33,350 irregular, 4.45M moves), d = 6 (766), n = 10 d = 2
(656): **M(G) > 0 for every irregular graph, and the shared-endpoint version (H1′) also holds.** No zero cases
(the Whitney-twist tie GCQrUo remains the only M = 0 graph found). n = 10 d = 3 is running.

### 2026-12-03 — batch 1 finished: (12,9) and the full (12,3) census
* (12,3), m = 18: all 14,484,609 connected graphs (752 s on 8 cores). Best cubic `K?ABEagE`gH_` has A = 1856657/5290740
  = 0.3509257684 (girth 5, κ = 3). The best non-cubic graph `K?`@Cb_@pgJO` (degrees 2,3¹⁰,4; girth 5) has A = 1444207/4232592 = 0.3412110121.
  Δ = −9.715e−3 (−2.77%). Both maximizers are unique. **This reproduces BKK's values 0.350925 / 0.34121.** The top three values were rechecked by
  arpy deletion–contraction and by networkx Tutte (identical). The first 29 graphs in the global ranking are cubic (BKK say "the first 28 are cubic",
  which is consistent). 85 cubic graphs in total. The 34th-ranked graph is again cubic.
* (12,9), m = 54: 39,242 connected graphs (13,635 s). Δ = −8.65e−4, regular optimum unique.
* Milestone-1 table regenerated (`results/delta_table.md`).

### 2026-12-03 — relocation test: n = 10 complete for d = 2, 3, 7, 8
* (10,3): 112,599 irregular graphs, 19.8M moves. M(G) > 0 for all but **5 graphs with M(G) = 0**. In all 5, the best relocation produces a
  cubic graph with an *identical* N-vector (Whitney-twist ties, same mechanism as `GCQrUo`; each G has degree signature 2,3⁸,4 and κ ≤ 2).
  No negative M.
* (10,7): 2,763 irregular graphs, M > 0. 31 individual moves had float-uncertain sign (m = 35 > 33), but every graph's maximum was clearly positive.
* (10,8): all positive.
* ⇒ H1 (non-strict) holds for every computed pair with n ≤ 10, except (10,4), (10,5), (10,6), which were not run. Every M = 0 case is a Whitney-twist tie.

### 2026-12-03 — "every x" max→min relocations, exact sign, any m (`experiments/maxmin_all_x.py`)
For each irregular G, each max-degree h, min-degree ℓ, and **every** x ∈ N(h)∖N[ℓ], compute the exact sign of A(G−hx+ℓx) − A(G)
(Python big integers) and whether ΔN_k ≥ 0 for all k (coefficientwise ⇒ R_{G'} ≥ R_G on [0,1]).
* d = n−3 (complement F has n edges), n = 6..9: **every** such move is strictly improving, and **every** such move is
  coefficientwise dominant (ΔN_k ≥ 0 ∀k). d = n−2 (n = 8): the same.
* Same test over *all* pairs (deg h ≥ deg ℓ + 2) for d = n−3, n ≤ 9: never negative. Zeros occur only when G has a pendant
  vertex x attached to h (moving the pendant edge leaves R unchanged), plus the induced "isomorphic core" cases. Coefficientwise dominance fails in 2
  moves per n, which involve a K₂ component of F and a non-maximal ℓ. Example: n = 7, F = {01,02,12,13,23,26,45}, (h,ℓ,x) = (4,1,2):
  ΔN_6 = −5 (fewer spanning trees), while ΔA > 0.
* d = n−4 (n = 8, d = 4): max→min every-x holds (0 negative moves). *[Corrected later the same day: this line first said it
  failed for 111 graphs. That number belongs to the all-pairs run.]* Coefficientwise dominance fails for 102 moves. d = 3, n = 8: every-x fails (301 negative moves).
* ⇒ New hypothesis **H7** (dense, c = 2): for d = n−3, every max→min relocation (any x) is coefficientwise dominant.
  This is supported for n ≤ 9.

### 2026-12-03 — multigraph version (user request #3)
New tools: nauty `multig` (built from source, `third_party/bin/multig.exe`) and `src/multiar.cpp` (vertex-subset recursion with
multiplicities, exact integer A·(m+1)!), validated against brute force on 102 multigraphs. Script: `experiments/run_multigraph.sh N D`.
All connected loopless multigraphs for (n,d) = (4,2), (4,3), (5,2), (5,4), (6,2), (6,3), (6,4), (6,5), (7,2), (7,4), (8,2), (8,3)
and, with d ≥ n (multigraphs only), (3,4), (4,4), (4,5), (5,6): **in every case the multigraph maximizer is unique and regular.** When d ≤ n−1 it
is the simple optimum. Every non-simple multigraph is strictly worse than the simple optimum, e.g. (7,4): best non-simple 0.525075 vs 0.530858.
For d ≥ n the optimum is a regular multigraph, e.g. (3,4): triangle with all edges doubled, A = 24/35. So the multigraph version is
also supported in this range (results/multigraph/).

### 2026-12-03 — dense regime: Theorems D, D⁺, D* (`theory/dense_regime.md`)
* **Theorem D** (proved): for fixed c and n ≥ n_0(c), every irregular G with d = n−1−c and Δ(Ḡ) ≤ c + n^{1/4}: every
  max→min relocation (any x) strictly increases A.
  Tools: identity (1) = Theorem 5; Lemma F (fragmentation, R super-polynomially small for q ≤ q_−); Lemma Q (ratio bound for a
  separated vertex set); Lemma T (cluster sum, via Cayley's formula and the tree function, T(1/e) = 1).
  The positive part comes from ℓ's isolation in the critical window q ≈ ln n/n (gain q²p^δ). Negative parts need two more
  h-private vertices cut off, or x cut off, which costs (nq p^{n})².
* Error found and fixed in the first write-up: the bound p^{−1} ≤ e^{2q} failed for s near n/2. Fixed by splitting at q = 1/10.
* **Theorem D⁺** (proved): the same conclusion for every irregular G with δ ≥ 0.9n, using per-vertex weights t_v = 2p^{deg v−s−1}.
  The dominant error is 4e⁴q|A|²p^{Δ+δ−9} = O(n^{−0.7} ln n), which needs the fragmentation threshold raised to 0.9 ln n/n.
* **Theorem D\*** (PROVED\*, new, needs an independent check): every irregular G, for n ≥ n_1(c). When δ < 0.9n, choose x of
  degree ≥ 0.9n (one exists, since |N(h)∖N[ℓ]| ≥ 0.1n − c − 1 > #low vertices). The relative gain is then (1 − p^{0.05n}), not q.
  Low-degree vertices (≤ 10c of them) are handled by Lemma M, a spanning-tree charging argument: an O-component glued by a
  low cluster is charged to the touch event, of probability ≤ 10c·q|K|.
  First draft errors, caught on re-checking: (a) Pos_II had q² instead of q; (b) gluing of O-components through low clusters,
  including into the giant, was ignored. Both are fixed in the current text.
* **Corollary D\*1:** for every fixed c ≥ 1 the strong conjecture holds for d = n−1−c and all n ≥ n_1(c) (nc even).
  This is the first infinite family with c ≥ 2 settled. c = 1 was already known via Kelmans.
* Data: (10,7), c = 2: all 40,447 max→min moves over 2,763 irregular graphs are strictly improving and coefficientwise dominant.
  So H7 is supported for n ≤ 10.
* PROOF_STATUS.md rewritten with a status table. HYPOTHESES H5 is now proved (D⁺) / PROVED\* (D\*).

### 2026-12-03 — (10,6) every-x run; correction of the (8,4) attribution
* (10,6), c = 3: 136,349 irregular graphs, 1,780,610 max→min moves. **0 negative**, 4 ties, 162 not coefficientwise dominant. The ties are
  pendant-edge moves: G has two degree-1 vertices, and moving the bridge h–x onto the other pendant vertex leaves R unchanged.
* Rechecking the per-file data showed that the earlier statement "(8,4) max→min every-x fails for 111 graphs (`G?bn^w`)" was wrong.
  That count is from the all-pairs run (`G?bn^w`: ℓ has degree 4, δ = 1). Max→min every-x holds at (8,4).
  Fixed in HYPOTHESES (H1'mmall now SUPPORTED for c ≤ 3, refuted at (8,3)) and in dense_regime §4.
* Certificates: `graphs/certificates.{csv,md}` (`experiments/export_certificates.py`). All 61 maximizers (regular and irregular, every pair)
  were recomputed by Python deletion–contraction, and all are equal to the C++ values.

### 2026-12-03 — every-x max→min runs: (12,9), (9,4), (10,3)
* (12,9), c = 2: 39,233 irregular graphs, 671,086 max→min moves. All strictly improving and all coefficientwise dominant.
  So H7 is SUPPORTED for n ≤ 12 (n = 6, …, 10, 12).
* (9,4), c = 4: 33,350 irregular graphs, 401,253 connected moves: 401 negative, 411 ties. One further move disconnects G and is
  excluded from these counts. **Every irregular graph has some x with a non-decreasing max→min move** (H1'mm holds). 33,076 graphs
  have no negative connected move.
* (10,3), c = 6: 112,599 irregular graphs, 1,539,387 connected moves: 40,521 negative, 55,308 ties, and 806 more moves disconnect G.
  Again every irregular graph has a good x (H1'mm holds).
* Source: `results/maxmin_summary.log`, `results/maxmin_summary2.log`, `results/maxmin/`.

### 2026-12-03 — sparse regime: isolation model, cumulant checks, Theorem S (`theory/sparse_regime.md`)
* **Isolation model** (`experiments/isolation_model.py` → `results/isolation_model.md`). The model gap
  ∫ R_reg(p)(e^{−p^{d−1}(1−p)²} − 1) dp, with R_reg the exact optimum polynomial, matches the sign of every exact Δ (19 pairs, d ≥ 3).
  exact/model lies in [1.03, 1.38]. n·Δ ≈ −0.12 for d = 3, and −0.05 to −0.07 for d = 4.
  Interpretation: at fixed d the irregularity penalty is first order (excess isolation of deficient vertices), unlike the dense regime.
* **Cumulant bookkeeping** (`experiments/check_cumulants.py`), on the (12,3) maximizers. Let P_fam be the probability of no
  isolation event I_v and no edge-pair event J_uv.
  * R ≤ P_fam at every p tested.
  * At p = 0.05: log P_fam = −0.001601, −κ1 = −0.001613, −κ1+κ2 = −0.001595, −κ1+κ2−κ3 = −0.001601.
  * At p = 0.3 the truncated expansion is poor, as expected.
* **Exact series check of Lemma C** (`experiments/check_lemmaC.py`). For d-regular graphs we expand log P_fam + n p^d + m ψ(p) as a
  power series and find its lowest order. Lemma C predicts min(3d−4, 2d).
  * d = 4, n = 8, 9, 10 (16 graphs): lowest order exactly 8 in every case.
  * d = 5, n = 8 (3 graphs): lowest order 10.
  * The leading coefficient is exactly −n/2 (from log(1−x) = −x − x²/2, the δ_1 term), plus 3 per triangle for d = 4. Example: n = 9
    with 2 triangles gives −9/2 + 6 = 3/2. So both error terms of Lemma C really occur, and no other term does.
  * Cubic graphs (d = 3): order 5 when triangles are present, 6 when absent.
* **Theorem S (PROVED\*, new)**: for fixed d ≥ 4 and n ≥ n_0(d), every irregular G satisfies A(G) ≤ A(H) − 1/(40e²dn), where H is a
  d-regular graph of large girth and good expansion. **So the strong conjecture holds for every fixed d ≥ 4, for all large n.**
  * Proof: a global comparison. For G we use excision plus an independent set of deficient vertices. Then MNPS Theorem 11 (k = 3)
    is applied to the far I/J family, which is the upper bound. For H, MNPS gives the lower bound, plus a union bound over
    connected sets of size ≥ 3, using girth and expansion.
  * Lemma W: every non-edge-local cluster has weight ≥ 3d − 4. This needs 4d − 8 ≥ 3d − 4, i.e. d ≥ 4. Errors integrate to
    O(n^{−2+3/d} polylog) = o(1/n).
  * Self-review fixes before recording: the T ≤ n/(2C_1) case split was unnecessary and was removed. The constants
    C_1 = 2d + 2d³ and p_1 = 1/(10C_1d²) are now explicit. The integration step was rewritten.
  * d = 3 stays open. Weight-5 structures (paths of 3 vertices, triangles, 5-cycles) contribute Θ(1/n), the same order as the
    penalty. A route is described in §5 of the file.

### 2026-12-03 — d = 3: Theorem S₃ (`theory/sparse_regime.md` §5)
* Obstacle at d = 3: terms of weight 5 are Θ(1/n), the same order as the penalty. Lemma W fails (in a triangle, (I_w, J_uv) has
  weight 5). G may have Θ(n) short cycles, and excision cannot remove them (cost p³ per vertex vs. a 5-cycle's penalty p⁵).
* Idea: put every connected S with |S| ≤ 7 and |∂S| ≤ 5 into G's family. Delete only *dominated defects*, which leaves P(no event)
  unchanged. Then:
  * W3(a): a cluster containing a kept defect A has weight ≥ w(A)+1.
  * W3(b): a standard-only cluster of weight ≤ 5 lies on a cycle of length ≤ 4. Proof: |U| ≥ |∂W| + (edges between inseparable
    classes) ≥ 7s/3 − e(W), plus case analysis on β using ex(n; {C₃, C₄}).
  * Lemma P: every deviation from the tree-like bookkeeping of weight w is charged to a nearby kept defect of weight ≤ w−1. So each
    defect contributes −p^w(1 − O(p)), a net penalty.
* **Theorem S₃ (PROVED\*)**: for even n ≥ n_0, every irregular G with m = 3n/2 has A(G) ≤ A(H) − 1/(120e²n).
  **Corollary S: for every fixed d ≥ 2 the strong conjecture holds for all large n.**
* Checks (`experiments/check_cubic_defects.py`):
  * W3(b) by brute force: 0 violations over all cubic graphs with n = 10, 12, 16 (7,967 + 415,945 clusters).
  * No non-edge-local standard cluster of weight ≤ 4.
  * Exact series of log P_fam + Y for all 104 cubic graphs with n = 10, 12. The lowest nonzero coefficient of order ≤ 5 is always
    negative, and it equals minus the number of minimum-weight defects. Positive coefficients occur only above the minimum defect
    weight, as the charging predicts.

### 2026-12-03 — Entropy-paper experiment reproduced (`experiments/entropy_experiment.py`, `results/entropy_experiment.txt`)
* Setup: 100 random graphs of each kind, one uniformly random deletion order per graph. N is the index of the deletion that first
  disconnects the graph, and A = E[N]/(m+1).
* Random 6-regular graphs (n = 500, m = 1500): mean N = 493.2 (sd 84.7, se 8.5), and 99/100 first disconnections isolate a vertex.
* Random (4,12)-semiregular bipartite graphs: mean N = 304.6 (se 9.0), and 100/100 isolate a vertex.
* The paper reports ≈ 460 and ≈ 325. The ordering and the isolation mechanism are reproduced, but both of the paper's numbers lie
  about 3 standard errors from ours.
* Our values agree with the isolation prediction E[N] ≈ m Γ(1+1/δ) n_δ^{−1/δ}: 1500·Γ(7/6)·500^{−1/6} = 494, and
  1500·Γ(5/4)·375^{−1/4} = 309. The paper's protocol (one graph or many; how N is counted) is not stated precisely enough to
  explain the gap.
* This experiment is motivation only. It plays no role in any proof.
* Follow-up: n = 14 (509 graphs, 46,164 clusters): W3(b) has no violation, and no lowest coefficient is positive. The note said "the lowest
  coefficient equals minus the number of minimum-weight defects", but the first script checked this only for graphs of girth ≥ 5.
  A full per-graph check was added and rerun: it holds for all 104 graphs with n = 10, 12. The n = 14 rerun is in progress.

### 2026-12-03 — every-x max→min runs: (10,5), (10,4) (`results/maxmin_summary2.log`)
* (10,5), c = 4: 1,057,836 irregular graphs, 13,583,007 moves. 58 negative, 444 ties, 27,773 not coefficientwise dominant.
* (10,4), c = 5: 1,032,695 irregular graphs, 13,315,650 connected moves. 18,148 negative and 19,152 ties; 30 further moves disconnect G.
* In both, every irregular graph has a good x (H1'mm holds).
* Pattern: H1'mmall holds for c ≤ 3 and fails at every computed pair with c ≥ 4. The failure rate grows with c and is tiny at c = 4,
  n = 10 (58 of 13.6 million moves).
* n = 14 rerun done: in all 509 graphs the leading coefficient is minus the number of minimum-weight defects (508 graphs), or there is
  no defect and nothing below order 6 (1 graph). The claim now holds for all 613 cubic graphs with n = 10, 12, 14.

### 2026-12-03 — Independent review: verification, corrections, exact re-certification
The review brief asked for: a correction of the false small-p claim; exact integer re-certification; adversarial verification of
S, S₃ and the dense regime; a novelty audit; and statuses VERIFIED / CORRECTED AND VERIFIED / PROOF INCOMPLETE / DISPROVED / OPEN.
* **Small-p claim (item 1): DISPROVED.** The n = 8 counterexample has ΔR = −p(1−p)⁷(4p²+3p+1)(6p²+3p+1), caused by a bridge of
  G−h−ℓ. Replaced by Proposition 5a (adds λ(G−h−ℓ) ≥ s_0+1), proved and checked exhaustively for n ≤ 7. The audit of
  downstream uses found none: the dense proofs use identity (1) only, as the referee confirmed.
* **Exact re-certification (item 2).** New `arel xscan` ranks by J = lcm(1..m+1)·A in overflow-checked uint128, with all ties
  recorded. All 26 pairs were rerun:
  * all consistent, with 0 disagreements between float and exact ranking;
  * every value and maximizer is unchanged;
  * every maximizer and runner-up was rechecked with arpy;
  * geng completeness was checked against OEIS A001349.

  (12,3): 14,484,609 graphs in 718 s. The "3-connected" overstatement is fixed: κ ≥ 3 for d ≥ 3, λ = d always, κ < d at (7,4)
  and (10,7).
* **Referees (items 3–6).** Separate adversarial agents rebuilt each proof and wrote their own falsification code.
  * Theorem S: CORRECTED AND VERIFIED (citation → Bordenave 2020; excision count; Lemma W first moment; Ξ₀; log exponent).
  * Theorem S₃: CORRECTED AND VERIFIED (charges counted in G_far; Lemma Y; Lemma D replaces a false domination claim; "exactly
    3p⁵"). It also found that `check_cubic_defects.py` does not test 𝓕*_G exactly; a new script does, on 80 irregular graphs.
  * Theorem 5: VERIFIED (320/320). Theorem D: VERIFIED.
  * D⁺: CORRECTED AND VERIFIED. The Case (ii) consecutive-ratio claim was false; the a_2 envelope repairs it, with Σa_s/a_2 ≤ 1.008
    numerically.
  * D\*: CORRECTED AND VERIFIED (Lemma M 2-cycle gap; s = 1 dominance proved).
  * Thresholds: S₃ n_0 ~ 10^{47}; D\* n_1(1) ~ 10^{85}.
* **Novelty (item 7).**
  * New: S, S₃ and D\* (as far as found).
  * Classical: d = 2, d = n−2, Cor. 7 (swing surgery).
  * Partly known: the Θ(1/n) heuristic and the n ≤ 9 certifications.
  * (7,4): arXiv:2012.04738v1 §3.6 (read directly) does claim C̄₇ is the 4-regular UMRG, citing Rela et al. 2019. The earlier entry
    in this log, which blamed a "garbled summary", was wrong and is annotated. Our identity refutes the 2019 claim, and C̄₃∪C₄ was
    already in the later literature.
* **Full BKK conjecture: still OPEN.** The middle regime, the finite ranges below the thresholds, and the multigraph reading are not
  covered.
* **Records.** Error history: `FAILED_APPROACHES.md` §E. Summary: `reports/INDEPENDENT_VERIFICATION.md`.

### 2026-12-04 — Extensions 1–3: structure, sharp constant, middle regime
* **Extension 1 (structure).** `experiments/irregular_structure.py` → `results/irregular_structure.md`. At all 26 pairs, the best
  irregular graph is the best single endpoint relocation of the regular maximizer (H4c). Its degree-(d+1) and degree-(d−1)
  vertices are adjacent except at (7,4) and (10,7), exactly the pairs whose regular maximizer has κ < d.
* **Extension 2 (sharp constant).** Theorem K (`theory/sharp_constant.md`), for fixed d ≥ 4:
  * (a) all regular graphs have A within o(1/n) of A(H);
  * (b) each deficient vertex of degree d−1 costs (1 − o(1))/(dn), and a vertex of degree ≤ d−2 costs more;
  * (c) the explicit move H − ux + vx loses only (1 + o(1))/(dn).

  Hence n·Δ(n,d) → −1/d (K1), and for large n the best irregular graph has signature (d−1)¹dⁿ⁻²(d+1)¹ (K2).
  * Where Theorem S lost its constant: 1/2 from absorbing the excision, e^{−2} from restricting to [0, n^{−1/d}], and an
    independent set instead of all deficient vertices. For bounded deficit T all three are sharp; for large T the old bound
    already gives ≥ 3/(dn).
  * Referee (`reports/review_theorem_K.md`): CORRECTED AND VERIFIED, with exposition fixes E1–E7 applied. Exact checks of
    (b) and (c) on small graphs found 0 violations.
  * Numerics: exact n·(A(H) − A(G₁)) for GP(n/2,k) up to n = 44 rises 0.118 → 0.160. The leading term converges like n^{−1/d}
    (d = 3: 0.224 at n = 44, 0.332 at n = 10⁸). So the old κ₃ ≈ 0.12 is consistent with 1/3.
* **Extension 3 (middle regime; exploratory).** The net isolation change of one move is q²p^{d−1}. Conjecture U:
  Δ ≈ −∫q²p^{d−1}e^{−Y}. Its ratio to the exact gaps is 1.01–1.38 on all 19 pairs with d ≥ 3. For d = α ln n it predicts
  n·d·Δ → −(1 − e^{−1/α})² (U-mid). Obstruction: the absolute-expansion comparison of Theorem S has a relative error
  ≍ n^{−1/d}, which is constant when d ≍ log n. A differential cluster expansion is needed (`theory/middle_regime.md`).

### 2026-12-04 — Sharp fixed-degree theory completed (d = 3), and documentation fixes
* **Documentation fixes requested in review.**
  * 2A: the heading in `sharp_constant.md` is now "Asymptotic near-optimality of high-girth regular expanders".
  * 2B: the relocation direction was reversed in `results/irregular_structure.md`, `experiments/irregular_structure.py`, H4c and
    `VERIFIED_RESULTS.md`. Correct form: G = H* − bx + ax, with a the surplus vertex and b the deficient vertex.
  * 2C: the dense-regime claim that (nd/2)ψ is of order np^d was **wrong**, because it dropped a q² factor. In fact
    (nd/2)ψ ≈ q²/2 = o(1).
  * 2D: `middle_regime.md` now separates the justified calculus limits of P(n,d) from the conjectural Δ ~ −P.
* **Theorem K₃** (`theory/cubic_sharp.md`), proved along the proposed Parts A–C, with no obstruction:
  * (a) every cubic G has A(G) ≤ A(H) + O(n^{−4/3}(ln n)^{7/3}). This uses Lemma P with V_far = V, and (L₃).
  * (b) the penalty is ≥ (min(k,3) − o(1))/(3n). Bonferroni handles T < 426, the S₃ bound handles T ≥ 426, and a degree-1 vertex
    costs ≍ n^{−2/3}.
  * (c) G₁ = H − ux + vx loses ≤ 1/(3n) + o(1/n). This uses the new Lemma C₃ on Q = V ∖ {u, v}, plus 22 exceptional events
    through Harris, plus union bounds that separate sets containing u (weight j + 1).
  * Hence n·Δ(n,3) → −1/3, and for large even n the best irregular graph has degree sequence (2, 3ⁿ⁻², 4). Conjecture C3 is closed.
* **Referee** (`reports/review_theorem_K3.md`): **VERIFIED**. There was no fatal or substantive issue, and the eight minor items
  M1–M8 were applied. One of them (M8) contained an arithmetic slip about T₀; we corrected it by an appended erratum (any T₀ ≥ 421
  works).
* **Theorem F** (`theory/fixed_degree_theorem.md`): the unified fixed-d ≥ 3 statement, with the proof structure and external results
  X1–X8.
* **Paper outline**: `reports/paper_outline.md` (no manuscript).
* Full BKK conjecture: still OPEN (middle regime; finite n below the thresholds).

### 2026-12-04 — Final proof consolidation (scope frozen)
* **W3 simplified (verified).** Once |U| ≤ 5, the bound |U| ≥ 7s/3 − e ≥ 5s/6 gives s ≤ 6. Then girth ≥ 5 with maximum degree 3
  forces β ≤ 1: a theta needs ≥ 7 vertices, and two cyclic blocks would be disjoint. So |U| ≥ 6 unless there is a cycle of length
  ≤ 4. Lemma P's weight-5 charge goes to a *shortest* cycle, which is chordless, so |∂S₀| = |S₀| ≤ 4.
  * No longer dependencies: the exact list {K₃, K₄ − e, K_{2,3} + e}, the local enumeration, and the ex(s; {C₃, C₄}) values.
  * The computations remain as supplementary checks.
* **Corrections.**
  * Lemma P, P6: 3t₃p⁵ was counted both explicitly and as C4 charges. It is now counted once. The conclusion is unaffected,
    because double counting only weakened an upper bound.
  * Lemma W is restricted to clusters of ≥ 2 distinct events.
  * Theorem F(4) is now stated precisely: O(n^{−1−1/d}(ln n)^{2+1/d}), i.e. O(n^{−4/3}(ln n)^{7/3}) for d = 3.
  * The tail lemma is described correctly: it uses an independent set, not a union bound.
  * References that said "d ≥ 4 only" are updated.
* **Consolidated proof** `theory/fixed_degree_proof.md`, in 8 sections: tail and cut events; Lemma E; W, W3 and Proposition 3.3;
  cubic charging (0, D, W3a, P, Y); near-optimality; penalty; construction; conclusions.
  * One error function, ε = np^{2d}, for every d ≥ 3.
  * One expansion proposition replaces Lemmas C and C₃.
  * Uniform g_d and T₀(d).
  * Theorems S and S₃ are superseded and not reproved.
* **Referee** (`reports/review_fixed_degree_proof.md`): VERIFIED WITH CORRECTIONS. There was no fatal or substantive issue, and the
  9 minor items R1–R9 were applied. Among them, the threshold remark was corrected to n ≈ 10^103 for d = 3.
* **Final report:** `reports/proof_consolidation.md`, covering the corrections, statements, dependency map, remaining concerns,
  external citations and the recommended manuscript structure. It recommends a fixed-degree paper first, with the dense regime
  separate. No manuscript has been drafted.
