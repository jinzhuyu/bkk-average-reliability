"""Test the strong 'max -> min, every x' relocation rule with exact big-integer arithmetic (any m).

For every connected irregular G in G_{n,m} (m = nd/2), every h of maximum degree, every l of minimum degree and
every x in N(h) \\ N[l] with G' = G - hx + lx connected, compute the exact sign of A(G') - A(G).
Also record whether Delta N_k >= 0 for all k (coefficientwise => R_{G'} >= R_G on [0,1]).

    python experiments/maxmin_all_x.py N D [--exe bin/arel_dev.exe] [--parts P --workers W]

Writes results/maxmin/n{N}_m{M}.json.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from math import factorial

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENG = os.path.join(ROOT, "third_party", "bin", "geng.exe")


def g6_decode(s):
    data = [ord(c) - 63 for c in s.strip()]
    n = data[0]
    bits = []
    for v in data[1:]:
        for k in range(5, -1, -1):
            bits.append((v >> k) & 1)
    adj = [0] * n
    idx = 0
    for j in range(1, n):
        for i in range(j):
            if bits[idx]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            idx += 1
    return n, adj


def g6_encode(n, adj):
    bits = []
    for j in range(1, n):
        for i in range(j):
            bits.append((adj[i] >> j) & 1)
    while len(bits) % 6:
        bits.append(0)
    out = [chr(n + 63)]
    for k in range(0, len(bits), 6):
        v = 0
        for b in bits[k:k + 6]:
            v = (v << 1) | b
        out.append(chr(v + 63))
    return "".join(out)


def connected(n, adj):
    seen = 1
    frontier = 1
    while frontier:
        nxt = 0
        f = frontier
        while f:
            v = (f & -f).bit_length() - 1
            f &= f - 1
            nxt |= adj[v]
        frontier = nxt & ~seen
        seen |= nxt
    return seen == (1 << n) - 1


def eval_batch(exe, g6s):
    if not g6s:
        return {}
    p = subprocess.run([exe, "eval"], input="\n".join(g6s) + "\n", capture_output=True, text=True, check=True)
    out = {}
    for line in p.stdout.splitlines():
        parts = line.split()
        out[parts[0]] = [int(t) for t in parts[6].split(",")]
    return out


def S_of(N, m):
    return sum(N[k] * factorial(k) * factorial(m - k) for k in range(len(N)))


def work(n, m, i, P, exe, allpairs=False):
    args = [GENG, "-c", "-q", str(n), f"{m}:{m}"] + ([f"{i}/{P}"] if P > 1 else [])
    graphs = subprocess.run(args, capture_output=True, text=True, check=True).stdout.split()
    d = 2 * m // n
    jobs = []  # (G6, [(h,l,x,H6)])
    need = set()
    for g in graphs:
        n_, adj = g6_decode(g)
        deg = [bin(a).count("1") for a in adj]
        if min(deg) == max(deg):
            continue
        mx, mn = max(deg), min(deg)
        moves = []
        for h in range(n):
            if not allpairs and deg[h] != mx:
                continue
            for l in range(n):
                if (not allpairs and deg[l] != mn) or deg[h] < deg[l] + 2:
                    continue
                X = adj[h] & ~adj[l] & ~(1 << l)
                while X:
                    x = (X & -X).bit_length() - 1
                    X &= X - 1
                    a2 = list(adj)
                    a2[h] &= ~(1 << x); a2[x] &= ~(1 << h)
                    a2[l] |= 1 << x; a2[x] |= 1 << l
                    if not connected(n, a2):
                        moves.append((h, l, x, None))
                        continue
                    H6 = g6_encode(n, a2)
                    moves.append((h, l, x, H6))
                    need.add(H6)
        jobs.append((g, moves))
        need.add(g)
    Ns = eval_batch(exe, sorted(need))
    res = {"irregular": 0, "moves": 0, "disconnected_moves": 0, "neg": 0, "zero": 0, "pos": 0,
           "coefwise_nonneg": 0, "graphs_all_x_good": 0, "graphs_some_x_good": 0, "graphs_all_x_strict": 0,
           "fail_all": [], "fail_some": [], "zero_examples": []}
    for g, moves in jobs:
        res["irregular"] += 1
        N0 = Ns[g]
        S0 = S_of(N0, m)
        allgood = True; somegood = False; allstrict = True
        for (h, l, x, H6) in moves:
            if H6 is None:
                res["disconnected_moves"] += 1
                continue
            res["moves"] += 1
            N1 = Ns[H6]
            dS = S_of(N1, m) - S0
            if all(a >= b for a, b in zip(N1, N0)):
                res["coefwise_nonneg"] += 1
            elif len(res.setdefault("coef_fail", [])) < 30:
                res["coef_fail"].append([g, h, l, x, H6, [a - b for a, b in zip(N1, N0)]])
            if dS > 0:
                res["pos"] += 1; somegood = True
            elif dS == 0:
                res["zero"] += 1; somegood = True; allstrict = False
                if len(res["zero_examples"]) < 20:
                    res["zero_examples"].append([g, h, l, x, H6])
            else:
                res["neg"] += 1; allgood = False; allstrict = False
                if len(res["fail_all"]) < 50:
                    res["fail_all"].append([g, h, l, x, H6, float(dS) / factorial(m + 1)])
        res["graphs_all_x_good"] += allgood
        res["graphs_some_x_good"] += somegood
        res["graphs_all_x_strict"] += allstrict
        if not somegood and len(res["fail_some"]) < 50:
            res["fail_some"].append(g)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("n", type=int)
    ap.add_argument("d", type=int)
    ap.add_argument("--exe", default=os.path.join(ROOT, "bin", "arel_dev.exe"))
    ap.add_argument("--parts", type=int, default=1)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--allpairs", action="store_true", help="all (h,l) with deg h >= deg l + 2, not only max/min")
    a = ap.parse_args()
    m = a.n * a.d // 2
    t0 = time.time()
    with ThreadPoolExecutor(a.workers) as ex:
        rs = list(ex.map(lambda i: work(a.n, m, i, a.parts, a.exe, a.allpairs), range(a.parts)))
    tot = {}
    for r in rs:
        for k, v in r.items():
            if isinstance(v, list):
                tot.setdefault(k, []).extend(v)
            else:
                tot[k] = tot.get(k, 0) + v
    tot.update({"n": a.n, "d": a.d, "m": m, "allpairs": a.allpairs, "wall_seconds": round(time.time() - t0, 1)})
    os.makedirs(os.path.join(ROOT, "results", "maxmin"), exist_ok=True)
    with open(os.path.join(ROOT, "results", "maxmin", f"n{a.n}_m{m}{'_allpairs' if a.allpairs else ''}.json"), "w") as f:
        json.dump(tot, f, indent=1)
    s = {k: v for k, v in tot.items() if not isinstance(v, list)}
    s["fail_all_head"] = tot["fail_all"][:5]
    s["fail_some_head"] = tot["fail_some"][:5]
    print(json.dumps(s))


if __name__ == "__main__":
    main()
