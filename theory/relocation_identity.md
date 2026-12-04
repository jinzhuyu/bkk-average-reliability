# Exact identities for single-edge relocations

Status legend: **[proved]** = complete proof below, checked; **[classical]** = known result, proof
reproduced; **[empirical]** = computational evidence only.

Conventions. G = (V,E) simple graph, p ∈ [0,1] = edge *failure* probability (so 1 − p = survival).
R_G(p) = P(surviving spanning subgraph connected); R_G ≡ 0 if G is disconnected.
A(G) = ∫_0^1 R_G(p) dp. For distinct a, b ∈ V,

    Π_G(a|b)(p) = P(surviving subgraph has exactly two components, a and b in different ones).

## Lemma 1 (edge addition) [proved]
For any graph F and any non-edge e = uv of F:  R_{F+e} = R_F + (1−p) Π_F(u|v).

*Proof.* Condition on e. If e fails (prob. p), F+e survives connected iff F does. If e survives
(prob. 1−p), the surviving graph is connected iff F's surviving graph is connected, or has exactly two
components separating u and v. Hence R_{F+e} = pR_F + (1−p)(R_F + Π_F(u|v)). ∎

## Corollary 2 (relocation formula) [proved]
Let e ∈ E(G), f ∉ E(G), F = G − e, H = F + f. Then

    R_H − R_G = (1−p)[Π_F(f) − Π_F(e)],
    A(H) − A(G) = Σ_k [ν_k(f) − ν_k(e)] · (k+1)!(m−1−k)!/(m+1)!,

where ν_k(xy) = # spanning subgraphs of F with k edges and exactly two components, x and y in
different components. (Π_F(xy) = Σ_k ν_k(xy)(1−p)^k p^{m−1−k}, and
∫_0^1 (1−p)^{k+1}p^{m−1−k} dp = (k+1)!(m−1−k)!/(m+1)!.)

**Necessary condition for AR-optimality.** If G maximizes A over 𝒢_{n,m}, then for all e ∈ E, f ∉ E with
G − e + f connected: Σ_k w_k ν_k^{G−e}(e) ≥ Σ_k w_k ν_k^{G−e}(f), w_k = (k+1)!(m−1−k)!.
Equivalently, every edge of an optimal graph is at least as valuable a "unique reconnector" as any
non-edge, relative to the rest of the graph.

## Lemma 3 (identification) [proved]
For distinct a, b let G/ab be the multigraph obtained by identifying a and b (the edge ab, if present,
becomes a loop, which is irrelevant). Then R_{G/ab} = R_G + Π_G(a|b).

*Proof.* The surviving subgraph of G/ab is connected iff that of G is connected or has exactly two
components separating a and b. ∎

## Lemma 4 (component decomposition of Π(a|b)) [proved]
Let W = V∖{a,b} and let H_0 be the random surviving subgraph of G[W]. For a component K of H_0 put
s_K = |N(a) ∩ K|, t_K = |N(b) ∩ K|, and π_K = p^{s_K} + p^{t_K} − 2p^{s_K+t_K}. Then

    Π_G(a|b) = p^{[ab∈E]} · E[ ∏_{K component of H_0} π_K ].

*Proof.* Given H_0, the event "exactly two components separating a and b" happens iff ab fails (if it is
an edge) and every component K is joined by a surviving edge to exactly one of a, b. Each side is then
automatically connected. The joining events for different K use disjoint edge sets, so they are
conditionally independent. P(K joined to a only) = (1−p^{s_K})p^{t_K} and P(K joined to b only)
= p^{s_K}(1−p^{t_K}). Their sum is π_K. ∎

## Theorem 5 (one-endpoint relocation identity) [proved; VERIFIED 2026-12-03 by independent referee, `reports/review_dense.md` §1; elementary — derived by the standard Kelmans identification argument, no explicit prior statement found]
Let h, ℓ, x be distinct, hx ∈ E, ℓx ∉ E, G' = G − hx + ℓx. With s_K = |N_G(ℓ)∩K|, t_K = |N_G(h)∩K|
(computed in G) and K_x the component of H_0 = random subgraph of G − h − ℓ containing x:

    R_{G'}(p) − R_G(p) = (1−p) p^{[hℓ∈E]} E[ ∏_{K≠K_x} π_K · ( p^{s(K_x)} − p^{t(K_x)−1} ) ].

*Proof.* G/hℓ ≅ G'/hℓ, because the merged vertex is joined to x in both. By Lemma 3,
R_{G'} − R_G = Π_G(h|ℓ) − Π_{G'}(h|ℓ). H_0 is the same random graph for G and G'. In Lemma 4, only K_x
changes, with (s,t) ↦ (s+1, t−1). So π − π' = p^s + p^t − p^{s+1} − p^{t−1} = (1−p)(p^s − p^{t−1}). ∎

Consequences.
* **Pointwise criterion.** If every connected K ⊆ V∖{h,ℓ} (connected in G − h − ℓ) with x ∈ K satisfies
  |N(h)∩K| ≥ |N(ℓ)∩K| + 1, then R_{G'} ≥ R_G on [0,1].
* **Small-p behaviour — CORRECTED (2026-12-03, review item 1).** The earlier text claimed: "if G − h − ℓ is connected, then
  R_{G'} − R_G = p^{deg ℓ}(1 + O(p)) > 0 for small p". **This is false.** Counterexample (n = 8, m = 12, h = 0, ℓ = 1, x = 2),
  E(G) = {02, 05, 06, 07, 13, 14, 23, 34, 24, 45, 56, 67}. G is bridgeless, G − h − ℓ is connected, and G' = G − 02 + 12 has the bridge 45.
  Exactly, R_{G'} − R_G = −p(1−p)⁷(4p²+3p+1)(6p²+3p+1) < 0 on (0,1), with A(G) = 764/2145 and A(G') = 1939/6435
  (`experiments/check_relocation_smallp.py`, two independent evaluators). The flaw: G − h − ℓ being connected does not make H_0
  connected with probability 1 − o(p^{deg ℓ}). The bridge 45 of G − h − ℓ fails with probability p, and then the component
  {5,6,7} touches only h (π ≈ 1) while K_x = {2,3,4} has s(K_x) = 2 ≥ t(K_x) − 1 = 0. That contributes −p.
  The false statement was not used anywhere else in the project (checked by search; the dense-regime proofs use the identity directly).

  **Proposition 5a [proved].** Let s_0 = deg ℓ − [hℓ∈E] and t_0 = deg h − [hℓ∈E]. Suppose deg h ≥ deg ℓ + 2, and G − h − ℓ is
  connected with edge connectivity λ' ≥ s_0 + 1 (λ' = ∞ if it has one vertex). Then R_{G'}(p) − R_G(p) = p^{deg ℓ}(1 + O(p)) as p → 0.
  In particular R_{G'} > R_G on some interval (0, p_0).
  *Proof.* Write Φ = ∏_{K≠K_x} π_K · (p^{s(K_x)} − p^{t(K_x)−1}). Each π_K is a probability, so π_K ∈ [0,1], and
  |p^s − p^{t−1}| ≤ 1. Hence |Φ| ≤ 1. On the event that H_0 is connected, K_x = V ∖ {h,ℓ} and Φ = p^{s_0} − p^{t_0−1}.
  H_0 is disconnected only if all edges of some cut of G − h − ℓ fail, so P(H_0 disconnected) ≤ 2^{n} p^{λ'}. By Theorem 5,
  ΔR = (1−p)p^{[hℓ∈E]}[p^{s_0} − p^{t_0−1} + O(p^{λ'})]. Here t_0 − 1 ≥ s_0 + 1 and λ' ≥ s_0 + 1, so ΔR = p^{[hℓ∈E]+s_0}(1 + O(p)),
  and [hℓ∈E] + s_0 = deg ℓ. ∎
  The hypothesis λ' ≥ s_0 + 1 cannot be dropped: in the counterexample λ' = 1 ≤ s_0 = 2. Exhaustive check over all connected graphs
  with n ≤ 7: all 3,568 relocations satisfying the hypotheses have leading term exactly +p^{deg ℓ}. 90 relocations violate the
  hypothesis and have a leading term that is negative or of lower order than p^{deg ℓ}.
* If {h,ℓ} separates G, all leading terms can also cancel. Example: `GCQrUo`, where ΔR ≡ 0 (a Whitney twist; see below).
* Negative contributions come only from configurations where K_x holds at least as many neighbours
  of ℓ as of h.

## Theorem 6 (Kelmans 1981) [classical; short proof via Lemma 4]
For vertices a, b let A = N(a)∖N[b], B = N(b)∖N[a], C = N(a)∩N(b). The Kelmans transform Γ' of Γ
replaces every edge bx (x ∈ B) by ax. Then R_{Γ'}(p) ≤ R_Γ(p) for all p ∈ [0,1].

*Proof.* Γ/ab ≅ Γ'/ab, so R_Γ − R_{Γ'} = Π_{Γ'}(a|b) − Π_Γ(a|b) by Lemma 3. Use Lemma 4 with the common
H_0. For a component K let α = |A∩K|, β = |B∩K|, γ = |C∩K|. Then
π_K(Γ) = p^{α+γ} + p^{β+γ} − 2p^{α+β+2γ} and π_K(Γ') = p^{α+β+γ} + p^{γ} − 2p^{α+β+2γ}, so
π_K(Γ') − π_K(Γ) = p^γ(1 − p^α)(1 − p^β) ≥ 0 for every K. Hence ∏π(Γ') ≥ ∏π(Γ) pointwise in H_0. ∎

**Corollary 7 (nested relocation) [proved; classical — this is "swing surgery", Satyanarayana–Schoppmann–Suffel 1992; Romero 2022 survey, Cor. 1. Attribution added 2026-12-03 after the novelty review].** If deg b ≥ deg a + 2 and N(a)∖{b} ⊆ N(b), then for every
x ∈ N(b)∖N[a], G' = G − bx + ax satisfies R_{G'} ≥ R_G on [0,1], and D(G') < D(G).
*Proof.* Apply the Kelmans transform at (a ← b) to G'. a receives all of b's private neighbours in G',
which together with x is N_G(b)∖{a}; b keeps N_G(a)∖{b}. The result is G with the labels a, b swapped,
so R_G ≤ R_{G'}. D drops by 2(deg b − deg a) − 2 ≥ 2. ∎

## Theorem 8 (d = n − 2) [classical, Kelmans 1981 (K_n minus a matching is UMRG); AR consequence proved]
For even n ≥ 4 and m = n(n−2)/2, every irregular G ∈ 𝒢_{n,m} satisfies R_G ≤ R_{K_n − PM} on [0,1], with
strict inequality near p = 0. Hence A(G) < A(K_n − PM). **Strong conjecture holds for d = n−2.**

*Proof.* F = Ḡ has n/2 edges and is not a perfect matching. So F has an isolated vertex b (universal in
G) and a vertex a with deg_F a ≥ 2. Then N_G(a)∖{b} ⊆ N_G(b) = V∖{b} and deg_G b − deg_G a ≥ 2.
Corollary 7 gives G' (simple, connected) with R_{G'} ≥ R_G and smaller D. Iterating ends at a regular
graph, and the only (n−2)-regular graph is K_n − PM. Strictness: an irregular G has a vertex of degree
≤ n−3, so 1 − R_G(p) ≥ p^{n−3}. But λ(K_n − PM) = n − 2, so 1 − R_{K_n−PM}(p) = O(p^{n−2}). ∎

## Whitney twists [proved; consequence for the strong conjecture]
If {u,v} is a 2-separation, G = G_1 ∪ G_2 with V(G_1) ∩ V(G_2) = {u,v}, the twist G^τ re-glues G_2 with u
and v exchanged. G and G^τ have the same cycle matroid (Whitney), hence the same Tutte polynomial,
R_G ≡ R_{G^τ}, and A(G) = A(G^τ). Degrees change: deg^τ(u) = deg_{G_1}(u) + deg_{G_2}(v), and similarly
for v.
* **Observation.** If some AR-optimal d-regular graph has a 2-separation with deg_{G_2}(u) ≠ deg_{G_2}(v),
  its twist is an irregular optimal graph, and the **strong** conjecture fails for that (n,d) while the
  weak one is unaffected. So the strong conjecture needs every AR-optimal regular graph to be "twist-rigid".
  3-connected graphs always are.
* **Empirical.** `GCQrUo` (n=8, m=12, degrees 2,3⁶,4) is the twist of a cubic graph. That is why its best
  degree-balancing relocation has ΔA = 0 exactly.
