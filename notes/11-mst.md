# 11 - Minimum Spanning Trees: Prim and Kruskal (Textbook 9.5; "Minimum Spanning Trees" + "Graph Algorithms Analysis" slides; HW8 Q4)

> **For the final (Dec 17).** The professor's sample **trace** question for the final is: *"Given the following graph, draw out the partial
> minimum spanning tree as it would be after each step of Prim's algorithm"* - answer: "From textbook p. 415" (Fig 9.51). So expect a **Prim trace**
> (partial tree after each step and/or the known/dv/pv tables of pp. 415-417) and a **Kruskal trace** (the single edge table of p. 417, Fig 9.58) -
> exactly HW8 Q4 (Exercise 9.15a). Also: **why Prim is O(|V|^2) without heaps and O(|E| log |V|) with heaps** (slides ask this verbatim),
> Kruskal O(|E| log |E|) = O(|E| log |V|), when each is better, MST definition/uniqueness, **coding** Prim with `priority_queue` / Kruskal with
> `sort` + union/find, and design questions (cheapest network).

**Conventions (textbook-exact):**

| Item | Rule |
|---|---|
| Graph | **undirected**, **connected**, weighted. In code, every edge goes in **both** adjacency lists. |
| Prim table | same as Dijkstra: v, known, dv, pv. Start vertex dv = 0. **dv = weight of the shortest edge connecting v to a known vertex.** |
| Prim update | after v is declared known, for each **unknown** w adjacent to v: **dw = min(dw, cw,v)** (strict `<` to change pw). NOT dv + cw,v. |
| Prim answer | edges (pv, v) for every v except the start; total = Σ dv. "Partial MST after each step" = the edges added so far (Fig 9.51). |
| Kruskal table | Fig 9.58: Edge, Weight, Action (Accepted / Rejected), edges in nondecreasing weight order; stop when |V| - 1 edges are accepted. |
| Ties | textbook: "arbitrarily breaking a tie" (it takes v2 before v3). Our questions: alphabetically first vertex; equal-weight edges in alphabetical order (as Fig 9.58 lists (v1,v4) before (v6,v7)). Ties can change *which* MST you get, never its cost. |

---

## 1. What an MST is (9.5; slides)

A **spanning tree** of an undirected graph G is a subgraph that is a **tree** (connected, no cycles) and includes **all** vertices of G. A **minimum spanning tree** is a spanning tree with the smallest possible total edge weight ("a subset of the edges of a connected, edge-weighted undirected graph that connects all the vertices together, without any cycles and with the minimum possible total edge weight").

**Worked example (Fig 9.50)** - the graph used for every example in 9.5 and in the slides:

```
Graph G (undirected)                       Its minimum spanning tree (cost 16)
              2                                          2
        v1 ------- v2                              v1 ------- v2
      /    \      /    \                                \
    4/     1\   3/      \10                             1\
    /        \  /        \                                 \
  v3 ---2---- v4 ---7---- v5                    v3 ---2---- v4          v5
    \        /  \        /                                    \        /
    5\     8/    \4    6/                                     \4    6/
      \    /      \    /                                        \    /
        v6 ---1--- v7                                    v6 ---1--- v7
```
(Edges: `v1-v2:2, v1-v3:4, v1-v4:1, v2-v4:3, v2-v5:10, v3-v4:2, v3-v6:5, v4-v5:7, v4-v6:8, v4-v7:4, v5-v7:6, v6-v7:1`.)

Facts:
- An MST has exactly **|V| - 1** edges (here 6). It is a *tree* (acyclic), *spanning* (covers every vertex), *minimum* (cheapest).
- An MST exists **iff G is connected** (disconnected -> a minimum spanning *forest*).
- If all edge weights are **distinct**, the MST is **unique**. With equal weights there may be several MSTs of the same cost (slides). Fig 9.50's MST "happens to be unique, but this is unusual".
- Defined for **undirected** graphs: for directed graphs the problem "makes sense ... but appears to be more difficult".
- Applications: wiring a house with minimum cable; network design (computer, telephone, transport, water, electrical grids - the original application); cluster analysis; as a subroutine (e.g. the Christofides TSP approximation).

**Why greed works (textbook).** For any spanning tree T, adding an edge e not in T creates a cycle; removing any edge of that cycle gives a spanning tree again, cheaper if e was cheaper than the removed edge. If each edge we add is the **minimum-cost edge that avoids creating a cycle**, the tree cannot be improved: any replacement edge would cost at least as much as an edge already in the tree. Both algorithms are greedy; they differ in **how the next minimum edge is selected**. Both are optimal, provable by contradiction ("assuming a lower-weight MST exists, we contradict the original algorithm" - slides).

---

## 2. Prim's algorithm (9.5.1)

Grow **one tree** from a root. At each stage, add the cheapest edge (u, v) with u in the tree and v not in the tree - and with it the vertex v.

### 2.1 Worked example: Fig 9.50 from v1 - the partial tree after each step (Fig 9.51, the professor's sample question)

| step | vertex added | edge added | tree edges after this step |
|---|---|---|---|
| 0 | v1 (start) | - | (none) |
| 1 | v4 | (v1, v4) weight 1 | (v1,v4) |
| 2 | v2 | (v1, v2) weight 2 | (v1,v4), (v1,v2) |
| 3 | v3 | (v4, v3) weight 2 | (v1,v4), (v1,v2), (v4,v3) |
| 4 | v7 | (v4, v7) weight 4 | (v1,v4), (v1,v2), (v4,v3), (v4,v7) |
| 5 | v6 | (v7, v6) weight 1 | (v1,v4), (v1,v2), (v4,v3), (v4,v7), (v7,v6) |
| 6 | v5 | (v7, v5) weight 6 | (v1,v4), (v1,v2), (v4,v3), (v4,v7), (v7,v6), (v7,v5) |

```
after step 1   after step 2       after step 3          after step 4          after step 5          after step 6
  v1             v1 -2- v2          v1 -2- v2             v1 -2- v2             v1 -2- v2             v1 -2- v2
    \1             \1                 \1                    \1                    \1                    \1
     v4             v4         v3 -2- v4             v3 -2- v4             v3 -2- v4             v3 -2- v4
                                                            \4                    \4                    \4
                                                             v7            v6 -1- v7            v6 -1- v7 -6- v5
```

### 2.2 The tables (Figs 9.52-9.57)

```
Initial configuration        After v1 is declared known   After v4 is declared known   After v2 is declared known
v   known  dv  pv            v   known  dv  pv            v   known  dv  pv            v   known  dv  pv
v1  F      0   0             v1  T      0   0             v1  T      0   0             v1  T      0   0
v2  F      ∞   0             v2  F      2   v1            v2  F      2   v1            v2  T      2   v1
v3  F      ∞   0             v3  F      4   v1            v3  F      2   v4            v3  F      2   v4
v4  F      ∞   0             v4  F      1   v1            v4  T      1   v1            v4  T      1   v1
v5  F      ∞   0             v5  F      ∞   0             v5  F      7   v4            v5  F      7   v4
v6  F      ∞   0             v6  F      ∞   0             v6  F      8   v4            v6  F      8   v4
v7  F      ∞   0             v7  F      ∞   0             v7  F      4   v4            v7  F      4   v4

After v3 is declared known   After v7 is declared known   After v6 is declared known   After v5 is declared known
v   known  dv  pv            v   known  dv  pv            v   known  dv  pv            v   known  dv  pv
v1  T      0   0             v1  T      0   0             v1  T      0   0             v1  T      0   0
v2  T      2   v1            v2  T      2   v1            v2  T      2   v1            v2  T      2   v1
v3  T      2   v4            v3  T      2   v4            v3  T      2   v4            v3  T      2   v4
v4  T      1   v1            v4  T      1   v1            v4  T      1   v1            v4  T      1   v1
v5  F      7   v4            v5  F      6   v7            v5  F      6   v7            v5  T      6   v7
v6  F      5   v3            v6  F      1   v7            v6  T      1   v7            v6  T      1   v7
v7  F      4   v4            v7  T      4   v4            v7  T      4   v4            v7  T      4   v4
```

- After **v1**: v2 = 2, v3 = 4, v4 = 1 (the edge weights from v1).
- After **v4**: every vertex is adjacent to v4. v1 is known (skip). v2 stays 2 (edge v4-v2 is 3 > 2). v3 = min(4, 2) = 2, v5 = 7, v6 = 8, v7 = 4.
- **v2** and **v3** tie at 2 (v2 first). v2 changes nothing (v5 via v2 = 10 > 7). v3: v6 = min(8, 5) = 5.
- After **v7** (4): v6 = min(5, 1) = 1, v5 = min(7, 6) = 6.
- Then **v6** (1), then **v5** (6).
- Read the tree from the final table: (v2, v1), (v3, v4), (v4, v1), (v5, v7), (v6, v7), (v7, v4); **total cost = Σ dv = 0+2+2+1+6+1+4 = 16**.

Compare with Dijkstra on the "same" shape (note 10): Dijkstra's dv is a **path length** (v6 = 6 via v1-v4-v7-v6); Prim's dv is a **single edge** (v6 = 1 via the edge v7-v6).

### 2.3 Second example (bank `mst-003`)

Edges `A-B:4, A-C:3, B-C:6, B-D:5, C-D:7, C-E:8, D-E:2, D-F:9, E-F:1, E-G:10, F-G:11` (all weights distinct):

```
Initial configuration       After A is declared known   After C is declared known   After B is declared known
v   known  dv  pv           v   known  dv  pv           v   known  dv  pv           v   known  dv  pv
A   F      0   0            A   T      0   0            A   T      0   0            A   T      0   0
B   F      ∞   0            B   F      4   A            B   F      4   A            B   T      4   A
C   F      ∞   0            C   F      3   A            C   T      3   A            C   T      3   A
D   F      ∞   0            D   F      ∞   0            D   F      7   C            D   F      5   B
E   F      ∞   0            E   F      ∞   0            E   F      8   C            E   F      8   C
F   F      ∞   0            F   F      ∞   0            F   F      ∞   0            F   F      ∞   0
G   F      ∞   0            G   F      ∞   0            G   F      ∞   0            G   F      ∞   0

After D is declared known   After E is declared known   After F is declared known   After G is declared known
v   known  dv  pv           v   known  dv  pv           v   known  dv  pv           v   known  dv  pv
A   T      0   0            A   T      0   0            A   T      0   0            A   T      0   0
B   T      4   A            B   T      4   A            B   T      4   A            B   T      4   A
C   T      3   A            C   T      3   A            C   T      3   A            C   T      3   A
D   T      5   B            D   T      5   B            D   T      5   B            D   T      5   B
E   F      2   D            E   T      2   D            E   T      2   D            E   T      2   D
F   F      9   D            F   F      1   E            F   T      1   E            F   T      1   E
G   F      ∞   0            G   F      10  E            G   F      10  E            G   T      10  E
```

Edges added in order: (A,C) 3, (A,B) 4, (B,D) 5, (D,E) 2, (E,F) 1, (E,G) 10 - total 25. Prim adds edges in **tree-growing order**, not weight order.

### 2.4 The rule and its cost

Implementation "virtually identical to that of Dijkstra's algorithm" - same table, same selection, only the update changes:

```
after v is declared known:
    for each unknown w adjacent to v:
        if (c(v,w) < w.dist) { w.dist = c(v,w); w.path = v; }     // Dijkstra: v.dist + c(v,w)
```

- **Without heaps (update table): O(|V|^2).** |V| stages; each finds the minimum unknown dv by scanning the table, O(|V|); the updates are O(1) each and O(|E|) in total (each edge examined from both ends). O(|V|^2 + |E|) = O(|V|^2). **Optimal for dense graphs** (linear in |E| when |E| = Θ(|V|^2)); works with an adjacency matrix.
- **With a binary heap: O(|E| log |V|).** deleteMin O(log |V|) per stage, decreaseKey (or a lazy push) O(log |V|) per update, at most O(|E|) updates: O((|V| + |E|) log |V|) = O(|E| log |V|) for a connected graph. **Good for sparse graphs.** Needs adjacency lists.
- (Fibonacci heap: O(|E| + |V| log |V|) - slides mention it; not covered.)

C++ with `priority_queue` (lazy deletion; tested in bank `mst-022`):

```cpp
int primMST(const vector<vector<pair<int,int>>>& adj, vector<int>& parent) {
    int n = adj.size();
    vector<int> dist(n, INT_MAX);
    vector<bool> known(n, false);
    parent.assign(n, -1);
    priority_queue<pair<int,int>, vector<pair<int,int>>, greater<pair<int,int>>> pq;
    int total = 0;
    dist[0] = 0;
    pq.push({0, 0});
    while (!pq.empty()) {
        int d = pq.top().first, v = pq.top().second;
        pq.pop();
        if (known[v]) continue;             // stale entry
        known[v] = true;
        total += d;
        for (const auto& e : adj[v]) {
            int w = e.first, cvw = e.second;
            if (!known[w] && cvw < dist[w]) {   // Prim: compare the EDGE weight
                dist[w] = cvw;
                parent[w] = v;
                pq.push({cvw, w});
            }
        }
    }
    return total;
}
```

---

## 3. Kruskal's algorithm (9.5.2)

"Continually select the edges in order of smallest weight and accept an edge if it does not cause a cycle." It maintains a **forest**: initially |V| one-vertex trees; each accepted edge merges two trees; at the end there is one tree, the MST. (Slides: like the Greedy TSP heuristic of the project - sort all edges, add the min-weight edge unless it creates a cycle.)

### 3.1 Worked example: Fig 9.50 (Fig 9.58, with the forest shown)

```
Edge      Weight  Action          Forest afterwards (extra column, not in Fig 9.58)
(v1, v4)  1       Accepted        {v1,v4} {v2} {v3} {v5} {v6} {v7}
(v6, v7)  1       Accepted        {v1,v4} {v2} {v3} {v5} {v6,v7}
(v1, v2)  2       Accepted        {v1,v2,v4} {v3} {v5} {v6,v7}
(v3, v4)  2       Accepted        {v1,v2,v3,v4} {v5} {v6,v7}
(v2, v4)  3       Rejected        {v1,v2,v3,v4} {v5} {v6,v7}
(v1, v3)  4       Rejected        {v1,v2,v3,v4} {v5} {v6,v7}
(v4, v7)  4       Accepted        {v1,v2,v3,v4,v6,v7} {v5}
(v3, v6)  5       Rejected        {v1,v2,v3,v4,v6,v7} {v5}
(v5, v7)  6       Accepted        {v1,v2,v3,v4,v5,v6,v7}
```

Fig 9.58 stops at (v5, v7): 6 = |V| - 1 edges are accepted, so (v4,v5) 7, (v4,v6) 8, (v2,v5) 10 are never examined. Same MST as Prim (cost 16).

Why each rejection: (v2,v4) - v2 and v4 already connected through v1; (v1,v3) - through v4; (v3,v6) - through v4 and v7.

### 3.2 Detecting cycles: union/find

Invariant: two vertices are in the **same set iff they are connected in the current spanning forest**. For edge (u, v): if find(u) == find(v) they are already connected and the edge would close a cycle: **reject**. Otherwise **accept** and union the two sets.

```cpp
vector<Edge> kruskal( vector<Edge> edges, int numVertices )      // Fig 9.60 (pseudocode)
{
    DisjSets ds{ numVertices };
    priority_queue pq{ edges };
    vector<Edge> mst;

    while( mst.size( ) != numVertices - 1 )
    {
        Edge e = pq.pop( );       // Edge e = (u, v)
        SetType uset = ds.find( e.getu( ) );
        SetType vset = ds.find( e.getv( ) );

        if( uset != vset )
        {
            // Accept the edge
            mst.push_back( e );
            ds.union( uset, vset );
        }
    }
    return mst;
}
```

A simple union/find you can write on the exam (parent array, -1 = root, path compression):

```cpp
int findSet(vector<int>& s, int x) {
    if (s[x] < 0) return x;
    return s[x] = findSet(s, s[x]);          // path compression
}
// in kruskal: sort(edges) by weight; for each edge: u = findSet(s, e.u), v = findSet(s, e.v);
//             if (u != v) { mst.push_back(e); s[v] = u; }  until mst.size() == n - 1
```

### 3.3 Cost

- **Order the edges:** sort, Θ(|E| log |E|); or (textbook's suggestion) **buildHeap in O(|E|)** then deleteMin per examined edge - "building a heap in linear time is a much better idea", because usually only a small fraction of the edges is examined before |V| - 1 are accepted (but all of them may be needed: e.g. add v8 joined only by (v5, v8) of cost 100).
- **Union/find:** two finds + at most one union per examined edge - nearly O(1) each with union by rank + path compression; never the bottleneck.
- **Total: O(|E| log |E|)**, dominated by the heap operations / sort. Since |E| = O(|V|^2), log |E| <= 2 log |V|, so this is **O(|E| log |V|)**. "In practice, the algorithm is much faster than this time bound would indicate."

---

## 4. Prim or Kruskal? MST or shortest-path tree?

| Graph | Best choice | Bound |
|---|---|---|
| Dense, |E| = Θ(|V|^2) (or adjacency matrix) | **Prim with an update table** | O(|V|^2) - linear in |E| |
| Sparse, |E| = O(|V|) | **Prim with a binary heap** or **Kruskal** | O(|E| log |V|) |
| Edges given as a list / already sorted | **Kruskal** | sort O(|E| log |E|), or ~O(|E|) if presorted |
| Graph not connected | Kruskal -> spanning forest; Prim only covers the start vertex's component | |

**MST is not the shortest-path tree.** Triangle `A-B:2, B-C:2, A-C:3`: MST = {A-B, B-C} (cost 4); Dijkstra from A gives {A-B, A-C} (dC = 3 < 4), total edge weight 5. The MST minimizes the **total weight of the tree**; the shortest-path tree minimizes **each vertex's distance from one source**. Prim's update is `min(dw, c(v,w))`, Dijkstra's is `min(dw, dv + c(v,w))`.

**Negative weights:** Prim and Kruskal both work (they only compare individual edges), unlike Dijkstra. Adding a constant to every weight does not change the MST (every spanning tree has |V| - 1 edges), unlike shortest paths.

**Uniqueness test (Exercise 9.15b):** for each non-tree edge, look at the cycle it closes with the tree; if some tree edge on that cycle has the **same** weight, swapping them gives another MST of the same cost.

**Check yourself**
1. Prim from A on `A-B:1, B-C:3, A-C:2, C-D:1`: order of vertices and total? 2. Kruskal on the same graph: which edge is rejected? 3. Why does Prim need every edge in both adjacency lists?

<details><summary>Answer</summary>

1. A (0); B via A-B 1; C via A-C 2 (B-C 3 is worse); D via C-D 1. Total 4.
2. Order: A-B 1, C-D 1, A-C 2 (accepted: joins {A,B} and {C,D}), then 3 = |V| - 1 edges: B-C 3 is **not even examined** (it would be rejected: same set).
3. The graph is undirected: when either endpoint becomes known, the edge must be seen from that endpoint's list.
</details>

---

## 5. Complexity summary

| Algorithm | Data structure | Time | Best for |
|---|---|---|---|
| Prim | update table (array of dv), list or matrix | **O(|V|^2)** | dense graphs |
| Prim | binary heap (decreaseKey or lazy insert), adjacency list | **O(|E| log |V|)** | sparse graphs |
| Prim | Fibonacci heap (not covered) | O(|E| + |V| log |V|) | |
| Kruskal | sort or heap of edges + union/find | **O(|E| log |E|) = O(|E| log |V|)** | sparse graphs, edge lists |
| Kruskal | edges already sorted | ~O(|E|) (union/find only) | |
| Union/find op | union by rank + path compression | nearly O(1) amortized | |

---

## 6. How it's graded / common mistakes

- **Using Dijkstra's update (dv + cv,w) in a Prim trace** - the most common error; Prim's dv is one edge weight.
- **"Partial MST after each step"** means the edges accumulated so far (Fig 9.51), one new edge per step, starting from the given vertex. Do not add edges in weight order in a Prim question (that is Kruskal).
- **Kruskal table:** list edges in nondecreasing weight order, mark Accepted/Rejected, stop after |V| - 1 accepted edges. Rejected = both endpoints already in the same tree (say why if asked).
- **Do not use "nearest neighbor from the last added vertex"** (TSP heuristic) - Prim takes the cheapest edge from **any** tree vertex.
- **Totals:** compute the MST cost and check it has |V| - 1 edges.
- **Analysis:** "Prim is O(|V|^2) without heaps because |V| stages each scan |V| table entries; O(|E| log |V|) with heaps because O(|E|) heap operations at O(log |V|)". Kruskal: sorting/heap dominates, O(|E| log |E|) = O(|E| log |V|) via log |E| <= 2 log |V|.
- **Undirected in code:** each edge in both lists (Prim); each edge once in the edge list (Kruskal).
- **Coding Kruskal:** an `Edge` struct with a comparison, `sort`, a union/find with a correct `find` (root when parent is itself / negative), stop at n - 1 edges and never index past the end of the edge vector.
- Claiming the MST must be unique, or that ties make it non-unique (they may or may not - use the cycle test).

---

## 7. What the exam asks

| Likely question | Answer shape |
|---|---|
| Prim trace (sample question; HW8 Q4) | Partial tree after each step + tables pp. 415-417; total cost. |
| Kruskal trace (HW8 Q4) | Single table: edge, weight, Accepted/Rejected (Fig 9.58); stop at |V| - 1. |
| "Why is Prim O(V^2) without heaps / O(E log V) with heaps?" | Section 2.4. |
| Kruskal complexity | O(E log E) = O(E log V); union/find nearly constant. |
| Short answer | Definition, |V| - 1 edges, connected/undirected, uniqueness, negative weights OK, MST vs shortest-path tree. |
| Coding | Prim with `priority_queue` (min-heap, lazy deletion); Kruskal with `sort` + union/find; cycle detection with union/find. |
| Design | Cheapest network connecting all sites -> MST; dense -> Prim table, sparse -> Kruskal/Prim heap; disconnected -> report. |

Practice: `bank/mst.json` (25 questions: 7 traces incl. the professor's sample and Ex 9.15, 4 coding, design/analysis, short answer, 1 proof). Check traces with `python tools/study.py graph prim fig9.50` / `graph kruskal fig9.50` (any graph: `"A-B:4, A-C:3, ..."`, `--start G`); drill with `study graph random --kind prim` / `--kind kruskal`.
