# CSCI 335 – Homework 9: Dynamic Programming

Due Thursday, December 10, 2026, before class. Readings: Weiss 10.1 intro, 10.3 intro, 10.3.1.

All solutions are bottom-up dynamic programming with a 1D or 2D table (no memoized recursion),
in C++17, in LeetCode form (`class Solution`). Every solution was compiled with
`g++ -std=c++17 -Wall -O2` and tested (`test_hw9.cpp`, 40/40 checks pass: the LeetCode examples, edge
cases, and random inputs compared against a brute-force solution).

**The DP recipe used in every problem** (lecture slides + textbook 10.3.1):
1. Define what one table entry means (the subproblem).
2. Write the recursive formula: how an entry is built from smaller entries.
3. Base cases: the entries that need no formula.
4. Fill order: an order where every entry the formula reads is already filled.
5. Read the answer from the table.

Brute-force recursion solves the same subproblems again and again (like `fib` in Fig. 10.40). The
table solves each one once.

---

## 1) LeetCode 118 – Pascal's Triangle

**Problem.** Given `numRows` (1 ≤ numRows ≤ 30), return the first `numRows` rows of Pascal's
triangle. Each number is the sum of the two numbers directly above it.

**Table.** `T[i][j]` = entry j of row i (both start at 0). Row i has i + 1 entries.

**Recurrence.**
- Base cases: the first and last entry of every row are 1: `T[i][0] = T[i][i] = 1`.
- Inside the row, each entry is the sum of the two numbers above it:
  `T[i][j] = T[i-1][j-1] + T[i-1][j]` for `0 < j < i`.

**Fill order.** Row by row from the top. Row i only reads row i − 1, which is already complete.
The order inside a row does not matter.

```cpp
class Solution {
public:
    vector<vector<int>> generate(int numRows) {
        vector<vector<int>> T(numRows);
        for (int i = 0; i < numRows; i++) {
            T[i].assign(i + 1, 1);                  // both ends (and everything, for now) = 1
            for (int j = 1; j < i; j++)             // interior entries only
                T[i][j] = T[i - 1][j - 1] + T[i - 1][j];
        }
        return T;
    }
};
```

**Complexity.**
- **Time O(numRows²).** There are 1 + 2 + … + numRows = numRows(numRows+1)/2 entries, each filled
  in O(1).
- **Space O(numRows²).** This is only the output. No extra memory is used.

You can't do better than this because you have to write out every entry of the output. A recursive
`pascal(i,j)` without a table would make about C(i,j) calls for one entry, which is exponential.
Fibonacci has the same problem.

**Worked example, `generate(5)`:**

| row i | T[i] | how the interior was computed |
|---|---|---|
| 0 | 1 | base case |
| 1 | 1 1 | base cases |
| 2 | 1 2 1 | 2 = 1+1 |
| 3 | 1 3 3 1 | 3 = 1+2, 3 = 2+1 |
| 4 | 1 4 6 4 1 | 4 = 1+3, 6 = 3+3, 4 = 3+1 |

Output: `[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]`.

---

## 2) LeetCode 279 – Perfect Squares

**Problem.** Given n (1 ≤ n ≤ 10⁴), return the least number of perfect squares (1, 4, 9, 16, …)
that add up to n. Example: 12 = 4 + 4 + 4, so the answer is 3. 13 = 4 + 9, so the answer is 2.

**Table.** `dp[i]` = the least number of perfect squares that add up to i, for i = 0..n.

**Recurrence.** Any sum of squares that makes i has a last square j² ≤ i. What comes before it adds
up to i − j², and it should use as few squares as possible (optimal substructure). So try every
possible last square and keep the best:

- Base case: `dp[0] = 0`. Zero needs no squares.
- `dp[i] = 1 + min{ dp[i − j²] : j ≥ 1, j² ≤ i }` for i ≥ 1.

The answer is always defined because j = 1 is always allowed (1 is a square).

**Fill order.** i = 1, 2, …, n. Since j ≥ 1, every `dp[i − j²]` has a smaller index and is already
filled.

```cpp
class Solution {
public:
    int numSquares(int n) {
        vector<int> dp(n + 1, INT_MAX);
        dp[0] = 0;
        for (int i = 1; i <= n; i++)
            for (int j = 1; j * j <= i; j++)
                if (dp[i - j * j] + 1 < dp[i])
                    dp[i] = dp[i - j * j] + 1;   // use square j*j last
        return dp[n];
    }
};
```

**Complexity.**
- **Time O(n√n).** For each of the n values of i, the inner loop tries ⌊√i⌋ ≤ √n squares.
  When n = 10⁴ that is at most 10⁴ · 100 = 10⁶ steps.
- **Space O(n)** for the table.

**Worked example, `numSquares(12)`:**

| i | candidates `dp[i − j²] + 1` | dp[i] |
|---|---|---|
| 0 | base case | **0** |
| 1 | j=1: dp[0]+1 = 1 | **1** |
| 2 | j=1: dp[1]+1 = 2 | **2** |
| 3 | j=1: dp[2]+1 = 3 | **3** |
| 4 | j=1: dp[3]+1 = 4; j=2: dp[0]+1 = 1 | **1** |
| 5 | j=1: dp[4]+1 = 2; j=2: dp[1]+1 = 2 | **2** |
| 6 | j=1: dp[5]+1 = 3; j=2: dp[2]+1 = 3 | **3** |
| 7 | j=1: dp[6]+1 = 4; j=2: dp[3]+1 = 4 | **4** |
| 8 | j=1: dp[7]+1 = 5; j=2: dp[4]+1 = 2 | **2** |
| 9 | j=1: dp[8]+1 = 3; j=2: dp[5]+1 = 3; j=3: dp[0]+1 = 1 | **1** |
| 10 | j=1: dp[9]+1 = 2; j=2: dp[6]+1 = 4; j=3: dp[1]+1 = 2 | **2** |
| 11 | j=1: dp[10]+1 = 3; j=2: dp[7]+1 = 5; j=3: dp[2]+1 = 3 | **3** |
| 12 | j=1: dp[11]+1 = 4; j=2: dp[8]+1 = **3**; j=3: dp[3]+1 = 4 | **3** |

Table: `dp[0..12] = 0 1 2 3 1 2 3 4 2 1 2 3 3`. The answer is 3 (12 = 4 + 8, and 8 = 4 + 4).

Notice that the greedy approach (always take the biggest square) fails: 12 = 9 + 1 + 1 + 1 uses 4
squares. That is why we have to try every possible last square.

---

## 3) LeetCode 3341 – Find Minimum Time to Reach Last Room I (why NOT DP)

**Problem.** The input is an n × m grid of rooms (2 ≤ n, m ≤ 50), with `moveTime[i][j]` between 0
and 10⁹. You start in room (0,0) at time 0. You can move to an adjacent room (up, down, left or
right), and each move takes exactly 1 second. You may only *start* moving into room (i,j) at a time
t ≥ `moveTime[i][j]`, and you may wait as long as you like. The goal is the minimum time to reach
room (n−1, m−1).

### Why dynamic programming does not work here

DP needs more than a recursive formula:
1. **Optimal substructure:** an optimal solution is built from optimal solutions of subproblems.
2. **Overlapping subproblems:** the same subproblems come up many times.
3. **An order of the subproblems** in which each one depends only on subproblems that are already
   solved. In other words, the "depends on" graph of the subproblems must have **no cycles**
   (a DAG). This is what lets us fill a table in one pass, as in 10.3.1.

This problem has (1) and (2). Shortest routes are made of shortest routes. **It fails (3).**

The natural recurrence for the earliest time to reach room (r,c) is

`best(r,c) = min over the 4 neighbors p of ( max(best(p), moveTime[r][c]) + 1 )`, with `best(0,0) = 0`.

- In Unique Paths, Triangle, or Minimum Path Sum you may only move **right/down**. So
  `f(r,c)` depends only on the cell above and the cell to the left, and filling row by row works.
- Here you may move in **all four directions**. So `best(0,1)` depends on `best(1,1)`, and
  `best(1,1)` depends on `best(0,1)`. Every pair of neighbors depends on each other, so the
  dependency graph is full of cycles.
  - **Recursion:** written recursively, the formula would recurse forever (0,1) → (1,1) → (0,1) → …
    Memoization does not help, because the value you need has not been computed yet when you need it.
  - **Table:** no fixed fill order (row-major, column-major, diagonal, …) guarantees that the
    neighbor giving the minimum is already final. The best route may go up or left, around rooms
    with large `moveTime`. Which neighbor is "earlier" depends on the **data** (the times), not on
    the **position**.
  - **Example** (tested in `test_hw9.cpp`). The 100s are rooms you can't enter before t = 100:
    ```
    0   0   0
    100 100 0
    0   0   0        <- the fast route goes LEFT along this row
    0   100 100
    0   0   0
    ```
    The fastest route is right, right, down, down, left, left, down, down, right, right, which
    arrives at time **10**. A "DP" that fills the table top-left to bottom-right (right/down moves
    only) gets **102**, which is wrong.

You *could* keep sweeping the table until no value changes. That is no longer a one-pass DP; it is
the Bellman–Ford shortest-path algorithm, and it is slower.

### The technique to use: Dijkstra's algorithm

Treat the grid as a graph. Each room is a vertex, and each pair of adjacent rooms is joined by an
edge. Then this is a **single-source shortest-path** problem. The only twist is that the "length"
of a move depends on when you start it:

`arrive(t → (r,c)) = max(t, moveTime[r][c]) + 1`. Wait until the room opens, then spend 1 second
moving.

Run **Dijkstra's algorithm** with a **min priority queue** keyed on arrival time. Start with
(time 0, room (0,0)). Repeatedly pop the room with the smallest time. The first time a room is
popped, its time is final. Then relax its 4 neighbors with the formula above. Stop when room
(n−1, m−1) is popped.

**Why the waiting rule still lets Dijkstra work.** Dijkstra's greedy step ("the smallest
tentative time in the queue is final") is correct when times never decrease along a path. Two facts
make that true here:
- **No going back in time.** `max(t, moveTime) + 1 ≥ t + 1 > t`. Every move makes the time
  strictly larger, so each edge effectively has a positive cost.
- **Arriving earlier is never worse.** If t₁ ≤ t₂, then `max(t₁, M) + 1 ≤ max(t₂, M) + 1`. The
  arrival function never decreases as the start time grows, because you are always allowed to wait.
  So the earliest arrival at a room is the only one worth extending. This is exactly the property
  that the usual Dijkstra proof needs.

Together these give the usual proof. When room u is popped with time T, any other route to u must
leave the set of finished rooms through some room still in the queue, whose time is already ≥ T.
Times never decrease after that, so that route can't beat T.

**Why plain BFS is not enough.** BFS finds the route with the **fewest moves**. That equals the
fastest route only when every move costs the same. Here a move costs 1 second *plus any waiting*,
and the waiting can be anything from 0 to 10⁹. In the example above, every fewest-moves route
(6 moves, right/down only) has to enter a 100-room, so the best it can do is time **102**. Dijkstra
finds the 10-move route that arrives at time **10**.

**Small trace (LeetCode example 1, `[[0,4],[4,4]]`):**
- Pop (0,0) at time 0. Push (0,1) with max(0,4)+1 = 5, and (1,0) with 5.
- Pop (0,1) at time 5. Push (1,1) with max(5,4)+1 = 6.
- Pop (1,0) at time 5. (1,1) would get 6 again, which is no improvement.
- Pop (1,1) at time 6. **Answer 6.**

**Complexity.** V = nm rooms and E ≤ 4V edges, so the time is O(E log V) = **O(nm log(nm))** and
the space is **O(nm)**.

### Bonus (optional): Dijkstra code

The problem did not ask for code. This is included as a bonus (`min_time_last_room.cpp`). It is
tested against a "relax until nothing changes" brute force on 3000 random grids.

```cpp
class Solution {
public:
    int minTimeToReach(vector<vector<int>>& moveTime) {
        int n = moveTime.size(), m = moveTime[0].size();
        vector<vector<long long>> dist(n, vector<long long>(m, LLONG_MAX));
        // min priority queue of (time, row, col)
        priority_queue<tuple<long long,int,int>, vector<tuple<long long,int,int>>,
                       greater<tuple<long long,int,int>>> pq;
        dist[0][0] = 0;
        pq.push({0, 0, 0});
        const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        while (!pq.empty()) {
            auto [t, r, c] = pq.top();
            pq.pop();
            if (t > dist[r][c]) continue;              // stale entry (lazy deletion)
            if (r == n - 1 && c == m - 1) return (int)t; // first time popped = final
            for (int k = 0; k < 4; k++) {
                int nr = r + dr[k], nc = c + dc[k];
                if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
                long long nt = max(t, (long long)moveTime[nr][nc]) + 1; // wait, then move
                if (nt < dist[nr][nc]) {
                    dist[nr][nc] = nt;
                    pq.push({nt, nr, nc});
                }
            }
        }
        return (int)dist[n - 1][m - 1];
    }
};
```

---

## 4) (Optional) LeetCode 1277 – Count Square Submatrices with All Ones

**Problem.** The input is an m × n matrix of 0s and 1s (1 ≤ m, n ≤ 300). Count the square
submatrices of every size that contain only 1s.

**Table (the professor's hint).** Overwrite each 1 with `dp[i][j]`, the side length of the
**largest** all-ones square whose **bottom-right corner** is (i,j). A cell with value k is the
bottom-right corner of exactly k squares (sizes 1, 2, …, k): it "completes" k squares. So the
answer is the **sum of the table**.

**Recurrence.**
- `dp[i][j] = 0` if `matrix[i][j] == 0`.
- `dp[i][j] = 1` if `matrix[i][j] == 1` and the cell is in the top row or left column (base cases).
- `dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])` otherwise. That is
  1 + min(up, left, up-left diagonal).

Why min? A k × k square with its corner at (i,j) needs a (k−1) × (k−1) all-ones square ending at the
cell above, one ending at the cell to the left, and one ending at the diagonal cell. Those three
overlap to cover the whole k × k square except (i,j) itself. The smallest of the three limits how
big the square can grow.

**Fill order.** Row by row, left to right. Up, left and up-left all come earlier in that order, so
they already hold their final values.

```cpp
class Solution {
public:
    int countSquares(vector<vector<int>>& matrix) {
        int m = matrix.size(), n = matrix[0].size();
        int total = 0;
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (matrix[i][j] == 1 && i > 0 && j > 0)
                    matrix[i][j] = 1 + min({matrix[i - 1][j],      // up
                                            matrix[i][j - 1],      // left
                                            matrix[i - 1][j - 1]}); // diagonal
                // zeros stay 0; ones on the top row / left column stay 1
                total += matrix[i][j];   // squares this cell "completes"
            }
        }
        return total;
    }
};
```

**Complexity.**
- **Time O(mn).** Each cell does O(1) work.
- **Space O(1) extra.** The input matrix is the table. To keep the input unchanged, copy it first,
  which costs O(mn).

**Worked example (LeetCode example 1):**

```
input            table after overwrite
0 1 1 1          0 1 1 1
1 1 1 1    ->    1 1 2 2
0 1 1 1          0 1 2 3
```
For example, cell (1,2) = 1 + min(up 1, left 1, diag 1) = 2, and cell (2,3) = 1 + min(up 2, left 2,
diag 2) = 3. The sum is 3 + 6 + 6 = **15**. Counted by size: 10 squares of side 1, 4 of side 2, and
1 of side 3.

The professor's 3×3 all-ones example becomes `1 1 1 / 1 2 2 / 1 2 3`. Its sum is 14 = 9 + 4 + 1.
LeetCode example 2, `[[1,0,1],[1,1,0],[1,1,0]]`, becomes `1 0 1 / 1 1 0 / 1 2 0`. Its sum is **7**.

---

## 5) (Optional) LeetCode 983 – Minimum Cost For Tickets

**Problem.** `days` is a strictly increasing list of travel days, each between 1 and 365, with
1 ≤ days.length ≤ 365. `costs = [c1, c7, c30]` are the prices of a 1-day, 7-day and 30-day pass,
each between 1 and 1000. A pass bought for day d covers d and the days after it (7 days total for
the 7-day pass). Find the minimum total cost that covers every travel day.

**Table.** `dp[d]` = the cheapest way to cover every travel day in 1..d, for d = 0..lastDay.

**Recurrence.** Look at the **last pass**: the one covering day d. Pretend it **ends** on day d. A
pass that ends later costs the same and covers at least as much, so this assumption is safe.

- Base case: `dp[0] = 0`. There is nothing to cover.
- If day d is **not** a travel day, you don't need to buy anything: `dp[d] = dp[d-1]`.
- If day d **is** a travel day:
  `dp[d] = min( dp[d-1] + c1, dp[max(0,d-7)] + c7, dp[max(0,d-30)] + c30 )`.
  A 1-day pass covers only day d. A 7-day pass covers days d−6..d. A 30-day pass covers d−29..d.
  The `max(0, ·)` handles passes that start before day 1.

**Fill order.** d = 1, 2, …, lastDay. Each entry reads only smaller indices.

```cpp
class Solution {
public:
    int mincostTickets(vector<int>& days, vector<int>& costs) {
        int last = days.back();
        vector<bool> travel(last + 1, false);
        for (int d : days) travel[d] = true;

        vector<int> dp(last + 1, 0);           // dp[0] = 0
        for (int d = 1; d <= last; d++) {
            if (!travel[d]) {                   // no trip today: same cost as yesterday
                dp[d] = dp[d - 1];
                continue;
            }
            dp[d] = min({ dp[d - 1] + costs[0],
                          dp[max(0, d - 7)] + costs[1],
                          dp[max(0, d - 30)] + costs[2] });
        }
        return dp[last];
    }
};
```

**Complexity.** Let W = the last travel day (≤ 365) and N = days.length.
- **Time O(W + N).** Marking the travel days is O(N), and each table entry is O(1).
- **Space O(W).** Since W ≤ 365, both are bounded by a constant.

**Worked example (LeetCode example 1):** `days = [1,4,6,7,8,20]`, `costs = [2,7,15]`.

| d | travel? | computation | dp[d] |
|---|---|---|---|
| 0 | – | base case | 0 |
| 1 | yes | min(0+2, dp[0]+7, dp[0]+15) | 2 |
| 2, 3 | no | copy | 2 |
| 4 | yes | min(2+2, dp[0]+7, dp[0]+15) | 4 |
| 5 | no | copy | 4 |
| 6 | yes | min(4+2, dp[0]+7, 15) | 6 |
| 7 | yes | min(6+2, **dp[0]+7**, 15) | 7 |
| 8 | yes | min(7+2, dp[1]+7 = 9, dp[0]+15) | 9 |
| 9 … 19 | no | copy | 9 |
| 20 | yes | min(9+2, dp[13]+7 = 16, dp[0]+15) | 11 |

Table: `dp[0..20] = 0 2 2 2 4 4 6 7 9 9 9 9 9 9 9 9 9 9 9 9 11`. The answer is **11**. One optimal plan is 1-day (day 1) +
7-day (days 4–10, covering 4, 6, 7, 8) + 1-day (day 20) = 2 + 7 + 2 = 11.
LeetCode example 2, `days = [1..10, 30, 31]` with the same costs, gives **17**.

---

## Testing

`homework/hw9/test_hw9.cpp` puts each solution file in its own namespace and checks:
- **Pascal:** the example, numRows = 1 and 2, and all 30 rows against C(i,j) (row sums 2ⁱ).
- **Perfect Squares:** 12 → 3, 13 → 2, 7 → 4, 10⁴ → 1, 9999 → 4, and every n ≤ 2000 against an
  independent number-theory check (Lagrange's four-square theorem and Legendre's three-square
  theorem).
- **Min Time (bonus):** the 3 LeetCode examples, moveTime = 10⁹, the snake grid, and 3000 random
  grids against a relax-until-stable brute force.
- **Count Squares:** both examples, the hint matrix, 1×1 cases, a 300×300 all-ones matrix
  (9,045,050), and 3000 random matrices against an O(n⁵) brute force.
- **Tickets:** both examples, a single day, all 365 days (187), and 3000 random inputs against an
  exhaustive search.

Result: `40 passed, 0 failed` with both g++ and clang++.
