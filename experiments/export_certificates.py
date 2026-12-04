"""Export certificate data for every exhaustively computed (n,d): the regular and irregular maximizers.

    python experiments/export_certificates.py            -> graphs/certificates.csv, graphs/certificates.md

For each maximizer the exact A = S/(m+1)! from the scan (arel, C++) is recomputed by the independent Python
deletion-contraction code (src/arpy.py, memoized multigraph contraction). The recheck is attempted for every graph and
reported per row ('dc' if it agrees, 'FAIL' if not, 'skipped' if over the time budget).
"""
from __future__ import annotations

import csv
import glob
import json
import os
import sys
import time
from fractions import Fraction
from concurrent.futures import ProcessPoolExecutor, TimeoutError as FTE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
import arpy  # noqa: E402


def recheck(g6):
    G = arpy.from_g6(g6)
    N = arpy.N_vector(G)
    return [int(x) for x in N], str(arpy.AR_exact(N, G.number_of_edges()))


def main():
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 600.0
    rows = []
    for fn in sorted(glob.glob(os.path.join(ROOT, "results", "exhaustive", "n*_m*.json"))):
        if os.path.basename(fn).count("_") != 1:
            continue
        r = json.load(open(fn))
        if r.get("geng_extra"):
            continue
        for role, key in (("regular_max", "top_regular"), ("irregular_max", "top_irregular")):
            lst = r.get(key) or []
            if not lst:
                continue
            x = lst[0]
            rows.append(dict(n=r["n"], d=r["d"], m=r["m"], role=role, g6=x["g6"], degrees=x["degs"],
                             A_exact=x["ar_exact"], A_float=f"{float(Fraction(x['ar_exact'])):.12f}",
                             N=" ".join(str(t) for t in x["N"]), count=r["count"]))
    rows.sort(key=lambda z: (z["n"], z["d"], z["role"]))
    with ProcessPoolExecutor(6) as ex:
        futs = [ex.submit(recheck, z["g6"]) for z in rows]
        t0 = time.time()
        for z, f in zip(rows, futs):
            try:
                N, A = f.result(timeout=max(1.0, budget - (time.time() - t0)))
                z["recheck"] = "dc" if A == z["A_exact"] else "FAIL"
            except FTE:
                z["recheck"] = "skipped"
        ex.shutdown(wait=False, cancel_futures=True)
    out = os.path.join(ROOT, "graphs", "certificates.csv")
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    md = ["# Certificates: AR-maximizers per (n,d)", "",
          "Exact A = S/(m+1)! from the exhaustive scan (`src/arel.cpp`; leaders re-evaluated by the independent vsr routine).",
          "Column *recheck*: `dc` = recomputed independently by Python deletion–contraction (`src/arpy.py`) and equal;",
          "`skipped` = over the time budget. N = (N_0..N_m), N_k = # connected spanning subgraphs with k edges.", "",
          "| n | d | m | #graphs | role | g6 | degrees | A (exact) | A | recheck |", "|---|---|---|---|---|---|---|---|---|---|"]
    for z in rows:
        md.append(f"| {z['n']} | {z['d']} | {z['m']} | {z['count']} | {z['role']} | `{z['g6']}` | {z['degrees']} | {z['A_exact']} | {z['A_float']} | {z['recheck']} |")
    open(os.path.join(ROOT, "graphs", "certificates.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print(sum(z["recheck"] == "dc" for z in rows), "dc-verified,", sum(z["recheck"] == "FAIL" for z in rows), "FAIL,",
          sum(z["recheck"] == "skipped" for z in rows), "skipped of", len(rows))


if __name__ == "__main__":
    main()
