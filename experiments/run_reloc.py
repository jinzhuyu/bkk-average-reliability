"""Run the degree-balancing relocation test over all connected graphs (n, m=nd/2) in parallel parts.

    python experiments/run_reloc.py N D [--parts P] [--workers W] [--exe bin/arel.exe]

Writes results/reloc/n{N}_m{M}.json (merged counts + list of graphs with M(G) <= 0 / no feasible move).
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENG = os.path.join(ROOT, "third_party", "bin", "geng.exe")


def part(n, m, i, P, exe, extra):
    g = subprocess.Popen([GENG, "-c", "-q"] + extra + [str(n), f"{m}:{m}"] + ([f"{i}/{P}"] if P > 1 else []),
                         stdout=subprocess.PIPE)
    a = subprocess.Popen([exe, "reloc", "--tag", f"{i}/{P}"], stdin=g.stdout, stdout=subprocess.PIPE, text=True)
    g.stdout.close()
    out, _ = a.communicate()
    g.wait()
    return json.loads(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("n", type=int)
    ap.add_argument("d", type=int)
    ap.add_argument("--parts", type=int, default=4)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--exe", default=os.path.join(ROOT, "bin", "arel_dev.exe"))
    ap.add_argument("--geng-extra", default="")
    ap.add_argument("--suffix", default="")
    a = ap.parse_args()
    m = a.n * a.d // 2
    extra = a.geng_extra.split() if a.geng_extra else []
    t0 = time.time()
    with ThreadPoolExecutor(a.workers) as ex:
        res = list(ex.map(lambda i: part(a.n, m, i, a.parts, a.exe, extra), range(a.parts)))
    keys = ["graphs", "irregular", "moves", "no_feasible", "M_pos", "M_zero", "M_neg", "float_uncertain_moves",
            "shared_pos", "shared_zero", "shared_neg", "shared_none"]
    tot = {k: sum(r[k] for r in res) for k in keys}
    tot.update({"n": a.n, "d": a.d, "m": m, "geng_extra": a.geng_extra, "wall_seconds": round(time.time() - t0, 1),
                "bad": [b for r in res for b in r["bad"]]})
    os.makedirs(os.path.join(ROOT, "results", "reloc"), exist_ok=True)
    with open(os.path.join(ROOT, "results", "reloc", f"n{a.n}_m{m}{a.suffix}.json"), "w") as f:
        json.dump(tot, f, indent=1)
    s = {k: tot[k] for k in tot if k != "bad"}
    s["n_bad"] = len(tot["bad"])
    s["bad_head"] = tot["bad"][:10]
    print(json.dumps(s))


if __name__ == "__main__":
    main()
