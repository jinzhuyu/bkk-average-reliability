"""Exact exhaustive certification (review item 2).

    python experiments/run_exhaustive_exact.py N D [--parts P] [--workers W] [--geng-extra "..."]

* geng (nauty) generates every non-isomorphic connected graph with n vertices and m = nd/2 edges, split into P parts by res/mod.
* `arel xscan` ranks every graph by the exact integer J(G) = L_m * A(G), L_m = lcm(1..m+1) (overflow-checked unsigned 128-bit), and
  records ALL graphs attaining the class maximum (regular / irregular), plus the runner-up value. No floating point is used in
  ranking, and there is no top-K truncation.
* Completeness checks: the number of regular graphs is recounted independently with geng's degree filter (-d D -D D); the part counts
  must add up; for n <= 10 the per-n total over all m is compared with OEIS A001349 by experiments/check_geng_counts.py.
* Every maximizer and every runner-up graph is recomputed with the independent Python deletion-contraction code (src/arpy.py),
  and its exact A must equal J/L_m.
* The result is compared with the earlier float-ranked result in results/exhaustive/ (if present).
Output: results/exhaustive_exact/n{N}_m{M}.json
"""
import argparse, json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from math import lcm
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
import arpy  # noqa: E402
AREL = os.path.join(ROOT, 'bin', 'arel.exe')
GENG = os.path.join(ROOT, 'third_party', 'bin', 'geng.exe')


def run_part(n, m, extra, i, parts):
    cmd = [GENG, '-c', '-q'] + extra + [str(n), f'{m}:{m}'] + ([f'{i}/{parts}'] if parts > 1 else [])
    g = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    a = subprocess.Popen([AREL, 'xscan', '--tag', f'{i}/{parts}'], stdin=g.stdout, stdout=subprocess.PIPE, text=True)
    g.stdout.close(); out, _ = a.communicate(); g.wait()
    if a.returncode or g.returncode:
        raise RuntimeError(f'part {i}: geng rc={g.returncode} arel rc={a.returncode}')
    return json.loads(out)


def merge(cls_list):
    best = max(int(c['best']) for c in cls_list if c['best'])
    arg = [x for c in cls_list if c['best'] and int(c['best']) == best for x in c['argmax']]
    nbest = sum(c['n_best'] for c in cls_list if c['best'] and int(c['best']) == best)
    cands = []
    for c in cls_list:
        if c['best'] and int(c['best']) < best: cands.append((int(c['best']), c['n_best'], [x['g6'] for x in c['argmax']][:10]))
        if c['second']: cands.append((int(c['second']), c['n_second'], c['arg_second']))
    second = max((v for v, _, _ in cands), default=None)
    n2 = sum(k for v, k, _ in cands if v == second); arg2 = [g for v, _, gs in cands if v == second for g in gs][:10]
    return best, nbest, arg, second, n2, arg2


def geng_count(args):
    r = subprocess.run([GENG] + args + ['-u'], capture_output=True, text=True)
    for line in r.stderr.splitlines():
        if '>Z' in line: return int(line.split()[1])
    raise RuntimeError(r.stderr)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('n', type=int); ap.add_argument('d', type=int)
    ap.add_argument('--parts', type=int, default=8); ap.add_argument('--workers', type=int, default=8)
    ap.add_argument('--geng-extra', default='')
    a = ap.parse_args(); n, d = a.n, a.d; m = n * d // 2; assert n * d % 2 == 0
    extra = a.geng_extra.split() if a.geng_extra else []
    t0 = time.time()
    with ThreadPoolExecutor(a.workers) as ex:
        parts = list(ex.map(lambda i: run_part(n, m, extra, i, a.parts), range(a.parts)))
    L = int(parts[0]['L']); assert L == lcm(*range(1, m + 2))
    assert all(int(p['L']) == L for p in parts if p['count'])
    res = {'n': n, 'd': d, 'm': m, 'L': str(L), 'count': sum(p['count'] for p in parts),
           'n_regular': sum(p['n_regular'] for p in parts), 'n_irregular': sum(p['n_irregular'] for p in parts),
           'float_disagreements': sum(p['float_disagreements'] for p in parts), 'wall_seconds': None}
    # independent recount of regular graphs with geng's degree filter (and connectivity)
    res['n_regular_geng_degree_filter'] = geng_count(['-c', f'-d{d}', f'-D{d}', str(n), f'{m}:{m}'])
    res['n_regular_consistent'] = res['n_regular_geng_degree_filter'] == res['n_regular']
    res['count_geng_direct'] = geng_count(['-c', str(n), f'{m}:{m}'])
    res['count_consistent'] = res['count_geng_direct'] == res['count']
    out = {}
    for cls in ('regular', 'irregular'):
        lst = [p[cls] for p in parts if p[cls]['best']]
        if not lst: continue
        best, nb, arg, second, n2, arg2 = merge(lst)
        # independent recomputation of every maximizer and runner-up example with arpy
        indep = []
        for g6 in [x['g6'] for x in arg] + list(arg2):
            N = arpy.N_vector(arpy.from_g6(g6))
            A = arpy.AR_exact(N, m)
            indep.append((g6, A))
        for x in arg:
            Nc = [int(t) for t in x['N']]
            Ap = dict(indep)[x['g6']]
            assert Ap == Fraction(best, L), f'arpy disagrees on maximizer {x["g6"]}'
            assert arpy.N_vector(arpy.from_g6(x['g6'])) == Nc, 'N-vector mismatch'
        for g6 in arg2:
            assert dict(indep)[g6] == Fraction(second, L), f'arpy disagrees on runner-up {g6}'
        out[cls] = best
        A = Fraction(best, L)
        res[cls] = {'A_exact': f'{A.numerator}/{A.denominator}', 'A_float': float(A), 'J': str(best),
                    'n_maximizers': nb, 'maximizers': [x['g6'] for x in arg], 'maximizer_N': arg[0]['N'],
                    'runner_up_A_exact': (lambda f: f'{f.numerator}/{f.denominator}')(Fraction(second, L)) if second else None,
                    'n_runner_up': n2, 'runner_up_examples': arg2,
                    'margin_best_minus_runner_up': (lambda f: f'{f.numerator}/{f.denominator}')(A - Fraction(second, L)) if second else None,
                    'independently_rechecked_with_arpy': len(indep)}
    if 'regular' in out and 'irregular' in out:
        gap = Fraction(out['irregular'] - out['regular'], L)
        res['gap_irr_minus_reg_exact'] = f'{gap.numerator}/{gap.denominator}'
        res['gap_irr_minus_reg_float'] = float(gap)
        res['gap_relative'] = float(gap / Fraction(out['regular'], L))
        res['strong_conjecture_holds'] = gap < 0
        res['maximizers_unique'] = res['regular']['n_maximizers'] == 1 and res['irregular']['n_maximizers'] == 1
    # comparison with the earlier float-ranked run
    old = os.path.join(ROOT, 'results', 'exhaustive', f'n{n}_m{m}.json')
    if os.path.exists(old):
        o = json.load(open(old))
        cmp = {}
        if 'regular' in res and o.get('best_regular_exact'):
            cmp['regular_value_same'] = Fraction(o['best_regular_exact']) == Fraction(res['regular']['A_exact'])
            cmp['regular_maximizer_same'] = sorted(o.get('regular_maximizers', [])) == sorted(res['regular']['maximizers'])
        if 'irregular' in res and o.get('best_irregular_exact'):
            cmp['irregular_value_same'] = Fraction(o['best_irregular_exact']) == Fraction(res['irregular']['A_exact'])
            cmp['irregular_maximizer_same'] = sorted(o.get('irregular_maximizers', [])) == sorted(res['irregular']['maximizers'])
        cmp['count_same'] = o.get('count') == res['count']
        res['comparison_with_float_run'] = cmp
    sig = {}
    for p in parts:
        for k, (J, g6) in p['by_signature'].items():
            if k not in sig or int(J) > int(sig[k][0]): sig[k] = (J, g6)
    res['best_by_signature'] = sorted(([k, float(Fraction(int(J), L)), g6] for k, (J, g6) in sig.items()), key=lambda t: -t[1])[:40]
    res['wall_seconds'] = round(time.time() - t0, 1)
    os.makedirs(os.path.join(ROOT, 'results', 'exhaustive_exact'), exist_ok=True)
    json.dump(res, open(os.path.join(ROOT, 'results', 'exhaustive_exact', f'n{n}_m{m}.json'), 'w'), indent=1)
    s = {k: res[k] for k in ('n', 'd', 'count', 'count_consistent', 'n_regular_consistent', 'float_disagreements',
                             'gap_irr_minus_reg_float', 'strong_conjecture_holds', 'maximizers_unique', 'comparison_with_float_run', 'wall_seconds') if k in res}
    print(json.dumps(s))


if __name__ == '__main__':
    main()
