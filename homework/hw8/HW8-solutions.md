# CSCI 335 — Homework 8 solutions (Chapter 9, Weiss 4th ed.)

Due Tuesday, December 8. Algorithms and table formats follow the textbook exactly:
topological sort = queue version (Fig 9.7, status table like Fig 9.6); Dijkstra = table version
(Figs 9.21–9.27: one `known / d_v / p_v` table initially and after each vertex is declared known);
Prim = same table with `d_v` = weight of the cheapest edge to a known vertex (Figs 9.52–9.57);
Kruskal = single `Edge / Weight / Action` table (Fig 9.58), stopping once |V| − 1 edges are accepted.
`p_v = 0` means "no path vertex yet" and `∞` means not reached, exactly as in the book.

**Tie-break rules** (the textbook leaves them open): adjacency lists are in vertex order; among unknown
vertices with equal `d_v`, the first in vertex order is selected; a `d_v` is only changed when the new
value is *strictly* smaller (Fig 9.31: `if (v.dist + cvw < w.dist)`); Kruskal processes equal-weight edges
in vertex order of their endpoints (as in Fig 9.58). Where one of these rules actually decided something,
it is pointed out below.

---

## The graphs (edge lists read from the figures, so the reader can check them)

**Figure 9.81** (directed; used in 9.1): s→A (1), s→D (4), s→G (6), A→B (2), A→E (2), B→C (2), C→t (4), D→A (3), D→E (3), E→C (2), E→F (3), E→I (3), F→C (1), F→t (3), G→D (2), G→E (1), G→H (6), H→E (2), H→I (6), I→F (1), I→t (4)

**Figure 9.82** (directed; used in 9.5): A→B (5), A→C (3), B→C (2), B→E (3), B→G (1), C→D (7), C→E (7), D→A (2), D→F (6), E→D (2), E→F (1), G→E (1)

**Figure 9.84** (undirected; used in 9.15): A–B (3), A–D (4), A–E (4), B–C (10), B–E (2), B–F (3), C–F (6), C–G (1), D–E (5), D–H (6), E–F (11), E–H (2), E–I (1), F–G (2), F–I (3), F–J (11), G–J (8), H–I (4), I–J (7)

---

## 1) Exercise 9.1 — topological ordering of Figure 9.81

**Answer:  s, G, D, H, A, B, E, I, F, C, t**

Every edge goes from an earlier vertex to a later one in this list. Topological orderings are not
unique (e.g. s, G, D, A, B, H, E, I, F, C, t is also valid); this is the one produced by the textbook's
queue algorithm (Fig 9.7), with adjacency lists in vertex order. (Optional supporting work in the style of
Fig 9.6 — "Indegree Before Dequeue #":)

| Vertex | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| s | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| B | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| C | 3 | 3 | 3 | 3 | 3 | 3 | 2 | 1 | 1 | 0 | 0 |
| D | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| E | 4 | 4 | 3 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| F | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 0 | 0 | 0 |
| G | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| I | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| t | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2 | 1 | 0 |
| **Enqueue** | s | G | D, H | A |  | B, E |  | I | F | C | t |
| **Dequeue** | s | G | D | H | A | B | E | I | F | C | t |

The only place the adjacency order mattered: when G is dequeued, both D and H drop to indegree 0 at the same
time; they are enqueued in adjacency-list (vertex) order D, H, so D comes out before H.

---

## 2) Exercise 9.5a — shortest (weighted) paths from A in Figure 9.82 (Dijkstra)

Vertices are declared known in the order **A, C, B, G, E, F, D**.
No ties occurred (every selection had a unique smallest `d_v`, and no update produced an equal value).

**Initial configuration**

| v | known | d_v | p_v |
|---|---|---|---|
| A | F | 0 | 0 |
| B | F | ∞ | 0 |
| C | F | ∞ | 0 |
| D | F | ∞ | 0 |
| E | F | ∞ | 0 |
| F | F | ∞ | 0 |
| G | F | ∞ | 0 |

**After A is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | F | 5 | A |
| C | F | 3 | A |
| D | F | ∞ | 0 |
| E | F | ∞ | 0 |
| F | F | ∞ | 0 |
| G | F | ∞ | 0 |

**After C is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | F | 5 | A |
| C | T | 3 | A |
| D | F | 10 | C |
| E | F | 10 | C |
| F | F | ∞ | 0 |
| G | F | ∞ | 0 |

**After B is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 5 | A |
| C | T | 3 | A |
| D | F | 10 | C |
| E | F | 8 | B |
| F | F | ∞ | 0 |
| G | F | 6 | B |

**After G is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 5 | A |
| C | T | 3 | A |
| D | F | 10 | C |
| E | F | 7 | G |
| F | F | ∞ | 0 |
| G | T | 6 | B |

**After E is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 5 | A |
| C | T | 3 | A |
| D | F | 9 | E |
| E | T | 7 | G |
| F | F | 8 | E |
| G | T | 6 | B |

**After F is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 5 | A |
| C | T | 3 | A |
| D | F | 9 | E |
| E | T | 7 | G |
| F | T | 8 | E |
| G | T | 6 | B |

**After D is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 5 | A |
| C | T | 3 | A |
| D | T | 9 | E |
| E | T | 7 | G |
| F | T | 8 | E |
| G | T | 6 | B |


What happened at each step:
- A known: B = 0 + 5 = 5, C = 0 + 3 = 3 (both from A).
- C (3) known: D = 3 + 7 = 10, E = 3 + 7 = 10 (from C).
- B (5) known: C already known; E improves 10 → 5 + 3 = 8 (p = B); G = 5 + 1 = 6 (p = B).
- G (6) known: E improves 8 → 6 + 1 = 7 (p = G).
- E (7) known: D improves 10 → 7 + 2 = 9 (p = E); F = 7 + 1 = 8 (p = E).
- F (8) known: F has no outgoing edges.
- D (9) known: A already known; F: 9 + 6 = 15 > 8, no change. Done.

**Final shortest paths from A** (read the `p_v` column backwards):

| v | shortest distance from A | path |
|---|---|---|
| A | 0 | A |
| B | 5 | A → B |
| C | 3 | A → C |
| D | 9 | A → B → G → E → D |
| E | 7 | A → B → G → E |
| F | 8 | A → B → G → E → F |
| G | 6 | A → B → G |

---

## 3) Exercise 9.7a — Dijkstra gives a wrong answer with a negative edge (no negative cycle)

Directed graph, start A: **A→B (2), A→C (4), B→D (1), C→B (−3)**. It has no cycles at all, so certainly
no negative-cost cycle.

Dijkstra (textbook version: once a vertex is known it is never changed):

**Initial configuration**

| v | known | d_v | p_v |
|---|---|---|---|
| A | F | 0 | 0 |
| B | F | ∞ | 0 |
| C | F | ∞ | 0 |
| D | F | ∞ | 0 |

**After A is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | F | 2 | A |
| C | F | 4 | A |
| D | F | ∞ | 0 |

**After B is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 2 | A |
| C | F | 4 | A |
| D | F | 3 | B |

**After D is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 2 | A |
| C | F | 4 | A |
| D | T | 3 | B |

**After C is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 2 | A |
| C | T | 4 | A |
| D | T | 3 | B |


- A known: B = 2, C = 4.
- B has the smallest `d_v` (2), so B is declared **known** with d = 2; it sets D = 2 + 1 = 3.
- D (3) is declared known.
- C (4) is declared known last. The edge C→B would give B the cost 4 + (−3) = 1 < 2, but B is already
  known, so the algorithm does not change it (and even if it did, D was already finalised from the old value).

| vertex | Dijkstra's answer | correct shortest distance | correct path |
|---|---|---|---|
| B | 2 (A→B) | **1** | A → C → B (4 − 3) |
| D | 3 (A→B→D) | **2** | A → C → B → D (4 − 3 + 1) |

Why it fails: Dijkstra's correctness proof assumes that once the unknown vertex with the smallest `d_v`
is chosen, no later path can be cheaper, because extending a path can only add cost. A negative edge
breaks that: the path through C (cost 4 so far) later becomes cheaper (1) than the value 2 already
declared final for B.

---

## 4) Exercise 9.15a — minimum spanning tree of Figure 9.84

### Prim's algorithm (start at A)

Vertices are declared known in the order **A, B, E, I, H, F, G, C, D, J**.

**Initial configuration**

| v | known | d_v | p_v |
|---|---|---|---|
| A | F | 0 | 0 |
| B | F | ∞ | 0 |
| C | F | ∞ | 0 |
| D | F | ∞ | 0 |
| E | F | ∞ | 0 |
| F | F | ∞ | 0 |
| G | F | ∞ | 0 |
| H | F | ∞ | 0 |
| I | F | ∞ | 0 |
| J | F | ∞ | 0 |

**After A is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | F | 3 | A |
| C | F | ∞ | 0 |
| D | F | 4 | A |
| E | F | 4 | A |
| F | F | ∞ | 0 |
| G | F | ∞ | 0 |
| H | F | ∞ | 0 |
| I | F | ∞ | 0 |
| J | F | ∞ | 0 |

**After B is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 3 | A |
| C | F | 10 | B |
| D | F | 4 | A |
| E | F | 2 | B |
| F | F | 3 | B |
| G | F | ∞ | 0 |
| H | F | ∞ | 0 |
| I | F | ∞ | 0 |
| J | F | ∞ | 0 |

**After E is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 3 | A |
| C | F | 10 | B |
| D | F | 4 | A |
| E | T | 2 | B |
| F | F | 3 | B |
| G | F | ∞ | 0 |
| H | F | 2 | E |
| I | F | 1 | E |
| J | F | ∞ | 0 |

**After I is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 3 | A |
| C | F | 10 | B |
| D | F | 4 | A |
| E | T | 2 | B |
| F | F | 3 | B |
| G | F | ∞ | 0 |
| H | F | 2 | E |
| I | T | 1 | E |
| J | F | 7 | I |

**After H is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 3 | A |
| C | F | 10 | B |
| D | F | 4 | A |
| E | T | 2 | B |
| F | F | 3 | B |
| G | F | ∞ | 0 |
| H | T | 2 | E |
| I | T | 1 | E |
| J | F | 7 | I |

**After F is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 3 | A |
| C | F | 6 | F |
| D | F | 4 | A |
| E | T | 2 | B |
| F | T | 3 | B |
| G | F | 2 | F |
| H | T | 2 | E |
| I | T | 1 | E |
| J | F | 7 | I |

**After G is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 3 | A |
| C | F | 1 | G |
| D | F | 4 | A |
| E | T | 2 | B |
| F | T | 3 | B |
| G | T | 2 | F |
| H | T | 2 | E |
| I | T | 1 | E |
| J | F | 7 | I |

**After C is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 3 | A |
| C | T | 1 | G |
| D | F | 4 | A |
| E | T | 2 | B |
| F | T | 3 | B |
| G | T | 2 | F |
| H | T | 2 | E |
| I | T | 1 | E |
| J | F | 7 | I |

**After D is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 3 | A |
| C | T | 1 | G |
| D | T | 4 | A |
| E | T | 2 | B |
| F | T | 3 | B |
| G | T | 2 | F |
| H | T | 2 | E |
| I | T | 1 | E |
| J | F | 7 | I |

**After J is declared known**

| v | known | d_v | p_v |
|---|---|---|---|
| A | T | 0 | 0 |
| B | T | 3 | A |
| C | T | 1 | G |
| D | T | 4 | A |
| E | T | 2 | B |
| F | T | 3 | B |
| G | T | 2 | F |
| H | T | 2 | E |
| I | T | 1 | E |
| J | T | 7 | I |


Notes on the steps:
- A known: B = 3, D = 4, E = 4.
- B (3) known: C = 10, E improves 4 → 2 (p = B), F = 3.
- E (2) known: D stays 4 (edge D–E is 5), F stays 3 (E–F is 11), H = 2, I = 1.
- I (1) known: F: edge I–F has cost 3, **equal** to F's current `d_v` = 3 → not strictly smaller, so F
  keeps p = B (tie rule: strict `<`); H stays 2 (H–I is 4); J = 7.
- H (2) known: D stays 4 (D–H is 6).
- F (3) known: C improves 10 → 6, G = 2; J stays 7 (F–J is 11).
- G (2) known: C improves 6 → 1; J stays 7 (G–J is 8).
- C (1), then D (4), then J (7) are declared known; nothing else changes.

No two unknown vertices were ever tied for the smallest `d_v`, so the selection order needed no tie-break.

**Edges of the tree** (read from the final table, as on p.417): (B, A), (C, G), (D, A), (E, B), (F, B), (G, F), (H, E), (I, E), (J, I).
**Total cost = 3 + 1 + 4 + 2 + 3 + 2 + 2 + 1 + 7 = 25.**

### Kruskal's algorithm

Edges in order of weight (equal weights taken in vertex order of the endpoints); the algorithm stops as soon
as |V| − 1 = 9 edges have been accepted, so the edges after (I, J) — (G, J) 8, (B, C) 10, (E, F) 11, (F, J) 11 —
are never examined.

| Edge | Weight | Action |
|---|---|---|
| (C, G) | 1 | Accepted |
| (E, I) | 1 | Accepted |
| (B, E) | 2 | Accepted |
| (E, H) | 2 | Accepted |
| (F, G) | 2 | Accepted |
| (A, B) | 3 | Accepted |
| (B, F) | 3 | Accepted |
| (F, I) | 3 | Rejected |
| (A, D) | 4 | Accepted |
| (A, E) | 4 | Rejected |
| (H, I) | 4 | Rejected |
| (D, E) | 5 | Rejected |
| (C, F) | 6 | Rejected |
| (D, H) | 6 | Rejected |
| (I, J) | 7 | Accepted |

Why each rejection: (F, I) — F and I are already connected via F–B–E–I; (A, E) — via A–B–E;
(H, I) — via H–E–I; (D, E) — via D–A–B–E; (C, F) — via C–G–F; (D, H) — via D–A–B–E–H.

**Accepted edges:** (C, G), (E, I), (B, E), (E, H), (F, G), (A, B), (B, F), (A, D), (I, J).
**Total cost = 1 + 1 + 2 + 2 + 2 + 3 + 3 + 4 + 7 = 25.**

Both algorithms give the same tree here (cost 25).

Tie note: the tie that matters is the weight-3 group (A, B), (B, F), (F, I). (B, F) was taken before (F, I)
by the vertex-order rule; with the opposite order, (F, I) would be accepted and (B, F) rejected — a different
tree with the same cost 25. (This is exactly why the answer to 9.15b, not assigned, is "no, the MST is not
unique": there are exactly 2 minimum spanning trees.) The other equal-weight groups do not change the result.

---

## 5) Floyd–Warshall Θ(|V|³) vs Johnson O(|V|² log |V| + |V||E|)

"Size n" = n vertices, so |V| = n. In every case Floyd–Warshall costs Θ(n³) no matter how many edges there
are; for Johnson we substitute |E| in terms of n.

**a) Each vertex has about 20 neighbors.** |E| ≈ 20n (counting each edge once if undirected: ≈ 10n) = Θ(n).
Johnson: O(n² log n + n · 20n) = O(n² log n + 20n²) = **O(n² log n)**.
Since n² log n / n³ = log n / n → 0, Johnson is asymptotically faster (by a factor of about n / log n).
**Best: Johnson's algorithm** (sparse graph).

**b) Each vertex is a neighbor of 10% of all vertices.** |E| ≈ 0.1n · n = 0.1n² = Θ(n²) (a dense graph).
Johnson: O(n² log n + n · 0.1n²) = O(n² log n + 0.1n³) = **O(n³)** — the same order as Floyd–Warshall's Θ(n³).
So asymptotically neither wins: it is a tie in big-O, and the choice comes down to constants and
practicality, which favor **Floyd–Warshall**: it is three nested loops over an n × n array with one
addition and one comparison in the body (tiny constant, no extra data structures), while Johnson must run
Bellman–Ford (itself O(|V||E|) = 0.1n³), reweight every edge, and then run Dijkstra n times with a priority
queue. Moreover, Johnson's stated bound O(V² log V + VE) assumes Fibonacci heaps (which have large constants);
with ordinary binary heaps each Dijkstra is O(|E| log |V|), making Johnson O(n · 0.1n² · log n) =
O(n³ log n), which is *worse* than Floyd–Warshall. **Best: Floyd–Warshall** (same Θ(n³) order, simpler and
faster in practice for dense graphs).

**c) Each vertex has √n neighbors.** |E| ≈ n · √n = n^1.5.
Johnson: O(n² log n + n · n^1.5) = O(n² log n + n^2.5) = **O(n^2.5)**, because log n grows more slowly than
√n, so n² log n = o(n^2.5). Compared with Floyd–Warshall's Θ(n³), n^2.5 / n³ = 1/√n → 0, so Johnson is
asymptotically faster by a factor of about √n. **Best: Johnson's algorithm.**
