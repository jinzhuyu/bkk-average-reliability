"""Exhaustive AR scan over all connected graphs with n vertices and m = n*d/2 edges.

    python experiments/run_exhaustive.py N D [--parts P] [--top K] [--geng-extra "-d2"]

geng (nauty 2.9.3) generates every non-isomorphic connected graph (optionally with extra
degree restrictions); the work is split with geng's res/mod mechanism into P independent
parts, each piped into `arel scan`.  Results of the parts are merged, then the leading
regular / irregular candidates are certified exactly:
  * N-vectors recomputed with the vertex-subset recursion (independent algorithm),
  * AR computed as an exact Fraction  S(G)/(m+1)!,
  * all graphs tied (within float tolerance) with each class maximum are listed exactly.
Output: results/exhaustive/n{N}_m{M}{suffix}.json
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
import arpy  # noqa: E402

AREL = os.path.join(ROOT, "bin", "arel.exe")
GENG = os.path.join(ROOT, "third_party", "bin", "geng.exe")


def run_part(n, m, extra, i, parts, top, method):
    cmd_g = [GENG, "-c", "-q"] + extra + [str(n), f"{m}:{m}"] + ([f"{i}/{parts}"] if parts > 1 else [])
    g = subprocess.Popen(cmd_g, stdout=subprocess.PIPE)
    a = subprocess.Popen([AREL, "scan", "--top", str(top), "--method", method, "--tag", f"{i}/{parts}"],
                         stdin=g.stdout, stdout=subprocess.PIPE, text=True)
    g.stdout.close()
    out, _ = a.communicate()
    g.wait()
    if a.returncode != 0 or g.returncode != 0:
        raise RuntimeError(f"part {i} failed: geng rc={g.returncode} arel rc={a.returncode}")
    return json.loads(out)


def exact_from_entry(e):
    N = [int(x) for x in e["N"]]
    return arpy.AR_exact(N), N


def vsr_N(g6s):
    if not g6s:
        return {}
    out = subprocess.run([AREL, "eval", "--method", "vsr"], input="\n".join(g6s) + "\n",
                         capture_output=True, text=True, check=True).stdout
    res = {}
    for line in out.strip().splitlines():
        p = line.split()
        res[p[0]] = [int(x) for x in p[6].split(",")]
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("n", type=int)
    ap.add_argument("d", type=int)
    ap.add_argument("--parts", type=int, default=8)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--top", type=int, default=40)
    ap.add_argument("--geng-extra", default="")
    ap.add_argument("--method", default="fdp")
    ap.add_argument("--suffix", default="")
    args = ap.parse_args()
    n, d = args.n, args.d
    assert (n * d) % 2 == 0
    m = n * d // 2
    extra = args.geng_extra.split() if args.geng_extra else []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(run_part, n, m, extra, i, args.parts, args.top, args.method) for i in range(args.parts)]
        parts = [f.result() for f in futs]
    wall = time.time() - t0
    count = sum(p["count"] for p in parts)
    nreg = sum(p["n_regular"] for p in parts)
    nirr = sum(p["n_irregular"] for p in parts)
    regs = [e for p in parts for e in p["top_regular"]]
    irrs = [e for p in parts for e in p["top_irregular"]]
    sig = {}
    for p in parts:
        for e in p["best_by_degree_signature"]:
            if e["degs"] not in sig or e["ar"] > sig[e["degs"]]["ar"]:
                sig[e["degs"]] = e
    bymin = {}
    for p in parts:
        for e in p["best_irregular_by_mindeg"]:
            md = int(e["degs"].split("^")[0])
            if md not in bymin or e["ar"] > bymin[md]["ar"]:
                bymin[md] = e
    regs.sort(key=lambda e: -e["ar"])
    irrs.sort(key=lambda e: -e["ar"])

    # exact certification of leading candidates (recompute N independently by vsr)
    lead = regs[: args.top] + irrs[: args.top]
    vs = vsr_N([e["g6"] for e in lead])
    def cert(lst):
        out = []
        for e in lst[: args.top]:
            a, N = exact_from_entry(e)
            N2 = vs.get(e["g6"])
            assert N2 == N, f"independent recomputation mismatch for {e['g6']}"
            out.append({"g6": e["g6"], "degs": e["degs"], "ar_float": float(a), "ar_exact": f"{a.numerator}/{a.denominator}", "N": N})
        out.sort(key=lambda x: -Fraction(x["ar_exact"]))
        return out
    creg, cirr = cert(regs), cert(irrs)
    res = {
        "n": n, "d": d, "m": m, "geng_extra": args.geng_extra, "count": count, "n_regular": nreg,
        "n_irregular": nirr, "wall_seconds": round(wall, 2), "parts": args.parts,
        "cpu_seconds_sum": round(sum(p["seconds"] for p in parts), 2),
    }
    if creg:
        best_r = Fraction(creg[0]["ar_exact"])
        res["best_regular_exact"] = creg[0]["ar_exact"]
        res["best_regular_float"] = float(best_r)
        res["regular_maximizers"] = [x["g6"] for x in creg if Fraction(x["ar_exact"]) == best_r]
    if cirr:
        best_i = Fraction(cirr[0]["ar_exact"])
        res["best_irregular_exact"] = cirr[0]["ar_exact"]
        res["best_irregular_float"] = float(best_i)
        res["irregular_maximizers"] = [x["g6"] for x in cirr if Fraction(x["ar_exact"]) == best_i]
    if creg and cirr:
        gap = Fraction(cirr[0]["ar_exact"]) - Fraction(creg[0]["ar_exact"])
        res["gap_irr_minus_reg_exact"] = f"{gap.numerator}/{gap.denominator}"
        res["gap_irr_minus_reg_float"] = float(gap)
        # rank of the best irregular graph among all graphs (how many regular graphs beat it)
        res["n_regular_above_best_irregular_in_toplist"] = sum(1 for x in creg if Fraction(x["ar_exact"]) > Fraction(cirr[0]["ar_exact"]))
        res["verdict"] = ("IRREGULAR BEATS REGULAR" if gap > 0 else ("TIE" if gap == 0 else "regular strictly best"))
    res["top_regular"] = creg
    res["top_irregular"] = cirr
    res["best_irregular_by_mindeg"] = sorted(bymin.values(), key=lambda e: -e["ar"])
    res["best_by_degree_signature"] = sorted(sig.values(), key=lambda e: -e["ar"])[:60]
    outdir = os.path.join(ROOT, "results", "exhaustive")
    os.makedirs(outdir, exist_ok=True)
    fn = os.path.join(outdir, f"n{n}_m{m}{args.suffix}.json")
    with open(fn, "w") as f:
        json.dump(res, f, indent=1)
    summ = {k: res[k] for k in res if k not in ("top_regular", "top_irregular", "best_by_degree_signature", "best_irregular_by_mindeg")}
    print(json.dumps(summ))


if __name__ == "__main__":
    main()
