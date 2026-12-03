# 17 — Algorithm Analysis & Big-O (Textbook Ch 2)

> **For the final.** This is the skill behind **half the exam**: every analysis/design question (2-3 of them, at least one pre-Ch-9) and every
> **complexity** question is graded on a tight, justified bound. Also likely as **short answer**: O vs Θ vs Ω, why a loose bound gets no credit,
> worst vs average vs amortized; and the classic examples (max subarray O(n³)/O(n²)/O(n log n)/O(n), binary search, naive Fibonacci exponential).

**Exam relevance.** "Analysis" was one of the five question types on Exam 1, and every data-structure question (printLots, HW1 Part C, HW4 `n log k`) is graded on *your complexity analysis*. Sources used here: Weiss Ch 2 (all), slides "Algorithm Analysis F26v2", "Asymptotic Complexity Addendum", HW1 Parts B and C with the official solutions, HW2 3.1 (printLots), and the sample exam question 3.

Conventions the professor grades by (memorise):

* **A Big-O answer means the TIGHT bound.** Saying a single loop is O(n³) is "technically correct" but earns **no credit** ("it is assumed … that you are stating the tightest bound you are aware of").
* He writes **∈** ("is in") instead of "=": `T(n) ∈ O(n²)`. Treat O(g) as a *set* of functions. The book's `=` is accepted, but never write `≥`/`≤` against an O (book: "It is bad to say f(N) ≤ O(g(N))").
* No constants or lower-order terms inside O: `O(n²)`, never `O(2n² + n)`.
* Justify: list each operation/part, give its complexity, combine (sum → max, nested → product). The solutions show this itemised style.

---

## 1. Math you must have at your fingertips (Ch 1.2, slides "Math Review")

**Exponents:** aˣ·aʸ = aˣ⁺ʸ; aˣ/aʸ = aˣ⁻ʸ; (aˣ)ʸ = aˣʸ; (ab)ˣ = aˣbˣ; a⁰ = 1; a⁻ˣ = 1/aˣ; a^(x/y) = y-th root of aˣ.
Consequences: 2^(N+1) = 2·2^N (same growth as 2^N), but 2^(2N) = 4^N (**faster** than 2^N), 2^(N/2) = (√2)^N (**slower** than 2^N).

**Logarithms (base 2 unless stated):** log(xy) = log x + log y; log(x/y) = log x − log y; log(xⁿ) = n·log x; log 1 = 0; log_b b = 1; change of base log_b x = log_k x / log_k b.
Consequences:
* Different bases differ only by a constant factor, so `O(log N)` needs no base.
* `log(N²) = 2 log N`, so `N log(N²) ∈ Θ(N log N)`.
* `log²N` means `(log N)²`, which is **not** `log(N²)`.
* `2^(log₂ N) = N`.  log(N!) ∈ Θ(N log N).

**Sums:**

| Sum | Value | Growth |
|---|---|---|
| Σ_{i=1}^{N} 1 | N | N |
| Σ_{i=1}^{N} i | N(N+1)/2 | N² |
| Σ_{i=1}^{N} i² | N(N+1)(2N+1)/6 | N³ |
| Σ_{i=1}^{N} i^k | ≈ N^(k+1)/(k+1) | N^(k+1) |
| Σ_{i=0}^{k} 2^i | 2^(k+1) − 1 | last term (geometric: dominated by largest term) |
| Σ_{i=1}^{N} 1/i (harmonic) | ≈ ln N | log N |
| Σ_{i=1}^{N} log i | log(N!) | N log N |

**Proof by induction / contradiction** are covered in `19-math-proofs.md`; here you only need the algebra above.

---

## 2. Formal definitions (Weiss 2.1; slides "Formal Definition of Big-O"; Addendum)

All four from the book (N = input size, c and n₀ positive constants):

| Notation | Definition | Reads as | Growth-rate meaning |
|---|---|---|---|
| **T(N) ∈ O(f(N))** | ∃ c, n₀ : T(N) ≤ c·f(N) for all N ≥ n₀ | "big-oh" | T grows **no faster than** f (≤); f is an **upper bound** |
| **T(N) ∈ Ω(g(N))** | ∃ c, n₀ : T(N) ≥ c·g(N) for all N ≥ n₀ | "omega" | T grows **at least as fast as** g (≥); **lower bound**, "can't do better than" |
| **T(N) ∈ Θ(h(N))** | T ∈ O(h) **and** T ∈ Ω(h) | "theta" | **same** growth rate (=) |
| **T(N) ∈ o(p(N))** | **for all** c > 0, ∃ n₀ : T(N) < c·p(N) for N > n₀ | "little-oh" | T grows **strictly slower** (<). Equivalently T ∈ O(p) but T ∉ Θ(p) |
| **T(N) ∈ ω(p(N))** | **for all** c > 0, ∃ n₀ : T(N) > c·p(N) for N > n₀ | "little-omega" | T grows **strictly faster** (>). Equivalent to p ∈ o(T) |

(The book only defines the first four; the Addendum adds ω informally as "faster-growing (slower algorithm), typically used for lower bounds rather than for actual algorithms". The ω definition above is the standard mirror of o.)

### Professor's interpretations (Addendum + slides)

* **Faster growth rate = higher runtime = slower algorithm.** "O(n) is *faster than* O(n²)" and also "*slower-growing than* O(n²)". Don't mix the two directions up.
* **O** = upper bound / "no slower than" / "at least as fast as". **Ω** = lower bound / "can't do better than". **Θ** = same growth rate. "There is **no** 'big theta' and 'little theta', only theta."
* **Big-O is only an upper bound** (Slides): it is *mathematically* true that one pass through an array is O(n³), but it is not credit-worthy. In practice you state the **tightest bound you know** — "a tight bound is implied".
* For **log / polynomial / exponential functions (and combinations)**, the functions form a strict hierarchy, so any two are related by o, Θ or ω, and *tight Big-O = Θ*.
* For **periodic or piecewise functions** this breaks: e.g. n^(1+sin n) oscillates between n⁰ and n². It is O(n²) (the tightest simple upper bound) but it is **not Θ of anything**, and it is not comparable with n (neither n ∈ O(n^(1+sin n)) nor n^(1+sin n) ∈ O(n)). This is the HW1 2.2(D) and 2.5 discussion.
* The complexity of a **problem** = the complexity of its most efficient solution. Upper bound = any algorithm you know (selection sort O(n²)); lower bound = proof that nothing is faster (comparison sorting Ω(n log n), proved in Ch 7); when they meet (merge sort O(n log n)) the problem is Θ(n log n).
* Examples from the book: 1000N is larger than N² for N < 1000, but 1000N ∈ O(N²) (c = 1, n₀ = 1000, or c = 100, n₀ = 10). 2N² ∈ O(N²), O(N³), O(N⁴) are all true; O(N²) is the *best* (tight) answer.
* Using the limit (below) is "overkill" in most cases; usually simple algebra shows the order.

### Proving T ∈ O(f) with the definition — recipe

1. Write what you must show: ∃ c > 0, n₀ such that T(N) ≤ c·f(N) ∀ N ≥ n₀.
2. **Pick c** (e.g. the sum of all coefficients) and then find the n₀ where the inequality starts to hold.
3. Show the inequality (algebra, or "each lower-order term ≤ N² for N ≥ 1").

Worked example: prove 3N² + 10N + 5 ∈ O(N²).
For N ≥ 1: 10N ≤ 10N² and 5 ≤ 5N², so 3N² + 10N + 5 ≤ 18N². Take **c = 18, n₀ = 1**. (Also valid: c = 4, n₀ = 11 because N² ≥ 10N + 5 once N ≥ 11: 121 ≥ 115, while N = 10 gives 100 < 105.)

To show T ∉ O(f): assume c, n₀ exist, then show a specific N ≥ n₀ breaks it. Example: N² ∉ O(N): N² ≤ cN ⇒ N ≤ c fails for N = max(n₀, c+1).

---

## 3. The rules and the limit method (Weiss 2.1)

**Rule 1.** If T₁ ∈ O(f) and T₂ ∈ O(g): (a) T₁ + T₂ ∈ O(f + g) = O(max(f, g)); (b) T₁ · T₂ ∈ O(f · g).
→ "consecutive statements add (max wins), nested loops multiply".

**Rule 2.** A polynomial of degree k is Θ(Nᵏ). (Drop all lower terms & constants.)

**Rule 3.** log^k N ∈ O(N) for any constant k (in fact o(N)). "Logs grow very slowly" — any power of N beats any power of log N: N^ε ≫ log^k N for ε > 0.

**Limit (L'Hôpital) method:** compute L = lim_{N→∞} f(N)/g(N).

| L | Conclusion |
|---|---|
| 0 | f ∈ o(g) (g grows strictly faster) |
| c with 0 < c < ∞ | f ∈ Θ(g) |
| ∞ | g ∈ o(f) (f grows strictly faster) |
| does not exist | no relation (periodic functions; "will not happen in our context") |

L'Hôpital: if f, g → ∞ then lim f/g = lim f′/g′. Example: log N / √N → (1/N·1/ln2)/(1/(2√N)) = 2/(ln 2 · √N) → 0, so log N ∈ o(√N), hence N log N ∈ o(N^1.5). Induction on k with L'Hôpital proves log^k N ∈ o(N) (HW1 exercise 2.4): lim log^k N / N = lim k·log^(k−1)N·(1/(N ln2)) / 1 = (k/ln 2)·lim log^(k−1)N / N = … = 0.

Simple-algebra shortcut (book): to compare N log N and N^1.5, cancel the common factor N and compare log N with N^0.5 ≈ compare log²N with N — N wins.

---

## 4. Ordering common functions

Slowest-growing → fastest-growing:

```
c (constants: 37, 10^6)  <  log log N  <  log N  <  log² N  <  N^ε (√N, N^(1/3))  <  N  <
N log log N  <  N log N  <  N log² N  <  N^1.5  <  N²  <  N² log N  <  N³  <  N^k  <
2^(N/2)  <  2^N  <  3^N  <  N!  <  N^N
```

**Book exercise 2.1 and the official answer** (functions: N, √N, N^1.5, N², N log N, N log log N, N log²N, N log(N²), 2/N, 2^N, 2^(N/2), 37, N² log N, N³):

> 2/N, 37, √N, N, N log log N, { N log N, N log(N²) }, N log²N, N^1.5, N², N² log N, N³, 2^(N/2), 2^N

Same-rate pair: **N log N and N log(N²)** (since log N² = 2 log N). 2/N → 0, so it is *below* the constant 37 (it is o(1)).

Tricky ones to be ready for:

| Comparison | Result | Why |
|---|---|---|
| N log(N²) vs N log N | Θ — same | log(N²) = 2 log N, constant factor 2 |
| N log²N vs N log N | N log²N faster | extra log N factor |
| N log²N vs N^1.5 | N^1.5 faster | log²N vs √N: any root beats any log power |
| N log N vs N^(1+ε)/log N | N^(1+ε)/log N faster | ratio = N^ε/log²N → ∞ (book 2.3) |
| 2^(N/2) vs 2^N | 2^N faster; 2^(N/2) ∈ o(2^N) | ratio 2^(−N/2) → 0; 2^(N/2) = (√2)^N is a *different* exponential base |
| 2^(N+1) vs 2^N | Θ — same | 2^(N+1) = 2·2^N |
| 2^(2N) vs 2^N | 2^(2N) faster | 2^(2N) = 4^N |
| log log N vs log N | log log N slower | |
| (log N)^k vs N^0.001 | log^k N slower | Rule 3 |
| N! vs 2^N | N! faster | |
| log(N!) | Θ(N log N) | N! ≤ N^N, and N! ≥ (N/2)^(N/2) |
| 2/N, 1/N | o(1): shrinks to 0 | below every constant |

**Figure 2.1 names:** c constant, log N logarithmic, log² N log-squared, N linear, N log N, N² quadratic, N³ cubic, 2^N exponential.

---

## 5. The model and what to analyze (2.2, 2.3)

* **Model:** a normal sequential computer; every *simple* operation (+, ×, comparison, assignment, memory access) takes exactly **one time unit**; fixed-size integers; no "fancy" operations (no matrix inversion or sorting in one step); infinite memory. Weaknesses: a disk read is not as cheap as an addition; memory access cost grows when slower memory is used. (Why fixed-size integers matter: otherwise arithmetic on huge numbers would not be O(1) — exercise 2.29.)
* **What to analyze:** the main resource is running time (also memory/space — slide "Big-O" says "run time or memory usage"). Compiler and machine are outside the model; the **algorithm** and the **input** matter, and input *size* is the main parameter.
* **T_avg(N) ≤ T_worst(N).** *Worst case* = guarantee for any input (default if unspecified; average is harder and "average" can be ambiguous). *Average case* = typical behaviour. *Best case* is rarely interesting. Example (linear search): best O(1), worst O(N), average ~(N+1)/2 comparisons for a successful search = O(N).
* **Amortized:** cost averaged over a *sequence* of operations, still a worst-case guarantee on the sequence (e.g. `vector::push_back` is O(1) amortized though one push may cost O(N); splay-tree operations are O(log N) amortized). The slide checklist explicitly asks "Does amortized complexity apply anywhere?".
* We analyze **algorithms, not programs** — but implementation slips (copying arrays instead of passing by reference, hidden vector copies) can make the program slower than the analysis.
* The empirical way (time it) is for comparing two similar algorithms; analysis eliminates bad ideas early and finds bottlenecks. Reading input is usually the bottleneck for fast algorithms.

---

## 6. Running-time calculations (2.4; slide "Running-Time Calculations")

### The four rules (slides, "From textbook 2.4.2, page 58")

1. **Loops:** time ≤ (statements inside, including the test) × (number of iterations).
2. **Nested loops:** analyze inside-out; cost of the innermost statement × the product of all loop sizes.
3. **Consecutive statements:** add → the maximum counts.
4. **If/else:** ≤ test + max(S1, S2) (may overestimate, never underestimates).

Function calls are analyzed first (inside out). Recursion: if it is "a thinly veiled loop" it's easy; otherwise write a recurrence.

Book example: `sum(n)` (Σi³) costs 6N + 4 units → O(N). Don't count exact units: lines 1 & 4 are insignificant; line 3 is O(1) per execution.

### Loop catalogue (know these cold)

| Code pattern | Iterations of body | Complexity |
|---|---|---|
| `for (i=0; i<n; ++i)` | n | O(n) |
| `for (i=0; i<n; i+=5)` (any constant step) | n/5 | O(n) |
| `for (i=1; i<n; i*=2)` / `i/=2` / `i*=3` | log₂n (log₃n) | O(log n) |
| `for (i=2; i<n; i=i*i)` | log log n | O(log log n) |
| `for (j=1; j*j<=n; ++j)` | √n | O(√n) |
| two independent nested loops `n` and `n` | n·n | O(n²) |
| `for i<n { for j<n }` with inner `j*=2` | n·log n | O(n log n) |
| outer `i*=2`, inner `j<n` | log n · n | O(n log n) |
| outer `i*=2`, inner `j*=2` (both to n) | log n · log n | O(log² n) |
| **dependent:** `for i<n; for j<i` | Σ i = n(n−1)/2 | O(n²) |
| `for i<n; for j<i*i` | Σ i² ≈ n³/3 | O(n³) |
| `for i<n; for j=1; j<=i; j*=2` | Σ log i ≈ n log n | O(n log n) |
| `for i=1; i<n; i*=2; for j<i` | 1+2+4+…+n < 2n (geometric) | **O(n)** — not n log n! |
| `n=…; while (n>1) { n/=2; for k<n …}` | n/2 + n/4 + … < n | **O(n)** |
| `for i<n; for (j=0; j<n; j+=i+1)` (harmonic) | Σ n/(i+1) ≈ n ln n | O(n log n) |
| inner loop with `break` | **worst case**: assume it does not break | usually same as without |

**Method for dependent bounds:** (1) write the exact sum, (2) evaluate with the sums table, (3) keep the dominant term. A shortcut that is *always an upper bound* (the book does this for algorithm 1): replace every dependent loop size by N. That gives a valid O(...) but it may not be tight (algorithm 1 is really N³/6 — a constant-factor loose, still Θ(N³)). Only use the shortcut when the dependent sum is Θ of the product anyway (as in Σ_{i<N}(N−i) ≈ N²/2, a constant factor of N²).

### Book exercise 2.7 — all six fragments with counting reasoning

```cpp
(1) sum = 0;  for (i = 0; i < n; ++i) ++sum;                                    // n
(2) sum = 0;  for (i = 0; i < n; ++i) for (j = 0; j < n; ++j) ++sum;            // n²
(3) sum = 0;  for (i = 0; i < n; ++i) for (j = 0; j < n*n; ++j) ++sum;          // n·n² = n³
(4) sum = 0;  for (i = 0; i < n; ++i) for (j = 0; j < i; ++j) ++sum;            // n(n−1)/2
(5) sum = 0;  for (i = 0; i < n; ++i) for (j = 0; j < i*i; ++j)
                  for (k = 0; k < j; ++k) ++sum;
(6) sum = 0;  for (i = 1; i < n; ++i) for (j = 1; j < i*i; ++j)
                  if (j % i == 0) for (k = 0; k < j; ++k) ++sum;
```

Official answers: **(1) O(n), (2) O(n²), (3) O(n³)** (inner loop goes to n·n), **(4) O(n²)** "but should take half the time of [2]", **(5) O(n⁵)**, **(6) O(n⁴)**.

* (5): for fixed i, j runs 0..i²−1 and the k-loop runs j times, so the body executes Σ_{j<i²} j = i²(i²−1)/2 ≈ i⁴/2 times; summing over i: Σ i⁴/2 ≈ n⁵/10. "A total of n⁵ though with a very low coefficient" (1/10).
* (6): the test `j % i == 0` runs for every j < i²: i² times per i → Σ i² ≈ n³/3 tests, only O(n³) total. The `if` is true only when j = i, 2i, …, (i−1)i (i−1 values). For such j = m·i the k-loop runs j times: Σ_{m=1}^{i−1} m·i = i·i(i−1)/2 ≈ i³/2 per i; summing over i: Σ i³/2 ≈ n⁴/8. Total ≈ n⁴/8 + n³/3 = O(n⁴). (The professor's phrasing: "k goes to a value up to i², i times (when j%i=0) rather than i² times as in the previous problem, and that all happens i times (outermost loop)": i · i · i² = n⁴.) Rule 4: if/else cost = test + the body; the body (k-loop) dominates.

Exact counts checked by program for n = 80: (4) 3160 = n(n−1)/2 ✓; (5) ≈ 0.097n⁵ (→ 1/10); (6) ≈ 0.12n⁴ (→ 1/8).

### Hidden costs — "what does each call really cost?" (slide: "Data structure used", "Basic operations used and their complexities", "Moving or copying")

A line that *looks* O(1) can be O(n). Always ask what each STL call costs:

| Operation | vector | list | set (balanced BST) |
|---|---|---|---|
| access k-th (`[]`, `at`) | O(1) | **O(k)** by iterating (no `at`) | — |
| `push_back` | O(1) **amortized** (O(n) when it reallocates) | O(1) | — |
| insert/erase at front or middle | **O(n)** (shifts) | O(1) *given the iterator* | `insert`/`erase`: O(log n) |
| `find` / `contains` | O(n) (O(log n) with binary search if sorted) | O(n) | O(log n) |
| `size()` | O(1) | O(1) (C++11) | O(1) |
| iterate everything | O(n) | O(n) | O(n) |
| `std::advance(it, k)` | O(1) random access | O(k) bidirectional | O(k) |
| copy the container | O(n) elements × cost to copy each | same | same |

* Passing a container **by value** copies it: O(n) hidden cost.
* **Moving vs copying elements:** moving an object that owns dynamic memory is O(1); copying it costs O(size of its dynamic memory). This changes *constants per element*, not the n/m/k terms (HW1 solution note) — unless objects are big (full text, bitmap).
* A loop that calls `v.erase(it)` for each match in a vector is O(n) **per erase** → O(n·k) total; the two-iterator compaction (HW2 `removeElement`) is O(n).
* `v.insert(v.begin(), x)` n times is O(n²); `list.push_front` n times is O(n).

---

## 7. Recursion analysis

**Thinly-veiled loop.** `factorial(n)`: one call, constant work, n decreases by 1 → T(N) = T(N−1) + 1 → **O(N)** (recursion depth N, so O(N) stack space too).

```cpp
long factorial( int n ) { if( n <= 1 ) return 1; else return n * factorial( n - 1 ); }
```

**Bad recursion (compound interest rule).**
```cpp
long fib( int n ) { if( n <= 1 ) return 1; else return fib( n - 1 ) + fib( n - 2 ); }
```
T(N) = T(N−1) + T(N−2) + 2, T(0) = T(1) = 1. By induction T(N) ≥ fib(N), and (3/2)^N ≤ fib(N) < (5/3)^N (for N > 4), so the running time is **exponential**: the same subproblems are recomputed again and again. Fix: array/loop (O(N)) or memoization. "Don't compute anything more than once."

**Divide and conquer → recurrence.** Algorithm 3 (max subarray): two half-size recursive calls + O(N) work to scan across the middle:
T(1) = 1, T(N) = 2T(N/2) + N.

### Solving recurrences by unrolling (substitution) — be able to do these by hand

Assume N = 2^k.

* **T(N) = T(N/2) + 1** (binary search): T(N) = T(N/4) + 2 = … = T(1) + k = **O(log N)**.
* **T(N) = 2T(N/2) + N** (merge-sort/algorithm 3): T(N) = 2(2T(N/4) + N/2) + N = 4T(N/4) + 2N = … = 2^k T(1) + kN = N + N log N → **O(N log N)**. Book check: T(2)=4, T(4)=12, T(8)=32, T(16)=80, T(N) = N(k + 1).
* **T(N) = 2T(N/2) + 1**: T(N) = 2^k T(1) + (2^k − 1) = **O(N)** (this is `pow` with line 8c: two half-size calls instead of one).
* **T(N) = T(N−1) + 1**: **O(N)**. **T(N) = T(N−1) + N**: T(N) = N + (N−1) + … + 1 = N(N+1)/2 → **O(N²)**.
* **T(N) = 2T(N−1) + 1**: T(N) = 2^N·T(0) + 2^N − 1 → **O(2^N)**.
* **T(N) = T(N/2) + N**: N + N/2 + N/4 + … < 2N → **O(N)** (geometric series).
* General shape: (a) each level of recursion's total work × (number of levels). For D&C with 2 halves + linear work: N per level × log N levels.
* Recurrences are only valid for N a power of 2; "when N is not a power of 2, … the Big-Oh result remains unchanged" (book). The rigorous Master-theorem-style treatment is Ch 7 (quicksort/mergesort recurrences, `05-quicksort-quickselect.md`).

---

## 8. Maximum subarray sum — four algorithms (2.4.3)

The book calls it the **Maximum Subsequence Sum** problem; the professor says it is *more commonly called* the **Maximum Subarray Sum Problem**, because the textbook's math notation (Σ_{k=i}^{j} A_k over a **contiguous** range) only considers **contiguous subarrays**, while a *subsequence* may skip elements. Terminology varies between sources; the math notation is the unambiguous definition.

Problem: given (possibly negative) integers A₁…A_N, find max of Σ_{k=i}^{j} A_k. By convention the answer is **0 if all integers are negative** (the empty subarray is allowed). Example: −2, 11, −4, 13, −5, −2 → **20** (A₂..A₄).

**Algorithm 1 — O(N³), exhaustive.**
```cpp
int maxSubSum1( const vector<int> & a )
{
    int maxSum = 0;
    for( int i = 0; i < a.size( ); ++i )
        for( int j = i; j < a.size( ); ++j )
        {
            int thisSum = 0;
            for( int k = i; k <= j; ++k )
                thisSum += a[ k ];
            if( thisSum > maxSum )
                maxSum = thisSum;
        }
    return maxSum;
}
```
Slide breakdown: **O(n²) subarrays × O(n) to add each = O(n³)**. Exact count of executions of the innermost line: Σ_{i}Σ_{j≥i}(j−i+1) = N(N+1)(N+2)/6 (the book's rough N·N·N is a factor 6 too high, "which is all right because constants do not matter") — Θ(N³). (Exercise 2.34: this is C(N+2, 3), the quadratic version does N(N+1)/2 = C(N+1, 2), the linear does N = C(N, 1): the number of ways to choose i ≤ j ≤ k … i.e. combinations with repetition.)

**Algorithm 2 — O(N²):** the inner sum is *reused*: Σ_{k=i}^{j} A_k = A_j + Σ_{k=i}^{j−1} A_k.
```cpp
int maxSubSum2( const vector<int> & a )
{
    int maxSum = 0;
    for( int i = 0; i < a.size( ); ++i )
    {
        int thisSum = 0;
        for( int j = i; j < a.size( ); ++j )
        {
            thisSum += a[ j ];
            if( thisSum > maxSum )
                maxSum = thisSum;
        }
    }
    return maxSum;
}
```
N(N+1)/2 iterations of the body.

**Algorithm 3 — O(N log N), divide and conquer.** The best subarray is (a) entirely in the left half, (b) entirely in the right half, or (c) crosses the middle = (best sum ending at center) + (best sum starting at center+1).
```cpp
int maxSumRec( const vector<int> & a, int left, int right )
{
    if( left == right )                       // Base case
        if( a[ left ] > 0 ) return a[ left ];
        else                return 0;

    int center = ( left + right ) / 2;
    int maxLeftSum  = maxSumRec( a, left, center );
    int maxRightSum = maxSumRec( a, center + 1, right );

    int maxLeftBorderSum = 0, leftBorderSum = 0;
    for( int i = center; i >= left; --i )
    {
        leftBorderSum += a[ i ];
        if( leftBorderSum > maxLeftBorderSum )
            maxLeftBorderSum = leftBorderSum;
    }

    int maxRightBorderSum = 0, rightBorderSum = 0;
    for( int j = center + 1; j <= right; ++j )
    {
        rightBorderSum += a[ j ];
        if( rightBorderSum > maxRightBorderSum )
            maxRightBorderSum = rightBorderSum;
    }

    return max3( maxLeftSum, maxRightSum, maxLeftBorderSum + maxRightBorderSum );
}
int maxSubSum3( const vector<int> & a ) { return maxSumRec( a, 0, a.size( ) - 1 ); }
```
Slide analysis: **O(log n) levels of dividing in half; O(n) total work at each level (the border scans touch every element once per level) ⇒ O(n log n).** Recurrence T(N) = 2T(N/2) + N. Worked example from the book: first half 4 −3 5 −2, second half −1 2 6 −2: left best 6, right best 8, best ending at the center = 4 (4−3+5−2), best starting after the center = 7 (−1+2+6), crossing = 11 → answer **11**.

**Algorithm 4 — O(N), one pass (this is Kadane's algorithm).**
```cpp
int maxSubSum4( const vector<int> & a )
{
    int maxSum = 0, thisSum = 0;
    for( int j = 0; j < a.size( ); ++j )
    {
        thisSum += a[ j ];
        if( thisSum > maxSum )
            maxSum = thisSum;
        else if( thisSum < 0 )
            thisSum = 0;
    }
    return maxSum;
}
```
Trace on −2, 11, −4, 13, −5, −2: (thisSum, maxSum) after each element = (0,0), (11,11), (7,11), (20,20), (15,20), (13,20) → 20.
*Why it is correct:* a negative prefix can never help, so when the running sum from i to j first becomes negative, **i can jump to j+1** (not just i+1): any start p in (i, j] gives at most the sum from i (whose prefix i..p−1 is non-negative, since j is the *first* index making it negative). Running time obvious, correctness subtle — "typical of many clever algorithms". It is an **online algorithm** (one pass, no need to store the data, can answer at any moment for the data read so far, **O(1) extra space**).

Time/space summary: alg 1 O(N³) time, O(1) space; alg 2 O(N²), O(1); alg 3 O(N log N), O(log N) recursion stack; alg 4 O(N), O(1). Book timings (Fig 2.2): N = 10,000 → 86.67 s / 0.033 s / 0.0006 s / 0.0002 s. Tenfold input → ×1000 (cubic), ×100 (quadratic), ×10 (linear).

---

## 9. Logarithms in the running time (2.4.4)

**General rule:** an algorithm is O(log N) if it takes **constant time to cut the problem size by a fraction** (usually ½). If constant time only shrinks the problem by a constant *amount* (e.g. by 1), it is O(N). Only special problems can be O(log N): reading N input items already costs Ω(N), so log-time algorithms presume **preread / already in memory** data.

### Binary search (sorted data in memory)
```cpp
template <typename Comparable>
int binarySearch( const vector<Comparable> & a, const Comparable & x )
{
    int low = 0, high = a.size( ) - 1;
    while( low <= high )
    {
        int mid = ( low + high ) / 2;
        if( a[ mid ] < x )        low = mid + 1;
        else if( a[ mid ] > x )   high = mid - 1;
        else                      return mid;      // Found
    }
    return NOT_FOUND;                              // NOT_FOUND is -1
}
```
Each iteration is O(1) and `high − low` at least halves; it starts at N−1 and ends at ≤ −1, so at most log(N−1) + 2 iterations (book); precisely ⌊log₂N⌋ + 1 for an unsuccessful search. **O(log N)**. Recurrence T(N) = T(N/2) + 1.
Traps: (a) it needs **random access** — on a `std::list` the O(1) steps become O(N) iterator walks, so the whole search is O(N); (b) `low = mid` instead of `low = mid + 1` can loop forever (low = 3, high = 4, a[3] < x: mid = 3, low stays 3) — exercise 2.31; (c) data must be sorted; insertion into a sorted vector is O(N) (binary search is a good static "data structure": `contains` O(log N), everything else O(N)).

### Euclid's gcd
```cpp
long long gcd( long long m, long long n )
{
    while( n != 0 )
    {
        long long rem = m % n;
        m = n;
        n = rem;
    }
    return m;
}
```
gcd(1989, 1590): remainders 399, 393, 6, 3, 0 → gcd 3 (5 iterations). The remainder does **not** shrink by a constant factor each step (399 → 393), but **after two iterations the remainder is at most half**:
**Theorem 2.1:** if M > N then M mod N < M/2.
*Proof:* Case N ≤ M/2: the remainder is < N ≤ M/2. Case N > M/2: N goes into M once, remainder M − N < M/2. ∎
So the number of iterations ≤ 2 log N = **O(log N)**. Worst case ≈ 1.44 log N (consecutive Fibonacci numbers, e.g. gcd(89, 55) takes 9 iterations); the average is about (12 ln 2 ln N)/π² + 1.47.

### Fast exponentiation (count multiplications)
Naive Xᴺ uses N − 1 multiplications. Recursive: N even → Xᴺ = X^(N/2)·X^(N/2); N odd → X^((N−1)/2)·X^((N−1)/2)·X.
```cpp
long long pow( long long x, int n )
{
    if( n == 0 ) return 1;
    if( n == 1 ) return x;
    if( isEven( n ) ) return pow( x * x, n / 2 );
    else              return pow( x * x, n / 2 ) * x;
}
```
At most 2 multiplications per halving ⇒ **≤ 2 log N = O(log N)** multiplications. Precise count (ex. 2.24): ⌊log₂N⌋ + (number of 1-bits of N) − 1. Example: X⁶² (111110₂): 5 + 5 − 1 = **9** multiplications (X³, X⁷, X¹⁵, X³¹, X⁶² as in the book; ex. 2.22 shows 8 is possible with a different chain).
**Bad variants:** `pow(pow(x,2), n/2)` and `pow(pow(x,n/2),2)` → infinite recursion when n = 2 (no progress); `pow(x,n/2) * pow(x,n/2)` makes **two** half-size calls: T(N) = 2T(N/2) + 1 = **O(N)** — you lost the log.

---

## 10. Limitations of worst-case analysis (2.4.5)

* The analysis can *over*estimate: a worst-case bound may be achieved only by contrived inputs. Then either the bound can be tightened (clever observation), or the average is genuinely lower and nothing better can be proved.
* Average-case analysis is usually far harder (often unsolved), so the pessimistic worst case is often "the best analytical result known" (e.g. Shellsort analysis still incomplete).
* Big-O is a *guarantee* (upper bound), so two programs with bounds 150N log²N and N² (ex. 2.25): the former has the better *guarantee* only for N > ≈ 34,000 (solve N = 150 log²N); for N < 100 the N² bound is better; nothing can be said about which is *faster* at N = 1000, since both are only upper bounds; and yes B could be faster on every input (its real time may be far below N²).
* Constants matter in practice (1000N vs N²); O only compares growth for large N. Memory hierarchy/cache effects are outside the model.
* Lower-bound proofs (Ω) apply to a whole class of algorithms and are the hardest.

---

## 11. The professor's "Algorithm Analysis Process" and checklists (slides)

1. **Understand the problem completely, including technical terms.** For an array X with n unique elements:
   * **subarray** (contiguous, non-empty): n(n+1)/2 = C(n+1, 2)  → Θ(n²)
   * **substring** of a string of length n (contiguous): same count, n(n+1)/2 non-empty (as positions, duplicates may repeat the same text)
   * **subsequence** (keep order, may skip; counted by positions): 2ⁿ − 1 non-empty (2ⁿ including empty)
   * **subset**: 2ⁿ (including empty set and X itself); non-empty 2ⁿ − 1; size-k subsets C(n,k); pairs C(n,2) = n(n−1)/2
   * **permutations**: n!
   For n = 5: subarrays 15, subsets 32 (31 non-empty), subsequences 31 non-empty, pairs 10, permutations 120.
2. **Break the algorithm into parts you can analyze.** Max subarray naive: O(n²) subarrays × O(n) to add each = O(n³). D&C: O(log n) levels, O(n) work per level = O(n log n).
3. Combine (sum → max; nested → product; recursion → recurrence).

**Things to consider (slide):** data structure used; basic operations and their complexities; memory accessed; number of possible solutions tried; nested loops; does amortized complexity apply anywhere; can we group operations or parts together; complexity of recursive functions; edge cases.

**Operations or parts to count (slide):** accessing/reading/writing a memory location (including following a pointer); incrementing/decrementing a counter; evaluating a mathematical expression; trying multiple possible solutions; solving a known math problem; **moving or copying**.

Brute force over all subsets costs Ω(2ⁿ): n = 40 is ≈ 1.1·10¹² subsets (~18 min at 10⁹ per second) — the reason "number of possible solutions tried" is on the checklist.

---

## 12. Scaling calculations (book 2.11, 2.12) — and a discrepancy

Assume T(N) = c·f(N), low-order terms negligible; find c from the given point.

**2.11 (0.5 ms for N = 100; time for N = 500):**
(a) linear: 0.5·5 = **2.5 ms**. (b) N log N: 0.5·(500 log 500)/(100 log 100) = 2.5·log 500/log 100 ≈ **3.37 ms**. (c) quadratic: 0.5·25 = **12.5 ms**. (d) cubic: 0.5·125 = **62.5 ms**. (Matches the official solution.)

**2.12 (0.5 ms for N = 100; largest N solvable in 1 min = 60,000 ms):**
Time per N = 60,000/0.5 = 120,000 × the base time.
(a) linear: N = 100·120,000 = **12,000,000** ✓ (official).
(b) N log N: solve N log N = 120,000·100·log 100 numerically → **≈ 3,656,807** (official 3,656,808) ✓.
(c) quadratic: N = 100·√120,000 = **≈ 34,641**.
(d) cubic: N = 100·(120,000)^(1/3) = **≈ 4,932**.
⚠ The official HW1 solution lists **109,544** and **10,627** for (c) and (d). Those numbers equal 100·√1,200,000 and 100·(1,200,000)^(1/3), i.e. what you get with **10 minutes** instead of 1; with 1 minute (as the problem and the solution's (a), (b) use) the correct values are 34,641 and 4,932. If you get these on the exam, show the formula N = N₀·(T/T₀)^(1/k); the method is what is graded.

Other useful scaling facts: double the input → linear ×2, N log N ×(2 + 2/log N ≈ a bit over 2), quadratic ×4, cubic ×8, exponential squares/multiplies by a huge factor, logarithmic adds a constant. Tenfold input: ×10, ×100, ×1000.

Note from the solution: 2.11/2.12 do not compare real algorithms of different classes (all assume 0.5 ms at N = 100); real differences would usually be larger.

---

## 13. Design + analysis answers: HW1 Part C as the model

**Problem.** Vectors X (size n, sorted by ISBN) and Y (size m, sorted by title) of `Book` objects (many members: unique ISBN, title, summary, author, icon …). A list of k ISBNs; **move** every listed Book from X to Y. Both must remain sorted (X by ISBN, Y by title). "Describe the most efficient solution you can think of, analyze its complexity, discuss all issues."

**Naive(ish) solution (official), for each of the k books:**
* binary search X for the book: O(log n)
* binary search Y for the insertion position: O(log m)
* shift everything after that position in Y: O(m)
* move the book into Y: O(1)
* shift everything after the old position in X to close the gap: O(n)
* per book log n + log m + m + 1 + n ⇒ total **k(m + n)** ("remove terms of strictly lower complexity").

**Efficient solution (official):** delete from X and insert into Y *all at once*, so cost is per step for all books:
1. Sort the k ISBNs: **O(k log k)**.
2. Traverse X **once** while looking for the next ISBN on the list (both are in order): **O(n)**.
3. Move the books into a new list/vector Z (each O(1)) and mark their slots in X: **O(k)**.
4. Delete all marked books from X in one compaction pass: **O(n)**.
5. Sort Z by title: **O(k log k)**.
6. Merge Z with Y exactly like the merge step of merge sort: **O(m + k)** (or append Z to the end of Y and `std::inplace_merge`, same complexity).
* **Total O(k log k + n + k + n + k log k + m + k) = O(k log k + n + m).**

**Issues to discuss (this is what "discuss all issues" means):**
* **Cost per element moved:** the official answer assumes moving one Book is O(1); if every move had to copy a large object, that per-element cost multiplies every term (it adds no new n/m/k terms).
* **Shifting** elements in a vector is O(n) per erase/insert — that is exactly what the efficient solution avoids by batching.
* **Edge cases:** ISBN not found in X; duplicates in the list; k = 0; k = n; empty vectors; X or Y empty.
* Sorting the ISBN list is only useful because X is sorted by ISBN; if k is small relative to n, k binary searches (O(k log n)) to *find* positions could beat the O(n) traversal, but deleting from the vector still needs an O(n) compaction pass.
* Alternative structures (e.g. a balanced BST / `std::set` for Y) would make single inserts O(log m) but change the other costs.

**Professor's solution style:** itemise every step with its own complexity, give a total with dominated terms removed, then discuss the issues (edge cases, alternatives).

### Sample exam question 3 — printLots (HW2 3.1)

> Given a list L and a list P of integers sorted ascending, `printLots(L,P)` prints the elements of L at the positions given by P (e.g. P = 1, 3, 4, 6 prints positions 1, 3, 4, 6). Write it using only public STL container operations. Running time? With a vector instead of a list? Justify.

**List (official):** iterate through L once, stopping at each position in P; keep track of the current index because `list` has no `.at()`. One pass through L and one through P: **O(|L| + |P|) = O(|L|)** (P has at most |L| useful entries).
```cpp
template <typename Object>
void printLots( const std::list<Object> & L, const std::list<int> & P )
{
    auto itL = L.begin( );
    int pos = 0;                                  // index of *itL (0-based)
    for( auto itP = P.begin( ); itP != P.end( ); ++itP )
    {
        while( itL != L.end( ) && pos < *itP )    // move forward only: P is ascending
        {
            ++itL;
            ++pos;
        }
        if( itL == L.end( ) )
            break;                                // remaining positions are past the end
        std::cout << *itL << ' ';
    }
}
```
**Vector (official):** iterate through P and print each position directly. Random access is O(1), so **O(|P|)**; you never traverse L.
```cpp
template <typename Object>
void printLots( const std::vector<Object> & L, const std::vector<int> & P )
{
    for( auto it = P.begin( ); it != P.end( ); ++it )
        if( *it >= 0 && *it < static_cast<int>( L.size( ) ) )
            std::cout << L[ *it ] << ' ';
}
```
Why the ascending order matters: it makes the one-pass list version possible (never move backwards). Trap: calling `L.at(i)`-style indexing in a loop on a list (e.g. `std::next(L.begin(), *it)` per element) is O(|L|) **each** → O(|P|·|L|).

---

## 14. How to write a complexity justification the professor gives credit for

1. **State the variables** (n = size of X, m = size of Y, k = number of ISBNs).
2. **Break the algorithm into parts** and list every operation with its complexity and *its source*: "binary search on a sorted vector is O(log n)", "`push_back` is amortized O(1)", "`lower_bound` on a set of size k is O(log k) as stated in the STL documentation" (HW4 style).
3. **Count how many times each part runs** (loop bounds; use sums for dependent loops; use levels × work-per-level for recursion; use a recurrence unrolled).
4. **Combine**: sequential → add (keep the max), nested → multiply.
5. **Give the final tight bound** with dominated terms dropped: "O(k log k + n + m)". Keep terms that are independent variables (don't merge k with n unless you can say k ≤ n).
6. **Say which case** (worst/average/amortized) if it matters, and mention edge cases and space if relevant.
7. Never give a loose bound "to be safe" — a too-large O gets no credit.

### Templates for the exam

*Template A — code fragment:* "The outer loop runs n times. For each i the inner loop runs [expression] times, so the body executes Σ_{i=…}^{…} [expr] = [closed form] times. Each execution is O(1) (assignment/comparison). Therefore T(n) ∈ O(n^…) [tight, Θ]."

*Template B — recursive function:* "Let T(n) be the running time. Non-recursive work is [O(…)]; there are [a] recursive calls on size [n/b or n−1]. So T(n) = aT(n/b) + [f(n)], T(1) = 1. Unrolling: T(n) = … = … after k = log₂n levels ⇒ T(n) ∈ O(…)."

*Template C — design question (Part C / printLots):* (1) restate input sizes; (2) naive solution + per-step costs + total; (3) improved solution: choose data structures (sorted vector + binary search, set, list), batch operations, one pass/merge; per-step costs + total; (4) compare; (5) issues: shifting, edge cases, invalidated iterators.

*Template D — prove f ∈ O(g):* "We need c > 0, n₀ such that f(n) ≤ c·g(n) ∀ n ≥ n₀. For n ≥ 1, [bound each term by the leading term]; so f(n) ≤ [sum of coefficients]·g(n). Choose c = …, n₀ = …. ∎"

*Template E — compare growth by limit:* "lim f/g = [simplify, L'Hôpital if ∞/∞] = L. Since L = 0 / c / ∞, f ∈ o(g) / Θ(g) / ω(g)."

*Template F — scaling:* "T(N) = c·f(N); c = T₀/f(N₀); T(N₁) = T₀·f(N₁)/f(N₀)." For "largest N in time T": solve c·f(N) = T (algebra for N^k; trial/iteration for N log N).

---

## 15. Common mistakes / exam traps

* Giving a **loose** bound (O(n³) for a single loop) or a bound with constants/lower terms (O(2n² + n)).
* Using `=`/`≤` weirdly: write `∈`, never `f(n) ≤ O(g(n))`.
* **Geometric loops:** `for(i=1;i<n;i*=2) for(j=0;j<i;++j)` is O(n), not O(n log n); halving then linear loop inside `while (n>1)` is O(n).
* **Harmonic loops** (`j += i`) are n log n, not n².
* Forgetting the work of the **test** or a hidden O(n) call (`insert` at front of a vector, `std::advance` on a list, passing by value, `v.erase` in a loop).
* Treating `log(N²)` as growing faster than `log N`; confusing `log²N` with `log(N²)`; thinking `2^(N/2)` = `2^N`, or `2^(2N)` = `2^N`.
* Believing O(f) means "always slower than"; an O(N²) algorithm can be faster than an O(N) one for small N / specific inputs.
* In recurrence unrolling, forgetting the work at *every* level (T(N) = 2T(N/2) + N gives N per level, not N once).
* Binary search on a list is O(N). Sorting ISBNs/titles costs O(k log k) — don't forget it.
* Forgetting that "max subarray" requires **contiguous** elements, and the all-negative convention (answer 0).
* In 2.12 write the formula, not just the number; the official numbers for (c) and (d) look inconsistent (see §12).

## 16. You must be able to…

- [ ] State the definitions of O, Ω, Θ, o (and ω), say what each means for growth, and use ∈.
- [ ] Prove f ∈ O(g) by choosing c and n₀; disprove with a contradiction; use limits/L'Hôpital.
- [ ] Order a list of functions (incl. N log N² vs N log N, N log²N vs N^1.5, 2^(N/2) vs 2^N) and spot Θ-equal pairs.
- [ ] Explain why the answer for periodic functions (n^(1+sin n)) is "not Θ of anything" and give f, g with neither f ∈ O(g) nor g ∈ O(f).
- [ ] Apply the four rules; count dependent nested loops with sums (2.7 (1)–(6)); handle i*=2, i/=2, harmonic, √n and early-break loops.
- [ ] Analyze `factorial`, `fib` (exponential), D&C (T(N) = 2T(N/2)+N) and unroll T(N) = T(N/2)+1, T(N−1)+N, 2T(N−1)+1, …
- [ ] Write algorithms 1–4 for maximum subarray with complexities, explain 3 and 4, trace 4, and write a variant (indices, non-empty).
- [ ] Binary search (code, O(log N), pitfalls), Euclid (why 2 iterations halve, O(log N)), fast exponentiation (count multiplications; why `pow(x,n/2)*pow(x,n/2)` is O(N)).
- [ ] Count subarrays/subsets/subsequences; know what "tight bound implied" and "worst case by default" mean.
- [ ] Do 2.11/2.12 style scaling by hand.
- [ ] Write a design-and-analysis answer like HW1 Part C and printLots, including the "issues" discussion.
