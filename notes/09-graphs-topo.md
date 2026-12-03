# 09 - Graphs: Definitions, Representation, Topological Sort, BFS/DFS (Textbook 9.1-9.2; "Graph Algorithms 1" + "Graph Algorithms Analysis" slides)

> **For the final (Dec 17).** Ch 9-10 are about half the exam, and **every** trace question is from Ch 9-10. From this note expect:
> (1) a **topological sort trace** in the Fig 9.6 table format (indegrees before each dequeue + Enqueue/Dequeue rows),
> (2) **short answers** on vocabulary (path length, simple path, cycle, DAG, strongly/weakly connected, dense/sparse) and on
> **adjacency matrix vs adjacency list**, (3) **complexity**: O(|E| + |V|) with lists vs O(|V|^2) with a matrix, and why,
> (4) **coding**: topological sort with an indegree vector + queue, BFS, connected components, cycle detection, (5) **design**: "courses with
> prerequisites", "friend groups". Scope: all of Ch 9 **except** 9.3.4, 9.3.6, 9.4, 9.6 (so DFS applications are out; DFS itself only as a basic traversal).

**Conventions (textbook-exact: a different "valid" variant is graded wrong):**

| Item | Rule |
|---|---|
| Size of a graph | |V| vertices, |E| edges; "linear time" for graphs means **O(|E| + |V|)** (textbook footnote). |
| Path length | number of **edges** (N - 1 for N vertices); a one-vertex path has length 0. |
| Topological sort | the **queue** version (Fig 9.7): compute indegrees, enqueue all indegree-0 vertices, dequeue v, decrement each neighbor, enqueue a neighbor **the moment** its indegree hits 0. Order = dequeue order. |
| Table format | Fig 9.6: one column per dequeue, showing indegrees **before** that dequeue; an Enqueue row and a Dequeue row. |
| Cycle | queue empties before all vertices are numbered (`counter != NUM_VERTICES`) -> `CycleFoundException`. |
| Ties | the algorithm does not fix an order among free vertices; our questions say "adjacency lists in alphabetical/numeric order" and initial vertices enqueued in that order. Fig 9.6 itself uses numeric order (v3 before v7). Any valid order earns credit only if it is what *the stated algorithm* produces. |
| Undirected graph in code | put every edge in **both** adjacency lists. |

---

## 1. Vocabulary from one picture (9.1)

Start with the textbook's running example (Fig 9.1/9.2/9.4 all use this shape). Directed, 7 vertices, 12 edges:

```
            v1 ---------> v2                 adjacency list
          /    \        /    \               v1: v2, v3, v4
         v      v      v      v              v2: v4, v5
      v3 <------- v4 <-------- v5            v3: v6
         \      /    \        /               v4: v3, v6, v7
          v    v      v      v               v5: v4, v7
            v6 <--------- v7                 v6: (empty)
                                             v7: v6
```
(Edge list: `v1>v2, v1>v3, v1>v4, v2>v4, v2>v5, v3>v6, v4>v3, v4>v6, v4>v7, v5>v4, v5>v7, v7>v6`; the arrowheads `v` and `<` show the direction.)

Read it with the definitions:

| Term | Definition (textbook) | In the example |
|---|---|---|
| graph G = (V, E) | set of vertices V and edges E; each edge is a pair (v, w) | V = {v1..v7}, |E| = 12 |
| directed / digraph | the pairs are **ordered** | yes: v1 -> v2 but not v2 -> v1 |
| adjacent | w is adjacent to v iff (v, w) ∈ E | v2 is adjacent to v1, not vice versa |
| weight / cost | optional third component of an edge | (none here; Fig 9.8 adds them) |
| path | sequence w1, ..., wN with (wi, wi+1) ∈ E | v1, v4, v7, v6 |
| **path length** | number of **edges** = N - 1 (a vertex alone: length 0) | v1, v4, v7, v6 has length 3 |
| loop | edge (v, v); graphs are usually loopless | none |
| simple path | all vertices distinct, **except first and last may be equal** | v1, v4, v7, v6 is simple |
| cycle (directed) | path of length >= 1 with w1 = wN | none - this graph is acyclic |
| cycle (undirected) | as above, but the **edges must be distinct** (u, v, u is *not* a cycle) | |
| DAG | directed acyclic graph | Fig 9.4 is a DAG |
| connected (undirected) | a path from every vertex to every other | |
| strongly connected (directed) | a path from every vertex to every other, **following directions** | no: nothing reaches v1 |
| weakly connected (directed) | not strongly connected, but the underlying undirected graph is connected | **yes** |
| complete graph | an edge between **every** pair of vertices: |V|(|V|-1)/2 undirected, |V|(|V|-1) directed | |
| indegree / outdegree | number of edges into / out of v | indeg(v4) = 3, outdeg(v4) = 3 |
| dense / sparse | dense: |E| = Θ(|V|^2); sparse: |E| much smaller, typically O(|V|) | |

Real-life models (textbook): airports (vertices) and nonstop flights (edges; weight = time/distance/cost; directed; we want it strongly connected); street intersections and streets (traffic flow; bottlenecks); course prerequisites (a DAG - section 3).

**Check yourself**
1. Directed graph `A>B, B>A`: is A, B, A a cycle? Same question for the undirected edge A-B. 2. Directed `A>B, C>B`: strongly or weakly connected? 3. Max edges of a simple undirected graph on 10 vertices?

<details><summary>Answer</summary>

1. Directed: **yes** (two different edges, length 2). Undirected: **no**, the same edge would be used twice.
2. Weakly connected (A cannot reach C; ignoring directions A-B-C is connected). 3. 10·9/2 = 45.
</details>

---

## 2. Representing a graph (9.1.1; slides "Adjacency Matrixes", "Adjacency List")

**Worked example first** (slides "Adjacency List for Weighted Graphs"): vertices 1..4, edges 1->2 (1), 1->3 (1), 2->3 (3), 3->4 (4), 4->1 (5).

```
Adjacency matrix (row = from, col = to;      Adjacency list
0 = no edge here, as in the slide)
     1  2  3  4                              1: (2,1) (3,1)
 1 [ 0  1  1  0 ]                            2: (3,3)
 2 [ 0  0  3  0 ]                            3: (4,4)
 3 [ 0  0  0  4 ]                            4: (1,5)
 4 [ 5  0  0  0 ]
```

- **Adjacency matrix:** `A[u][v]` = true / the weight, with a **sentinel** for "no edge" (∞ when looking for cheapest routes, -∞ or 0 for most expensive). Space **Θ(|V|^2)** no matter how few edges. Appropriate only for **dense** graphs.
- **Adjacency list:** for each vertex, a list of its adjacent vertices (with weights if weighted). Space **O(|E| + |V|)**, linear in the size of the graph. **The standard representation.** Undirected: each edge appears in **two** lists (space roughly doubles).
- Textbook's numbers: a Manhattan-like street map with 3,000 intersections, each on ~4 two-way streets: |E| ≈ 4|V| = 12,000, but a matrix needs 9,000,000 cells, almost all empty.
- C++ choices: `vector<vector<int>>` (vertices numbered 0..n-1), `vector<vector<pair<int,int>>>` for {neighbor, weight}, or `unordered_map<string, vector<pair<string,int>>>` when vertices are names (the textbook's "map from vertex name to adjacency list"; a `Vertex` object holding its own list avoids repeated map lookups).

### Cost of each operation (the table to memorize)

| Operation | Adjacency matrix | Adjacency list |
|---|---|---|
| Space | Θ(|V|^2) | Θ(|V| + |E|) |
| Initialize | Θ(|V|^2) | Θ(|V|) |
| Add edge | O(1) | O(1) |
| Is (u, v) an edge? | **O(1)** | O(outdeg(u)) |
| All neighbors of u | **Θ(|V|)** (whole row) | O(outdeg(u)) |
| Visit all edges | Θ(|V|^2) | Θ(|V| + |E|) |
| Remove edge | O(1) | O(outdeg(u)) |

**The key analysis fact** (slides "Checking all neighbors of each node"): "for each vertex, for each neighbor" is naively |V| × (|V| - 1) = O(|V|^2), but the total length of all adjacency lists is |E| (directed) or 2|E| (undirected), so with **lists** it is O(|V| + |E|). With a **matrix** you check every cell of every row, edge or not: Θ(|V|^2). "Any algorithm that can work on one representation can work on any representation" (slides) - but the complexity may change.

**Check yourself**
1. Space of each representation for |V| = 1,000, |E| = 3,000? 2. Which representation answers "is there a flight from JFK to LAX?" fastest? 3. Why does an undirected list use about 2|E| entries?

<details><summary>Answer</summary>

1. Matrix 1,000,000 cells; list 1,000 heads + 3,000 entries = 4,000. 2. Matrix, O(1) (the list needs a scan of JFK's list). 3. Every edge {u, v} is stored in u's list and in v's list.
</details>

---

## 3. Topological sort (9.2; slides "Topological Sort", "Kahn's Algorithm")

A **topological ordering** of a directed graph: if there is a path from vi to vj, then vj appears **after** vi. Edges = "must come before" (course prerequisites, job scheduling). Possible **iff the graph is a DAG** (on a cycle, v must precede w and w must precede v). **Not unique**: Fig 9.4 has v1, v2, v5, v4, v3, v7, v6 and v1, v2, v5, v4, v7, v3, v6.

### Worked example: Fig 9.4 -> Fig 9.6

Edges `v1>v2, v1>v3, v1>v4, v2>v4, v2>v5, v3>v6, v4>v3, v4>v6, v4>v7, v5>v4, v5>v7, v7>v6`. Indegree = number of edges **into** a vertex: v1 0, v2 1, v3 2, v4 3, v5 1, v6 3, v7 2.

```
         Indegree before dequeue #
Vertex   1       2       3       4       5       6       7
v1       0       0       0       0       0       0       0
v2       1       0       0       0       0       0       0
v3       2       1       1       1       0       0       0
v4       3       2       1       0       0       0       0
v5       1       1       0       0       0       0       0
v6       3       3       3       3       2       1       0
v7       2       2       2       1       0       0       0
Enqueue  v1      v2      v5      v4      v3, v7          v6
Dequeue  v1      v2      v5      v4      v3      v7      v6
```

How to fill it, column by column:
1. Column 1 = the initial indegrees. Enqueue every vertex with indegree 0 (v1). **Dequeue v1.**
2. Decrement v1's neighbors v2, v3, v4 -> 0, 1, 2. v2 hit 0 -> enqueue v2 (that is column 2's Enqueue entry). Column 2 = indegrees now. **Dequeue v2.**
3. v2's neighbors v4 (2 -> 1), v5 (1 -> 0, enqueue v5). Column 3. Dequeue v5.
4. v5: v4 (1 -> 0, enqueue), v7 (2 -> 1). Column 4. Dequeue v4.
5. v4: v3 (1 -> 0), v6 (3 -> 2), v7 (1 -> 0): **two** vertices enqueued, v3 then v7 (adjacency order). Column 5. Dequeue v3.
6. v3: v6 (2 -> 1). Nothing enqueued (blank entry in column 6). Dequeue v7. v7: v6 (1 -> 0) -> enqueue v6. Column 7. Dequeue v6. Queue empty, 7 vertices numbered: done.

**Answer: v1, v2, v5, v4, v3, v7, v6** (the dequeue row).

A second worked example, letters (bank `graphs-002`), edges `D>A, D>F, A>C, F>C, F>B, C>E, B>E, B>G, E>H, G>H`:

```
         Indegree before dequeue #
Vertex   1     2     3     4     5     6     7     8
A        1     0     0     0     0     0     0     0
B        1     1     1     0     0     0     0     0
C        2     2     1     0     0     0     0     0
D        0     0     0     0     0     0     0     0
E        2     2     2     2     1     0     0     0
F        1     0     0     0     0     0     0     0
G        1     1     1     1     0     0     0     0
H        2     2     2     2     2     2     1     0
Enqueue  D     A, F        B, C  G     E           H
Dequeue  D     A     F     B     C     G     E     H
```

### The rule (textbook code)

```cpp
void Graph::topsort( )                         // Fig 9.7 (pseudocode)
{
    Queue<Vertex> q;
    int counter = 0;

    q.makeEmpty( );
    for each Vertex v
        if( v.indegree == 0 )
            q.enqueue( v );

    while( !q.isEmpty( ) )
    {
        Vertex v = q.dequeue( );
        v.topNum = ++counter; // Assign next number

        for each Vertex w adjacent to v
            if( --w.indegree == 0 )
                q.enqueue( w );
    }

    if( counter != NUM_VERTICES )
        throw CycleFoundException{ };
}
```

Indegrees are computed beforehand with `for each v: for each w adjacent to v: w.indegree++` - also O(|E| + |V|) "even though there are nested loops".

**Running time O(|E| + |V|)** with adjacency lists: each vertex is enqueued/dequeued at most once (O(|V|)); the body of the inner loop runs once per edge (O(|E|)); computing indegrees is O(|E| + |V|). With a matrix: O(|V|^2).

The slides' **Kahn's algorithm** (set S of indegree-0 nodes, "remove edge e from the graph", error if edges remain) is the same algorithm; "if we implement S as a queue" it is exactly Fig 9.7. Use the textbook version (indegree counters, no edge removal) on the exam.

### The simple version (Fig 9.5) - O(|V|^2)

```cpp
void Graph::topsort( )                         // Fig 9.5
{
    for( int counter = 0; counter < NUM_VERTICES; counter++ )
    {
        Vertex v = findNewVertexOfIndegreeZero( );   // sequential scan: O(|V|)
        if( v == NOT_A_VERTEX )
            throw CycleFoundException{ };
        v.topNum = counter;
        for each Vertex w adjacent to v
            w.indegree--;
    }
}
```
|V| scans × O(|V|) = **O(|V|^2)**, even for sparse graphs (each scan starts over and passes the already-numbered vertices). The fix is the "box" of indegree-0 vertices (a queue or a stack), giving O(|E| + |V|). On graph `B>A, B>E, C>A, C>D, A>F, D>F, E>F, D>G, F>G` the scan picks the alphabetically first free vertex each round and gives B, C, A, D, E, F, G, while the queue gives B, C, E, A, D, F, G - both valid (bank `graphs-003`).

### Cycle detection (worked example)

Edges `A>B, A>E, B>C, C>D, D>B, E>F, F>D` (B -> C -> D -> B is a cycle):

```
         Indegree before dequeue #
Vertex   1     2     3
A        0     0     0
B        2     1     1
C        1     1     1
D        2     2     2
E        1     0     0
F        1     1     0
Enqueue  A     E     F
Dequeue  A     E     F
```

The queue empties after A, E, F: counter = 3 != 6 -> **cycle**. The vertices left with indegree > 0 (B, C, D) are on or behind the cycle.

### Stack instead of queue (Exercise 9.2)

A stack also works (same O(|E| + |V|)), but generally gives a **different** valid order: on `D>A, D>F, A>C, F>C, F>B, C>E, B>E, B>G, E>H, G>H` the stack gives D, F, B, G, A, C, E, H instead of D, A, F, B, C, G, E, H. Queue = level by level (all currently free tasks first); stack = finish the chain of tasks just unlocked first.

**Check yourself**
1. Run the queue algorithm on `A>C, B>C, C>D, B>D` (alphabetical). 2. What does the algorithm report on `A>B, B>A`? 3. Why can the same vertex never be enqueued twice?

<details><summary>Answer</summary>

1. Indegrees A 0, B 0, C 2, D 2. Enqueue A, B. Dequeue A (C -> 1). Dequeue B (C -> 0 enqueue, D -> 1). Dequeue C (D -> 0 enqueue). Dequeue D. Order **A, B, C, D**.
2. No vertex has indegree 0: the queue starts empty, counter = 0 != 2 -> cycle.
3. A vertex is enqueued only when its indegree becomes exactly 0, and indegrees only decrease, so that happens once.
</details>

---

## 4. Breadth-first and depth-first search - the basics (slides "Breadth-First Search"; 9.3.1; template of 9.6)

**BFS** (slides' pseudocode; root = source):
```
procedure BFS(G, root):
    let Q be a queue
    label root as explored
    Q.enqueue(root)
    while Q is not empty:
        v := Q.dequeue()
        if v is the goal: return v
        for all edges from v to w in G.adjacentEdges(v):
            if w is not labeled as explored:
                label w as explored
                w.parent := v
                Q.enqueue(w)
```
- Visits vertices **in layers** of distance (like a level-order traversal of a tree); the parent links trace **fewest-edge** paths back to the root. That is why BFS is "the most efficient shortest-path algorithm for unweighted graphs" (note 10, section 2).
- Mark a vertex **when it is enqueued**, not when dequeued, so it never enters the queue twice.
- **O(|V| + |E|)** with lists (each vertex enqueued once, each list scanned once); **O(|V|^2)** with a matrix.

**DFS** (template of 9.6 - the applications of 9.6 are not on the exam):
```
void Graph::dfs( Vertex v )
{
    v.visited = true;
    for each Vertex w adjacent to v
        if( !w.visited )
            dfs( w );
}
```
Goes as deep as possible before backing up (a preorder traversal generalized to graphs). Also **O(|V| + |E|)** with lists. To visit a whole graph that is not connected, call it from every unvisited vertex.

**Worked example** (undirected, `A-B, A-C, B-D, C-D, C-E, D-F, E-F, F-G`, alphabetical lists, start A):

| | visit order | parents |
|---|---|---|
| BFS | A, B, C, D, E, F, G | B<-A, C<-A, D<-B, E<-C, F<-D, G<-F |
| DFS | A, B, D, C, E, F, G | B<-A, D<-B, C<-D, E<-C, F<-E, G<-F |

**Uses you can be asked to code:** connected components (run BFS/DFS from each unvisited vertex and count the starts), reachability within k edges, the fewest-edge path s -> t, cycle detection in a directed graph (topological sort fails), cycle detection in an undirected graph (union/find, note 11).

---

## 5. Complexity summary

| Algorithm / operation | Adjacency list | Adjacency matrix | Why |
|---|---|---|---|
| Space | Θ(|V| + |E|) | Θ(|V|^2) | list stores only present edges |
| Compute all indegrees | O(|V| + |E|) | Θ(|V|^2) | sum of list lengths = |E| |
| Topological sort, Fig 9.5 (scan) | O(|V|^2) | O(|V|^2) | |V| scans of |V| vertices |
| Topological sort, Fig 9.7 (queue) | **O(|V| + |E|)** | Θ(|V|^2) | each vertex queued once, each edge decremented once |
| BFS / DFS / connected components | **O(|V| + |E|)** | Θ(|V|^2) | each vertex once, each list once |
| Edge test (u, v) | O(outdeg(u)) | O(1) | |
| Max |E| | |V|(|V|-1) directed, |V|(|V|-1)/2 undirected | | complete graph |

---

## 6. How it's graded / common mistakes

- **Wrong table format.** The topological-sort trace must be the Fig 9.6 table: indegrees **before** each dequeue (column 1 = the original indegrees), plus the Enqueue and Dequeue rows. Writing only the final order loses most of the points when the question asks for the table.
- **Enqueuing too early or too late.** A vertex is enqueued the moment its indegree reaches 0 while processing the dequeued vertex - not at the start of the next column, and not when it is first seen.
- **Using DFS finishing times / "reverse postorder"** (the CLRS topological sort an AI or website gives you) - a different algorithm: **graded wrong** even though the order may be valid.
- **Kahn with edge deletion** (the slide's pseudocode) is fine as an idea, but write the textbook's indegree-counter version.
- **Forgetting cycle detection** (`counter != NUM_VERTICES`) in a coding answer.
- **Undirected graph in code:** forgetting to put the edge in both lists.
- **Saying O(|V|^2) for BFS/topological sort with adjacency lists**, or O(|V| + |E|) with a matrix. Always state the representation and justify with "each vertex once, each edge once (sum of list lengths = |E|)".
- **Loose bounds** (e.g. "O(|V|^3)") get no credit: give the tight bound in |V| and |E|.
- **Path length** counts edges, not vertices.
- **"Strongly connected"** is only for directed graphs; "connected" for undirected.
- Coding: `queue::pop()` returns void (use `front()` first); `operator[]` on a `const unordered_map` does not compile - use `find`/`at`.

---

## 7. What the exam asks

| Likely question | Answer shape |
|---|---|
| Topological sort trace (Ex 9.1, HW8) | Fig 9.6 table; final order = dequeue order; note cycles. |
| Matrix vs list (short answer) | Space Θ(V^2) vs Θ(V+E); edge test O(1) vs O(deg); neighbors Θ(V) vs O(deg); lists for sparse graphs. |
| Complexity of topological sort / BFS | O(V+E) with lists (each vertex once, each edge once); O(V^2) with a matrix or with the scanning version. |
| Coding: topological sort / BFS / components / cycle | Complete C++ with `vector<vector<int>>` or `unordered_map<string, vector<...>>`, `queue`, indegree `vector`; state the complexity. |
| Design: prerequisites, build systems, task scheduling | DAG + topological sort, cycle = impossible, O(n + m). |
| Design: groups / reachability | Connected components with BFS/DFS (or union/find), O(n + m). |

Practice: `bank/graphs.json` (25 questions: 7 traces, 5 coding, design/analysis, short answer). Check any trace with the engine: `python tools/study.py graph topo fig9.4` (or a graph like `"A>B, A>C, B>D"`), `graph bfs ...`, `graph dfs ...`; unlimited auto-graded practice: `/trace` or `study graph random --kind topo`.
