// arel.cpp -- exact all-terminal reliability / average reliability (AR) of simple graphs.
//
// For a connected simple graph G with n vertices, m edges, every edge independently
// failing with probability q, R_G(q) = sum_k N_k (1-q)^k q^(m-k), N_k = # connected
// spanning subgraphs with k edges.  AR(G) = int_0^1 R_G = (1/(m+1)) sum_k N_k / C(m,k).
//
// Three independent exact algorithms for the vector N = (N_0..N_m):
//   fdp : frontier (connectivity-partition) dynamic programming over a vertex order
//   vsr : vertex-subset recursion  Rel_S(q) = 1 - sum_{v0 in T < S} q^{e(T,S\T)} Rel_T(q)
//   bf  : brute force over all 2^m edge subsets (m <= 26)
//
// Modes (graphs read as graph6 lines from stdin):
//   eval [--method fdp|vsr|bf] [--check]   print  g6 n m mindeg maxdeg AR N_0..N_m
//   xscan [--tag name]                     exhaustive scan ranked by the exact integer J = lcm(1..m+1)*AR;
//                                          records every maximizer (ties) and the runner-up value per class
//   scan [--top K] [--tag name]            (legacy, float-ranked) exhaustive scan; best regular / irregular,
//                                          per-degree-signature bests, JSON summary
// AR printed with long double; exact certification is done separately (python, Fractions).
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
typedef unsigned __int128 u128;
typedef __int128 i128;

struct Graph {
    int n = 0, m = 0;
    vector<u64> adj;
    vector<pair<int,int>> edges;
};

static bool parse_g6(const string& line0, Graph& G) {
    string s = line0;
    if (s.rfind(">>graph6<<", 0) == 0) s = s.substr(10);
    while (!s.empty() && (s.back() == '\n' || s.back() == '\r' || s.back() == ' ')) s.pop_back();
    if (s.empty()) return false;
    size_t p = 0; int n;
    if ((unsigned char)s[0] < 126) { n = s[0] - 63; p = 1; }
    else {
        if (s.size() < 4 || (unsigned char)s[1] >= 126) return false;
        n = ((s[1] - 63) << 12) | ((s[2] - 63) << 6) | (s[3] - 63); p = 4;
    }
    if (n > 64) { fprintf(stderr, "n>64 unsupported\n"); exit(2); }
    G.n = n; G.adj.assign(n, 0); G.edges.clear();
    long long k = 0;
    for (int j = 1; j < n; j++)
        for (int i = 0; i < j; i++) {
            size_t byte = p + k / 6; int off = 5 - (int)(k % 6);
            if (byte >= s.size()) return false;
            int val = s[byte] - 63;
            if ((val >> off) & 1) {
                G.adj[i] |= 1ULL << j; G.adj[j] |= 1ULL << i;
                G.edges.push_back({i, j});
            }
            k++;
        }
    G.m = (int)G.edges.size();
    return true;
}

static bool is_connected_mask(const Graph& G, u64 S) {
    if (!S) return false;
    u64 reach = S & (~S + 1), frontier = reach;
    while (frontier) {
        u64 nf = 0;
        for (u64 f = frontier; f; f &= f - 1) nf |= G.adj[__builtin_ctzll(f)];
        nf &= S & ~reach;
        reach |= nf; frontier = nf;
    }
    return reach == S;
}

// ---------------------------------------------------------------- frontier DP
// order heuristic: greedy max-connectivity ordering, best over all start vertices,
// minimising (max frontier size, sum of frontier sizes).
static vector<int> choose_order(const Graph& G) {
    int n = G.n;
    vector<int> best; int bestMax = INT_MAX; long long bestSum = LLONG_MAX;
    for (int s = 0; s < n; s++) {
        vector<int> ord; ord.reserve(n);
        u64 placed = 0; int mx = 0; long long sum = 0;
        int cur = s;
        for (int step = 0; step < n; step++) {
            if (step > 0) {
                int bc = -1, bscore = INT_MIN;
                for (int v = 0; v < n; v++) if (!((placed >> v) & 1)) {
                    int in = __builtin_popcountll(G.adj[v] & placed);
                    int out = __builtin_popcountll(G.adj[v] & ~placed) ;
                    int score = in * 64 - out;
                    if (score > bscore) { bscore = score; bc = v; }
                }
                cur = bc;
            }
            ord.push_back(cur); placed |= 1ULL << cur;
            // frontier = placed vertices with an unplaced neighbour
            int f = 0;
            for (u64 P = placed; P; P &= P - 1) { int v = __builtin_ctzll(P); if (G.adj[v] & ~placed) f++; }
            mx = max(mx, f); sum += f;
        }
        if (mx < bestMax || (mx == bestMax && sum < bestSum)) { bestMax = mx; bestSum = sum; best = ord; }
    }
    return best;
}

static inline int lab(u64 code, int i) { return (int)((code >> (4 * i)) & 15); }

static u64 normalize(const int* L, int len) {
    int mp[16]; for (int i = 0; i < 16; i++) mp[i] = -1;
    int nx = 0; u64 c = 0;
    for (int i = 0; i < len; i++) {
        int l = L[i];
        if (mp[l] < 0) mp[l] = nx++;
        c |= (u64)mp[l] << (4 * i);
    }
    return c;
}

template <class T>
struct StateSet {
    int W; // poly length
    vector<u64> codes;
    vector<T> pool;
    unordered_map<u64, int> idx;
    explicit StateSet(int w) : W(w) { idx.reserve(256); }
    T* get(u64 code) {
        auto it = idx.find(code);
        if (it != idx.end()) return &pool[(size_t)it->second * W];
        int id = (int)codes.size();
        idx.emplace(code, id); codes.push_back(code);
        pool.resize(pool.size() + W, T(0));
        return &pool[(size_t)id * W];
    }
};

template <class T>
static vector<T> fdp_count(const Graph& G) {
    int n = G.n, m = G.m, W = m + 1;
    vector<T> result(W, T(0));
    if (n == 1) { result[0] = 1; return result; }
    if (n == 0) return result;
    vector<int> order = choose_order(G);
    vector<int> pos(n);
    for (int i = 0; i < n; i++) pos[order[i]] = i;
    vector<int> lastpos(n);
    for (int v = 0; v < n; v++) {
        int lp = pos[v];
        for (u64 a = G.adj[v]; a; a &= a - 1) lp = max(lp, pos[__builtin_ctzll(a)]);
        lastpos[v] = lp;
    }
    vector<int> F; // frontier vertex ids, index = position in code
    StateSet<T> cur(W);
    { T* p = cur.get(0); p[0] = 1; } // empty frontier, empty partition
    bool started = false;
    for (int i = 0; i < n; i++) {
        int v = order[i];
        // 1. introduce v as singleton block
        {
            StateSet<T> nxt(W);
            int len = (int)F.size();
            for (size_t s = 0; s < cur.codes.size(); s++) {
                u64 c = cur.codes[s];
                int nb = 0;
                for (int t = 0; t < len; t++) nb = max(nb, lab(c, t) + 1);
                if (nb >= 16) { fprintf(stderr, "frontier labels overflow\n"); exit(3); }
                u64 nc = c | ((u64)nb << (4 * len));
                T* dst = nxt.get(nc); const T* src = &cur.pool[s * W];
                for (int k = 0; k < W; k++) dst[k] += src[k];
            }
            F.push_back(v);
            if (F.size() > 16) { fprintf(stderr, "frontier > 16\n"); exit(3); }
            cur = std::move(nxt);
        }
        (void)started;
        int vi = (int)F.size() - 1;
        // 2. edges to earlier vertices
        for (u64 a = G.adj[v]; a; a &= a - 1) {
            int u = __builtin_ctzll(a);
            if (pos[u] >= i) continue;
            int ui = (int)(find(F.begin(), F.end(), u) - F.begin());
            int len = (int)F.size();
            StateSet<T> nxt(W);
            for (size_t s = 0; s < cur.codes.size(); s++) {
                u64 c = cur.codes[s];
                const T* src = &cur.pool[s * W];
                { T* dst = nxt.get(c); for (int k = 0; k < W; k++) dst[k] += src[k]; }
                int lu = lab(c, ui), lv = lab(c, vi);
                int L[16];
                for (int t = 0; t < len; t++) { int l = lab(c, t); L[t] = (l == lv) ? lu : l; }
                u64 nc = (lu == lv) ? c : normalize(L, len);
                T* dst = nxt.get(nc);
                for (int k = 0; k + 1 < W; k++) dst[k + 1] += src[k];
            }
            cur = std::move(nxt);
        }
        // 3. forget vertices with no remaining edges
        for (int t = (int)F.size() - 1; t >= 0; t--) {
            int w = F[t];
            if (lastpos[w] > i) continue;
            int len = (int)F.size();
            StateSet<T> nxt(W);
            for (size_t s = 0; s < cur.codes.size(); s++) {
                u64 c = cur.codes[s];
                const T* src = &cur.pool[s * W];
                int lw = lab(c, t); bool other = false;
                int L[16]; int ln = 0;
                for (int r = 0; r < len; r++) {
                    if (r == t) continue;
                    int l = lab(c, r); if (l == lw) other = true;
                    L[ln++] = l;
                }
                if (!other) {
                    if (len == 1 && i == n - 1) { for (int k = 0; k < W; k++) result[k] += src[k]; }
                    continue; // closed component: accepted (end) or disconnected (drop)
                }
                u64 nc = normalize(L, ln);
                T* dst = nxt.get(nc);
                for (int k = 0; k < W; k++) dst[k] += src[k];
            }
            F.erase(F.begin() + t);
            cur = std::move(nxt);
        }
    }
    return result;
}

// ---------------------------------------------------------------- vertex-subset recursion
static vector<i128> vsr_count(const Graph& G) {
    int n = G.n, m = G.m, W = m + 1;
    if (n > 16) { fprintf(stderr, "vsr: n>16\n"); exit(4); }
    size_t NS = (size_t)1 << n;
    vector<int> ein(NS, 0);
    for (size_t S = 1; S < NS; S++) {
        int v = __builtin_ctzll(S);
        u64 rest = S & (S - 1);
        ein[S] = ein[rest] + __builtin_popcountll(G.adj[v] & rest);
    }
    vector<char> conn(NS, 0);
    for (size_t S = 1; S < NS; S++) conn[S] = is_connected_mask(G, S);
    vector<i128> R(NS * W, 0);
    vector<i128> poly(W);
    for (size_t S = 1; S < NS; S++) {
        if (!conn[S]) continue;
        u64 v0 = S & (~S + 1);
        u64 rest = S ^ v0;
        fill(poly.begin(), poly.end(), 0); poly[0] = 1;
        if (rest) {
            u64 U = rest;
            while (true) {
                U = (U - 1) & rest;
                u64 T = U | v0;
                if (conn[T]) {
                    int c = ein[S] - ein[T] - ein[S ^ T];
                    const i128* r = &R[T * W];
                    int et = ein[T];
                    for (int j = 0; j <= et; j++) poly[j + c] -= r[j];
                }
                if (U == 0) break;
            }
        }
        copy(poly.begin(), poly.end(), R.begin() + S * W);
    }
    // R_full(q) = sum_j c_j q^j ;  N_k = sum_j c_j C(m-j, k)
    const i128* c = &R[(NS - 1) * W];
    vector<vector<i128>> C(W + 1, vector<i128>(W + 1, 0));
    for (int a = 0; a <= W; a++) { C[a][0] = 1; for (int b = 1; b <= a; b++) C[a][b] = C[a - 1][b - 1] + (b <= a - 1 ? C[a - 1][b] : 0); }
    vector<i128> N(W, 0);
    for (int j = 0; j <= m; j++) if (c[j] != 0)
        for (int k = 0; k <= m - j; k++) N[k] += c[j] * C[m - j][k];
    return N;
}

// ---------------------------------------------------------------- vertex-subset recursion mod p
// Same recursion, arithmetic mod p = 2^61-1.  N_k < C(m,k) <= C(60,30) < p for m <= 60, so the
// residues equal the true N_k.  (Exactness of the reduction: the final N_k are integers in [0,p).)
static const u64 P61 = (1ULL << 61) - 1;
static inline u64 subm(u64 a, u64 b) { return a >= b ? a - b : a + P61 - b; }
static inline u64 addm(u64 a, u64 b) { u64 s = a + b; return s >= P61 ? s - P61 : s; }
static inline u64 mulm(u64 a, u64 b) { u128 z = (u128)a * b; u64 lo = (u64)(z & P61), hi = (u64)(z >> 61); return addm(lo, hi); }

static vector<i128> vsr_mod_count(const Graph& G) {
    int n = G.n, m = G.m, W = m + 1;
    if (n > 18 || m > 60) { fprintf(stderr, "vsrm: n>18 or m>60\n"); exit(4); }
    size_t NS = (size_t)1 << n;
    static vector<int> ein; static vector<char> conn; static vector<u64> R;
    ein.assign(NS, 0); conn.assign(NS, 0);
    for (size_t S = 1; S < NS; S++) {
        int v = __builtin_ctzll(S);
        u64 rest = S & (S - 1);
        ein[S] = ein[rest] + __builtin_popcountll(G.adj[v] & rest);
    }
    for (size_t S = 1; S < NS; S++) conn[S] = is_connected_mask(G, S);
    if (R.size() < NS * W) R.resize(NS * W);
    vector<u64> poly(W);
    for (size_t S = 1; S < NS; S++) {
        if (!conn[S]) continue;
        u64 v0 = S & (~S + 1);
        u64 rest = S ^ v0;
        fill(poly.begin(), poly.end(), 0); poly[0] = 1;
        if (rest) {
            u64 U = rest;
            while (true) {
                U = (U - 1) & rest;
                u64 T = U | v0;
                if (conn[T]) {
                    int c = ein[S] - ein[T] - ein[S ^ T];
                    const u64* r = &R[T * W];
                    int et = ein[T];
                    u64* pp = &poly[c];
                    for (int j = 0; j <= et; j++) pp[j] = subm(pp[j], r[j]);
                }
                if (U == 0) break;
            }
        }
        int es = ein[S];
        copy(poly.begin(), poly.begin() + es + 1, R.begin() + S * W);
    }
    const u64* c = &R[(NS - 1) * W];
    static vector<vector<u64>> C; static int Cm = -1;
    if (Cm != m) {
        C.assign(W + 1, vector<u64>(W + 1, 0));
        for (int a = 0; a <= W; a++) { C[a][0] = 1; for (int b = 1; b <= a; b++) C[a][b] = addm(C[a - 1][b - 1], (b <= a - 1 ? C[a - 1][b] : 0)); }
        Cm = m;
    }
    vector<u64> Nm(W, 0);
    for (int j = 0; j <= m; j++) if (c[j] != 0)
        for (int k = 0; k <= m - j; k++) Nm[k] = addm(Nm[k], mulm(c[j], C[m - j][k]));
    vector<i128> N(W);
    for (int k = 0; k < W; k++) N[k] = (i128)Nm[k];
    return N;
}

static int max_frontier(const Graph& G) {
    vector<int> ord = choose_order(G);
    u64 placed = 0; int mx = 0;
    for (int v : ord) {
        placed |= 1ULL << v; int f = 0;
        for (u64 P = placed; P; P &= P - 1) { int w = __builtin_ctzll(P); if (G.adj[w] & ~placed) f++; }
        mx = max(mx, f);
    }
    return mx;
}

// ---------------------------------------------------------------- brute force
static vector<u64> bf_count(const Graph& G) {
    int n = G.n, m = G.m;
    if (m > 26) { fprintf(stderr, "bf: m>26\n"); exit(5); }
    vector<u64> N(m + 1, 0);
    u64 full = (n == 64) ? ~0ULL : ((1ULL << n) - 1);
    for (u64 X = 0; X < (1ULL << m); X++) {
        // union-find
        int par[64]; for (int i = 0; i < n; i++) par[i] = i;
        function<int(int)> fnd = [&](int x) { while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; } return x; };
        int comps = n;
        for (int e = 0; e < m; e++) if ((X >> e) & 1) {
            int a = fnd(G.edges[e].first), b = fnd(G.edges[e].second);
            if (a != b) { par[a] = b; comps--; }
        }
        if (comps == 1) N[__builtin_popcountll(X)]++;
    }
    (void)full;
    return N;
}

// ---------------------------------------------------------------- utilities
static string i128_to_string(i128 x) {
    if (x == 0) return "0";
    bool neg = x < 0; u128 y = neg ? (u128)(-x) : (u128)x;
    string s; while (y) { s.push_back('0' + (int)(y % 10)); y /= 10; }
    if (neg) s.push_back('-');
    reverse(s.begin(), s.end()); return s;
}

static vector<long double> binom_row(int m) {
    vector<long double> b(m + 1); b[0] = 1;
    for (int k = 1; k <= m; k++) b[k] = b[k - 1] * (long double)(m - k + 1) / (long double)k;
    return b;
}

template <class T>
static long double ar_from_N(const vector<T>& N, int m) {
    static int cm = -1; static vector<long double> b;
    if (cm != m) { b = binom_row(m); cm = m; }
    long double s = 0;
    for (int k = 0; k <= m; k++) if (N[k] != 0) s += (long double)N[k] / b[k];
    return s / (long double)(m + 1);
}

static vector<i128> count_N(const Graph& G, string method) {
    vector<i128> N;
    if (method == "auto") {
        // vertex-subset recursion mod p is cheap for n <= 13; frontier DP otherwise
        if (G.n <= 16 && G.m <= 60 && max_frontier(G) > 6) return vsr_mod_count(G);
        method = "fdp";
    }
    if (method == "vsr") return vsr_count(G);
    if (method == "vsrm") return vsr_mod_count(G);
    if (method == "bf") { auto v = bf_count(G); for (auto x : v) N.push_back((i128)x); return N; }
    if (G.m <= 63) { auto v = fdp_count<u64>(G); for (auto x : v) N.push_back((i128)x); }
    else { auto v = fdp_count<u128>(G); for (auto x : v) N.push_back((i128)x); }
    return N;
}

// exact S(G) = sum_k N_k k! (m-k)!  (= AR * (m+1)!) in unsigned 128-bit; valid for m <= 33
static bool S_exact(const vector<i128>& N, int m, u128& out) {
    if (m > 33) return false;
    static u128 F[40]; static bool init = false;
    if (!init) { F[0] = 1; for (int i = 1; i < 40; i++) F[i] = F[i - 1] * (u128)i; init = true; }
    u128 s = 0;
    for (int k = 0; k <= m; k++) if (N[k] != 0) s += (u128)N[k] * F[k] * F[m - k];
    out = s; return true;
}

static Graph make_graph(int n, const vector<u64>& adj) {
    Graph H; H.n = n; H.adj = adj; H.edges.clear();
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) if ((adj[i] >> j) & 1) H.edges.push_back({i, j});
    H.m = (int)H.edges.size();
    return H;
}

static string to_g6(const Graph& G) {
    string s; s.push_back((char)(63 + G.n));
    int bits = 0, cur = 0;
    for (int j = 1; j < G.n; j++) for (int i = 0; i < j; i++) {
        cur = (cur << 1) | (int)((G.adj[i] >> j) & 1); bits++;
        if (bits == 6) { s.push_back((char)(63 + cur)); bits = 0; cur = 0; }
    }
    if (bits) { cur <<= (6 - bits); s.push_back((char)(63 + cur)); }
    return s;
}

static string Nstr(const vector<i128>& N) {
    string s;
    for (size_t k = 0; k < N.size(); k++) { if (k) s += ","; s += i128_to_string(N[k]); }
    return s;
}

struct Entry { long double ar; string g6; string N; string degs; };
struct TopK {
    size_t K; vector<Entry> v; // kept sorted desc
    explicit TopK(size_t k) : K(k) {}
    bool would_accept(long double a) const { return v.size() < K || a > v.back().ar - 1e-15L; }
    void add(const Entry& e) {
        v.push_back(e);
        sort(v.begin(), v.end(), [](const Entry& a, const Entry& b) { return a.ar > b.ar; });
        // keep everything within 1e-15 of the K-th value (possible ties) but cap at 4K
        while (v.size() > K && (v.size() > 4 * K || v.back().ar < v[K - 1].ar - 1e-15L)) v.pop_back();
    }
};

static string degsig(const Graph& G, int& mind, int& maxd) {
    map<int,int> cnt; mind = INT_MAX; maxd = 0;
    for (int v = 0; v < G.n; v++) { int d = __builtin_popcountll(G.adj[v]); cnt[d]++; mind = min(mind, d); maxd = max(maxd, d); }
    string s;
    for (auto& kv : cnt) { if (!s.empty()) s += " "; s += to_string(kv.first) + "^" + to_string(kv.second); }
    return s;
}

static string json_escape(const string& s) {
    string r;
    for (char ch : s) { if (ch == '\\' || ch == '"') r.push_back('\\'); r.push_back(ch); }
    return r;
}

static void json_entries(FILE* f, const vector<Entry>& v) {
    fprintf(f, "[");
    for (size_t i = 0; i < v.size(); i++) {
        fprintf(f, "%s{\"ar\": %.18Lf, \"g6\": \"%s\", \"degs\": \"%s\", \"N\": [%s]}", i ? ",\n  " : "\n  ",
                v[i].ar, json_escape(v[i].g6).c_str(), v[i].degs.c_str(), v[i].N.c_str());
    }
    fprintf(f, "]");
}


// ---------------------------------------------------------------- exact objective (review item 2)
// J(G) = sum_k N_k * L_m / ((m+1) C(m,k)),  L_m = lcm_k (m+1) C(m,k) = lcm(1..m+1).  Then J(G) = L_m * A(G) exactly.
// J <= L_m < 2^128 for m+1 <= 88; every product and sum is overflow-checked.
static u128 g_L = 0; static vector<u128> g_w; static int g_wm = -1;
static u128 gcd128(u128 a, u128 b) { while (b) { u128 t = a % b; a = b; b = t; } return a; }
static void init_weights(int m) {
    if (g_wm == m) return;
    if (m + 1 > 88) { fprintf(stderr, "xscan: m too large for 128-bit exact objective\n"); exit(3); }
    vector<u128> C(m + 1); C[0] = 1;
    for (int k = 1; k <= m; k++) C[k] = C[k - 1] * (u128)(m - k + 1) / (u128)k;   // exact: C[k-1]*(m-k+1) divisible by k
    u128 L = 1;
    for (int k = 0; k <= m; k++) {
        u128 a = (u128)(m + 1) * C[k];
        u128 g = gcd128(L, a); u128 q = a / g, r;
        if (__builtin_mul_overflow(L, q, &r)) { fprintf(stderr, "xscan: L overflow\n"); exit(3); }
        L = r;
    }
    u128 L2 = 1;   // independent check: lcm(1..m+1)
    for (int j = 1; j <= m + 1; j++) { u128 g = gcd128(L2, (u128)j); L2 = L2 / g * (u128)j; }
    if (L != L2) { fprintf(stderr, "xscan: lcm identity check failed\n"); exit(3); }
    g_w.assign(m + 1, 0);
    for (int k = 0; k <= m; k++) {
        u128 a = (u128)(m + 1) * C[k];
        if (L % a != 0) { fprintf(stderr, "xscan: weight not integral\n"); exit(3); }
        g_w[k] = L / a;
    }
    g_L = L; g_wm = m;
}
static u128 J_exact(const vector<i128>& N, int m) {
    init_weights(m);
    u128 s = 0, t;
    for (int k = 0; k <= m; k++) {
        if (N[k] < 0) { fprintf(stderr, "xscan: negative N\n"); exit(3); }
        if (__builtin_mul_overflow((u128)N[k], g_w[k], &t) || __builtin_add_overflow(s, t, &s)) {
            fprintf(stderr, "xscan: overflow in J\n"); exit(3);
        }
    }
    if (s > g_L) { fprintf(stderr, "xscan: J > L (A > 1)\n"); exit(3); }
    return s;
}
static string u128s(u128 x) { return i128_to_string((i128)x); }

struct XClass {
    u128 best = 0, second = 0; bool have = false, have2 = false;
    vector<pair<string,string>> arg;        // all graphs attaining best (g6, N)
    vector<string> arg2;                    // up to 10 graphs attaining second
    long long nbest = 0, nsecond = 0;
    void add(u128 J, const string& g6, const vector<i128>& N) {
        if (!have || J > best) {
            if (have) { second = best; have2 = true; arg2.clear(); nsecond = nbest; for (auto& a : arg) if (arg2.size() < 10) arg2.push_back(a.first); }
            best = J; have = true; arg.clear(); nbest = 0;
        }
        if (J == best) { nbest++; if (arg.size() < 1000) arg.push_back({g6, Nstr(N)}); return; }
        if (!have2 || J > second) { second = J; have2 = true; arg2.clear(); nsecond = 0; }
        if (J == second) { nsecond++; if (arg2.size() < 10) arg2.push_back(g6); }
    }
    void json(FILE* f) const {
        fprintf(f, "{\"best\": \"%s\", \"n_best\": %lld, \"argmax\": [", have ? u128s(best).c_str() : "", nbest);
        for (size_t i = 0; i < arg.size(); i++) fprintf(f, "%s{\"g6\": \"%s\", \"N\": [%s]}", i ? ", " : "", json_escape(arg[i].first).c_str(), arg[i].second.c_str());
        fprintf(f, "], \"second\": \"%s\", \"n_second\": %lld, \"arg_second\": [", have2 ? u128s(second).c_str() : "", nsecond);
        for (size_t i = 0; i < arg2.size(); i++) fprintf(f, "%s\"%s\"", i ? ", " : "", json_escape(arg2[i]).c_str());
        fprintf(f, "]}");
    }
};

int main(int argc, char** argv) {
    string mode = argc > 1 ? argv[1] : "eval";
    string method = "auto"; bool check = false; size_t topk = 30; string tag = "";
    for (int i = 2; i < argc; i++) {
        string a = argv[i];
        if (a == "--method" && i + 1 < argc) method = argv[++i];
        else if (a == "--check") check = true;
        else if (a == "--top" && i + 1 < argc) topk = stoul(argv[++i]);
        else if (a == "--tag" && i + 1 < argc) tag = argv[++i];
    }
    ios::sync_with_stdio(false);
    string line; Graph G;
    if (mode == "eval") {
        long long mism = 0, cnt = 0;
        while (getline(cin, line)) {
            if (!parse_g6(line, G)) continue;
            vector<i128> N = count_N(G, method);
            if (check) {
                vector<i128> N2 = count_N(G, method == "vsr" ? "fdp" : "vsr");
                if (N2 != N) { mism++; fprintf(stderr, "MISMATCH %s\n", line.c_str()); }
                if (G.m <= 22) { vector<i128> N3 = count_N(G, "bf"); if (N3 != N) { mism++; fprintf(stderr, "MISMATCH-BF %s\n", line.c_str()); } }
            }
            int mind, maxd; string ds = degsig(G, mind, maxd);
            string g6 = line; while (!g6.empty() && (g6.back() == '\r' || g6.back() == '\n')) g6.pop_back();
            printf("%s %d %d %d %d %.18Lf %s\n", g6.c_str(), G.n, G.m, mind, maxd, ar_from_N(N, G.m), Nstr(N).c_str());
            cnt++;
        }
        if (check) fprintf(stderr, "checked %lld graphs, mismatches %lld\n", cnt, mism);
        return mism ? 1 : 0;
    }
    if (mode == "scan") {
        TopK reg(topk), irr(topk);
        map<string, Entry> bestBySig;   // best graph per degree signature
        map<int, Entry> bestByMinDeg;   // best irregular graph per minimum degree
        long long cnt = 0, nreg = 0, nirr = 0; int n0 = -1, m0 = -1;
        long double minReg = 1e9, minIrr = 1e9;
        auto t0 = chrono::steady_clock::now();
        while (getline(cin, line)) {
            if (!parse_g6(line, G)) continue;
            if (n0 < 0) { n0 = G.n; m0 = G.m; }
            vector<i128> N = count_N(G, method);
            long double a = ar_from_N(N, G.m);
            int mind, maxd; string ds = degsig(G, mind, maxd);
            string g6 = line; while (!g6.empty() && (g6.back() == '\r' || g6.back() == '\n')) g6.pop_back();
            bool isreg = (mind == maxd);
            cnt++;
            Entry e{a, g6, "", ds};
            if (isreg) { nreg++; minReg = min(minReg, a); if (reg.would_accept(a)) { e.N = Nstr(N); reg.add(e); } }
            else {
                nirr++; minIrr = min(minIrr, a);
                if (irr.would_accept(a)) { e.N = Nstr(N); irr.add(e); }
                auto it = bestByMinDeg.find(mind);
                if (it == bestByMinDeg.end() || a > it->second.ar) { if (e.N.empty()) e.N = Nstr(N); bestByMinDeg[mind] = e; }
            }
            auto it = bestBySig.find(ds);
            if (it == bestBySig.end() || a > it->second.ar) { if (e.N.empty()) e.N = Nstr(N); bestBySig[ds] = e; }
        }
        double secs = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        printf("{\"tag\": \"%s\", \"n\": %d, \"m\": %d, \"count\": %lld, \"n_regular\": %lld, \"n_irregular\": %lld, \"seconds\": %.3f,\n",
               tag.c_str(), n0, m0, cnt, nreg, nirr, secs);
        printf("\"min_regular\": %.18Lf, \"min_irregular\": %.18Lf,\n", nreg ? minReg : (long double)-1, nirr ? minIrr : (long double)-1);
        printf("\"top_regular\": "); json_entries(stdout, reg.v); printf(",\n");
        printf("\"top_irregular\": "); json_entries(stdout, irr.v); printf(",\n");
        vector<Entry> bm; for (auto& kv : bestByMinDeg) bm.push_back(kv.second);
        printf("\"best_irregular_by_mindeg\": "); json_entries(stdout, bm); printf(",\n");
        vector<Entry> bs; for (auto& kv : bestBySig) bs.push_back(kv.second);
        sort(bs.begin(), bs.end(), [](const Entry& a, const Entry& b) { return a.ar > b.ar; });
        printf("\"best_by_degree_signature\": "); json_entries(stdout, bs); printf("\n}\n");
        return 0;
    }
    if (mode == "xscan") {
        // exhaustive scan ranked by the exact integer J(G) = L_m * A(G); records ALL maximizers (ties) per class
        XClass reg, irr; map<string, pair<u128,string>> bestBySig;
        long long cnt = 0, nreg = 0, nirr = 0; int n0 = -1, m0 = -1; long long floatDisagree = 0;
        auto t0 = chrono::steady_clock::now();
        while (getline(cin, line)) {
            if (!parse_g6(line, G)) continue;
            if (n0 < 0) { n0 = G.n; m0 = G.m; }
            if (G.m != m0 || G.n != n0) { fprintf(stderr, "xscan: mixed (n,m)\n"); return 3; }
            vector<i128> N = count_N(G, method);
            if (N[G.m] != 1) { fprintf(stderr, "xscan: N_m != 1 for %s\n", line.c_str()); return 3; }
            u128 J = J_exact(N, G.m);
            // consistency of the old floating-point value with the exact one (relative 1e-15)
            long double a = ar_from_N(N, G.m), ax = (long double)J / (long double)g_L;
            if (fabsl(a - ax) > 1e-15L * ax + 1e-300L) floatDisagree++;
            int mind, maxd; string ds = degsig(G, mind, maxd);
            string g6 = line; while (!g6.empty() && (g6.back() == '\r' || g6.back() == '\n')) g6.pop_back();
            cnt++;
            if (mind == maxd) { nreg++; reg.add(J, g6, N); } else { nirr++; irr.add(J, g6, N); }
            auto it = bestBySig.find(ds);
            if (it == bestBySig.end() || J > it->second.first) bestBySig[ds] = {J, g6};
        }
        double secs = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        printf("{\"tag\": \"%s\", \"n\": %d, \"m\": %d, \"L\": \"%s\", \"count\": %lld, \"n_regular\": %lld, \"n_irregular\": %lld, \"seconds\": %.3f, \"float_disagreements\": %lld,\n",
               tag.c_str(), n0, m0, g_L ? u128s(g_L).c_str() : "", cnt, nreg, nirr, secs, floatDisagree);
        printf("\"regular\": "); reg.json(stdout); printf(",\n\"irregular\": "); irr.json(stdout); printf(",\n\"by_signature\": {");
        bool first = true;
        for (auto& kv : bestBySig) { printf("%s\"%s\": [\"%s\", \"%s\"]", first ? "" : ", ", kv.first.c_str(), u128s(kv.second.first).c_str(), json_escape(kv.second.second).c_str()); first = false; }
        printf("}}\n");
        return 0;
    }
    if (mode == "reloc") {
        // Degree-balancing relocation test.  For each irregular G with integer average degree d,
        // enumerate all H = G - e + f (e in E, f not in E), H connected, D(H) < D(G),
        // D = sum (deg - d)^2.  M(G) = max_H A(H) - A(G).  Also M_sh: only relocations sharing an
        // endpoint (e = ax, f = bx).  Sign decided exactly (u128 S-values) when m <= 33.
        long long cnt = 0, nirr = 0, nNoFeas = 0, nPos = 0, nZero = 0, nNeg = 0, nUncertain = 0;
        long long nShPos = 0, nShZero = 0, nShNeg = 0, nShNone = 0, nMoves = 0;
        bool verbose = false;
        for (int i = 2; i < argc; i++) if (string(argv[i]) == "--verbose") verbose = true;
        auto t0 = chrono::steady_clock::now();
        vector<string> bad;
        while (getline(cin, line)) {
            if (!parse_g6(line, G)) continue;
            cnt++;
            int n = G.n, m = G.m;
            if ((2 * m) % n) continue;
            int d = 2 * m / n;
            vector<int> deg(n);
            bool reg = true;
            for (int v = 0; v < n; v++) { deg[v] = __builtin_popcountll(G.adj[v]); if (deg[v] != d) reg = false; }
            if (reg) continue;
            nirr++;
            vector<i128> N0 = count_N(G, method);
            long double a0 = ar_from_N(N0, m);
            u128 S0 = 0; bool ex = S_exact(N0, m, S0);
            long double best = -1e9L, bestSh = -1e9L; int bestSign = -2, bestShSign = -2; // sign vs G: 1,0,-1
            string bestH;
            int feas = 0;
            u64 full = (n == 64) ? ~0ULL : ((1ULL << n) - 1);
            for (int ei = 0; ei < m; ei++) {
                int u = G.edges[ei].first, v = G.edges[ei].second;
                for (int y = 1; y < n; y++) for (int x = 0; x < y; x++) {
                    if ((G.adj[x] >> y) & 1) continue; // f must be a non-edge
                    int ch[64]; int vs[4] = {u, v, x, y}; int cv[4] = {-1, -1, 1, 1};
                    // D change
                    for (int t = 0; t < 4; t++) ch[vs[t]] = 0;
                    for (int t = 0; t < 4; t++) ch[vs[t]] += cv[t];
                    long long dD = 0; bool seen[64] = {false};
                    for (int t = 0; t < 4; t++) { int w = vs[t]; if (seen[w]) continue; seen[w] = true;
                        long long o = deg[w] - d, nn = deg[w] + ch[w] - d; dD += nn * nn - o * o; }
                    if (dD >= 0) continue;
                    vector<u64> adj = G.adj;
                    adj[u] &= ~(1ULL << v); adj[v] &= ~(1ULL << u);
                    adj[x] |= 1ULL << y; adj[y] |= 1ULL << x;
                    Graph H = make_graph(n, adj);
                    if (!is_connected_mask(H, full)) continue;
                    feas++; nMoves++;
                    vector<i128> N1 = count_N(H, method);
                    long double a1 = ar_from_N(N1, m);
                    int sign;
                    if (ex) { u128 S1; S_exact(N1, m, S1); sign = (S1 > S0) ? 1 : (S1 == S0 ? 0 : -1); }
                    else { long double df = a1 - a0; sign = (df > 1e-15L) ? 1 : (df < -1e-15L ? -1 : 0); if (fabsl(df) <= 1e-15L) nUncertain++; }
                    bool shared = (u == x || u == y || v == x || v == y);
                    if (a1 - a0 > best || (sign > bestSign)) {
                        if (sign > bestSign || (sign == bestSign && a1 - a0 > best)) { best = a1 - a0; bestSign = sign; bestH = to_g6(H); }
                    }
                    if (shared && (sign > bestShSign || (sign == bestShSign && a1 - a0 > bestSh))) { bestSh = a1 - a0; bestShSign = sign; }
                }
            }
            string g6 = line; while (!g6.empty() && (g6.back() == '\r' || g6.back() == '\n')) g6.pop_back();
            long long D0 = 0; for (int v = 0; v < n; v++) D0 += (long long)(deg[v] - d) * (deg[v] - d);
            if (feas == 0) { nNoFeas++; bad.push_back("NOFEAS " + g6); }
            else if (bestSign > 0) nPos++;
            else if (bestSign == 0) { nZero++; bad.push_back("ZERO " + g6 + " " + bestH); }
            else { nNeg++; char buf[64]; snprintf(buf, sizeof buf, " %.6Le", best); bad.push_back("NEG " + g6 + buf + " " + bestH); }
            if (feas) { if (bestShSign > 0) nShPos++; else if (bestShSign == 0) nShZero++; else if (bestShSign == -1) nShNeg++; else nShNone++; }
            if (verbose) printf("G %s D=%lld feas=%d M=%.6Le sign=%d Msh=%.6Le shsign=%d best=%s\n", g6.c_str(), D0, feas, best, bestSign, bestSh, bestShSign, bestH.c_str());
        }
        double secs = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        printf("{\"tag\": \"%s\", \"graphs\": %lld, \"irregular\": %lld, \"moves\": %lld, \"no_feasible\": %lld, \"M_pos\": %lld, \"M_zero\": %lld, \"M_neg\": %lld, \"float_uncertain_moves\": %lld, \"shared_pos\": %lld, \"shared_zero\": %lld, \"shared_neg\": %lld, \"shared_none\": %lld, \"seconds\": %.2f, \"bad\": [",
               tag.c_str(), cnt, nirr, nMoves, nNoFeas, nPos, nZero, nNeg, nUncertain, nShPos, nShZero, nShNeg, nShNone, secs);
        for (size_t i = 0; i < bad.size() && i < 2000; i++) printf("%s\"%s\"", i ? ", " : "", json_escape(bad[i]).c_str());
        printf("]}\n");
        return 0;
    }
    if (mode == "pairs") {
        // Shared-endpoint relocations G'_x = G - hx + lx, deg h >= deg l + 2, x in N(h)\N[l].
        // Per ordered pair (h,l): best_x, sum over x with G'_x connected, sum over all x (A=0 if disconnected).
        // Exact integer arithmetic on S = A (m+1)!  (requires m <= 32).
        long long cnt = 0, nirr = 0;
        long long f_exists_pair_best = 0, f_all_pairs_best = 0, f_exists_pair_sumc = 0, f_all_pairs_sumc = 0,
                  f_maxmin_all_sumc = 0, f_all_pairs_sumall = 0, f_maxmin_best = 0, nopairs = 0;
        vector<string> ex_fail_exists, ex_fail_allbest, ex_fail_maxmin_sumc, ex_fail_allsumc;
        auto t0 = chrono::steady_clock::now();
        while (getline(cin, line)) {
            if (!parse_g6(line, G)) continue;
            cnt++;
            int n = G.n, m = G.m;
            if ((2 * m) % n || m > 32) continue;
            int d = 2 * m / n;
            vector<int> deg(n); int mind = INT_MAX, maxd = 0;
            for (int v = 0; v < n; v++) { deg[v] = __builtin_popcountll(G.adj[v]); mind = min(mind, deg[v]); maxd = max(maxd, deg[v]); }
            if (mind == maxd) continue;
            nirr++;
            u128 S0u; S_exact(count_N(G, method), m, S0u); i128 S0 = (i128)S0u;
            u64 full = (1ULL << n) - 1;
            bool anyPairBest = false, allPairsBest = true, anyPairSumc = false, allPairsSumc = true,
                 maxminAllSumc = true, allPairsSumall = true, maxminBest = false, haveMaxmin = false; int npairs = 0;
            for (int h = 0; h < n; h++) for (int l = 0; l < n; l++) {
                if (deg[h] < deg[l] + 2) continue;
                u64 X = G.adj[h] & ~G.adj[l] & ~(1ULL << l);
                if (!X) continue;
                npairs++;
                i128 best = -((i128)1 << 120), sumc = 0, sumall = 0; int nconn = 0;
                for (u64 xs = X; xs; xs &= xs - 1) {
                    int x = __builtin_ctzll(xs);
                    vector<u64> adj = G.adj;
                    adj[h] &= ~(1ULL << x); adj[x] &= ~(1ULL << h);
                    adj[l] |= 1ULL << x; adj[x] |= 1ULL << l;
                    Graph H = make_graph(n, adj);
                    i128 dS;
                    if (!is_connected_mask(H, full)) dS = -S0;
                    else { u128 S1; S_exact(count_N(H, method), m, S1); dS = (i128)S1 - S0; sumc += dS; nconn++; }
                    sumall += dS; best = max(best, dS);
                }
                bool okb = best >= 0, okc = (nconn > 0 && sumc >= 0);
                anyPairBest |= okb; allPairsBest &= okb; anyPairSumc |= okc; allPairsSumc &= okc; allPairsSumall &= (sumall >= 0);
                if (deg[h] == maxd && deg[l] == mind) { haveMaxmin = true; maxminAllSumc &= okc; maxminBest |= okb; }
            }
            string g6 = line; while (!g6.empty() && (g6.back() == '\r' || g6.back() == '\n')) g6.pop_back();
            if (!npairs) { nopairs++; continue; }
            f_exists_pair_best += anyPairBest; f_all_pairs_best += allPairsBest; f_exists_pair_sumc += anyPairSumc;
            f_all_pairs_sumc += allPairsSumc; f_maxmin_all_sumc += (haveMaxmin && maxminAllSumc); f_all_pairs_sumall += allPairsSumall;
            f_maxmin_best += (haveMaxmin && maxminBest);
            if (!anyPairBest && ex_fail_exists.size() < 50) ex_fail_exists.push_back(g6);
            if (!allPairsBest && ex_fail_allbest.size() < 20) ex_fail_allbest.push_back(g6);
            if (!(haveMaxmin && maxminAllSumc) && ex_fail_maxmin_sumc.size() < 20) ex_fail_maxmin_sumc.push_back(g6);
            if (!allPairsSumc && ex_fail_allsumc.size() < 20) ex_fail_allsumc.push_back(g6);
        }
        double secs = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        auto lst = [&](const vector<string>& v) { string s = "["; for (size_t i = 0; i < v.size(); i++) s += (i ? ", \"" : "\"") + json_escape(v[i]) + "\""; return s + "]"; };
        printf("{\"tag\": \"%s\", \"graphs\": %lld, \"irregular\": %lld, \"no_pairs\": %lld, \"exists_pair_with_good_x\": %lld, \"all_pairs_have_good_x\": %lld, "
               "\"exists_pair_sum_conn_nonneg\": %lld, \"all_pairs_sum_conn_nonneg\": %lld, \"maxmin_pairs_all_sum_conn_nonneg\": %lld, "
               "\"maxmin_pair_has_good_x\": %lld, \"all_pairs_sum_all_nonneg\": %lld, \"seconds\": %.2f,\n \"fail_exists\": %s,\n \"fail_allbest\": %s,\n \"fail_maxmin_sumc\": %s,\n \"fail_allsumc\": %s}\n",
               tag.c_str(), cnt, nirr, nopairs, f_exists_pair_best, f_all_pairs_best, f_exists_pair_sumc, f_all_pairs_sumc, f_maxmin_all_sumc,
               f_maxmin_best, f_all_pairs_sumall, secs, lst(ex_fail_exists).c_str(), lst(ex_fail_allbest).c_str(), lst(ex_fail_maxmin_sumc).c_str(), lst(ex_fail_allsumc).c_str());
        return 0;
    }
    fprintf(stderr, "unknown mode\n");
    return 1;
}
