# 12 - NP-Completeness and Vertex Cover (Textbook 9.7, "Vertex Cover" slides, "Graph Algorithms 2" NP slides)

> **Priority: medium-low (about 4% of the final), but cheap points.** Expect **short-answer** questions (define P / NP /
> NP-complete / NP-hard, decision vs optimization, which way a reduction goes, "is X in NP? why?", halting problem) and
> possibly a small **vertex cover** trace or analysis ("find a minimum vertex cover", "run the 2-approximation with this
> edge order", "why is the 2-approximation within a factor 2?", "show the greedy heuristic is not optimal", brute-force
> complexity). The professor replaced TSP with **vertex cover** this semester: the **last 5 slides of "Graph Algorithms 2"
> (Nearest Neighbor, NN for sparse graphs, Greedy TSP x3) are NOT on the exam**; slides 17-22 (TSP definition, brute
> force, NP-hardness, heuristic vs approximation) still are, and so is the short "Vertex Cover" slide set (3 slides).

**Sources:** textbook 9.7 (9.7.1 Easy vs. Hard, 9.7.2 The Class NP, 9.7.3 NP-Complete Problems) and Exercise 9.54;
slides *Vertex Cover* (definition, greedy "most uncovered edges" heuristic, 2-approximation, the two "how can we prove"
questions); slides *Graph Algorithms 2* slide 1 and 17-22. Sections marked **(beyond the slides)** are short enrichment
(trees, clique/independent set) that make the slide questions easier to answer; they are lower priority.

**Exam vocabulary in one box**

| Term | One-line definition you can write on the exam |
|---|---|
| Decision problem | A yes/no question ("does G have a vertex cover with at most K vertices?"). |
| Optimization problem | Find the best (smallest/largest/cheapest) solution ("find a smallest vertex cover"). |
| P | Decision problems solvable by a (deterministic) algorithm in polynomial time, O(N^c). |
| NP | Nondeterministic polynomial time = decision problems where every **yes** instance has a certificate that can be **checked in polynomial time**. |
| Polynomial reduction P1 -> P2 | A polynomial-time transformation of any instance of P1 into an instance of P2 with the same yes/no answer, so a solver for P2 solves P1. |
| NP-complete | In NP **and** every problem in NP polynomially reduces to it (the hardest problems in NP). |
| NP-hard | At least as hard as every problem in NP (every NP problem reduces to it); it does **not** have to be in NP (may be an optimization problem or even undecidable). |
| Undecidable | No algorithm can solve it at all, for every input (halting problem). |
| Heuristic | Fast, usually good answer, **no guarantee** of how close to optimal. |
| Approximation algorithm (c-approximation) | Fast, with a **proven worst-case guarantee**: answer <= c x optimal (for a minimization problem). |
| Vertex cover | A set of vertices that includes at least one endpoint of **every** edge. |

---

## 1. Easy vs. hard (9.7.1) and the undecidable halting problem

Start with two pairs of problems from Chapter 9 that look almost the same (textbook 9.7 intro):

| Easy (polynomial, even linear) | Looks similar, but no polynomial algorithm is known |
|---|---|
| **Euler circuit**: a cycle using every **edge** exactly once. O(\|E\| + \|V\|). | **Hamiltonian cycle**: a simple cycle through every **vertex** exactly once. |
| **Single-source unweighted shortest path**: BFS, O(\|E\| + \|V\|). | **Longest simple path**. |

For the right column the best known algorithms take **exponential** time on some inputs. The textbook (and the slides,
"by the exponential time hypothesis") say these hard problems are *thought* to need exponential time, but nobody has proved it.

**Running time is measured as a function of the input size.** The gcd of M and N takes O(log N) steps, but the numbers are
written with about log M + log N bits, so gcd is really *linear in the size of its input*. Generally we cannot do better than
linear time (we must at least read the input).

### Undecidable problems: the halting problem
At the far end are problems that are **impossible**: no program can solve them for every input. The textbook example: a C++
compiler feature that detects **all infinite loops** (the **halting problem**).

Proof by contradiction (the textbook's LOOP program, memorize the shape):
1. Suppose an infinite-loop checker exists. Use it to build **LOOP(P)**: run the checker on "P run on itself".
   If P(P) loops, LOOP prints YES and halts. If P(P) terminates, LOOP goes into an **infinite loop**.
2. Run **LOOP(LOOP)**. If LOOP(LOOP) terminates, then by its own definition it must loop forever. If LOOP(LOOP) loops forever,
   then by definition it must terminate. Both cases are contradictions ("This sentence is a lie").
3. So LOOP cannot exist, so the checker cannot exist. The problem is **undecidable** ("recursively undecidable", because the
   program has trouble checking itself).

Undecidable problems stay undecidable even with nondeterminism (so they are **not in NP**). The halting problem *is* NP-hard
(every NP problem reduces to it), which is a good example of "NP-hard but not in NP".

---

## 2. Decision vs. optimization problems

The theory of NP is stated for **yes/no (decision)** problems. Every optimization problem has a decision version with a bound K:

| Optimization version ("find the best") | Decision version ("is there one at least this good?") |
|---|---|
| Find a **minimum** vertex cover of G. | Given G and K, is there a vertex cover with **at most K** vertices? |
| Find the cheapest tour visiting every city (TSP). | Given a complete weighted graph and K, is there a simple cycle through all vertices with total cost **<= K**? (the textbook's TSP) |
| Find the longest simple path. | Is there a simple path of length **> K**? (textbook) |
| Find the largest clique. | Does G contain a complete subgraph with **at least K** vertices? (Exercise 9.54) |

They are equally hard up to a polynomial factor: if you can solve the decision version, you find the optimum value by trying
K = 0, 1, 2, ... (at most |V| + 1 tries for vertex cover, or binary search); and the optimization answer trivially answers the decision question.
That is why the slides call **vertex cover** and **TSP** "NP-hard" (they talk about the optimization problems) while the
textbook calls TSP "NP-complete" (it states the decision version). See "Slides vs textbook" at the end.

---

## 3. The class NP (9.7.2)

**NP = nondeterministic polynomial time.** A deterministic machine has one next instruction; a nondeterministic machine may
choose among several next steps and "always guesses right" (perfect guessing). A problem is in NP if such a machine solves it in
polynomial time. The practical test the textbook gives (use this on the exam):

> Phrase the problem as a **yes/no** question. It is in NP if, for every **yes** instance, there is a proof (certificate) that can
> be **checked in polynomial time**. "No" instances don't need a proof.

| Problem | Certificate for "yes" | Check | In NP? |
|---|---|---|---|
| Hamiltonian cycle | the cycle (order of the vertices) | each vertex appears once, consecutive vertices adjacent, last to first adjacent: O(\|V\| + \|E\|) | yes |
| Simple path of length > K | the path | distinct vertices, edges exist, length > K | yes |
| Vertex cover with <= K vertices | the set S | \|S\| <= K and every edge has an endpoint in S: O(\|V\| + \|E\|) | yes |
| TSP: tour of cost <= K | the tour | it is a Hamiltonian cycle and the sum of weights <= K | yes |
| Satisfiability (SAT) | the true/false assignment | evaluate the formula | yes |
| Any problem in P (e.g. "is there a path from s to t of length <= K?") | none needed: just solve it | polynomial | yes, **P is a subset of NP** |
| **Non**-Hamiltonian cycle ("G has **no** Hamiltonian cycle") | ??? no known short proof; seems to need checking every cycle | - | **not known** to be in NP |
| Halting problem | - | undecidable | **no** |

Facts to state:
- **P is a subset of NP**: if you can solve it in polynomial time, the solution itself is the check.
- **P = NP?** is open. Checking looks much easier than solving, so experts believe P != NP, but no problem in NP has been
  proved to need more than polynomial time. Proving exponential **lower bounds** is extremely hard (the decision-tree argument
  that gave Omega(N log N) for sorting is not strong enough here).
- Not every decidable problem is known to be in NP (non-Hamiltonian cycle).

---

## 4. Polynomial reductions: the direction matters (9.7.3)

**P1 reduces to P2** (P1 <=p P2): give a mapping that turns **any instance of P1 into an instance of P2**, solve P2, map the
answer back; all transformation work is polynomial. Textbook analogy: a calculator converts decimal input to binary, computes
in binary, converts the answer back to decimal.

Meaning: **P2 is at least as hard as P1** (a P2 solver + polynomial overhead solves P1).

```
   instance x of P1 --(poly-time transform)--> instance y of P2 --(solver for P2)--> yes/no  (same answer for x)
```

**To prove a NEW problem X is NP-complete** (textbook recipe):
1. Show **X is in NP** (give the certificate and a polynomial check).
2. Take a problem **K already known to be NP-complete** and reduce **K -> X** (transform instances of the known problem into
   instances of X). Since every NP problem reduces to K, and K reduces to X, every NP problem reduces to X (closure of polynomials under composition).

**The classic mistake:** reducing X -> K (the new problem to the known one). That only shows X is *no harder* than K, which
says nothing (even trivial problems reduce to SAT). Mnemonic: **"reduce FROM the known hard problem TO the new one"**:
if X were easy, K would be easy too.

**Consequence:** if **any** NP-complete problem had a polynomial-time algorithm, **every** problem in NP would (P = NP).
Either all NP-complete problems are polynomial or none are.

### Worked reduction (textbook Fig 9.80): Hamiltonian cycle -> TSP
Given G = (V, E) (an instance of Hamiltonian cycle), build G' on the same vertices, **complete**: edge (v, w) gets weight **1**
if (v, w) is in E, and **2** otherwise. Set **K = |V|**.
- G has a Hamiltonian cycle  <=>  G' has a tour of total weight |V| (a tour has exactly |V| edges; weight |V| means every edge had weight 1, i.e. was an edge of G).
- Building G' takes O(|V|^2) (one weight per pair): polynomial.
- TSP is in NP (check a tour in polynomial time). So, since Hamiltonian cycle is NP-complete, **TSP is NP-complete**.

### Where it started: Cook (1971)
A first NP-complete problem had to be proved directly: **satisfiability (SAT)**. Cook showed that the computation of any
nondeterministic polynomial-time Turing machine can be written as a long (but polynomial) Boolean formula that is true iff the
machine answers yes. After that, reductions gave a long list. Textbook list of NP-complete problems: **satisfiability,
Hamiltonian cycle, traveling salesman, longest path, bin packing, knapsack, graph coloring, clique** (and vertex cover, Exercise 9.54).

```
  +- NP --------------------------------+
  |                                     |
  |  +- P -----------+                  |
  |  |               |   +--------------+------------------------- NP-hard -+
  |  | sorting, MST, |   | NP-COMPLETE: |                                   |
  |  | shortest path,|   | SAT, Ham.    |  min vertex cover (optimization)  |
  |  | topo sort,    |   | cycle,       |  shortest TSP tour                |
  |  | Euler circuit |   | TSP(<=K),    |  halting problem (undecidable)    |
  |  +---------------+   | VC(<=K),     |                                   |
  |                      | clique, ...  |                                   |
  +----------------------+--------------+                                   |
                         |                                                  |
                         +--------------------------------------------------+
   NP-complete = NP intersected with NP-hard (the overlap). P is inside NP.
   Believed (not proved): P != NP. If one NP-complete problem is in P, then P = NP.
```

---

## 5. TSP (Graph Algorithms 2, slides 17-22) - context only

- **TSP**: "Given a list of cities and the distances between each pair of cities, what is the shortest possible route that visits
  each city exactly once and returns to the origin city?" Modeled as an undirected, complete, weighted graph.
- **Brute force:** fix the start city; the 2nd city has n-1 choices, the 3rd n-2, ...: **(n-1)!** tours, **(n-1)!/2** distinct
  ones in an undirected graph (a tour and its reverse have the same weight). Factorial: hopeless except for tiny n.
- TSP is **NP-hard**; there are exponential-but-not-factorial exact algorithms (the textbook's DP chapter has the idea), still
  infeasible for large n. In practice: **heuristics and approximation algorithms**.
- **Heuristic vs approximation** (slide 22): both aim for near-optimal answers quickly; an **approximation algorithm** has a
  **worst-case guarantee** (Christofides is a **1.5-approximation** for TSP with the triangle inequality: never more than 1.5x the
  optimal weight, even on inputs designed to fool it); a **heuristic** (Nearest Neighbor) has no guarantee (without the triangle
  inequality NN can even find the *worst* tour).
- The same split appears in vertex cover: "most uncovered edges" = **heuristic**; "pick an edge, take both endpoints" = **2-approximation**.

---

## 6. Vertex cover (the "Vertex Cover" slides)

**Definition (slide 1):** a **vertex cover** of an undirected graph is a set of vertices that includes **at least one endpoint of
every edge**. The **minimum vertex cover problem** is the optimization problem of finding a **smallest** vertex cover.

Examples (check every edge has a cover vertex at one end):

```
   Star:  B   C          Path A-B-C-D-E:        Triangle A-B-C:
           \ /             A - B - C - D - E          A
        E - A - D                                    / \
                                                    B - C
   min cover {A}, size 1   min cover {B, D}, size 2   min cover: any 2 vertices (one vertex leaves the opposite edge uncovered)
```

- **Decision version** (Exercise 9.54): given G and K, is there V' (subset of V) with |V'| <= K covering every edge?
  It is **in NP** (certificate = V'; check |V'| <= K and scan every edge once with a boolean "inCover" array: O(|V| + |E|)) and it is
  **NP-complete** (Karp 1972: a known NP-complete problem such as clique / 3-SAT reduces to it). The optimization version is
  **NP-hard** (slides: "Since vertex cover is an NP-hard problem, let's consider an approximation algorithm and heuristic algorithm").
- The whole vertex set V is always a (bad) cover; the empty set is a cover only if there are no edges.
- Lower bounds you can use to prove a cover is minimum: (1) a **triangle** needs 2 of its 3 vertices; an odd cycle of length 2k+1 needs k+1;
  (2) a set of **disjoint edges** (a matching) of size m needs m cover vertices (one per edge, all different). Add the bounds for
  vertex-disjoint pieces.

### 6.1 Brute force (exact, exponential)
Try every subset S of V (2^|V| subsets); for each, check it is a cover (O(|V| + |E|) with a boolean array) and keep the smallest.
**O(2^V (V + E))**, which is **O(2^V * E)** for a graph without isolated vertices (then E >= V/2). Trying sizes k = 0, 1, 2, ...
and stopping at the first cover found is faster in practice (sum of C(V, i) for i <= k subsets) but still exponential in the worst case.

### 6.2 The greedy heuristic: "most uncovered edges" (slide 2, the project's algorithm)
> Repeatedly add the vertex with the **most edges** to the cover set, then **remove that vertex and all its adjacent edges**
> from the graph. In the case of a **tie, any vertex tied for the most edges may be chosen**. Stop when no edges remain.

Trace on graph G1 (used again in the bank; ties broken alphabetically here):

```
   A ---- B ---- D ---- F        edges: A-B, A-C, B-C, B-D, C-E, D-E, D-F, E-G, F-G
    \    /       |      |        degrees: A2 B3 C3 D3 E3 F2 G2
     \  /        |      |
      C -------- E ---- G
```

| Step | Remaining degrees | Pick | Edges removed |
|---|---|---|---|
| 1 | A2 B3 C3 D3 E3 F2 G2 | **B** (3, tie B/C/D/E) | A-B, B-C, B-D |
| 2 | A1 C2 D2 E3 F2 G2 | **E** (3) | C-E, D-E, E-G |
| 3 | A1 C1 D1 F2 G1 | **F** (2) | D-F, F-G |
| 4 | A1 C1 | **A** (1, tie A/C) | A-C |

Cover {A, B, E, F}, size 4. Here that is optimal (see 6.4), but greedy is **not optimal in general**:

**Greedy fails (deterministically, no ties involved) - the "spider" tree:**

```
        D       E       F          X has degree 3 (the unique maximum), A, B, C degree 2, D, E, F degree 1
        |       |       |
        A       B       C          Greedy: takes X first (deg 3). Remaining edges A-D, B-E, C-F are disjoint,
         \      |      /           so it needs 3 more: cover size 4, e.g. {X, A, B, C}.
          \     |     /            Optimal: {A, B, C}, size 3 (every edge touches A, B or C).
             X
```

**Ties can also hurt:** on the path A-B-C-D-E, picking C first (allowed, B, C, D all have degree 2) leaves A-B and D-E: size 3 instead of {B, D}.

**Cost of the heuristic:** each round scans all vertices for the maximum remaining degree (O(V)) and then decrements the
degree of the chosen vertex's neighbors (O(deg)); at most V rounds, and every edge is removed once: **O(V^2 + E)** with an
adjacency list and a degree array. With a max-heap of (degree, vertex) entries and lazy updates (push a new entry whenever a
degree drops, skip stale entries, like Dijkstra with a heap) it is O((V + E) log V).

**Is greedy a 2-approximation? No (the slides ask "how can we prove it is not?").** One counterexample where greedy returns
**more than twice** the optimum is enough. Construction (left side L is the optimal cover):
- L = k vertices. For each i = 1, 2, ..., k, split L into floor(k/i) disjoint blocks of i vertices and add one new right-side
  vertex adjacent to each block (degree i).
- Every edge touches L, so OPT <= k. A left vertex is in at most one block per group, so while the groups k, k-1, ..., i+1 have been
  removed, every left vertex has at most i remaining edges, the same as the group-i right vertices: on every tie greedy *may*
  take a right vertex (slides: "any vertex tied for the most edges may be chosen"), so greedy can take **all right vertices**:
  floor(k/1) + floor(k/2) + ... + floor(k/k) of them.
- k = 6: OPT = 6 (the six pendant edges from group 1 force it), greedy = 6 + 3 + 2 + 1 + 1 + 1 = **14 > 2 x 6**.
  (Without group 1 and with k = 20 there are not even ties: greedy is forced to take 46 > 2 x 20 vertices.)
- In general the ratio grows like ln k (harmonic numbers), so **no constant c** makes greedy a c-approximation. It is a heuristic.
  (Verified by brute force in `scratch/ch10/vc_bad.py`.)

### 6.3 The 2-approximation: "pick an edge, take both endpoints" (slide 3)
> Randomly pick an edge, **add both vertices** it connects to the cover set, then remove that edge, both vertices, and all edges
> connected to those vertices from the graph. Repeat until no edges remain.

Implementation: walk the edge list once; an edge is "still in the graph" iff **neither** endpoint is in the cover yet.

Trace on G1 with the edges taken in the order A-B, A-C, B-C, B-D, C-E, D-E, D-F, E-G, F-G:

| Edge | Both endpoints uncovered? | Action | Cover |
|---|---|---|---|
| A-B | yes | take A, B | {A, B} |
| A-C, B-C, B-D | no (A or B covered) | skip | |
| C-E | yes | take C, E | {A, B, C, E} |
| D-E | no (E) | skip | |
| D-F | yes | take D, F | {A, B, C, D, E, F} |
| E-G, F-G | no | skip | |

Result: size **6**; the optimum is 4; 6 <= 2 x 4. Picked edges {A-B, C-E, D-F} share no vertices: a **matching**.

**Proof that it is a 2-approximation (the slides' question - learn this one):**
1. The output is a cover: the loop stops only when no edge remains, and an edge is removed only when one of its endpoints was put in the cover.
2. Let M = the set of picked edges. After picking (u, v), every edge touching u or v is removed, so no later picked edge shares
   an endpoint with (u, v): **M is a matching** (pairwise vertex-disjoint edges).
3. **Any** vertex cover, in particular an optimal one C*, must contain at least one endpoint of each edge of M, and since the
   edges of M are disjoint these endpoints are all different: **|C*| >= |M|**.
4. The algorithm returns exactly **2|M|** vertices, so **|cover| = 2|M| <= 2|C*|**.

The factor 2 is **tight**: on a single edge (or a star when the first edge picked is A-B) it returns 2 vertices while the optimum is 1.

**Cost:** one pass over the edge list with O(1) work per edge (boolean array lookups): **O(V + E)**.

```cpp
vector<int> approxVertexCover( int n, const vector<pair<int,int>> & edges )
{
    vector<bool> inCover( n, false );
    vector<int> cover;
    for( const auto & e : edges )
        if( !inCover[ e.first ] && !inCover[ e.second ] )   // edge still in the graph
        {
            inCover[ e.first ] = inCover[ e.second ] = true; // take both endpoints
            cover.push_back( e.first );
            cover.push_back( e.second );
        }
    return cover;
}
```

| | Greedy "most uncovered edges" | 2-approximation | Brute force |
|---|---|---|---|
| Kind | heuristic (no guarantee) | approximation (<= 2 x OPT, proved) | exact |
| Typical quality | usually better than 2-approx in practice | often worse than greedy, never worse than 2x | optimal |
| Time | O(V^2 + E) (or O((V+E) log V) with a heap) | O(V + E) | O(2^V (V + E)) |

### 6.4 Finding a minimum vertex cover by hand (trace-question technique)
1. Lower bound: find vertex-disjoint triangles / odd cycles / edges (each triangle needs 2, each extra disjoint edge needs 1).
2. Upper bound: find a cover of exactly that size (start from high-degree vertices and from the **neighbors of degree-1 vertices**).
3. If they match, you have proved it is minimum.

G1: triangle A-B-C needs 2 of {A, B, C}; the 4-cycle D-E-G-F-D needs 2 of {D, E, F, G}; these are disjoint, so OPT >= 4.
{A, B, E, F} covers everything, so **OPT = 4**. (All minimum covers: {A,B,E,F}, {A,C,D,G}, {B,C,D,G}, {B,C,E,F}.)

### 6.5 Vertex cover on trees (beyond the slides; a nice greedy/DP link)
On a **tree** the problem is easy:
- **Leaf rule (greedy that IS optimal):** the edge from a leaf to its parent must be covered; taking the **parent** instead of the
  leaf is never worse (the parent covers that edge plus others). Repeatedly take the parent of a leaf, delete both and their edges. O(V).
  Spider: leaves D, E, F force A, B, C, and X's edges are then covered: {A, B, C} (optimal, while the degree greedy got 4).
- **DP (Chapter 10 style):** root the tree; for each vertex v (children first, i.e. post-order):
  `in[v] = 1 + sum over children c of min(in[c], out[c])` (v in the cover; children free),
  `out[v] = sum over children c of in[c]` (v not in the cover: every child must be). Answer = min(in[root], out[root]). O(V).
  Spider rooted at X: leaves in = 1, out = 0; A, B, C: in = 1 + 0 = 1, out = 1; X: in = 1 + 3 = 4, out = 1 + 1 + 1 = **3**.

### 6.6 Independent set and clique (Exercise 9.54; beyond the slides)
- **Independent set**: no two vertices adjacent. **S is a vertex cover  <=>  V - S is an independent set** (an edge with both ends
  outside S would be uncovered, and vice versa). So min vertex cover = |V| - max independent set.
- **Clique**: every two vertices adjacent. S is a clique in G <=> S is independent in the **complement** graph G' (edge iff not an edge of G)
  <=> V - S is a vertex cover of G'.
- **Reduction clique -> vertex cover (Exercise 9.54):** given (G, K), build the complement G' (O(V^2)) and ask "does G' have a vertex cover
  of size <= |V| - K?". Same answer, polynomial transform. Since clique is NP-complete and vertex cover is in NP, vertex cover is NP-complete.

---

## 7. Check yourself

1. Give the decision version of minimum vertex cover and say why it is in NP. 2. You want to show a new problem X is NP-complete.
   Which direction do you reduce? 3. Run the 2-approximation on the path A-B-C-D-E with edges in the order B-C, D-E, A-B, C-D.
4. Why can't the greedy heuristic be a 2-approximation? 5. Is "G has no Hamiltonian cycle" in NP? 6. Brute-force VC cost?

<details><summary>Answer</summary>

1. "Given G and K, is there a set of at most K vertices touching every edge?" Certificate = the set; check size and scan every edge: O(V + E), polynomial.
2. From a known NP-complete problem **to** X (and also show X is in NP).
3. B-C: take B, C. D-E: take D, E. A-B: covered (B). C-D: covered. Cover {B, C, D, E}, size 4 = 2 x OPT (OPT {B, D} = 2).
4. Counterexample construction (6.2): greedy can take 14 vertices when 6 suffice (ratio grows like ln n), so no constant factor holds.
5. Not known: there is no known short certificate for "no" (you would have to rule out every cycle).
6. 2^V subsets x O(V + E) check = O(2^V (V + E)) = O(2^V E) without isolated vertices.
</details>

---

## 8. What the exam asks (and how to answer)

| Likely question | Answer shape |
|---|---|
| Define P, NP, NP-complete, NP-hard | Use the vocabulary box; NP = **yes-answers verifiable in polynomial time**; NP-complete = in NP + everything in NP reduces to it. |
| Decision vs optimization | Yes/no with a bound K vs "find the best"; give the VC example. |
| "Is X in NP?" | Phrase as yes/no, name the certificate, describe the check, give its polynomial cost. |
| Reduction direction | Known NP-complete -> new problem; plus "new problem is in NP". |
| Halting problem | Undecidable; LOOP(LOOP) contradiction. |
| Minimum vertex cover of a small graph | Lower bound (triangles, disjoint edges) + a cover of that size. |
| Run the 2-approx / the greedy heuristic | Table: edge (or vertex + degrees) per step, cover after each step, final size. |
| Prove the 2-approx bound | Picked edges form a matching; OPT >= \|M\|; output = 2\|M\|. |
| Greedy is not optimal / not a 2-approx | Spider tree (4 vs 3); the k-block construction (14 vs 6). |
| Complexities | brute force O(2^V (V+E)); 2-approx O(V+E); greedy O(V^2 + E). |

## Slides vs textbook (the slides win for the exam)

- **"NP-hard" vs "NP-complete":** the slides call TSP and vertex cover **NP-hard** (they mean the optimization problems); the textbook
  calls TSP **NP-complete** (its decision version "cost <= K"). Both are correct: decision versions are NP-complete, optimization versions
  NP-hard. On the exam say which version you mean.
- **TSP** is replaced by **vertex cover** this semester; the last 5 slides of Graph Algorithms 2 (Nearest Neighbor, Greedy TSP) are out.
- The textbook doesn't cover vertex cover except Exercise 9.54 (clique -> vertex cover); the slides' algorithms (greedy heuristic, 2-approximation) are the exam material.
