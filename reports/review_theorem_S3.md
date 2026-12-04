# Referee report: Theorem S₃ (`theory/sparse_regime.md` §5, d = 3)

Reviewer stance: adversarial. Everything below was rebuilt from the definitions. The MNPS statement was re-read at the source
(arXiv:1711.06216, ar5iv rendering, Theorem 11 and the definitions of κ_k, Δ_k, δ_k, ρ_k). No existing repository file was edited.
New files: `experiments/review_S3_{extremal,W3b_local,irregular}.py`, `results/review_S3_{extremal,W3b_local,irregular}.txt`, and
this report.

## Status: **CORRECTED AND VERIFIED**

The architecture of the proof is sound. Lemma W3 (a) and (b) are true, and Lemma P is true. I found no counterexample, and I
know of no configuration that breaks the charging. I did find four defects of exposition or justification. None of them changes
a statement or a constant of Theorem S₃, and each is repaired below:

1. **(Justification gap, Lemma P counting.)** The bound "each kept defect receives at most M_0 charges, since degrees and cluster
   sizes are bounded", with charges "within distance r_0", is not justified as written for irregular G. A G-ball of radius r_0
   around a far vertex may contain a hub of unbounded degree, and through it unboundedly many far vertices. The fix: every charged
   object, together with the defect that receives the charge, is connected inside G_far := G[V_far], whose maximum degree is 3.
   Measure distances in G_far (Lemma 0.3 and Step P5 below).
2. **(Inaccurate justification, Setup.)** "Since |V∖V_far|, |E∖E_far| ≤ C_1T we have Y_far ≥ Y − C_1T(p³+p⁴+p⁵)" does not
   address the path count N. With C_1 = 60, the p⁵-coefficient bound 3n − N ≤ 60T is false. For example, T = 1 with a tree-like
   N₂[D] gives 3n − N = 108. The inequality itself still holds for p ≤ 0.9, because
   Y − Y_far ≤ 20Tp³ + 60Tp⁴ + 108Tp⁵ ≤ 60T(p³+p⁴+p⁵). See Lemma Y below.
3. **(Inaccurate auxiliary claim, Lemma P.)** "A standard event can dominate a defect only when the defect has weight ≥ 4, which
   happens only for a 4-cycle whose three boundary edges go to one outside vertex x" is false as a general statement. I_x can
   dominate weight-5 defects, such as a 5-cycle with x adjacent to three of its vertices. J_xy can dominate weight-5 defects. I_x can
   dominate 6-vertex weight-4 defects (β = 2). The claim is true in the only context where it is used: a chain that starts at the
   vertex set S_0 of a cycle of length ≤ 4, where only S_0 itself can have weight 4. The text also leaves implicit why
   x ∈ V_far: it holds because I_x ∈ 𝓕_G. I replace the "chain" by a one-step minimum-weight argument (Lemma D), which is cleaner
   and works for every |S_0| ≤ 6.
4. **(Imprecise, Lemma P(i).)** "At most 3p⁵ per triangle" should read "exactly 3p⁵ per triangle of G_far". This is harmless.

Separately, the repository's numerical check (`check_cubic_defects.py`) does not test 𝓕*_G as defined. It reduces to an
antichain that also deletes dominated standard events, and it caps |S| at (n−1)/2 = 4 for n = 10. The exact P(no event) is
unaffected, but the check is not a test of the bookkeeping of 𝓕*_G. My script `review_S3_irregular.py` tests 𝓕*_G as defined.

## Essential steps and verdicts

| # | Step | Verdict | Justification |
|---|------|---------|---------------|
| 1 | MNPS Thm 11 as quoted (κ_k, Δ_k, δ_k over connected k-*sets*, no 1/k!, ρ_{k+1} ≤ 1−ε, error K(δ_{1,K}+Δ_{k+1,K})) | OK | Re-read at source. The definitions are set-based: no repeated indices and no normalisation. |
| 2 | R_G ≤ ∏_{I*}(1−p^{deg v}) · P(no event of 𝓕*_G) | OK | Each B_S (∅ ≠ S, \|S\| ≤ 7 < n) disconnects. Edges of ∂S, S ⊆ V_far, have both ends at distance ≥ 2 from D, and star edges of I* ⊆ D⁻ have ends at distance ≤ 1, so the two families are independent. |
| 3 | \|I*\| ≥ τ = max(1, T/6) | OK | T ≤ 2\|D⁻\|, and G[D⁻] has max degree ≤ 2. D⁻ ≠ ∅ for irregular G with average degree 3. |
| 4 | Reduction 𝓕_G → 𝓕*_G preserves P(no event) | OK | Lemma 0.5 below (minimal events are kept). |
| 5 | Distinct supports give distinct edge sets | OK | ∂ is GF(2)-linear and ∂X = ∅ iff X ∈ {∅, V}. Needs \|S\|,\|S'\| ≤ 7 < n/2. |
| 6 | MNPS applicability: ρ_4 ≤ 1/2, number of events O(n), dependency degree ≤ M | OK* | True, but "bounded degree" needs the G_far-locality of Lemma 0.3. G itself may have unbounded degrees. |
| 7 | Bookkeeping (i): standard singletons + edge-local pairs/triple = −Y_far + 3t p⁵ (t = #triangles of G_far) | OK | Lemma E holds verbatim for every uv ∈ E_far (only deg u = deg v = 3 is used). Two centred 2-paths have the same vertex set iff they span a triangle. |
| 8 | Y_far ≥ Y − C T(p³+p⁴+p⁵) | GAP (fixed) | The stated justification misses N. The correct bound is 3n − N ≤ 108T (Lemma Y). The inequality with C = 60 still holds for p ≤ 0.9. |
| 9 | Lemma W3(a) | OK | An undominated defect A plus a dependent event B with E_B ⊆ E_A would give E_B ⊊ E_A by step 5, so A would be dominated. |
| 10 | Lemma W3(b): pairs have union ≥ 5 | OK | Also certified exhaustively (L1). The only exceptions are 3-regular F = K4, K_{3,3}, prism, which cannot occur inside V_far of a connected G. |
| 11 | W3(b): \|U\| ≥ \|∂W\| + e(W) − (s − #classes) ≥ 7s/3 − e | OK | Proof re-derived. Certified (L5) on all clusters with \|U\| ≤ 7, s ≤ 7. |
| 12 | Extremal inputs: ex(n;{C3,C4}), n ≤ 10, = 0,1,2,3,5,6,8,10,12,15; least girth-≥5, Δ≤3 connected graphs with β = 1,2,3,4: s = 5,7,8,9 | OK | geng exhaustive (`results/review_S3_extremal.txt`), and by proof (§W3 below). |
| 13 | W3(b) conclusion: \|U\| = 5 forces a cycle of length ≤ 4 in G[W] | OK | Proof re-derived. Exhaustive local certificate: the only non-edge-local standard clusters with \|U\| ≤ 5 are the 12 pairs in K3, K4−e and K_{2,3}+e (= "C4 + apex"). No such cluster spans ≥ 6 vertices. |
| 14 | Lemma P: classification of all terms with exponent ≤ 5 | OK | Complete list C1–C4 below. Every other term has exponent ≥ 6 (aggregate O(np⁶)). |
| 15 | Domination chain: S_0 deleted ⇒ kept defect of weight ≤ w(S_0) − 1 | OK (restated) | See Lemma D. The general claim quoted in the text is false; the special case used is true (item 3 above). S_0 ∪ {x} ⊆ V_far because I_x ∈ 𝓕_G; \|S_0 ∪ {x}\| ≤ 5. |
| 16 | Each charge ≤ C p^{w(A*)+1} | OK | The exponent h ≥ w(A*)+1 in every category: W3(a); W3(b) + Lemma D (h = 5, w(A*) ≤ 4); triangle surplus (h = 5, w(A*) ≤ 3); δ_1 (h = 2w ≥ w+1). |
| 17 | Each kept defect receives ≤ M_0 charges | GAP (fixed) | Needs distance in G_far, not G (item 1). After the fix: every charged object ∪ S* is G_far-connected of bounded size. |
| 18 | Only \|U\| ≤ 5 is charged; \|U\| ≥ 6 sums to O(np⁶) | OK | At most (#events)(eM)^K = O(n) clusters of size ≤ K, each term ≤ 6K p⁶. δ-terms of standard clusters have exponent ≥ 7, and δ_1 of standard events has exponent ≥ 6. |
| 19 | Irregular G: only V_far is locally cubic | OK | Every argument uses only degrees of vertices in supports (⊆ V_far) and G_far-connectivity. Edges of ∂S may end at distance-2 vertices (degree 3); hubs are never touched. |
| 20 | H lower bound: standard family, union bound for \|S\| ≥ 4, W3(b) with girth ≥ 5 | OK | Trees: \|∂S\| = \|S\|+2 ≥ 6. For \|S\| ≥ g_0: α_3 g_0 ≥ 15, giving n(3e)^{g_0}p_+^{15} = o(n^{−3}). |
| 21 | Integration: p_+ = (36 ln n/n)^{1/3}, Y ≤ 2 on [0,n^{−1/3}], ∫e^{−np³}np⁶ = O(n^{−4/3}), ∫_0^{p_+} np⁶ = O(n^{−4/3}(ln n)^{7/3}), main term e^{−2}/(12n) | OK | Re-derived. The final constant 1/(120e²n) has a large margin. |

## Certificates produced

All commands are run from the repository root with `PYTHONIOENCODING=utf-8`, where `GENG` is the nauty `geng.exe` path.

* `experiments/review_S3_extremal.py GENG` → `results/review_S3_extremal.txt`.
  (E1) ex(n;{C3,C4}) for n = 1..10 equals 0,1,2,3,5,6,8,10,12,15, as claimed. The same values hold with max degree ≤ 3.
  (E2) The least s of a connected girth-≥5 graph with Δ ≤ 3 and cyclomatic number β = 1,2,3,4,5 is 5,7,8,9,10. Each is unique:
  C5, θ(2,3,3), an 8-vertex graph, Petersen − vertex (β = 4), Petersen − edge (β = 5).
  (E3) Over every (s, β) that occurs for s ≤ 12, the lower bound max(|∂W| + [β≥1], ⌈7s/3 − e⌉) is ≥ 6 whenever s ≥ 4.
* `experiments/review_S3_W3b_local.py GENG 10` → `results/review_S3_W3b_local.txt`. This is the exhaustive local certificate for
  W3(b); its completeness argument is given in §W3 below. Scope: all 2571 connected graphs F with ≤ 10 vertices and Δ ≤ 3, minus
  27 cubic F, which cannot occur. In each, all standard events and all dependency-connected clusters with |U| ≤ 5 were enumerated,
  and with |U| ≤ 7 for s ≤ 7.
  Results: (L1) every dependent pair has union ≥ 5. (L2) every non-edge-local cluster has |U| ≥ 5. (L3) the only non-edge-local
  clusters with |U| = 5 are 12 pairs in K3, K4−e and K_{2,3}+e. (L4) none spans ≥ 6 vertices, hence by the step argument none
  spans ≥ 6 in any graph. (L5) |U| ≥ 7s/3 − e(F) on all 5,864 spanning clusters with |U| ≤ 7 and s ≤ 7. Zero violations.
* `experiments/review_S3_irregular.py 80 7` → `results/review_S3_irregular.txt`. This is a test, not a proof. It builds irregular
  graphs (n = 45–110, hubs of degree 4–7, vertices of degree 1–2, m = 3n/2). Their far regions contain planted triangles,
  diamonds, C4s, C4+apex (weight-1 bridges), K_{3,3}−e, prism−e (weight-2 cuts), C5, θ(2,3,3) and Petersen−v. For each graph it
  builds 𝓕*_G exactly as defined and computes the exact power series of log P(no event of 𝓕*_G) to order 6. The series comes
  from the identity P = Σ_{𝒜⊆𝓕*}(−1)^{|𝒜|}p^{|U(𝒜)|}; a self-test against brute force over all 2^m failure sets on cubic graphs
  agrees. The script checks the prediction r_{w_0} = −#(kept defects of weight w_0) with all lower residuals 0, and W3(a), W3(b),
  Lemma D and the charge counts on every cluster with |U| ≤ 5.
  **Results:** the self-test passed on 6/6 graphs. Over 80 graphs, n = 50–110 with max degree 4–7, |V_far| ranged over 19–87
  (3822 far vertices in total), and 22 graphs had weight-1 defects. The prediction held in 80/80 graphs, with 0 structural
  violations. Configurations met:
  * 31,107 defect-containing clusters with |U| ≤ 5;
  * 5,352 of them containing a standard event dominated by a kept defect;
  * 1,889 standard non-edge-local clusters with |U| = 5, all with short cycles;
  * 19,608 edge-local clusters;
  * 1,121 short-cycle sets, 70 of them deleted, 50 of those dominated by a standard I_x. In every deleted case the minimum-weight
    dominator was a kept defect of smaller weight, G_far-connected to S_0.

  The largest number of charges received by one defect was 75.

## Corrected, self-contained proof of Lemmas W3 and P

**Notation.** G is connected, with n ≥ 250 vertices (any n > 7·32 works below) and 3n/2 edges, and is irregular. D = {deg ≠ 3}, T = Σ(3 − deg)^+,
V_far = {v : dist_G(v, D) ≥ 3}, G_far = G[V_far], E_far = E(G_far). Edges fail independently with probability p. For S ⊆ V,
∂S is the set of edges with exactly one end in S, and B_S is the event that all of ∂S fails, with P(B_S) = p^{|∂S|}. Further:

* 𝓕_G = {B_S : S ⊆ V_far, G[S] connected, |S| ≤ 7, |∂S| ≤ 5}, and w(B_S) = |∂S|.
* *Standard* means G[S] is a tree; *defect* means G[S] has a cycle.
* B_S is *dominated* if some B_{S'} ∈ 𝓕_G has ∂S' ⊊ ∂S.
* 𝓕*_G = 𝓕_G minus the dominated defects.

**Lemma 0 (basic facts).**
(0.1) Every v ∈ V_far and every neighbour of v has degree 3. For S ⊆ V_far with G[S] connected, |∂S| = 3|S| − 2e(S) =
|S| + 2 − 2β(S). Hence the standard events of 𝓕_G are exactly I_v (v ∈ V_far), J_uv (uv ∈ E_far), and B_P (P an induced
3-vertex path of G_far), with weights 3, 4 and 5. A tree with |S| ≥ 4 has weight ≥ 6.
(0.2) If S ≠ S' are both of size ≤ 7 < n/2, then ∂S ≠ ∂S'. Indeed ∂S Δ ∂S' = ∂(S Δ S'), which is non-empty because G is connected
and ∅ ≠ S Δ S' ≠ V.
(0.3) (*G_far-locality.*) If B_S, B_{S'} ∈ 𝓕_G share an edge ab with a ∈ S, then either a ∈ S' or b ∈ S'. In the second case
b ∈ V_far and ab ∈ E_far. So S ∪ S' is connected in G_far. Consequently the union W of the supports of a dependency-connected
cluster is connected in G_far.
(0.4) (*Bounded geometry.*) G_far has max degree 3. So a vertex lies in ≤ (3e)^k connected k-subsets of G_far. 𝓕_G has
≤ (3e)^7 |V_far| events. By (0.3), each event is dependent on at most M := 20(3e)^7 others (its ≤ 5 edges have ≤ 10 ends, and each end lies in ≤ 2(3e)^7 supports). The number of dependency-connected
j-sets containing a given event is ≤ (eM)^j.
(0.5) Every event of 𝓕_G contains (as an event) a member of 𝓕*_G, so P(no event of 𝓕*_G) = P(no event of 𝓕_G). Indeed, take
an event of 𝓕_G whose edge set is inclusion-minimal among those ⊆ ∂S. It is undominated, so it is kept whether it is standard or a
defect, and B_S ⊆ B_{S'} whenever ∂S' ⊆ ∂S.

**Lemma D (domination).** Let B_{S_0} ∈ 𝓕_G be a defect with |S_0| ≤ 6 and w(S_0) ≤ 4 that is dominated. Let A* = B_{S*}
be an event of 𝓕_G of minimum weight among those with E_{A*} ⊊ ∂S_0. Then A* is a kept defect, w(A*) ≤ w(S_0) − 1, and
S* ∪ S_0 is connected in G_far.
*Proof.*
1. A* is undominated. If some B had E_B ⊊ E_{A*}, then E_B ⊊ ∂S_0 with smaller weight, contradicting minimality.
2. Strict inclusion gives w(A*) ≤ w(S_0) − 1 ≤ 3.
3. Suppose A* were standard. Its weight would be exactly 3, so A* = I_x and w(S_0) = 4.
   * Then x ∉ S_0: otherwise δ(x) would contain an edge inside the connected set S_0, which has ≥ 3 vertices.
   * So all three neighbours of x lie in S_0, and x ∈ V_far because I_x ∈ 𝓕_G.
   * Hence S' := S_0 ∪ {x} is connected, lies in V_far, and has |S'| ≤ 7 and ∂S' = ∂S_0 ∖ δ(x), of weight w(S_0) − 3 = 1.
   * So B_{S'} ∈ 𝓕_G has edge set ⊊ ∂S_0 and weight 1 < 3, contradicting minimality.
4. So A* is a defect. Being undominated, it is kept.
5. Finally, E_{A*} is non-empty and contained in ∂S_0. Take ab ∈ E_{A*} with a ∈ S_0. Then a ∈ S* or b ∈ S*, and in the latter
   case b ∈ V_far. Either way S* ∪ S_0 is G_far-connected. ∎

In Lemma P, S_0 is a triangle (w = 3), a diamond (w = 2) or an induced 4-cycle (w = 4), so |S_0| ≤ 4. The excluded standard
case is exactly the "4-cycle plus apex x" of the original text, where S_0 ∪ {x} is a weight-1 defect. The original's general
sentence, "a standard event can dominate a defect only when … a 4-cycle …", is false without the restriction w(S_0) ≤ 4.
For example, I_x dominates a 5-cycle when x has three neighbours on it, J_xy can dominate weight-5 defects, and I_x can
dominate weight-4 defects on 6 vertices.

**Lemma W3.** Let 𝒱 ⊆ 𝓕*_G be dependency-connected with |𝒱| ≥ 2. Let U be the union of its edge sets and W the union of its
supports.
(a) If 𝒱 contains a defect A, then |U| ≥ w(A) + 1.
(b) If 𝒱 consists of standard events and is not edge-local (W ⊄ {u, v} for every edge uv), then |U| ≥ 5. If |U| = 5, then G[W] is
one of K3, K4−e, K_{2,3}+e. In particular G[W] contains a cycle of length ≤ 4, and |W| ≤ 5.

*Proof of (a).* Take B ∈ 𝒱 ∖ {A}. If E_B ⊆ E_A, then by (0.2) E_B ⊊ E_A, so A is dominated. But dominated defects are not in
𝓕*_G. Hence E_B ⊄ E_A and |U| ≥ |E_A| + 1. ∎

*Proof of (b).*
1. *Pairs.* Two distinct dependent standard events have union ≥ 5. Two I's share ≤ 1 edge. δ(v) ⊄ ∂{x,y}: if v ∉ {x,y}, all
   three neighbours of v would lie in {x,y}; if v = x, then xy ∈ δ(v) ∖ ∂{x,y}. Two distinct J's have distinct 4-sets by (0.2).
   A 3-path event has weight 5. So |U| ≥ 5.
2. *Counting.* ∂W ⊆ U: an edge leaving W leaves the support containing its inner end. Call x, y ∈ W *inseparable* if every support
   of 𝒱 contains both or neither. Each class is contained in a support, so it has ≤ 3 vertices and induces a forest. Every edge of
   G[W] joining two classes lies in ∂S_i for some support S_i separating its ends, and it is not in ∂W. With s = |W|, e = e(G[W])
   and β = e − s + 1:

       |U| ≥ |∂W| + e − Σ_classes (|class| − 1) ≥ (3s − 2e) + e − s + s/3 = 7s/3 − e,

   and |U| ≥ |∂W| + 1 if β ≥ 1, since a cycle cannot lie in one class.
3. *Girth ≥ 5 is impossible at |U| = 5.* Suppose G[W] has no cycle of length ≤ 4.
   * s ≤ 2 means edge-local.
   * s = 3: W is an induced path, |∂W| = 5. If |U| = 5, no internal edge is covered, so W is a single class, and every support
     equals W. That is impossible for |𝒱| ≥ 2 by (0.2).
   * s ≥ 4, β = 0: |U| ≥ s + 2 ≥ 6.
   * β = 1: s ≥ 5, and |U| ≥ s + 1 ≥ 6.
   * β = 2: s ≥ 7, and |U| ≥ s − 1 ≥ 6. A connected girth-≥5 graph with β = 2 and Δ ≤ 3 contains a theta subgraph θ(a,b,c)
     or two disjoint cycles joined by a path; a figure-eight would need degree 4. A theta has a+b+c−1 vertices with all pairwise
     sums ≥ 5, which forces a+b+c ≥ 8. Two disjoint 5-cycles give ≥ 10.
   * β = 3: s ≥ 8, since e = s + 2 > ex(s;{C3,C4}) for s ≤ 7. Then |U| ≥ 4s/3 − 2 ≥ 6.
   * β ≥ 4: s ≥ 9, since s + 3 > ex(s;{C3,C4}) for s ≤ 8. Then, using e ≤ 3s/2, |U| ≥ 5s/6 > 6.

   The values ex(s;{C3,C4}) for s ≤ 10 are certified by geng in `results/review_S3_extremal.txt`. They also follow by hand from
   a Moore-type bound. In a {C3,C4}-free graph, N(v) is independent and distinct neighbours of v have no common neighbour other
   than v, so s ≥ 1 + Σ_{u∈N(v)} deg u. Summing over v gives s² ≥ s + Σ_u deg(u)² ≥ s + 4e²/s, that is e ≤ ⌊s√(s−1)/2⌋. For
   s = 1,…,10 this bound evaluates to 0,1,2,3,5,6,8,10,12,15, and constructions attain every value (for example C5 at s = 5,
   θ(2,3,3) with 8 edges at s = 7, the Petersen graph at s = 10; geng confirms attainment for all s ≤ 10), so these are the exact values. The proof uses only s ≤ 8:
   e ≤ s + 1 for s ≤ 7 and e ≤ s + 2 for s = 8.
4. *Exact list at |U| = 5.* Steps 1–3 imply |U| ≥ 6 unless G[W] has a short cycle. They also give s ≤ 6, because
   |U| ≥ 7s/3 − 3s/2 = 5s/6. The exhaustive local enumeration then gives the exact list.

   *Completeness of the local enumeration.* The edge sets of standard events with support ⊆ W, and hence U and the dependency
   relation, are determined by F = G[W] together with 3 − deg_F(v) pairwise distinct stub edges at each v ∈ W. Edges leaving W
   are distinct edges of G, and their outer ends never enter a standard event's support ⊆ W. Moreover, P ⊆ W is an induced path of
   G iff it is one of F. F is connected (0.3) and has Δ ≤ 3. F is not 3-regular, since otherwise W would be a component of G,
   whereas |W| ≤ 7·32 < n. Every connected F with s ≤ 10 was enumerated. Any standard cluster with |U| ≤ 5 can be grown one event
   at a time through dependency-connected sub-clusters, with |U| ≤ 5 throughout, and each step adds ≤ 3 vertices to the span. So a
   cluster spanning ≥ 11 vertices would have a sub-cluster spanning 8–10 vertices. None exists (L4). The result is that only 12
   clusters exist, all pairs:
   * in K3 = {a,b,c}: {I_a, J_bc} and its rotations;
   * in the diamond with hubs h, h' and tips t, t': {I_h, B_{t h' t'}}, {I_{h'}, B_{t h t'}}, {J_{th}, J_{t'h'}}, {J_{th'}, J_{t'h}};
   * in K_{2,3}+e (a 4-cycle plus an apex adjacent to three of its vertices): five pairs, each consisting of a J and a B_P.

   Each pair has union exactly 5. ∎

**Lemma Y.** Let N = Σ_{y∈V_far} C(deg_{G_far} y, 2), Y_far = |V_far|p³ + |E_far|ψ + Np⁵, and Y = np³ + (3n/2)ψ + 3np⁵. For
0 ≤ p ≤ 1/3 (where 0 ≤ ψ ≤ p⁴),

    0 ≤ Y − Y_far ≤ 20Tp³ + 60Tp⁴ + 108Tp⁵ ≤ 60T(p³ + p⁴ + p⁵).

*Proof.* |D| ≤ 2T and Σ_{v∈D} deg v = 3|D|. There are ≤ 3|D| vertices at distance 1 and ≤ 6|D| at distance 2. So
|V∖V_far| ≤ 10|D| ≤ 20T, and |E∖E_far| ≤ Σ_{v∉V_far} deg v = 3|V∖V_far| ≤ 60T. For N: a far vertex with k neighbours outside
V_far loses 3 − C(3−k, 2) ≤ 2k paths. There are ≤ 2·6|D| ≤ 24T edges from V_far to V∖V_far. So
3n − N ≤ 3·20T + 2·24T = 108T. Finally, 20p³ + 108p⁵ ≤ 60p³ + 60p⁵ for p² ≤ 5/6. ∎

**Lemma P.** There are absolute constants p_2 > 0 and C such that for all G as above and 0 ≤ p ≤ p_2:

    log P(no event of 𝓕*_G) ≤ −Y_far − ½ Σ_{A kept defect} p^{w(A)} + C n p⁶ ≤ −Y_far + C n p⁶.

*Proof.*
**P1 (MNPS).** By (0.4), ρ_4 ≤ 4(1+M)p ≤ 1/2 for p ≤ 1/(8(M+1)). MNPS Theorem 11 with k = 3, ε = 1/2 and K = K(3, 1/2) gives
log P ≤ −κ_1 + κ_2 − κ_3 + K(δ_{1,K} + Δ_{4,K}), where all sums run over dependency-connected sets of 𝓕*_G. To every term t
assign an *exponent* h(t) with |t| ≤ 6K p^{h(t)}:
* h = |U| for κ- and Δ-terms. A product over the blocks of a partition is ≤ p^{|U|}, and Σ|Möbius coefficients| ≤ 6 for
  size ≤ 3.
* h = |U| + min_{A∈𝒱} w(A) for δ-terms.

**P2 (exact part).** The following terms are computed exactly:
* the singletons of standard events: −|V_far|p³ − |E_far|p⁴ − (N − 3t)p⁵, with t the number of triangles of G_far, because
  exactly the 3t centred 2-paths spanning triangles are not standard events;
* the edge-local κ_2 and κ_3 terms: Lemma E per edge of E_far, valid because only deg u = deg v = 3 is used.

Their sum is −Y_far + 3t p⁵. The defect singletons give −Σ_{A kept defect} p^{w(A)}.

**P3 (high exponent).** Every remaining term with h ≥ 6 is bounded by 6K p⁶. These are the terms of clusters of size ≤ K, and
there are ≤ |𝓕*_G|(eM)^K ≤ C' n of them. So their total is ≤ C n p⁶. This class contains all δ_j-terms of standard-only clusters
(h ≥ |U| + 3 ≥ 7), all δ_1-terms of standard events (h ≥ 6), and all edge-local δ_2, δ_3 terms (h = 8).

**P4 (the complete list of terms with h ≤ 5), and where each is charged.**
* **C1.** κ-, Δ- or δ-terms of clusters 𝒱 (|𝒱| ≥ 2) that contain a defect. Charge to a defect A ∈ 𝒱. By W3(a),
  h ≥ |U| ≥ w(A) + 1. This includes pairs (B_P, A) in which a kept standard B_P is dominated by a kept defect A (|U| = 5 ≥ w(A) + 1),
  and every mixed standard/defect cluster.
* **C2.** δ_1-terms p^{2w(A)} of defects with 2w(A) ≤ 5. Charge to A: h = 2w(A) ≥ w(A) + 1.
* **C3.** κ- or Δ-terms of standard-only, non-edge-local clusters with |U| ≤ 5. By W3(b), |U| = 5 and G[W] ∈ {K3, K4−e,
  K_{2,3}+e}. Choose S_0 ⊆ W, the vertex set of a triangle or 4-cycle of G[W]. Then B_{S_0} ∈ 𝓕_G is a defect of weight 3, 2 or
  4 (triangle, diamond, induced C4), with |S_0| ≤ 4. Charge to A* = B_{S_0} if it is kept, else to the A* of Lemma D. Either way
  w(A*) ≤ 4 = h − 1.
  (Edge-local clusters have ≤ 3 events and no κ-terms outside P2. Standard non-edge-local clusters with |U| ≤ 4 do not exist,
  by W3(b).)
* **C4.** The bookkeeping surplus 3p⁵ of each triangle of G_far. Charge to the triangle's event (weight 3) if kept, else to the
  A* of Lemma D (weight ≤ 2). In both cases w(A*) ≤ 4.

No other terms have h ≤ 5. Singletons are covered by P2 or C2. Clusters of size ≥ 2 either contain a defect (C1) or are
standard-only. Standard-only ones are edge-local (κ-terms in P2, δ-terms in P3) or non-edge-local with |U| ≥ 5, which is C3 if
|U| = 5 (κ, Δ terms) and P3 otherwise; their δ-terms are in P3.

**P5 (charges per defect are bounded).** In every category the charged object together with the support S* of the receiving
defect lies in a G_far-connected vertex set of size ≤ R := 7·32 + 7.
* C1: S* ⊆ W. A cluster with |U| ≤ 5 has ≤ 2⁵ events, since the edge sets are distinct subsets of U, and W is G_far-connected
  by (0.3).
* C3 and C4: S_0 ⊆ W, |W| ≤ 5, and S* ∪ S_0 is G_far-connected by Lemma D.
* C2: trivial.

G_far has max degree 3, so the number of G_far-connected sets of size ≤ R containing a vertex of S* is bounded by a constant. Each
such set carries a bounded number of clusters and triangles. So every kept defect receives at most M_0 charges, with M_0 an
absolute constant. Distances must be taken in G_far here: G-balls may contain hubs of unbounded degree.

**P6 (conclusion).** Collecting P2–P5:

    log P ≤ −Y_far + 3t p⁵ − Σ_A p^{w(A)} + Σ_{charges} + C n p⁶ ≤ −Y_far − Σ_A p^{w(A)}(1 − 6K M_0 p) + C n p⁶,

because each charge to A is ≤ 6K p^{w(A)+1}. For p ≤ p_2 := min(1/(8(M+1)), 1/(12KM_0)), the bracket is ≥ ½. ∎

**Proof of Theorem S₃ (corrected wording).** For p ≤ p_+ = (36 ln n/n)^{1/3} → 0 and n ≥ n_0, steps 2–3 give the following.
Lemma P and Lemma Y give

    log R_G ≤ −τp² − Y_far + Cnp⁶ ≤ −Y − τp² + 60T(p³+p⁴+p⁵) + Cnp⁶ ≤ −Y − τp²/2 + Cnp⁶,

using τ ≥ T/6 and p ≤ 1/2160 (then 60T(p³+p⁴+p⁵) ≤ 180Tp³ ≤ Tp²/12 ≤ τp²/2). The H-side and the integration are exactly as in the text, and I re-derived them:
* (L) R_H ≥ e^{−Y−Cnp⁶} − Cnp⁶ − n^{−3}.
* Lemma 1 gives ∫_{p_+}^1 R_G ≤ n^{−3}.
* On [0, n^{−1/3}], Y ≤ 1 + O(n^{−1/3}) ≤ 2, and 1 − e^{−p²/2} ≥ p²/4. This gives the main term e^{−2}/(12n).
* The errors are ∫e^{−np³}np⁶ = O(n^{−4/3}) and ∫_0^{p_+} np⁶ = O(n^{−4/3}(ln n)^{7/3}).

Hence A(H) − A(G) ≥ 1/(12e²n) − o(1/n) ≥ 1/(120e²n). ∎

## Remaining gaps

* None in the logic, after the corrections above.
* As stated by the author, n_0 is not explicit. The H-side union bound alone needs p_+^{α_3} < 1/(6e) with α_3 ≈ 0.081, that is p_+ ≲ 10^{-15},
  i.e. n of order 10^{47}–10^{48} for the argument as written. So Theorem S₃ says nothing about computationally accessible n.
* External inputs are used as black boxes: MNPS Theorem 11 (statement re-checked at source), Friedman's second-eigenvalue
  theorem, and the Bollobás–Wormald girth distribution for random cubic graphs.
* The local certificate covers W3(b) completely, via the step argument. Lemma P's charging is a proof, not a computation. The
  irregular-graph run is corroboration only.

## Addendum (author, 2026-12-04, final consolidation): two corrections to the proofs above

The referee's text above is kept unchanged. Its consolidated replacement is `theory/fixed_degree_proof.md` §3–4.

1. **P6 counted the triangle term twice.**
   * P2 gives the exact part −Y_far + 3t₃p⁵, and C4 charges the same +3t₃p⁵ to triangle defects.
   * The first line of P6 writes "+3t p⁵" explicitly *and* includes the C4 charges in Σ_{charges}, which counts it twice.
   * The conclusion is unaffected: double counting a non-negative term only weakens an upper bound, and the final constant absorbs
     it.
   * Correct bookkeeping: log P ≤ −Y_far − Σ_A p^{w(A)} + Σ_{C1–C4} + Cnp⁶, where Σ_{C4} = 3t₃p⁵ (Lemma 4.4, P6, of the
     consolidated proof).
2. **W3(b) does not need the exact list at |U| = 5, nor any computation.** Step 4's s ≤ 6 can be derived first. Then Step 3's
   cases reduce to β ≤ 1, because a theta subgraph of girth ≥ 5 has ≥ 7 vertices, and two cyclic blocks sharing a vertex would
   need degree 4. So ex(s; {C₃, C₄}) is not needed. In C3, charge to the vertex set S₀ of a *shortest* cycle of G[W]. It is
   chordless, so |∂S₀| = |S₀| ≤ 4. Lemma D applies, since |S₀| ≤ 4. P5 then uses |W| ≤ 6 in place of |W| ≤ 5.

   The enumeration (`results/review_S3_*`, `experiments/check_cubic_defects.py`) remains as supplementary verification.
