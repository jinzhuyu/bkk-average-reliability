// Exact average reliability of loopless multigraphs (nauty multig -T format on stdin).
// Input lines: "n e  u v mult  u v mult ..." (e = number of distinct edges).
// Uses the vertex-subset recursion with integer polynomials in p (edge failure probability):
//   Rel_S(p) = 1 - sum_{T: v0 in T, T proper subset of S} p^{e(T, S\T)} Rel_T(p),   e counted with multiplicity.
// A(G) = int_0^1 Rel_V(p) dp; reported exactly as the integer  A * (m+1)!  (m = total multiplicity <= 30).
// Summary (JSON) of the best regular / irregular / simple / non-simple multigraphs; with --all, one line per graph.
#include <bits/stdc++.h>
using namespace std;
typedef __int128 i128;

static string i128s(i128 v) {
    if (v == 0) return "0";
    bool neg = v < 0; if (neg) v = -v;
    string s; while (v) { s.push_back('0' + (int)(v % 10)); v /= 10; }
    if (neg) s.push_back('-');
    reverse(s.begin(), s.end()); return s;
}

int main(int argc, char** argv) {
    bool all = false;
    for (int i = 1; i < argc; i++) if (string(argv[i]) == "--all") all = true;
    string line;
    long long cnt = 0;
    struct Best { i128 v = -1; string g; int ties = 0; };
    Best bReg, bIrr, bSimple, bMulti, bSimpleReg, bMultiReg;
    long long nReg = 0, nIrr = 0, nSimple = 0, nMulti = 0;
    int M = -1, Nn = -1;
    while (getline(cin, line)) {
        if (line.empty() || line[0] == '>') continue;
        istringstream is(line);
        int n, e; if (!(is >> n >> e)) continue;
        vector<vector<int>> mu(n, vector<int>(n, 0));
        int m = 0; bool simple = true;
        for (int k = 0; k < e; k++) { int u, v, c; is >> u >> v >> c; mu[u][v] += c; mu[v][u] += c; m += c; if (c > 1) simple = false; }
        if (m > 30) { fprintf(stderr, "m too large\n"); return 1; }
        M = m; Nn = n;
        vector<int> deg(n, 0);
        for (int u = 0; u < n; u++) for (int v = 0; v < n; v++) deg[u] += mu[u][v];
        bool regular = *min_element(deg.begin(), deg.end()) == *max_element(deg.begin(), deg.end());
        int full = (1 << n) - 1;
        // cut sizes e(T, S\T) computed on the fly: e(T, S\T) = sum_{u in T} sum_{v in S\T} mu[u][v]
        vector<vector<i128>> rel(1 << n);
        vector<int> order;
        for (int S = 1; S <= full; S++) if (S & 1) order.push_back(S);
        sort(order.begin(), order.end(), [](int a, int b) { return __builtin_popcount(a) < __builtin_popcount(b); });
        for (int S : order) {
            vector<i128> r(m + 1, 0); r[0] = 1;
            int rest = S & ~1;
            // enumerate T = {0} ∪ sub, sub proper subset of rest
            for (int sub = (rest - 1) & rest;; sub = (sub - 1) & rest) {
                int T = sub | 1;
                if (T != S) {
                    int cut = 0, U = S & ~T;
                    for (int u = 0; u < n; u++) if (T >> u & 1) for (int v = 0; v < n; v++) if (U >> v & 1) cut += mu[u][v];
                    const vector<i128>& rt = rel[T];
                    for (int k = 0; k + cut <= m; k++) if (rt[k]) r[k + cut] -= rt[k];
                }
                if (sub == 0) break;
            }
            if (rest == 0) { r.assign(m + 1, 0); r[0] = 1; }
            rel[S] = r;
        }
        const vector<i128>& R = rel[full];
        // A*(m+1)! = sum_k R_k (m+1)!/(k+1)
        i128 fact = 1; for (int i = 2; i <= m + 1; i++) fact *= i;
        i128 Sv = 0; for (int k = 0; k <= m; k++) Sv += R[k] * (fact / (k + 1));
        cnt++;
        auto upd = [&](Best& b) { if (Sv > b.v) { b.v = Sv; b.g = line; b.ties = 1; } else if (Sv == b.v) b.ties++; };
        if (regular) { nReg++; upd(bReg); } else { nIrr++; upd(bIrr); }
        if (simple) { nSimple++; upd(bSimple); if (regular) upd(bSimpleReg); } else { nMulti++; upd(bMulti); if (regular) upd(bMultiReg); }
        if (all) printf("%s|%d|%d|%s\n", line.c_str(), regular, simple, i128s(Sv).c_str());
    }
    i128 fact = 1; for (int i = 2; i <= M + 1; i++) fact *= i;
    auto js = [&](const char* name, const Best& b) {
        printf("\"%s\": {\"S\": \"%s\", \"A\": %.15Lf, \"ties\": %d, \"g\": \"%s\"}", name, i128s(b.v).c_str(),
               b.v < 0 ? -1.0L : (long double)b.v / (long double)fact, b.ties, b.g.c_str());
    };
    if (!all) {
        printf("{\"n\": %d, \"m\": %d, \"count\": %lld, \"regular\": %lld, \"irregular\": %lld, \"simple\": %lld, \"nonsimple\": %lld, \"fact\": \"%s\",\n ",
               Nn, M, cnt, nReg, nIrr, nSimple, nMulti, i128s(fact).c_str());
        js("best_regular", bReg); printf(",\n "); js("best_irregular", bIrr); printf(",\n ");
        js("best_simple", bSimple); printf(",\n "); js("best_nonsimple", bMulti); printf(",\n ");
        js("best_simple_regular", bSimpleReg); printf(",\n "); js("best_nonsimple_regular", bMultiReg); printf("}\n");
    }
    return 0;
}
