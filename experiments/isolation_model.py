"""Compare the exact gap Delta(n,d) with the 'deficient-vertex isolation' model.

Model: an irregular degree sequence with the minimum excess (signature (d-1)^1 d^(n-2) (d+1)^1) adds
p^(d-1) - 2p^d + p^(d+1) = p^(d-1)(1-p)^2 to the expected number of isolated vertices, so
R_irr ~ R_reg * exp(-p^(d-1)(1-p)^2). The model gap is int_0^1 R_reg(p) (exp(-p^(d-1)(1-p)^2) - 1) dp,
using the exact reliability polynomial of the best regular graph. Output: results/isolation_model.md
"""
import glob, json, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = []
for fn in glob.glob(os.path.join(ROOT, "results", "exhaustive", "n*_m*.json")):
    if os.path.basename(fn).count("_") != 1:
        continue
    r = json.load(open(fn))
    if r.get("geng_extra") or not r.get("top_irregular") or r["d"] < 3:
        continue
    n, d, m = r["n"], r["d"], r["m"]
    ps = np.linspace(0, 1, 40001); q = 1 - ps
    R = lambda N: sum(N[k] * q**k * ps**(m - k) for k in range(m + 1))
    Rr, Ri = R(r["top_regular"][0]["N"]), R(r["top_irregular"][0]["N"])
    exact = np.trapezoid(Ri - Rr, ps)
    model = np.trapezoid(Rr * (np.exp(-ps**(d - 1) * (1 - ps)**2) - 1), ps)
    rows.append((n, d, exact, model))
rows.sort()
out = ["| n | d | Δ exact | Δ model (isolation excess) | exact/model | n·Δ |", "|---|---|---|---|---|---|"]
for n, d, e, mo in rows:
    out.append(f"| {n} | {d} | {e:.4e} | {mo:.4e} | {e/mo:.3f} | {n*e:.4f} |")
open(os.path.join(ROOT, "results", "isolation_model.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
