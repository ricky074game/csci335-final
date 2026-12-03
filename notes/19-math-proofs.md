# 19 - Math Review & Proofs

> **For the final.** There is no separate "proof" question type on the final, but this math is what the **analysis/design** questions
> ("state and **prove** the complexity") run on: sums (Σi = n(n+1)/2, geometric series, Σ heights in buildHeap), logs (log E = O(log V)
> because E ≤ V²), recurrences, and induction/contradiction (e.g. why Prim/Kruskal are optimal, why the vertex-cover 2-approximation works).

**Sources:** Weiss 4th ed. §1.2 (Mathematics Review: exponents, logarithms, series, modular arithmetic, "The P Word" = proofs) and §1.3 (Recursion, the four rules); Ch 1 exercises 1.7-1.12; §2.4.2 (the `fib` example for the compound interest rule); slides *Algorithm Analysis* ("Math Review - Exponents", "Math Review - Logarithms", "Formal Definition of Big-O").

Exam 1 type: **proof** ("math proof/properties"). Exam 1 sample: "What is the size of the smallest AVL tree of height 6? Explain your answer and show your work" - a recurrence + induction-flavoured argument (AVL specifics are in the tree notes; the proof *skills* are here).

Convention: **in computer science all logarithms are base 2 unless specified** (book). `ln` = natural log. `log^k N` = `(log N)^k`.

---

## 1. Exponents (§1.2.1; slide "Math Review - Exponents")

| Rule | Formula |
|---|---|
| Product | `X^A * X^B = X^(A+B)` |
| Quotient | `X^A / X^B = X^(A-B)` |
| Power of a power | `(X^A)^B = X^(AB)` |
| Power of a product | `(XY)^A = X^A * Y^A` |
| Zero exponent | `X^0 = 1` (X != 0) |
| Negative exponent | `X^(-A) = 1 / X^A` |
| Fractional exponent | `X^(A/B) = B-th root of (X^A)` ; `X^(1/2) = sqrt(X)` |
| Doubling (book) | `X^N + X^N = 2 X^N`, but `2^N + 2^N = 2^(N+1)` (and `X^N + X^N != X^(2N)`) |

Traps: `2^N + 2^N = 2^(N+1)`, **not** `2^(2N)`. `(X+Y)^2 != X^2 + Y^2`. `2^(N+1) = 2 * 2^N`. `(2^N)^2 = 2^(2N) = 4^N`.

Powers of 2 to know: 2^10 = 1,024; 2^20 = 1,048,576; 2^30 ~ 1.07e9; 2^16 = 65,536; 2^8 = 256.

---

## 2. Logarithms (§1.2.2; slide "Math Review - Logarithms")

**Definition 1.1:** `X^A = B  iff  log_X B = A`. With default base 2: `log B = A  iff  2^A = B`. Everything below follows from this.

| Rule | Formula | Notes |
|---|---|---|
| Product | `log(AB) = log A + log B` | A, B > 0 |
| Quotient | `log(A/B) = log A - log B` | |
| Power | `log(A^B) = B log A` | |
| Zero | `log_b 1 = 0` | |
| Identity | `log_b b = 1` (so `log 2 = 1`) | |
| Inverse | `b^(log_b x) = x`, `log_b (b^x) = x` | e.g. `2^(log N) = N` |
| **Change of base** (Theorem 1.1) | `log_A B = log_C B / log_C A` | A, B, C > 0, A != 1 |
| Growth | `log X < X` for all X > 0 | log grows slower than linear |
| Values | `log 1 = 0, log 2 = 1, log 1,024 = 10, log 1,048,576 = 20` | |

**Proof of change of base (book):** Let `X = log_C B`, `Y = log_C A`, `Z = log_A B`. By definition `C^X = B`, `C^Y = A`, `A^Z = B`. Then `B = C^X = (C^Y)^Z = C^(YZ)`, so `X = YZ`, i.e. `Z = X/Y`. QED.

**Proof of product rule (book):** Let `X = log A`, `Y = log B`, `Z = log AB`. Then `2^X = A`, `2^Y = B`, `2^Z = AB`. So `2^X 2^Y = AB = 2^Z`, hence `X + Y = Z`. QED. (Quotient and power rules are proved the same way.)

**Proof of the power rule `log(A^B) = B log A` (Ex 1.7b):** Let `Y = log A`, so `2^Y = A`. Then `A^B = (2^Y)^B = 2^(YB)`. By definition of log, `log(A^B) = YB = B log A`. QED.

**Proof of `log X < X` for all X > 0 (Ex 1.7a):** Since `2^t` is strictly increasing, `log X < X` is equivalent to `X < 2^X`; we prove that.
- If `0 < X <= 1`: `2^X > 1 >= X`.
- If `X > 1`: let `n = floor(X) >= 1`, so `X < n + 1`. Claim `n + 1 <= 2^n` for integers `n >= 1` (induction: n=1: 2 <= 2; if `n+1 <= 2^n` then `n+2 <= 2^n + 1 <= 2^n + 2^n = 2^(n+1)`). Hence `X < n + 1 <= 2^n <= 2^X` (as `n <= X`). QED.

**Logarithm facts used all the time in CS:**
- Base doesn't matter asymptotically: `log_a N = log_b N / log_b a`, a constant factor times `log_b N`. So `O(log_2 N) = O(log_10 N) = O(ln N)`.
- Number of times you can halve `N` until reaching 1: `floor(log N)`. Number of bits to write `N` in binary: `floor(log N) + 1`. Height of a perfect/complete binary tree with `N` nodes: `floor(log N)`. Binary search on N items: ~`log N` steps.
- `log(N^k) = k log N` so `O(log N^2) = O(log N)`; but `(log N)^2 = log^2 N` is **not** `O(log N)`.
- `log(N!) = Theta(N log N)`: upper bound `N! <= N^N` gives `N log N`; lower bound: the top N/2 factors are each `>= N/2`, so `N! >= (N/2)^(N/2)` and `log N! >= (N/2) log(N/2)`.
- `2^(log N) = N`, and more generally `a^(log_b c) = c^(log_b a)`.
- `log(A + B)` is NOT `log A + log B`. `log(AB) = log A + log B`.

---

## 3. Series (§1.2.3)

### 3.1 Geometric series
```
sum_{i=0}^{N} 2^i   = 2^(N+1) - 1
sum_{i=0}^{N} A^i   = (A^(N+1) - 1) / (A - 1)           (A != 1)
if 0 < A < 1:   sum_{i=0}^{N} A^i <= 1/(1 - A)           and as N -> infinity the sum -> 1/(1 - A)
```
**Derivation of the infinite sum (book):** let `S = 1 + A + A^2 + A^3 + ...`. Then `AS = A + A^2 + A^3 + ...`. Subtract (permissible only because the series converges): `S - AS = 1`, so `S = 1/(1 - A)`.

**Derivation of `sum_{i=1}^inf i/2^i = 2` (book):** `S = 1/2 + 2/4 + 3/8 + 4/16 + ...`. Then `2S = 1 + 2/2 + 3/4 + 4/8 + 5/16 + ...`. Subtract: `S = 1 + 1/2 + 1/4 + 1/8 + ... = 2`.

Useful consequences: `1 + 2 + 4 + ... + 2^k = 2^(k+1) - 1 < 2 * 2^k` (a geometric sum is dominated by its largest term - e.g. summing `N/2 + N/4 + ... + 1` gives `< N`; summing `1 + 2 + 4 + ... + N` (N a power of 2) gives `2N - 1`).

### 3.2 Arithmetic series
```
sum_{i=1}^{N} i = N(N+1)/2  ~  N^2/2
```
**Example (book): `2 + 5 + 8 + ... + (3k - 1)`.** Rewrite as `3(1 + 2 + ... + k) - (1 + 1 + ... + 1) = 3k(k+1)/2 - k`. Or pair first+last: `(3k+1)` per pair, `k/2` pairs, total `k(3k+1)/2` - same answer: `3k(k+1)/2 - k = (3k^2 + 3k - 2k)/2 = k(3k+1)/2`. ✓ (Check k = 3: `2 + 5 + 8 = 15` and `3 * 10 / 2 = 15`.)

### 3.3 Other standard sums
```
sum_{i=1}^{N} i^2 = N(N+1)(2N+1)/6  ~  N^3/3
sum_{i=1}^{N} i^k ~ N^(k+1) / |k+1|        (k != -1)
sum_{i=1}^{N} 1/i  = H_N ~ ln N            (k = -1: harmonic numbers; error -> gamma ~ 0.57721566, Euler's constant)
sum_{i=1}^{N} f(N) = N f(N)               (the summand doesn't depend on i)
sum_{i=n0}^{N} f(i) = sum_{i=1}^{N} f(i) - sum_{i=1}^{n0-1} f(i)
sum_{i=1}^{N} c = cN
sum_{i=1}^{N} (a_i + b_i) = sum a_i + sum b_i ;   sum c*a_i = c * sum a_i
```
Counting the terms: number of terms in `sum_{i=a}^{b}` is `b - a + 1`. Shifting index: `sum_{i=1}^{N} f(i) = sum_{j=0}^{N-1} f(j+1)`.

Handy: `sum_{i=1}^{N} i 2^i = (N-1) 2^(N+1) + 2` (provable by induction); `sum_{i=1}^{N} log i = log(N!) = Theta(N log N)`; `sum_{i=1}^{N} 1/i = Theta(log N)` (this is why e.g. `N/1 + N/2 + ... + N/N = N H_N = Theta(N log N)`).

### 3.4 Counting facts from the slides (arrays of n unique elements)
- **Subarrays / substrings (contiguous), nonempty:** `n + C(n,2) = n(n+1)/2` (choose start <= end). Hence the brute-force maximum subarray sum looks at `O(n^2)` subarrays; adding up each is `O(n)` -> `O(n^3)`.
- **Subsets:** `2^n` (including the empty set). **Subsequences** (any positions in order, not necessarily contiguous): `2^n` including empty, `2^n - 1` nonempty - each subsequence corresponds to a subset of positions.
- Subarray != subsequence != subset. (The book calls the *contiguous* problem "maximum subsequence sum"; standard name is maximum *subarray* sum.)

---

## 4. Modular arithmetic (§1.2.4)

`A ≡ B (mod N)` means **N divides A - B**; equivalently, A and B leave the same remainder when divided by N. E.g. `81 ≡ 61 ≡ 1 (mod 10)`.

Rules: if `A ≡ B (mod N)` then `A + C ≡ B + C` and `AD ≡ BD (mod N)`. Hence also `A^k ≡ B^k (mod N)`. And `(A + B) mod N = ((A mod N) + (B mod N)) mod N`, `(AB) mod N = ((A mod N)(B mod N)) mod N`.

**Three theorems for prime N (book):**
1. `ab ≡ 0 (mod N)` iff `a ≡ 0` or `b ≡ 0 (mod N)` (a prime dividing a product divides one factor).
2. `ax ≡ 1 (mod N)` has a **unique** solution `0 < x < N` for every `0 < a < N` (the multiplicative inverse). E.g. mod 7: `3 * 5 = 15 ≡ 1`, so `3^-1 = 5`.
3. `x^2 ≡ a (mod N)` has **either two solutions or none** for `0 < a < N`. E.g. mod 7: `x^2 ≡ 2` has x = 3, 4; `x^2 ≡ 3` has none.

**Computing big powers: find the cycle.** Example (Ex 1.10): `2^100 mod 5`. Powers of 2 mod 5: `2, 4, 3, 1, 2, 4, 3, 1, ...` period 4, and `2^4 = 16 ≡ 1`. Since `100 = 4 * 25`, `2^100 = (2^4)^25 ≡ 1^25 = 1 (mod 5)`. **Answer: 1.**
(Aside, beyond the book: Fermat's little theorem says `a^(p-1) ≡ 1 (mod p)` for prime p and `p ∤ a`, which gives `2^4 ≡ 1 (mod 5)` immediately.)

More examples: `3^50 mod 7`: powers of 3 mod 7 are `3, 2, 6, 4, 5, 1` (period 6); `50 = 6*8 + 2` so `3^50 ≡ 3^2 = 9 ≡ 2`. `7^2026 mod 10`: units digits of powers of 7 cycle `7, 9, 3, 1`; `2026 mod 4 = 2`, so digit **9**. Divisibility by 9: `10 ≡ 1 (mod 9)` so a number ≡ its digit sum (mod 9).

---

## 5. Proofs (§1.2.5 "The P Word")

Book: the two most common methods in data-structure analysis are **induction** and **contradiction**; the best way to prove a theorem *false* is a **counterexample**.

### 5.1 Proof by induction - template
Goal: prove `P(n)` for all integers `n >= n0`.

1. **Claim.** State exactly what is being proved and the induction variable.
2. **Base case(s).** Verify `P(n0)` (and as many further cases as the inductive step needs). Show the arithmetic.
3. **Inductive hypothesis (IH).** Assume `P(k)` is true for some `k >= n0` (**weak**) or for all `n0 <= j <= k` (**strong**; needed when `P(k+1)` depends on more than just `P(k)`, e.g. Fibonacci, tree recurrences).
4. **Inductive step.** Show `P(k+1)`: write the `k+1` case, rewrite it in terms of the `k` (or earlier) case, **apply the IH explicitly** (say "by the IH"), and simplify algebraically to exactly the target form `P(k+1)`.
5. **Conclusion.** "By induction, `P(n)` holds for all `n >= n0`."

Grading traps: not verifying enough base cases for a strong induction (if the step uses `k` and `k-1`, you need **two** base cases and the step must be valid for the smallest `k` you use); never actually using the IH; assuming what you're trying to prove; starting at the wrong `n0`.

### 5.2 Worked inductions

**(A) Theorem 1.3: for `N >= 1`, `sum_{i=1}^{N} i^2 = N(N+1)(2N+1)/6`.** (Book)
*Base:* N = 1: left = 1; right = `1*2*3/6 = 1`. ✓ *IH:* true for N. *Step:* 
`sum_{i=1}^{N+1} i^2 = sum_{i=1}^{N} i^2 + (N+1)^2 = N(N+1)(2N+1)/6 + (N+1)^2` (by IH)
`= (N+1)[ N(2N+1)/6 + (N+1) ] = (N+1)(2N^2 + N + 6N + 6)/6 = (N+1)(2N^2 + 7N + 6)/6 = (N+1)(N+2)(2N+3)/6`,
which is the formula with `N+1` substituted: `(N+1)[(N+1)+1][2(N+1)+1]/6`. ✓

**(B) Fibonacci bound (book): with `F0 = 1, F1 = 1, F_i = F_{i-1} + F_{i-2}`, prove `F_i < (5/3)^i` for `i >= 1`.**
*Base cases (two, because the step uses two previous terms):* `F1 = 1 < 5/3`; `F2 = 2 < 25/9 ≈ 2.78`. *IH (strong):* `F_i < (5/3)^i` for `i = 1, ..., k`. *Step:* show `F_{k+1} < (5/3)^{k+1}` (k >= 2). `F_{k+1} = F_k + F_{k-1} < (5/3)^k + (5/3)^{k-1}` (IH twice) `= (3/5)(5/3)^{k+1} + (3/5)^2 (5/3)^{k+1} = (3/5 + 9/25)(5/3)^{k+1} = (24/25)(5/3)^{k+1} < (5/3)^{k+1}`. ✓
(The key algebra: `(5/3)^k = (3/5)(5/3)^{k+1}` and `(5/3)^{k-1} = (3/5)^2 (5/3)^{k+1}`.)

**(C) Ex 1.12a: `sum_{i=1}^{N} (2i - 1) = N^2`** (sum of first N odd numbers).
*Base:* N=1: `1 = 1^2` ✓. *Step:* `sum_{i=1}^{N+1}(2i-1) = N^2 + (2(N+1) - 1)` (IH) `= N^2 + 2N + 1 = (N+1)^2` ✓.
(Direct proof: `2 sum i - N = N(N+1) - N = N^2`.)

**(D) Ex 1.12b: `sum_{i=1}^{N} i^3 = ( sum_{i=1}^{N} i )^2 = (N(N+1)/2)^2`.**
*Base:* N=1: `1 = 1`. *Step:* `sum_{i=1}^{N+1} i^3 = (N(N+1)/2)^2 + (N+1)^3` (IH) `= (N+1)^2 [ N^2/4 + (N+1) ] = (N+1)^2 (N^2 + 4N + 4)/4 = (N+1)^2 (N+2)^2 / 4 = ((N+1)(N+2)/2)^2` ✓.

**(E) Geometric sum: `sum_{i=0}^{N} 2^i = 2^(N+1) - 1`.** *Base:* N=0: `1 = 2^1 - 1` ✓. *Step:* `sum_{i=0}^{N+1} 2^i = (2^(N+1) - 1) + 2^(N+1) = 2*2^(N+1) - 1 = 2^(N+2) - 1` ✓.

**(F) Ex 1.11a: `sum_{i=1}^{N-2} F_i = F_N - 2` for `N >= 2`** (with `F0 = F1 = 1`).
*Base:* N = 2: empty sum = 0 = `F_2 - 2 = 0` ✓ (also N=3: `F1 = 1 = F_3 - 2 = 3 - 2` ✓). *Step:* `sum_{i=1}^{N-1} F_i = ( sum_{i=1}^{N-2} F_i ) + F_{N-1} = (F_N - 2) + F_{N-1} = F_{N+1} - 2` ✓ (the sum up to `(N+1)-2 = N-1`).

**(G) Ex 1.11b: `F_N < phi^N` for `N >= 1`, with `phi = (1 + sqrt 5)/2 ≈ 1.618`.** (Note: with `F0 = 1` it fails at N = 0 since `F_0 = 1 = phi^0`; so state N >= 1.) Key fact: `phi^2 = phi + 1` (phi is a root of `x^2 - x - 1`). *Base:* `F1 = 1 < phi`; `F2 = 2 < phi^2 = phi + 1 ≈ 2.618`. *Step (strong):* `F_{k+1} = F_k + F_{k-1} < phi^k + phi^(k-1) = phi^(k-1)(phi + 1) = phi^(k-1) phi^2 = phi^(k+1)` ✓.

**(H) Ex 1.11c: closed form.** With `F0 = F1 = 1`: `F_N = ( phi^(N+1) - psi^(N+1) ) / sqrt 5`, where `phi = (1+sqrt5)/2`, `psi = (1-sqrt5)/2`. (If you use the other convention `F0 = 0, F1 = 1`, it's Binet's `F_N = (phi^N - psi^N)/sqrt 5`; the book's indexing is shifted by one.) *Base:* `N=0`: `(phi - psi)/sqrt5 = sqrt5/sqrt5 = 1` ✓; `N=1`: `(phi^2 - psi^2)/sqrt5 = (phi - psi)(phi + psi)/sqrt5 = 1 * 1 = 1` ✓ (`phi + psi = 1`). *Step:* both `phi` and `psi` satisfy `x^2 = x + 1`, so `phi^(k+2) = phi^(k+1) + phi^k` and the same for `psi`; therefore `(phi^(k+2) - psi^(k+2))/sqrt5 = (phi^(k+1) - psi^(k+1))/sqrt5 + (phi^k - psi^k)/sqrt5`. By the (strong) IH the first term is `F_k` and the second is `F_{k-1}` (recall `F_j = (phi^(j+1) - psi^(j+1))/sqrt5`), so the left side is `F_k + F_{k-1} = F_{k+1}`. ✓

**(I) Inequality: `2^n > n^2` for all integers `n >= 5`.**
*Base:* `n = 5`: `32 > 25` ✓. (Fails for n = 2 [4 = 4], 3 [8 < 9], 4 [16 = 16]; so the base is 5 not 1.)
*IH:* `2^k > k^2` for some `k >= 5`. *Step:* `2^(k+1) = 2 * 2^k > 2k^2` (IH). Need `2k^2 >= (k+1)^2 = k^2 + 2k + 1`, i.e. `k^2 >= 2k + 1`, i.e. `(k-1)^2 >= 2`, true for `k >= 3`, in particular `k >= 5`. So `2^(k+1) > 2k^2 >= (k+1)^2` ✓.

**(J) Strong induction example: every integer `n >= 2` is a prime or a product of primes.** *Base:* 2 is prime. *IH (strong):* every `m` with `2 <= m <= k` is prime or a product of primes. *Step:* consider `k+1`. If prime, done. Otherwise `k+1 = ab` with `2 <= a, b <= k`; by the IH, each of `a`, `b` is prime or a product of primes, so `k+1` is a product of primes. ✓ (Weak induction isn't enough: the IH is needed for `a` and `b`, not just `k`.)

**(K) Divisibility: `3 | (n^3 - n)` for `n >= 1`** (also note `n^3 - n = (n-1)n(n+1)`, three consecutive integers). *Base:* `n=1: 0` ✓. *Step:* `(k+1)^3 - (k+1) = k^3 + 3k^2 + 3k + 1 - k - 1 = (k^3 - k) + 3(k^2 + k)`; first term divisible by 3 by IH, second obviously ✓.

### 5.3 Proof by counterexample
To disprove "for all x, P(x)" exhibit **one** x where P fails and **verify it completely**.
- **"`F_k <= k^2`" is false** (book): `F_11 = 144 > 11^2 = 121` (with `F0 = F1 = 1`: 1,1,2,3,5,8,13,21,34,55,89,144). (It does hold for smaller k - e.g. `F_10 = 89 <= 100` - which is why a *specific* counterexample is needed.)
- **"`n^2 + n + 41` is prime for all `n >= 0`" is false:** n = 40: `1600 + 40 + 41 = 1681 = 41^2`.
- **"If `f(n) ∈ O(g(n))` then `g(n) ∈ O(f(n))`" is false:** `f(n) = n`, `g(n) = n^2`. (Compare HW1 2.2 style questions.)
- **"`log(A + B) = log A + log B`" is false:** take `A = B = 4`: `log 8 = 3` but `log 4 + log 4 = 4`. (Choose the counterexample carefully and verify it really fails: `A = B = 2` would *not* work, since `log 4 = 2 = log 2 + log 2` by coincidence.)
Do **not** "prove" a universal statement with examples (examples are not a proof), only disprove with one.

### 5.4 Proof by contradiction
Assume the **negation** of the theorem; derive something false (contradicts a known fact or the assumption itself); conclude the theorem.

**Infinitely many primes (book).** Assume the theorem is false: there is a largest prime `P_k`. Let `P_1, P_2, ..., P_k` be all the primes in order and set `N = P_1 P_2 P_3 ... P_k + 1`. Clearly `N > P_k`, so by assumption `N` is not prime. But none of `P_1, ..., P_k` divides `N` exactly - each leaves remainder 1. Yet every integer > 1 is either prime or a product of primes (so some prime divides `N`, and it would have to be on our list). Contradiction; so the assumption that there is a largest prime is false. QED.

**`sqrt 2` is irrational.** Suppose `sqrt2 = p/q` in lowest terms (p, q integers, no common factor). Then `p^2 = 2q^2`, so `p^2` is even, so `p` is even (an odd number squared is odd): `p = 2m`. Then `4m^2 = 2q^2`, `q^2 = 2m^2`, so `q` is even. Both even contradicts lowest terms. QED.

**There is no largest integer:** assume `M` is the largest integer; `M + 1` is an integer larger than `M`. Contradiction.

---

## 6. Recursion (§1.3)

A function defined in terms of itself. Example (Fig 1.2): `f(0) = 0; f(x) = 2 f(x-1) + x^2`:
```cpp
int f( int x )
{
    if( x == 0 )
        return 0;
    else
        return 2 * f( x - 1 ) + x * x;
}
```
Values: `f(1) = 1, f(2) = 6, f(3) = 21, f(4) = 58`. Evaluating `f(5)` via `f(4)` is not circular, but `f(5)` via `f(5)` would be. Bookkeeping of pending calls is done by the computer's call stack.

### The four rules of recursion
1. **Base cases.** You must always have some base cases that can be solved **without recursion**.
2. **Making progress.** Every recursive call must be to a case that makes **progress toward a base case**.
3. **Design rule.** **Assume that all the recursive calls work.** (Don't trace the whole call tree; combine the answers of smaller subproblems. Mathematical justification: induction.)
4. **Compound interest rule.** **Never duplicate work** by solving the same instance of a problem in separate recursive calls.

### Rule violations - recognise them
- **No base case / unreachable base case** (violates rule 1 or 2): `f(-1)` calls `f(-2)`, `f(-3)`, ... forever -> stack overflow.
  ```cpp
  int bad( int n )            // Fig 1.3
  {
      if( n == 0 ) return 0;
      else return bad( n / 3 + 1 ) + n - 1;
  }
  ```
  `bad(1)` calls `bad(1/3 + 1) = bad(0 + 1) = bad(1)`: it is defined in terms of itself (no progress), so `bad(1)` never terminates, and neither does `bad(2)` (-> `bad(1)`), `bad(3)` (-> `bad(2)`), etc.: it fails for **every** positive n; "with recursive programs, there is no such thing as a special case." Only `bad(0)` works.
- **Wrong step direction:** `int sum(int n){ if(n==0) return 0; return n + sum(n+1);}` - moves away from the base case (rule 2).
- **Skipping the base case:** `countdown(n){ if(n==0) return; countdown(n-2); }` - for odd n goes -1, -3, ... never hits 0 (rule 2: progress must *reach* a base case).
- **Duplicated work** (rule 4): `long fib(int n){ if(n<=1) return 1; return fib(n-1) + fib(n-2); }`. `T(N) = T(N-1) + T(N-2) + 2`, so `T(N) >= fib(N)` (induction); `fib(N) < (5/3)^N` and (for `N > 4`) `fib(N) >= (3/2)^N`, so the running time is **exponential**. `fib(n-1)` computes `fib(n-2)` and the result is thrown away and recomputed by the second call; "the amount of information thrown away compounds recursively". Fix: an array / two variables in a loop (O(N)), or memoisation.
- Not-so-good use: `factorial` by recursion (simple loop is fine) - "recursion should not be used as a substitute for a simple for loop."

### printOut and the proof that it works (book Fig 1.4, Thm 1.4)
```cpp
void printOut( int n )   // Print nonnegative n
{
    if( n >= 10 )
        printOut( n / 10 );
    printDigit( n % 10 );
}
```
**Theorem 1.4:** the algorithm is correct for `n >= 0`. *Proof (induction on the number of digits).* One digit: calls `printDigit(n)` - correct. Assume it works for numbers of `k` or fewer digits. A `k+1`-digit number is its first `k` digits followed by its least significant digit; the first `k` digits form `floor(n/10)`, which by the IH is printed correctly by `printOut(n/10)`, and the last digit `n mod 10` is then printed. ∎ This illustrates the **design rule**: assume smaller instances work.

Recurrence-ish note: each call divides n by 10, so the depth is the number of digits, `floor(log_10 n) + 1`.

---

## 7. Book exercises 1.7-1.12 - quick answers

| Ex | Statement | Answer / method |
|---|---|---|
| 1.7a | prove `log X < X`, X > 0 | §2 above (via `X < 2^X`). |
| 1.7b | prove `log(A^B) = B log A` | §2 above (via `2^Y = A`). |
| 1.8a | `sum_{i=0}^inf 1/4^i` | geometric, A = 1/4: `1/(1 - 1/4) = 4/3`. |
| 1.8b | `sum_{i=0}^inf i/4^i` | `S = 1/4 + 2/16 + 3/64 + ...`; `4S = 1 + 2/4 + 3/16 + ...`; `4S - S = 1 + 1/4 + 1/16 + ... = 4/3` so `3S = 4/3`, **S = 4/9**. |
| 1.8c | `sum_{i=0}^inf i^2/4^i` | `T`: `4T = sum_{j>=0} (j+1)^2/4^j = T + 2S + 4/3`, so `3T = 2(4/9) + 4/3 = 20/9`, **T = 20/27**. |
| 1.8d | `sum_{i=0}^inf i^N/4^i` | Let `S_N` denote it. `4 S_N = sum_{j>=0} (j+1)^N / 4^j = sum_{k=0}^{N} C(N,k) S_k`, so **`3 S_N = sum_{k=0}^{N-1} C(N,k) S_k`**, with `S_0 = 4/3`. (Gives `S_1 = 4/9`, `S_2 = 20/27`, `S_3 = 44/27`.) The book's 1.8 upper limits are infinite (the PDF text dropped the symbol). |
| 1.9 | estimate `sum_{i=ceil(N/2)}^{N} 1/i` | `H_N - H_{N/2} ≈ ln N - ln(N/2) = ln 2 ≈ 0.693`. |
| 1.10 | `2^100 mod 5` | **1** (period-4 cycle, `2^4 ≡ 1`; `100 = 4*25`). |
| 1.11a | `sum_{i=1}^{N-2} F_i = F_N - 2` | induction (F) above. |
| 1.11b | `F_N < phi^N`, `phi = (1+sqrt5)/2` | induction (G) above (N >= 1; uses `phi^2 = phi + 1`). |
| 1.11c | closed form for `F_N` | (H) above: `F_N = (phi^(N+1) - psi^(N+1))/sqrt5` in the book's indexing. |
| 1.12a | `sum_{i=1}^N (2i-1) = N^2` | induction (C). |
| 1.12b | `sum_{i=1}^N i^3 = (sum_{i=1}^N i)^2` | induction (D). |

---

## 8. Formal Big-O (slides "Formal Definition of Big-O") - the proof-style hook
`f(n) = O(g(n))` iff there exist positive constants `c` and `N0` such that `f(n) <= c g(n)` for all `n >= N0` (book Def 2.1; the professor writes `f(n) ∈ O(g(n))`). Technically a single array pass is also `O(n^3)`, but **loose bounds earn no credit**: state the tightest bound you know. Proving `f ∈ O(g)` = **exhibit `c` and `N0` and show the inequality**. Example: `3n^2 + 10n ∈ O(n^2)`: for `n >= 10`, `10n <= n^2`, so `3n^2 + 10n <= 4n^2`; take `c = 4`, `N0 = 10`. Disproving: `n^2 ∉ O(n)`: assume `n^2 <= cn` for all `n >= N0`; then `n <= c` for all `n >= N0`, false for `n = max(N0, c) + 1` - contradiction. (Full treatment is in the complexity notes.)

---

## 9. Common mistakes / exam traps
1. `log(A + B) != log A + log B`; `log(AB) = log A + log B`. `(log N)^2 != log N^2`.
2. `2^N + 2^N = 2^(N+1)`, not `2^(2N)`.
3. Geometric sum off-by-one: `sum_{i=0}^{N} 2^i = 2^(N+1) - 1` has `N+1` terms. For `sum_{i=1}^{N}` subtract the `i = 0` term.
4. Applying `1/(1-A)` when `A >= 1` (diverges) or for a finite sum (it's only an upper bound for finite sums with `0 < A < 1`).
5. Induction: wrong or insufficient base cases; never invoking the IH; proving `P(k+1)` by assuming `P(k+1)`; for Fibonacci you need **two** base cases and **strong** hypothesis; `F_N < phi^N` fails at `N = 0` in the book's indexing.
6. Counterexample: must *verify* the claim fails (show the arithmetic); examples never prove a "for all".
7. Contradiction: state the negation correctly; point to the *specific* contradiction.
8. Fibonacci indexing: book has `F0 = F1 = 1` (F2 = 2, F3 = 3, F4 = 5 ...). Many sources use `F0 = 0, F1 = 1`. Always state yours.
9. Recursion: check base case exists, is reachable, each call moves toward it, and subproblems aren't recomputed.
10. In a series answer give the **closed form** and simplify; for harmonic sums give `~ ln N` (+ constant).

## 10. You must be able to...
- [ ] Recite all exponent and log rules; derive change of base and the product rule from the definition.
- [ ] Prove `log X < X` and `log(A^B) = B log A`.
- [ ] Evaluate geometric (finite & infinite, `0 < A < 1`), arithmetic, `sum i^2`, and `sum i/2^i`-type series; use the `S - AS` / `kS - S` trick (Ex 1.8).
- [ ] Approximate harmonic sums (`H_N ~ ln N`, so `sum_{N/2}^{N} 1/i ~ ln 2`).
- [ ] Compute `a^b mod n` by finding the cycle (Ex 1.10: `2^100 mod 5 = 1`); state the three prime-modulus theorems.
- [ ] Write a complete induction proof using the template (weak and strong) - sums, inequalities (`2^n > n^2`, `n >= 5`), Fibonacci bounds, divisibility.
- [ ] Give a clean counterexample (`F_11 = 144 > 121`) and a contradiction proof (infinitely many primes).
- [ ] State the 4 rules of recursion, and identify which rule a broken recursive function violates; explain why naive `fib` is exponential.
- [ ] Prove a simple recursive function correct by induction (printOut).
- [ ] Formal Big-O: give `c` and `N0`.
