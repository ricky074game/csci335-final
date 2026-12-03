// HW9 test harness.
// Build: g++ -std=c++17 -Wall -O2 test_hw9.cpp -o ../../scratch/hw9/test_hw9
//
// Each solution file defines its own `class Solution` (LeetCode form), so each one is
// #included inside its own namespace. All standard headers are included FIRST, at global
// scope, so the #includes inside the solution files are no-ops (include guards).
#include <algorithm>
#include <climits>
#include <cstdio>
#include <functional>
#include <iostream>
#include <queue>
#include <random>
#include <string>
#include <tuple>
#include <vector>
using namespace std;

namespace p1 {
#include "pascals_triangle.cpp"
}
namespace p2 {
#include "perfect_squares.cpp"
}
namespace p3 {
#include "min_time_last_room.cpp"
}
namespace p4 {
#include "count_square_submatrices.cpp"
}
namespace p5 {
#include "min_cost_tickets.cpp"
}

static int passed = 0, failed = 0;
#define CHECK(cond, msg)                                                   \
    do {                                                                   \
        if (cond) passed++;                                                \
        else { failed++; cout << "  FAIL: " << msg << "  (line " << __LINE__ << ")\n"; } \
    } while (0)

using Grid = vector<vector<int>>;

// ------------------------------------------------------------------ 1. Pascal
static long long binom(int n, int k) {           // C(n,k) by the multiplicative formula
    long long r = 1;
    for (int i = 1; i <= k; i++) r = r * (n - k + i) / i;
    return r;
}

static void testPascal() {
    cout << "[1] Pascal's Triangle (LC 118)\n";
    p1::Solution s;
    Grid ex1 = {{1}, {1, 1}, {1, 2, 1}, {1, 3, 3, 1}, {1, 4, 6, 4, 1}};
    CHECK(s.generate(5) == ex1, "generate(5)");
    CHECK(s.generate(1) == Grid({{1}}), "generate(1)");
    CHECK(s.generate(2) == Grid({{1}, {1, 1}}), "generate(2)");
    // cross-check every entry up to the max constraint against C(i,j); rows sum to 2^i
    Grid t = s.generate(30);
    bool ok = t.size() == 30;
    for (int i = 0; i < 30 && ok; i++) {
        long long sum = 0;
        ok = (int)t[i].size() == i + 1;
        for (int j = 0; j <= i && ok; j++) { ok = t[i][j] == binom(i, j); sum += t[i][j]; }
        ok = ok && sum == (1LL << i);
    }
    CHECK(ok, "generate(30) == binomial coefficients, row sums 2^i");
    cout << "    row 29 middle = " << t[29][14] << " (C(29,14) = " << binom(29, 14) << ")\n";
}

// ------------------------------------------------------------------ 2. Perfect squares
static bool isSq(int x) { int r = 0; while ((r + 1) * (r + 1) <= x) r++; return r * r == x; }
// Independent check: Lagrange (every n is a sum of <= 4 squares) + Legendre
// (n needs 4 squares iff n = 4^a (8b + 7)).
static int numSquaresMath(int n) {
    if (isSq(n)) return 1;
    for (int a = 1; a * a <= n; a++) if (isSq(n - a * a)) return 2;
    int m = n;
    while (m % 4 == 0) m /= 4;
    if (m % 8 == 7) return 4;
    return 3;
}

static void testPerfectSquares() {
    cout << "[2] Perfect Squares (LC 279)\n";
    p2::Solution s;
    CHECK(s.numSquares(12) == 3, "numSquares(12) == 3 (4+4+4)");
    CHECK(s.numSquares(13) == 2, "numSquares(13) == 2 (4+9)");
    CHECK(s.numSquares(1) == 1, "numSquares(1)");
    CHECK(s.numSquares(7) == 4, "numSquares(7) == 4 (4+1+1+1)");
    CHECK(s.numSquares(10000) == 1, "numSquares(10000) == 1");
    CHECK(s.numSquares(9999) == 4, "numSquares(9999) == 4 (9999 = 8*1249+7)");
    int bad = 0;
    for (int n = 1; n <= 2000; n++) if (s.numSquares(n) != numSquaresMath(n)) bad++;
    CHECK(bad == 0, "numSquares(n) matches Lagrange/Legendre for n = 1..2000");
    // print the worked tables used in the write-up
    for (int N : {12, 13}) {
        cout << "    dp[0.." << N << "] =";
        for (int i = 0; i <= N; i++) cout << ' ' << (i == 0 ? 0 : s.numSquares(i));
        cout << '\n';
    }
}

// ------------------------------------------------------------------ 3. Min time (Dijkstra)
// Brute force: Bellman-Ford style relaxation of ALL cells until nothing changes.
static long long minTimeRelax(const Grid& mt) {
    int n = mt.size(), m = mt[0].size();
    vector<vector<long long>> d(n, vector<long long>(m, LLONG_MAX / 4));
    d[0][0] = 0;
    const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    for (bool changed = true; changed;) {
        changed = false;
        for (int r = 0; r < n; r++)
            for (int c = 0; c < m; c++)
                for (int k = 0; k < 4; k++) {
                    int pr = r + dr[k], pc = c + dc[k];
                    if (pr < 0 || pr >= n || pc < 0 || pc >= m) continue;
                    long long nt = max(d[pr][pc], (long long)mt[r][c]) + 1;
                    if (nt < d[r][c]) { d[r][c] = nt; changed = true; }
                }
    }
    return d[n - 1][m - 1];
}
// The WRONG "DP" that only allows right/down moves (fill top-left to bottom-right).
static long long minTimeRightDownDP(const Grid& mt) {
    int n = mt.size(), m = mt[0].size();
    vector<vector<long long>> d(n, vector<long long>(m, LLONG_MAX / 4));
    d[0][0] = 0;
    for (int r = 0; r < n; r++)
        for (int c = 0; c < m; c++) {
            if (r == 0 && c == 0) continue;
            long long best = LLONG_MAX / 4;
            if (r > 0) best = min(best, d[r - 1][c]);
            if (c > 0) best = min(best, d[r][c - 1]);
            d[r][c] = max(best, (long long)mt[r][c]) + 1;
        }
    return d[n - 1][m - 1];
}
// Plain BFS (fewest moves), then report the time along that fewest-moves route.
static long long minTimeFewestMoves(const Grid& mt) {
    int n = mt.size(), m = mt[0].size();
    // a fewest-moves path in a grid with no walls is any right/down path; take the
    // all-right-then-all-down one, which is what a BFS parent chain would give here.
    long long t = 0;
    for (int c = 1; c < m; c++) t = max(t, (long long)mt[0][c]) + 1;
    for (int r = 1; r < n; r++) t = max(t, (long long)mt[r][m - 1]) + 1;
    return t;
}

static void testMinTime() {
    cout << "[3] Min Time to Reach Last Room I (LC 3341) - bonus Dijkstra\n";
    p3::Solution s;
    Grid a = {{0, 4}, {4, 4}}, b = {{0, 0, 0}, {0, 0, 0}}, c = {{0, 1}, {1, 2}};
    CHECK(s.minTimeToReach(a) == 6, "example 1 -> 6");
    CHECK(s.minTimeToReach(b) == 3, "example 2 -> 3");
    CHECK(s.minTimeToReach(c) == 3, "example 3 -> 3");
    Grid big = {{0, 1000000000}, {1000000000, 1000000000}};
    CHECK(s.minTimeToReach(big) == 1000000002, "huge moveTime -> 1e9 + 2");
    // Snake: the only fast route goes LEFT along row 2, so no top-left -> bottom-right
    // table order can work, and the fewest-moves route is slow.
    Grid snake = {{0, 0, 0},
                  {100, 100, 0},
                  {0, 0, 0},
                  {0, 100, 100},
                  {0, 0, 0}};
    long long dij = s.minTimeToReach(snake);
    CHECK(dij == 10, "snake grid -> 10 (needs left moves)");
    cout << "    snake grid: Dijkstra = " << dij
         << ", right/down-only DP = " << minTimeRightDownDP(snake)
         << ", fewest-moves (BFS) route = " << minTimeFewestMoves(snake) << '\n';
    CHECK(minTimeRightDownDP(snake) > dij, "right/down DP is wrong on the snake");
    CHECK(minTimeFewestMoves(snake) > dij, "fewest-moves route is slower on the snake");
    mt19937 rng(335);
    int bad = 0;
    for (int it = 0; it < 3000; it++) {
        int n = 2 + rng() % 5, m = 2 + rng() % 5;
        Grid g(n, vector<int>(m));
        int hi = (it % 3 == 0) ? 3 : (it % 3 == 1 ? 20 : 1000);
        for (auto& row : g) for (int& x : row) x = rng() % (hi + 1);
        g[0][0] = 0;
        if (s.minTimeToReach(g) != minTimeRelax(g)) bad++;
    }
    CHECK(bad == 0, "Dijkstra == relax-until-stable on 3000 random grids");
}

// ------------------------------------------------------------------ 4. Count squares
static int countSquaresBrute(const Grid& g) {
    int m = g.size(), n = g[0].size(), cnt = 0;
    for (int i = 0; i < m; i++)
        for (int j = 0; j < n; j++)
            for (int k = 1; i + k <= m && j + k <= n; k++) {
                bool all = true;
                for (int a = i; a < i + k && all; a++)
                    for (int b = j; b < j + k && all; b++) all = g[a][b] == 1;
                if (all) cnt++;
            }
    return cnt;
}

static void printGrid(const Grid& g, const string& indent) {
    for (auto& row : g) {
        cout << indent;
        for (int x : row) cout << x << ' ';
        cout << '\n';
    }
}

static void testCountSquares() {
    cout << "[4] Count Square Submatrices with All Ones (LC 1277)\n";
    p4::Solution s;
    Grid e1 = {{0, 1, 1, 1}, {1, 1, 1, 1}, {0, 1, 1, 1}};
    Grid e2 = {{1, 0, 1}, {1, 1, 0}, {1, 1, 0}};
    Grid hint = {{1, 1, 1}, {1, 1, 1}, {1, 1, 1}};
    Grid e1c = e1;
    CHECK(s.countSquares(e1c) == 15, "example 1 -> 15");
    cout << "    example 1 table after overwrite:\n";
    printGrid(e1c, "      ");
    Grid e2c = e2;
    CHECK(s.countSquares(e2c) == 7, "example 2 -> 7");
    CHECK(s.countSquares(hint) == 14, "3x3 all ones -> 14 (9+4+1)");
    CHECK(hint == Grid({{1, 1, 1}, {1, 2, 2}, {1, 2, 3}}), "hint table 1 1 1 / 1 2 2 / 1 2 3");
    Grid z = {{0}}, o = {{1}};
    CHECK(s.countSquares(z) == 0, "[[0]] -> 0");
    CHECK(s.countSquares(o) == 1, "[[1]] -> 1");
    Grid all(300, vector<int>(300, 1));
    long long expect = 0;
    for (long long k = 1; k <= 300; k++) expect += k * k;   // sum of k^2 = 9,045,050
    CHECK(s.countSquares(all) == expect, "300x300 all ones -> 9045050");
    mt19937 rng(1277);
    int bad = 0;
    for (int it = 0; it < 3000; it++) {
        int m = 1 + rng() % 7, n = 1 + rng() % 7;
        Grid g(m, vector<int>(n));
        for (auto& row : g) for (int& x : row) x = (rng() % 4) != 0;  // 75% ones
        Grid copy = g;
        if (s.countSquares(copy) != countSquaresBrute(g)) bad++;
    }
    CHECK(bad == 0, "DP == brute force on 3000 random matrices");
}

// ------------------------------------------------------------------ 5. Tickets
// Brute force: at the first uncovered travel day, try all three passes (exponential).
static int ticketsBrute(const vector<int>& days, const vector<int>& costs, size_t i) {
    if (i == days.size()) return 0;
    static const int len[3] = {1, 7, 30};
    int best = INT_MAX;
    for (int k = 0; k < 3; k++) {
        size_t j = i;
        while (j < days.size() && days[j] < days[i] + len[k]) j++;
        best = min(best, costs[k] + ticketsBrute(days, costs, j));
    }
    return best;
}

static void testTickets() {
    cout << "[5] Minimum Cost For Tickets (LC 983)\n";
    p5::Solution s;
    vector<int> c = {2, 7, 15};
    vector<int> d1 = {1, 4, 6, 7, 8, 20};
    vector<int> d2 = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 30, 31};
    CHECK(s.mincostTickets(d1, c) == 11, "example 1 -> 11");
    CHECK(s.mincostTickets(d2, c) == 17, "example 2 -> 17");
    vector<int> one = {365}, c2 = {5, 3, 1};
    CHECK(s.mincostTickets(one, c2) == 1, "single day, 30-day pass cheapest -> 1");
    vector<int> every;
    for (int d = 1; d <= 365; d++) every.push_back(d);
    CHECK(s.mincostTickets(every, c) == 12 * 15 + 7,
          "every day of the year, costs 2,7,15 -> 187 (twelve 30-day + one 7-day)");
    cout << "    every day 1..365, costs {2,7,15}: " << s.mincostTickets(every, c) << '\n';
    mt19937 rng(983);
    int bad = 0;
    for (int it = 0; it < 3000; it++) {
        int maxDay = 1 + rng() % 80;
        vector<int> days;
        for (int d = 1; d <= maxDay; d++) if (rng() % 4 == 0) days.push_back(d);
        if (days.empty()) days.push_back(maxDay);
        if (days.size() > 12) days.resize(12);
        vector<int> cs = {1 + int(rng() % 10), 1 + int(rng() % 40), 1 + int(rng() % 120)};
        if (s.mincostTickets(days, cs) != ticketsBrute(days, cs, 0)) bad++;
    }
    CHECK(bad == 0, "DP == brute force on 3000 random inputs");
    // worked table for the write-up: example 1
    int last = d1.back();
    vector<int> dp(last + 1, 0);
    vector<bool> tr(last + 1, false);
    for (int d : d1) tr[d] = true;
    for (int d = 1; d <= last; d++)
        dp[d] = !tr[d] ? dp[d - 1]
                       : min({dp[d - 1] + c[0], dp[max(0, d - 7)] + c[1], dp[max(0, d - 30)] + c[2]});
    cout << "    example 1 dp[0..20] =";
    for (int x : dp) cout << ' ' << x;
    cout << '\n';
}

// ------------------------------------------------------------------ bank questions (extra DP)
static int coinChange(const vector<int>& coins, int amount, vector<int>* table) {
    vector<int> dp(amount + 1, INT_MAX);
    dp[0] = 0;
    for (int a = 1; a <= amount; a++)
        for (int c : coins)
            if (c <= a && dp[a - c] != INT_MAX) dp[a] = min(dp[a], dp[a - c] + 1);
    if (table) *table = dp;
    return dp[amount] == INT_MAX ? -1 : dp[amount];
}
static int minPathSum(Grid g) {
    int m = g.size(), n = g[0].size();
    for (int i = 0; i < m; i++)
        for (int j = 0; j < n; j++) {
            if (i == 0 && j == 0) continue;
            if (i == 0) g[i][j] += g[i][j - 1];
            else if (j == 0) g[i][j] += g[i - 1][j];
            else g[i][j] += min(g[i - 1][j], g[i][j - 1]);
        }
    return g[m - 1][n - 1];
}
static int minCostClimbing(const vector<int>& cost) {
    int n = cost.size();
    vector<int> dp(n + 1, 0);   // dp[i] = min cost to stand on step i (top = n)
    for (int i = 2; i <= n; i++) dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2]);
    return dp[n];
}

static void testBankExtras() {
    cout << "[bank] extra DP questions\n";
    vector<int> t;
    CHECK(coinChange({1, 5, 6, 9}, 11, &t) == 2, "coinChange({1,5,6,9},11) == 2");
    cout << "    coin change {1,5,6,9} dp[0..11] =";
    for (int x : t) cout << ' ' << x;
    cout << '\n';
    CHECK(coinChange({2}, 3, nullptr) == -1, "coinChange({2},3) == -1");
    CHECK(coinChange({1, 2, 5}, 11, nullptr) == 3, "coinChange({1,2,5},11) == 3");
    CHECK(minPathSum({{1, 3, 1}, {1, 5, 1}, {4, 2, 1}}) == 7, "minPathSum example -> 7");
    CHECK(minPathSum({{1, 2, 3}, {4, 5, 6}}) == 12, "minPathSum 2x3 -> 12");
    CHECK(minPathSum({{3, 1, 4, 1}, {1, 5, 9, 2}, {6, 5, 3, 5}}) == 16, "minPathSum 3x4 -> 16");
    CHECK(minCostClimbing({10, 15, 20}) == 15, "minCostClimbing {10,15,20} -> 15");
    CHECK(minCostClimbing({1, 100, 1, 1, 1, 100, 1, 1, 100, 1}) == 6, "minCostClimbing ex2 -> 6");
}

int main() {
    testPascal();
    testPerfectSquares();
    testMinTime();
    testCountSquares();
    testTickets();
    testBankExtras();
    cout << "\n" << passed << " passed, " << failed << " failed\n";
    return failed == 0 ? 0 : 1;
}
