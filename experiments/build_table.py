"""Build the Milestone-1 Δ(n,d) table from results/exhaustive/*.json.

    python experiments/build_table.py  > results/delta_table.md

For each admissible (n,d): counts, exact A*_reg and A*_irr, Δ (absolute, relative), number of
regular graphs ranked above the best irregular graph, uniqueness of maximizers, vertex/edge
connectivity of the regular maximizer (twist rigidity check, hypothesis H3), and the top irregular graphs.
"""
from __future__ import annotations

import glob
import json
import os
import sys
from fractions import Fraction

import networkx as nx

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
import arpy  # noqa: E402


def load():
    rows = {}
    for fn in glob.glob(os.path.join(ROOT, "results", "exhaustive", "n*_m*.json")):
        base = os.path.basename(fn)
        if base.count("_") != 1:  # skip suffixed variants (e.g. restricted runs)
            continue
        r = json.load(open(fn))
        if r.get("geng_extra"):
            continue
        rows[(r["n"], r["d"])] = r
    return rows


def twist_info(g6):
    G = arpy.from_g6(g6)
    kappa = nx.node_connectivity(G)
    lam = nx.edge_connectivity(G)
    degchanging = None
    if kappa == 2:
        degchanging = False
        for u, v in nx.all_node_cuts(G, k=2):
            pass
        # explicit 2-separation check
        for u in G:
            for v in G:
                if u >= v:
                    continue
                H = G.copy()
                H.remove_nodes_from([u, v])
                comps = list(nx.connected_components(H))
                if len(comps) < 2:
                    continue
                for c in comps:
                    du = sum(1 for w in G[u] if w in c)
                    dv = sum(1 for w in G[v] if w in c)
                    if du != dv:
                        degchanging = True
    return kappa, lam, degchanging


def main():
    rows = load()
    out = []
    out.append("| n | d | m | #connected graphs | #regular | A*_reg (exact) | A*_reg | A*_irr | Δ = A*_irr − A*_reg | Δ/A*_reg | #reg above best irr | unique reg max? | unique irr max? | κ, λ of reg max | best regular g6 | best irregular g6 (degrees) |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    details = []
    for (n, d) in sorted(rows):
        r = rows[(n, d)]
        reg = r.get("top_regular", [])
        irr = r.get("top_irregular", [])
        Ar = Fraction(r["best_regular_exact"]) if reg else None
        Ai = Fraction(r["best_irregular_exact"]) if irr else None
        kappa, lam, tw = twist_info(reg[0]["g6"]) if reg else (None, None, None)
        if Ai is not None:
            gap = Ai - Ar
            above = sum(1 for x in reg if Fraction(x["ar_exact"]) > Ai)
            above_s = f"{above}" if above < len(reg) or len(reg) == r["n_regular"] else f"≥{above}"
            row = (f"| {n} | {d} | {r['m']} | {r['count']} | {r['n_regular']} | {Ar.numerator}/{Ar.denominator} | {float(Ar):.10f} | "
                   f"{float(Ai):.10f} | {float(gap):+.4e} | {float(gap/Ar):+.3%} | {above_s} | {len(r['regular_maximizers']) == 1} | "
                   f"{len(r['irregular_maximizers']) == 1} | {kappa}, {lam} | `{reg[0]['g6']}` | `{irr[0]['g6']}` ({irr[0]['degs']}) |")
        else:
            row = (f"| {n} | {d} | {r['m']} | {r['count']} | {r['n_regular']} | {Ar.numerator}/{Ar.denominator} | {float(Ar):.10f} | "
                   f"— | — (no irregular graph) | — | — | {len(r['regular_maximizers']) == 1} | — | {kappa}, {lam} | `{reg[0]['g6']}` | — |")
        out.append(row)
        if irr:
            det = [f"### (n,d) = ({n},{d}), m = {r['m']}: top irregular graphs vs best regular A*_reg = {float(Ar):.10f}", "",
                   "| rank among irregular | g6 | degrees | A (float) | A − A*_reg | (A − A*_reg)/A*_reg |", "|---|---|---|---|---|---|"]
            for i, x in enumerate(irr[:8]):
                a = Fraction(x["ar_exact"])
                det.append(f"| {i+1} | `{x['g6']}` | {x['degs']} | {float(a):.10f} | {float(a-Ar):+.4e} | {float((a-Ar)/Ar):+.3%} |")
            det.append("")
            det.append(f"Top regular graphs: " + ", ".join(f"`{x['g6']}` {float(Fraction(x['ar_exact'])):.8f}" for x in reg[:5]))
            det.append("")
            details.append("\n".join(det))
    print("\n".join(out))
    print()
    print("\n\n".join(details))


if __name__ == "__main__":
    main()
