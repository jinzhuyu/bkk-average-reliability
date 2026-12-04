# Research specification (condensed, with corrections)

Source: the project brief supplied by the user (2026-12-02), corrected by the user on 2026-12-03.
This file restates the problem precisely; the full brief's workflow requirements are summarized at the end.

## Problem

`G = (V,E)` finite, simple, connected, undirected; `n = |V|`, `m = |E|`. Vertices are perfect, each edge
fails independently with probability `p` (the BKK paper writes `q`; the integral is the same).
`R_G(p)` = probability the surviving spanning subgraph is connected.

Average reliability:  `A(G) = ∫_0^1 R_G(p) dp`.

Let `d = 2m/n` be an integer.
* `𝒢_{n,m}`: connected simple graphs with `n` vertices and `m` edges.
* `𝒢^reg_{n,d}`: connected simple `d`-regular graphs on `n` vertices (assumed nonempty: admissible pairs).

### Conjecture (Brown–Kolokolnikov–Kooij 2024) — corrected statement

**Weak version.**
```
max_{G ∈ 𝒢_{n,m}} A(G)  =  max_{G ∈ 𝒢^reg_{n,d}} A(G)
```
i.e. at least one globally AR-optimal graph is regular.

**Strong version.** Every globally AR-optimal graph in `𝒢_{n,m}` is regular.

Strong ⇒ weak; not conversely.

Define, whenever the classes are nonempty,
```
A*_reg(n,d) = max_{G ∈ 𝒢^reg_{n,d}} A(G),
A*_irr(n,d) = max_{G ∈ 𝒢_{n,m} \ 𝒢^reg_{n,d}} A(G),
Δ(n,d)      = A*_irr(n,d) − A*_reg(n,d).
```
* `Δ(n,d) > 0` disproves both versions for that pair.
* `Δ(n,d) = 0` (an irregular graph attains the global optimum) disproves the strong version only.
* `Δ(n,d) < 0` for a pair means both versions hold for that pair, and the regular maximizers are the
  only global maximizers.

Verbatim statement in the paper (Brown, Kolokolnikov, Kooij, *Networks* 84(1) (2024) 51–63, §6):
> "**Conjecture.** Among all the graphs with a fixed number of nodes n and a fixed integer average degree d,
> the graph that maximizes the average reliability is a d−regular graph."

Scope question (simple graphs vs multigraphs): see `PROOF_STATUS.md` §1.

## Equivalent exact forms used

* `R_G(p) = Σ_k N_k (1−p)^k p^{m−k}`, `N_k` = # connected spanning subgraphs with `k` edges.
* `A(G) = (1/(m+1)) Σ_k N_k / C(m,k) = S(G)/(m+1)!`, `S(G) = Σ_k N_k k!(m−k)!` (exact integer comparison).
* `A(G) = 1 − (1/(m+1)) Σ_k C_k / C(m,k)`, `C_k` = # disconnecting `k`-subsets.
* `A(G) = E[T_G]/(m+1)`, `T_G` = # edges deleted (uniform random order) until disconnection.
* Tutte: for connected `G`, `R_G(p) = p^{m−n+1} (1−p)^{n−1} T_G(1, 1/p)`.

## Workflow requirements (from the brief)

* No fabrication; distinguish proved / computationally certified / empirical / disproved / unresolved.
* Exact arithmetic for any certification; independent implementations cross-checked.
* Counterexample certification needs the full regular class (or a rigorous upper bound on it) plus an
  exact value for the irregular graph, with explicit graph data.
* Project layout: `literature/ src/ tests/ experiments/ results/ graphs/ theory/ reports/`, key documents
  `README.md, RESEARCH_PLAN.md, RESEARCH_LOG.md, HYPOTHESES.md, FAILED_APPROACHES.md, VERIFIED_RESULTS.md,
  PROOF_STATUS.md, FINAL_REPORT.md`.

## User priorities (2026-12-03)

1. Milestone 1 first and nothing else: exact, verified `A(G)` for all connected simple graphs for every
   admissible `(n,d)` with `n ≤ 10`, plus `n = 11–12` for `d = 3` (note: `(11,3)` is inadmissible since
   `nd` is odd, so this means `(12,3)`); a `Δ(n,d)` table; top irregular graphs and their distance from
   the best regular graph.
2. Independent check of `A(G)` through an existing Tutte-polynomial implementation.
3. The Entropy 2024 paper (Kolokolnikov) concerns *algebraic connectivity*, not average reliability; it is
   motivation for counterexample search only.
4. Check BKK's scope (simple vs multi), record in `PROOF_STATUS.md`; test the multigraph version too.
5. Check arXiv 2025–2026 (incl. arXiv:2603.01256) and works citing 10.1002/net.22215.
6. Save progress to `RESEARCH_LOG.md` after every major step. Skip Lean and the manuscript until a
   result exists.
