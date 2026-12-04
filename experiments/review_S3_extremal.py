"""Referee check (Theorem S3, Lemma W3(b)): extremal facts by exhaustive enumeration with nauty geng.

(E1) ex(n; {C3, C4}) for n = 1..10 (all graphs, geng -tf), and also restricted to max degree 3 (-D3).
(E2) For beta = 1..5: the least s such that a CONNECTED graph with s vertices, girth >= 5 (no C3, no C4), max degree <= 3,
     and cyclomatic number beta (e = s - 1 + beta) exists.  Searched for s <= 14.
(E3) The bound used in the proof: for every connected girth>=5 max-deg-3 graph with s <= 12 vertices,
     the quantity  min(|dW| + [beta>=1], 7s/3 - e)  ... we simply tabulate, for each (s, beta) that occurs, |dW| = 3s-2e and
     the lower bound LB(s,e) = max(|dW| + [beta >= 1], ceil(7s/3 - e)), and confirm LB >= 6 whenever s >= 4 (non-path cases).

usage: python experiments/review_S3_extremal.py GENG_PATH
"""
import sys, subprocess
from math import ceil

GENG = sys.argv[1]


def count(args):
    # geng rejects some trivially empty classes (e.g. maxdeg > n-1) with an error; those classes are empty -> 0,
    # except that we then fall back to dropping -D3 when n <= 3 (maxdeg <= n-1 <= 2 < 3 there anyway).
    out = subprocess.run([GENG, '-u'] + args, capture_output=True, text=True)
    txt = out.stderr + out.stdout
    if 'impossible' in txt:
        if '-D3' in args:
            return count([a for a in args if a != '-D3'])
        return 0  # geng: no graph with these parameters can exist (e.g. e > n(n-1)/2)
    for line in txt.splitlines():
        if '>Z' in line:
            return int(line.split('>Z')[1].split()[0])
    raise RuntimeError(txt)


print('(E1) ex(n;{C3,C4}) : max e such that geng -tf n e:e is nonempty')
known = [0, 1, 2, 3, 5, 6, 8, 10, 12, 15]
for n in range(1, 11):
    best = max(e for e in range(0, n * (n - 1) // 2 + 1) if e <= 3 * n and count(['-tf', str(n), f'{e}:{e}']) > 0)
    bestD3 = max(e for e in range(0, 3 * n // 2 + 1) if count(['-tf', '-D3', str(n), f'{e}:{e}']) > 0)
    print(f'  n={n:2d}: ex = {best:2d} (claimed {known[n-1]:2d}) {"OK" if best == known[n-1] else "MISMATCH"};'
          f'  with max degree 3: {bestD3}')

print('(E2) least s with a connected girth>=5, maxdeg<=3 graph of cyclomatic number beta')
for beta in range(1, 6):
    found = None
    for s in range(3, 15):
        e = s - 1 + beta
        if e > 3 * s // 2: continue
        c = count(['-c', '-tf', '-D3', str(s), f'{e}:{e}'])
        if c > 0:
            found = (s, c); break
    print(f'  beta={beta}: least s = {found[0]}  (#graphs at that s: {found[1]})')

print('(E3) lower bound LB(s,beta) = max(|dW| + [beta>=1], ceil(7s/3 - e)) over occurring (s, beta), girth>=5, maxdeg 3, connected')
bad = 0
for s in range(1, 13):
    for e in range(s - 1, 3 * s // 2 + 1):
        beta = e - s + 1
        c = count(['-c', '-tf', '-D3', str(s), f'{e}:{e}'])
        if c == 0: continue
        dW = 3 * s - 2 * e
        LB = max(dW + (1 if beta >= 1 else 0), ceil(7 * s / 3 - e))
        flag = '' if (s <= 3 or LB >= 6) else '  <-- LB < 6'
        if flag: bad += 1
        print(f'  s={s:2d} beta={beta} e={e:2d} #graphs={c:6d} |dW|={dW:2d} LB={LB}{flag}')
print(f'(E3) cases with s >= 4 and LB < 6: {bad}')
