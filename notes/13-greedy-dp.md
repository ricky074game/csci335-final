# 13 - Greedy Algorithms and Dynamic Programming (Textbook 10.1 intro, 10.3 intro, 10.3.1; "Dynamic Programming" slides; HW9)

> **Priority: high (about 12% of the final, and the most likely Ch 10 coding question).** The scope page says: *"You should
> have a general understanding of greedy algorithms, though we mostly discussed them in relation to algorithms we'd learned
> previously [Dijkstra, Prim, Kruskal] and did not cover the algorithms presented in 10.1"*, and *"You should also understand
> when you can use dynamic programming, and how to use it."* Expect:
> (a) a **DP coding question** in the HW9 / slides style: write the function with a **1D or 2D table** (climbing stairs, unique
> paths, triangle, edit distance, coin change, LCS, knapsack, ...);
> (b) **analysis**: give the recurrence, base cases, fill order and complexity; why the naive recursion is exponential;
> (c) **short answer**: when DP applies (optimal substructure + overlapping subproblems), greedy vs DP, memoization vs
> tabulation, why greedy change-making fails for some coin systems, why a problem can NOT be solved with DP (HW9 Q3);
> (d) possibly a **trace**: fill in a DP table for a small input.
> Not on the exam in detail: the 10.1.x algorithms (scheduling, Huffman codes, bin packing) and 10.3.2-10.3.4 (matrix
> multiplication order, optimal BST, Floyd-Warshall; 10.3.4 is mentioned here only as context).

**How the professor writes DP (slides):** *"The actual hardest part of a DP problem is usually the first step: understanding the
problem and expressing it as a recursive function. Once we have the recursive function, the implementation is often trivial,
but you may run into some issues with memory allocation and edge cases."* So on the exam: **write the recurrence first** (in a
comment), then the table. The slides use `vector`s or fixed arrays (`int grid[100][100]` when the problem size is bounded);
a `vector` sized from the input is always safe. Initialize **the first row and first column separately** ("the (literal) edge
cases"); add **an extra row and column** when index 0 means "empty prefix" (edit distance: `matrix[501][501]`).

---

## 1. Greedy algorithms (10.1 introduction)

**Definition (textbook):** a greedy algorithm works in **phases**. In each phase it makes the decision that **looks best right
now**, *without regard for future consequences* (a **local optimum**), and never takes it back. "Take what you can get now."
When it ends we *hope* the local optima add up to the **global optimum**. If they always do, the algorithm is correct;
otherwise it produces a suboptimal answer, which can still be useful as a fast **approximate** answer.

### Making change (the textbook's first example)
U.S. currency: repeatedly hand out the **largest denomination that fits**. $17.61 = $10 + $5 + 2 x $1 + 2 quarters + 1 dime + 1 penny.
For U.S. coins (even with $2 bills and 50-cent pieces) this provably **minimizes** the number of bills and coins.

**It does not work for every coin system.** Coins {1, 5, 12}, amount 15:

| Method | Coins | Count |
|---|---|---|
| Greedy (largest first) | 12 + 1 + 1 + 1 | **4** |
| Optimal (DP, section 6.3) | 5 + 5 + 5 | **3** |

Taking the 12 looks best locally but forces three pennies. Other counterexamples: {1, 3, 4} for 6 (greedy 4+1+1 = 3 coins, optimal 3+3 = 2);
{1, 7, 10} for 14 (greedy 10+1+1+1+1 = 5, optimal 7+7 = 2). **One counterexample is enough to prove a greedy algorithm is not optimal.**
Textbook non-computer example: in rush-hour traffic, the empty-looking main street (locally best) can be the worst choice; sometimes a
detour *away* from the destination is best.

### Greedy algorithms you already know (Ch 9) - be able to say what the greedy choice is

| Algorithm | Greedy choice in each phase | Optimal? |
|---|---|---|
| **Dijkstra** (single-source shortest paths) | declare **known** the unknown vertex with the **smallest d_v**; never revisit it | yes, **if all edge weights are >= 0** (a negative edge can break the "never revisit" decision) |
| **Prim** (MST) | add the **cheapest edge leaving the tree** (smallest d_v vertex) | yes (proof by contradiction / exchange) |
| **Kruskal** (MST) | take the **cheapest remaining edge that doesn't form a cycle** (union/find) | yes |
| Making change (U.S. coins) | largest coin that fits | yes for U.S. coins, **no** in general |
| Vertex cover "most uncovered edges" (note 12) | vertex with the most uncovered edges | **no**: a heuristic (spider tree: 4 vs 3) |
| Huffman codes, scheduling, bin packing (10.1.1-10.1.3) | named only: not covered this semester | - |

The MST slides: *"Both of these [Prim, Kruskal] are greedy algorithms. Both of them give a guaranteed optimal solution ...
we can prove they're optimal using a proof by contradiction: that by assuming that a lower-weight MST exists, we contradict the
original algorithm."*

**Why greedy is attractive:** simple and fast (it never reconsiders; usually one sort or one priority queue: O(n log n),
O(E log V)). **Why it is dangerous:** correctness must be *proved*; a greedy that "obviously" works may not.

---

## 2. Dynamic programming: what and when (10.3 introduction + slides)

**Textbook:** any recursive mathematical formula can be translated directly into a recursive algorithm, but often the result is
very inefficient because the same subproblems are solved over and over. Then we *"rewrite the recursive algorithm as a
nonrecursive algorithm that systematically records the answers to the subproblems in a table."* That technique is **dynamic programming**.

**Slides:** DP is *"an algorithmic paradigm where a problem that can be recursively defined is solved by first solving the problem
for smaller inputs"*, used when the problem has
- **optimal substructure**: an optimal solution can be **built from optimal solutions of its subproblems**
  (the cheapest path to cell (i, j) extends the cheapest path to (i-1, j) or (i, j-1)), and
- **overlapping subproblems**: a recursive algorithm for the problem **solves the same subproblem multiple times**
  (fib(n-2) is needed by both fib(n) and fib(n-1)).

**Slide question: "If a problem has an optimal substructure but not overlapping subproblems, what techniques can we use?"**
Plain recursion / **divide and conquer** (mergesort, quicksort, binary search): each subproblem is solved once anyway, so a table
saves nothing. (If in addition a local choice is always safe, a **greedy** algorithm.)

**Kinds of recursion (slides)** - recognize which ones blow up:

| Kind | Example | Naive recursion |
|---|---|---|
| Single recursion (one call) | f(n) = 2 f(n-1) | O(n) calls, fine (no overlap; just a loop) |
| Multiple recursion | f(n) = f(n-1) + f(n-2) (Fibonacci) | **exponential**: same calls repeated |
| Multivariate recursion (also multiple) | f(x, y) = f(x-1, y) + f(x, y-1) (Unique Paths) | exponential; a **2D table** fixes it |
| Mutual recursion | f(x) = g(y-1) + 2, g(y) = 2 f(x-1) | functions call each other |

### The full checklist: "can I use DP here?"
1. **Recursive formulation**: the answer for an input is a function of answers for **smaller** inputs (a *state* and a *recurrence*).
2. **Optimal substructure** (for optimization problems): best answer = best combination of best sub-answers.
3. **Overlapping subproblems**: otherwise plain recursion is already efficient.
4. **An order to fill the table**: the "depends on" relation between subproblems has **no cycles** (it is a DAG), so you can compute
   every entry after the entries it needs (increasing n; row by row; by increasing string length). **Cyclic dependencies = no DP**
   (section 9).
5. A **reasonable number of distinct subproblems** (polynomial), so the table fits in memory.

---

## 3. Fibonacci: exponential recursion vs table vs two variables (10.3.1)

Textbook definition (Ch 1): **F(0) = F(1) = 1**, F(N) = F(N-1) + F(N-2). (Slides use f(0) = f(1) = 1 on one slide and f(1) = f(2) = 1
on the next; on the exam, **state your base cases**.)

```cpp
long long fib( int n )                         // Fig 10.40: exponential
{
    if( n <= 1 )
        return 1;
    else
        return fib( n - 1 ) + fib( n - 2 );
}
```

**Why it is exponential.** T(N) >= T(N-1) + T(N-2): the running time satisfies the same recurrence as the Fibonacci numbers with
the same initial conditions, so it grows like F(N) itself, about **1.618^N** (exponential). F(N-1) calls F(N-2) again, so F(N-2) is
computed twice, F(N-3) three times, F(N-4) five times, F(N-5) eight times (Fig 10.42). Verified call counts for fib(6) (= 13):

| argument | 6 | 5 | 4 | 3 | 2 | 1 | 0 | total calls |
|---|---|---|---|---|---|---|---|---|
| times computed | 1 | 1 | 2 | 3 | 5 | 8 | 5 | **25** (= 2 F(6) - 1) |

For N = 10: 177 calls for F(10) = 89; each extra N multiplies the work by about 1.6.

**DP table (1D, bottom-up).** State f[i] = F(i); base f[0] = f[1] = 1; recurrence f[i] = f[i-1] + f[i-2]; fill i = 2..n
(increasing: both entries needed are ready); answer f[n]. **O(N) time, O(N) space.**

| i | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| f[i] | 1 | 1 | 2 | 3 | 5 | 8 | 13 |

```cpp
long long fib( int n )
{
    if( n <= 1 )
        return 1;
    vector<long long> f( n + 1 );
    f[ 0 ] = 1;
    f[ 1 ] = 1;
    for( int i = 2; i <= n; ++i )
        f[ i ] = f[ i - 1 ] + f[ i - 2 ];
    return f[ n ];
}
```

**Two variables (textbook Fig 10.41):** F(N) needs only the last two values, so keep `last` and `nextToLast`:
**O(N) time, O(1) space.**

```cpp
long long fibonacci( int n )
{
    if( n <= 1 )
        return 1;
    long long last = 1, nextToLast = 1, answer = 1;
    for( int i = 2; i <= n; ++i )
    {
        answer = last + nextToLast;
        nextToLast = last;
        last = answer;
    }
    return answer;
}
```

The slides' version computes the first n numbers into `fib[0..n-1]` (`vector<int> fib; fib.push_back(1); fib.push_back(1);
for (int i=2; i<n; i++) fib.push_back(fib[i-1] + fib[i-2]);`) and note that *"you can't allocate a static array to the size of a variable"*
(use `new int[n]` or a `vector`). **Climbing Stairs** (slides Example 1) is "just Fibonacci": ways(n) = ways(n-1) + ways(n-2)
because the last move was a 1-step or a 2-step; the slide stores ways(1) = 1, ways(2) = 2 in `fib[0]`, `fib[1]` and returns `fib[n-1]`.

---

## 4. The second 10.3.1 example: C(N) = (2/N) * sum_{i=0}^{N-1} C(i) + N, C(0) = 1

This is the quicksort average-case recurrence from Ch 7. Evaluating it directly (Fig 10.43):

```cpp
double eval( int n )
{
    if( n == 0 )
        return 1.0;
    else
    {
        double sum = 0.0;
        for( int i = 0; i < n; ++i )
            sum += eval( i );
        return 2.0 * sum / n + n;
    }
}
```

**Running time:** one recursive call of **each** size 0..N-1 plus O(N) work: T(N) = sum_{i=0}^{N-1} T(i) + N.
Subtract the same equation for N-1: T(N) - T(N-1) = T(N-1) + 1, so **T(N) = 2 T(N-1) + 1 = Theta(2^N)**. (Verified: eval(N) makes
exactly 2^N calls.) The call tree (Fig 10.44) has 2^N nodes; the textbook asks "where else have we seen this tree?": it is a binomial tree (binomial queues, 6.8, not in our scope).

**With a table (Fig 10.45):** c[0] = 1; for i = 1..N: c[i] = 2 (c[0] + ... + c[i-1]) / i + i. The inner sum is O(i), so the total is
1 + 2 + ... + N = **O(N^2)**.

```cpp
double eval( int n )
{
    vector<double> c( n + 1 );
    c[ 0 ] = 1.0;
    for( int i = 1; i <= n; ++i )
    {
        double sum = 0.0;
        for( int j = 0; j < i; ++j )
            sum += c[ j ];
        c[ i ] = 2.0 * sum / i + i;
    }
    return c[ n ];
}
```

**The exercise ("make the simple change that reduces its running time to O(N)"):** keep a **running sum** instead of re-adding the
whole prefix: before computing c[i], do `sum += c[i-1]`. Each iteration is O(1): **O(N) time** (O(N) space for the table, or O(1) if
you keep only `sum` and the latest value).

```cpp
double evalLinear( int n )
{
    vector<double> c( n + 1 );
    c[ 0 ] = 1.0;
    double sum = 0.0;                  // sum = c[0] + ... + c[i-1]
    for( int i = 1; i <= n; ++i )
    {
        sum += c[ i - 1 ];
        c[ i ] = 2.0 * sum / i + i;
    }
    return c[ n ];
}
```

| N | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| running sum (c[0..N-1]) | - | 1 | 4 | 10 | 59/3 | 67/2 | 519/10 |
| C(N) | 1 | 2(1)/1+1 = **3** | 2(4)/2+2 = **6** | 2(10)/3+3 = **29/3 = 9.67** | **83/6 = 13.83** | **92/5 = 18.4** | **233/10 = 23.3** |

---

## 5. How to design a DP (the recipe; write these six lines before the code)

1. **State**: what does one table entry mean, in words? ("`best[a]` = fewest coins that make amount a"; "`d[i][j]` = edit distance of
   the first i chars of word1 and the first j chars of word2"). Include *all* information the future needs.
2. **Recurrence**: how an entry is computed from **smaller** entries (think "what was the **last** decision?": last coin used,
   last move, last character, take/skip the last item).
3. **Base cases**: the entries with no smaller subproblem (amount 0, empty string, first row/column, F(0), F(1)).
4. **Fill order**: an order where every entry's dependencies are already filled (increasing i; row by row, left to right; for
   0/1 one-row tables, *downward*).
5. **Answer location**: `best[amount]`, `d[m][n]`, `max` over the last row, `max` over all entries (LIS, Kadane).
6. **Complexity**: time = **number of states x work per state**; space = table size (often reducible, section 8).
   Say *why* (e.g. "(m+1)(n+1) entries, each O(1) from three neighbors: O(mn) time and space").

### Top-down memoization vs bottom-up tabulation

| | Top-down (memoization) | Bottom-up (tabulation) |
|---|---|---|
| How | keep the recursive function; store each result in a table the first time; return the stored value on later calls | loops fill the table from the base cases up in a dependency-respecting order |
| Order | automatic (recursion finds it) | you must choose a valid fill order |
| Computes | only the subproblems actually needed | every entry in the table |
| Overhead | recursion (call stack depth can be O(n), stack overflow risk), a "not computed" marker | none; simple loops; easy to reduce space |
| Complexity | same: #states x work per state | same |
| Textbook / slides | - | this is what 10.3 and the slides do ("a nonrecursive algorithm that records the answers in a table") |

```cpp
// Top-down: Unique Paths with memoization (memo initialized to -1 = "not computed yet")
long long pathsMemo( int i, int j, vector<vector<long long>> & memo )
{
    if( i == 0 || j == 0 )
        return 1;                                   // top row / left column: one path
    if( memo[ i ][ j ] != -1 )
        return memo[ i ][ j ];                      // already solved: O(1)
    memo[ i ][ j ] = pathsMemo( i - 1, j, memo ) + pathsMemo( i, j - 1, memo );
    return memo[ i ][ j ];
}
long long uniquePaths( int m, int n )
{
    vector<vector<long long>> memo( m, vector<long long>( n, -1 ) );
    return pathsMemo( m - 1, n - 1, memo );
}

// Bottom-up: the slides' Example 2 with a vector (row 0 and column 0 are all 1)
long long uniquePathsTable( int m, int n )
{
    vector<vector<long long>> grid( m, vector<long long>( n, 1 ) );
    for( int i = 1; i < m; ++i )
        for( int j = 1; j < n; ++j )
            grid[ i ][ j ] = grid[ i - 1 ][ j ] + grid[ i ][ j - 1 ];
    return grid[ m - 1 ][ n - 1 ];
}
```

Unique paths, m = 3 rows, n = 4 columns (answer 10); without the table the recursion makes about 2 x C(m+n-2, m-1) calls, exponential in m+n:

```
1  1  1  1
1  2  3  4
1  3  6 10
```

---

## 6. 1D patterns (one index; fill left to right)

### 6.1 Climbing stairs / Fibonacci-like
`ways[i] = ways[i-1] + ways[i-2]`, `ways[0] = ways[1] = 1`. With steps of 1, 2 or 3: `ways[i] = ways[i-1] + ways[i-2] + ways[i-3]`
(n = 0..7: 1, 1, 2, 4, 7, 13, 24, 44). O(n) time.

### 6.2 House robber (no two adjacent)
State `best[i]` = most money from houses 0..i. Last decision: rob house i or not.
`best[i] = max(best[i-1], best[i-2] + nums[i])`, `best[0] = nums[0]`, `best[1] = max(nums[0], nums[1])`. Answer `best[n-1]`. O(n).

| i | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| nums | 2 | 7 | 9 | 3 | 1 |
| best | 2 | 7 | 11 | 11 | **12** (2 + 9 + 1) |

### 6.3 Coin change: minimum number of coins (where greedy fails)
State `best[a]` = fewest coins making exactly a. Last coin c: `best[a] = 1 + min over coins c <= a of best[a - c]`; `best[0] = 0`;
unreachable = infinity (answer -1). Fill a = 1..amount. **O(amount x #coins)** time, O(amount) space.
Coins {1, 5, 12}, amount 15:

| a | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| best[a] | 0 | 1 | 2 | 3 | 4 | 1 | 2 | 3 | 4 | 5 | 2 | 3 | 1 | 2 | 3 | **3** |

best[15] = 1 + min(best[14], best[10], best[3]) = 1 + min(3, 2, 3) = 3 (from best[10] = 5 + 5). Greedy would give 4.

### 6.4 Coin change: number of ways (combinations)
`ways[0] = 1`; for each coin c (**outer loop**), for a = c..amount: `ways[a] += ways[a - c]`. Coins outside means each combination is
counted once, in coin order (coins inside would count orderings: 1+2 and 2+1 separately). O(amount x #coins).
Coins {1, 2, 5}, amount 5 (rows = after processing that coin):

| after coin | a=0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| (none) | 1 | 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 1 | 1 | 2 | 2 | 3 | 3 |
| 5 | 1 | 1 | 2 | 2 | 3 | **4** |

(5 = 5 = 2+2+1 = 2+1+1+1 = 1+1+1+1+1.)

### 6.5 Longest increasing subsequence, O(n^2)
State `len[i]` = length of the longest strictly increasing subsequence **ending at a[i]**. `len[i] = 1 + max{ len[j] : j < i, a[j] < a[i] }`
(or 1). Answer = **max over all i** (it can end anywhere). n states x O(n) each = **O(n^2)**.

| i | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| a | 5 | 2 | 8 | 6 | 3 | 6 | 9 | 7 |
| len | 1 | 1 | 2 | 2 | 2 | 3 | 4 | 4 |

Answer 4 (e.g. 2, 3, 6, 9).

### 6.6 Maximum subarray (Kadane's algorithm is a DP)
State `E[i]` = best sum of a subarray **ending at i**: `E[i] = max(a[i], E[i-1] + a[i])` (start fresh or extend). Answer max E[i]. O(n) time,
O(1) space (only E[i-1] is needed).
a = -2, 1, -3, 4, -1, 2, 1, -5, 4 gives E = -2, 1, -2, 4, 3, 5, **6**, 1, 5: answer 6 (4, -1, 2, 1).

### 6.7 Subset sum / partition into equal halves (1D boolean)
`can[s]` = some subset of the items so far sums to s. `can[0] = true`; for each x: for s = target **down to** x: `can[s] |= can[s - x]`
(downward so x is used at most once). O(n x target). {1, 5, 11, 5}: total 22, target 11, reachable after all items {0, 1, 5, 6, 10, 11}: yes (11 = 1 + 5 + 5).

---

## 7. 2D patterns (two indices; fill row by row)

### 7.1 Grid paths (slides Example 2) and with obstacles
`paths[i][j] = paths[i-1][j] + paths[i][j-1]`; first row and column = 1 (only one way along an edge). With obstacles: an obstacle cell is 0,
and the first row/column are 1 only **until the first obstacle** (handle with "0 if out of range" instead of a fixed 1).
Grid (1 = obstacle) and table:

```
grid          paths
0 0 0 0       1 1 1 1
0 1 0 0       1 0 1 2
0 0 0 1       1 1 2 0
1 0 0 0       0 1 3 3      -> 3 paths
```

### 7.2 Minimum path sum (right/down moves)
`best[i][j] = grid[i][j] + min(best[i-1][j], best[i][j-1])`; first row/column are prefix sums. O(mn).
grid `[[1,3,1],[1,5,1],[4,2,1]]` gives best `[[1,4,5],[2,7,6],[6,8,7]]`: answer **7** (1-3-1-1-1).

### 7.3 Triangle (slides Example 3, 2D non-rectangular)
Row i has i+1 entries; (i, j) comes from (i-1, j-1) or (i-1, j); the **edges** have only one parent (`j = 0` and `j = i`).
The slide overwrites the input (*"I'm being lazy ... so I don't have to allocate or initialize"*). Answer = min of the last row.

```
triangle        best (min path sum to each cell)
   2               2
  3 4             5  6
 6 5 7          11 10 13
4 1 8 3        15 11 18 16      -> 11  (2 + 3 + 5 + 1)
```

### 7.4 Edit distance (slides Example 4) - insert, delete, replace
`d[i][j]` = edit distance between the first i chars of word1 and first j chars of word2. **Extra row/column for the empty string**:
`d[0][j] = j`, `d[i][0] = i`.
`d[i][j] = d[i-1][j-1]` if `word1[i-1] == word2[j-1]`, else `1 + min(d[i-1][j-1] (replace), d[i-1][j] (delete), d[i][j-1] (insert))`.
Fill row by row. **O(mn) time and space.** (Slide formula: lev(i, j) = max(i, j) if min(i, j) = 0, else min(lev(i-1,j)+1, lev(i,j-1)+1, lev(i-1,j-1)+[a_i != b_j]).)
"horse" -> "ros" (rows = h o r s e, columns = "" r o s):

| | "" | r | o | s |
|---|---|---|---|---|
| "" | 0 | 1 | 2 | 3 |
| h | 1 | 1 | 2 | 3 |
| o | 2 | 2 | 1 | 2 |
| r | 3 | 2 | 2 | 2 |
| s | 4 | 3 | 3 | 2 |
| e | 5 | 4 | 4 | **3** |

(The slide's INTENTION -> EXECUTION table ends in **5**; verified.)

### 7.5 Longest common subsequence
`L[i][j]` = LCS length of prefixes a[0..i-1], b[0..j-1]; row/column 0 = 0.
`L[i][j] = L[i-1][j-1] + 1` if `a[i-1] == b[j-1]`, else `max(L[i-1][j], L[i][j-1])`. O(mn).
a = BACDB (rows), b = BDCB (columns):

| | "" | B | D | C | B |
|---|---|---|---|---|---|
| "" | 0 | 0 | 0 | 0 | 0 |
| B | 0 | 1 | 1 | 1 | 1 |
| A | 0 | 1 | 1 | 1 | 1 |
| C | 0 | 1 | 1 | 2 | 2 |
| D | 0 | 1 | 2 | 2 | 2 |
| B | 0 | 1 | 2 | 2 | **3** |

LCS length 3 (BCB or BDB). To recover one, walk back from the corner: diagonal on a match, else toward the larger neighbor.

### 7.6 0/1 knapsack
`K[i][c]` = best value using the first i items with capacity c. Last decision: skip item i (`K[i-1][c]`) or take it if it fits
(`K[i-1][c - w_i] + v_i`). Row 0 = 0. **O(nW) time and space.**
Weights (1, 3, 4, 5), values (1, 4, 5, 7), W = 7:

| items \ c | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| none | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| (1, 1) | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| (3, 4) | 0 | 1 | 1 | 4 | 5 | 5 | 5 | 5 |
| (4, 5) | 0 | 1 | 1 | 4 | 5 | 6 | 6 | 9 |
| (5, 7) | 0 | 1 | 1 | 4 | 5 | 7 | 8 | **9** |

Answer 9 (items of weight 3 and 4). **O(nW) is "pseudo-polynomial":** W is a number written with log W bits, so nW is exponential in the
input *size*. That is why this does not contradict knapsack being NP-complete (textbook list, 9.7.3).

### 7.7 Binomial coefficients (Pascal's rule)
C(i, j) = C(i-1, j-1) + C(i-1, j), C(i, 0) = C(i, i) = 1. Table of (n+1) x (k+1): O(nk). Row 6: 1 6 15 20 15 6 1.
(The naive recursion is exponential; a single row suffices if filled right to left.)

---

## 8. Space optimization

If row i only needs row i-1 (or entry i only the last few entries), keep only those:
- Fibonacci: two variables, O(1) (Fig 10.41). Kadane: one variable.
- Grid paths / LCS / edit distance: two rows (or one row with care) = O(n) instead of O(mn).
- 0/1 knapsack and subset sum: one row, loop capacity **downward** so `best[c - w]` is still last row's value.
  Unbounded versions (coin change) loop **upward** (an item may be reused).
- Saving space usually loses the ability to **reconstruct** the solution (which coins, which characters), which needs the full table.

```cpp
long long uniquePathsRow( int m, int n )
{
    vector<long long> row( n, 1 );
    for( int i = 1; i < m; ++i )
        for( int j = 1; j < n; ++j )
            row[ j ] += row[ j - 1 ];    // old row[j] = from above; row[j-1] = from the left (this row)
    return row[ n - 1 ];
}
```

---

## 9. When DP does NOT apply (HW9 Q3) and what to use instead

**Cyclic dependencies.** DP needs an order in which every subproblem is computed after the ones it depends on. HW9 Q3
("Find Minimum Time to Reach Last Room I", explain why it can NOT be solved with DP): you may move **up, down, left or right**
and must wait until a room's `moveTime` before entering, so the best time to reach a room can depend on a neighbor *below or to
the right*, whose best time depends on this room in turn. The dependency graph has **cycles**: there is no row-by-row (or any) fill
order, and a detour up or left can be optimal, so the right/down DP of section 7.2 gives wrong answers.
**Use a shortest-path algorithm instead:** model rooms as vertices, moves as edges; arrival time at a neighbor =
max(current time, moveTime of the neighbor) + 1 never decreases, so **Dijkstra** with a min-heap works, O(V log V) for a grid
(E = O(V)). (With all moves costing exactly 1 and no waiting, plain **BFS** would do.) Dijkstra settles vertices in increasing
distance order, which creates the processing order that DP lacks.

Other ways DP fails:
- **No optimal substructure.** Longest *simple* path: the longest path from s to t need not contain a longest path to an intermediate
  vertex, and sub-paths interfere (they cannot reuse vertices). It is NP-complete.
- **Too many states.** Exact TSP by DP needs a state per (subset of cities, last city): 2^n n states, exponential.
- **No overlapping subproblems.** Not an error, but DP is pointless: use divide and conquer (mergesort).

Contrast: shortest paths in a **DAG** *are* a DP (fill in topological order); Floyd-Warshall (10.3.4, context only) is a DP over
"intermediate vertices allowed so far" k = 1..|V|, O(|V|^3), and works with negative edges (no negative cycles).

### Greedy vs DP

| | Greedy | Dynamic programming |
|---|---|---|
| Decisions | one choice per phase, the locally best, **never reconsidered** | tries **all** choices for the last step, keeps the best, using stored sub-answers |
| Subproblems | solves one subproblem after each choice | solves **every** subproblem once (table) |
| Correctness | only if the greedy choice is provably safe (Dijkstra with w >= 0, Prim, Kruskal, U.S. coins) | whenever optimal substructure holds and the dependencies are acyclic |
| Speed | usually faster (sort / heap) | #states x work per state (polynomial if the states are) |
| Coins {1, 5, 12}, 15 | 4 coins (wrong) | 3 coins (right), O(amount x #coins) |

---

## 10. Check yourself

1. Why is `fib(n) = fib(n-1) + fib(n-2)` exponential, and what are the costs of the table and two-variable versions?
2. State the two conditions from the slides for DP, and the third practical one.
3. Recurrence, base cases, fill order and complexity for edit distance.
4. Greedy change for 15 with coins {1, 5, 12}? Optimal?
5. Why can't the HW9 Q3 grid problem use a DP table, and what do you use?
6. Fill in C(N) for N = 0..3 of the 10.3.1 recurrence. How do you make the table version O(N)?

<details><summary>Answer</summary>

1. T(N) >= T(N-1) + T(N-2): same growth as the Fibonacci numbers, ~1.618^N; subproblems are recomputed (F(N-2) twice, F(N-3) three times, ...).
   Table: O(N) time, O(N) space. Two variables: O(N) time, O(1) space.
2. Optimal substructure and overlapping subproblems; plus an acyclic dependency order (and a polynomial number of states).
3. d[i][j] for prefixes; d[0][j] = j, d[i][0] = i; equal chars: d[i-1][j-1], else 1 + min(diag, up, left); row by row; O(mn) time and space.
4. Greedy: 12 + 1 + 1 + 1 = 4 coins. Optimal: 5 + 5 + 5 = 3 coins.
5. Moves in 4 directions with waiting times: dependencies are cyclic, no fill order. Dijkstra (non-negative, non-decreasing arrival times).
6. 1, 3, 6, 29/3. Keep a running sum of c[0..i-1] instead of re-summing: O(1) per entry.
</details>

---

## 11. What the exam asks (and how to answer)

| Likely question | Answer shape |
|---|---|
| DP coding (function header given) | Comment with state + recurrence; allocate `vector` (1D or 2D, +1 for empty prefix); base cases / first row+col; loops in fill order; return the answer cell. State the complexity. |
| "Why is the naive recursion exponential?" | Name the repeated subproblems; recurrence T(N) >= T(N-1) + T(N-2) or T(N) = 2T(N-1) + 1. |
| Give recurrence / base / order / complexity | The six-line recipe of section 5. |
| Fill in the table for input ... | Draw the full table with row/column labels; circle the answer. |
| When can DP be used? Greedy vs DP? Memo vs table? | Sections 2, 5, 9. |
| Why does greedy fail here? | One counterexample with numbers (coins {1, 5, 12}, amount 15). |
| Why can't DP be used? | Cyclic dependencies (no fill order) / no optimal substructure / too many states; name the alternative (Dijkstra/BFS). |

## Slides vs textbook (the slides win for the exam)

- **Fibonacci base cases:** textbook F(0) = F(1) = 1 (so F(6) = 13); slides write f(0) = f(1) = 1 on one slide and f(1) = f(2) = 1 on the next,
  and their loop `for (int i=2; i<n; i++)` fills the first n values `fib[0..n-1]`. Say which convention you use; the method is identical.
- **What DP is:** the slides define it by the two properties (optimal substructure + overlapping subproblems); the textbook describes it as
  replacing an inefficient recursion with a table. Same idea; quote the slides' two properties when asked "when can DP be used?".
- **Greedy:** the textbook's 10.1.1-10.1.3 algorithms (scheduling, Huffman, bin packing) are **not** covered; the slides discuss greedy only through
  Dijkstra, Prim and Kruskal (and the vertex cover heuristic). Know the definition, the change-making example and counterexamples.
- The slides' code uses fixed-size arrays (`int fib[45]`, `int grid[100][100]`, `int matrix[501][501]`) sized from the LeetCode limits; on the exam a
  `vector` sized from the input is the safe choice (no stated limits, no overflow of a fixed array).
