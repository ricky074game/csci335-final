# 10 - Shortest Paths: Unweighted (BFS), Dijkstra, Negative Edges, All-Pairs (Textbook 9.3, 9.3.1-9.3.3, 9.3.5; "Graph Algorithms 1/2" + "Analysis" slides; HW8)

> **For the final (Dec 17).** The professor's own sample questions for the final include **"Analyze the complexity of Dijkstra's algorithm: (a) update table
> (b) min heap ... Which is better for sparse graphs, and why?"** - learn the model answer in section 3.6 almost word for word. Also expect:
> a **Dijkstra trace** in the textbook table format (Figs 9.21-9.27; HW8 Q2 = Exercise 9.5a "write out the full sequence of tables"),
> an **unweighted (BFS) trace** (Fig 9.19), **short answer** on why Dijkstra fails with negative edges (Exercise 9.7a = HW8 Q3), negative cycles,
> the all-pairs choice (Floyd-Warshall vs Johnson vs |V| × Dijkstra = HW8 Q5), **coding** (BFS shortest path, Dijkstra with `priority_queue`),
> and **design** ("road network / flights - which algorithm, which data structures, what complexity"). Out of scope: 9.3.4 (acyclic graphs), 9.3.6 (word ladders).

**Conventions (textbook-exact):**

| Item | Rule |
|---|---|
| Table | columns **v, known, dv, pv**; initially known = F, dv = ∞, pv = 0 (0 = "no vertex"), except ds = 0. Show the table **after each vertex is declared known** (Figs 9.21-9.27). |
| Unweighted (Fig 9.18) | queue; when v is dequeued, every w adjacent to v **with dw = ∞** gets dw = dv + 1, pw = v, and is enqueued. Fig 9.19 also shows the queue Q under each table. |
| Dijkstra (Fig 9.31) | repeat: v = unknown vertex with **smallest dv**; known = T; for each **unknown** w adjacent to v: if dv + cv,w < dw then dw = dv + cv,w, pw = v. Strict `<`: equal costs do not change pv. |
| Ties | the textbook breaks ties arbitrarily (Fig 9.25 takes v5 before v3, Fig 9.55 takes v2 before v3). Our questions state "alphabetically first"; the final table never depends on it. |
| Negative edges (Fig 9.32) | queue, **no known flags**; dequeue v; for every w with dv + cv,w < dw: update dw, pw and enqueue w **if it is not already in the queue**. |
| printPath (Fig 9.30) | recursive: if v.path exists, printPath(v.path) then " to "; then print v. |

---

## 1. The problem (9.3 intro)

Input: a weighted graph; each edge (vi, vj) has cost ci,j. The **weighted path length** of v1 ... vN is the sum of its edge costs; the **unweighted path length** is the number of edges, N - 1. Unless stated otherwise, "path length" in a weighted graph means weighted.

**Single-source shortest-path problem:** given G and a distinguished vertex s, find the shortest weighted path from s to **every** other vertex. There is no known algorithm that finds the path from s to *one* vertex t faster (by more than a constant factor) than to all vertices - you just stop once t is done (slides: "The only difference is that if you're looking for a path to a single destination, you stop once you find it").

**Negative-cost cycles** (Fig 9.9): if a cycle has negative total cost, you can go around it arbitrarily often, so the shortest path through it is **undefined**. Negative *edges* alone are allowed but make the problem harder. With no negative cycle, the shortest path from s to s is 0.

The four versions in the book (three are on the exam):

| Version | Algorithm | Time |
|---|---|---|
| Unweighted | BFS with a queue (9.3.1) | O(|E| + |V|) |
| Weighted, no negative edges | Dijkstra (9.3.2) | O(|V|^2) table / O(|E| log |V|) binary heap |
| Weighted, negative edges allowed | queue algorithm (9.3.3) | O(|E| · |V|) |
| Acyclic (9.3.4, **not on the exam**) | topological order | O(|E| + |V|) |

---

## 2. Unweighted shortest paths (9.3.1)

### Worked example: Fig 9.10 from s = v3 (Fig 9.19)

Edges: `v1>v2, v1>v4, v2>v4, v2>v5, v3>v1, v3>v6, v4>v3, v4>v5, v4>v6, v4>v7, v5>v7, v7>v6` (v1 -> v2, v4; v2 -> v4, v5; v3 -> v1, v6; v4 -> v3, v5, v6, v7; v5 -> v7; v7 -> v6).

```
Initial State         v3 Dequeued           v1 Dequeued           v6 Dequeued
v   known  dv  pv     v   known  dv  pv     v   known  dv  pv     v   known  dv  pv
v1  F      ∞   0      v1  F      1   v3     v1  T      1   v3     v1  T      1   v3
v2  F      ∞   0      v2  F      ∞   0      v2  F      2   v1     v2  F      2   v1
v3  F      0   0      v3  T      0   0      v3  T      0   0      v3  T      0   0
v4  F      ∞   0      v4  F      ∞   0      v4  F      2   v1     v4  F      2   v1
v5  F      ∞   0      v5  F      ∞   0      v5  F      ∞   0      v5  F      ∞   0
v6  F      ∞   0      v6  F      1   v3     v6  F      1   v3     v6  T      1   v3
v7  F      ∞   0      v7  F      ∞   0      v7  F      ∞   0      v7  F      ∞   0
Q: v3                 Q: v1, v6             Q: v6, v2, v4         Q: v2, v4

v2 Dequeued           v4 Dequeued           v5 Dequeued           v7 Dequeued
v   known  dv  pv     v   known  dv  pv     v   known  dv  pv     v   known  dv  pv
v1  T      1   v3     v1  T      1   v3     v1  T      1   v3     v1  T      1   v3
v2  T      2   v1     v2  T      2   v1     v2  T      2   v1     v2  T      2   v1
v3  T      0   0      v3  T      0   0      v3  T      0   0      v3  T      0   0
v4  F      2   v1     v4  T      2   v1     v4  T      2   v1     v4  T      2   v1
v5  F      3   v2     v5  F      3   v2     v5  T      3   v2     v5  T      3   v2
v6  T      1   v3     v6  T      1   v3     v6  T      1   v3     v6  T      1   v3
v7  F      ∞   0      v7  F      3   v4     v7  F      3   v4     v7  T      3   v4
Q: v4, v5             Q: v5, v7             Q: v7                 Q: empty
```

Layers: distance 0 = {v3}; 1 = {v1, v6}; 2 = {v2, v4}; 3 = {v5, v7}. Notice when v2 is dequeued, v4 already has dv = 2, so v2 -> v4 is ignored; the queue never holds more than two distance values (currDist and currDist + 1).

The slides draw the same run as pictures (Figs 9.11-9.14), with a "visited queue" and an "unvisited set": same algorithm, same result.

### The code: two versions

```cpp
void Graph::unweighted( Vertex s )             // Fig 9.16: O(|V|^2)
{
    for each Vertex v { v.dist = INFINITY; v.known = false; }
    s.dist = 0;
    for( int currDist = 0; currDist < NUM_VERTICES; currDist++ )
        for each Vertex v
            if( !v.known && v.dist == currDist )
            {
                v.known = true;
                for each Vertex w adjacent to v
                    if( w.dist == INFINITY )
                    { w.dist = currDist + 1; w.path = v; }
            }
}
```
**O(|V|^2)** because of the doubly nested loop (|V| passes, each scanning all |V| vertices) - and it does not help to stop early: Fig 9.17 (a chain v9 -> v8 -> ... -> v1 started at v9) makes it use all the passes.

```cpp
void Graph::unweighted( Vertex s )             // Fig 9.18: O(|E| + |V|)
{
    Queue<Vertex> q;
    for each Vertex v
        v.dist = INFINITY;
    s.dist = 0;
    q.enqueue( s );
    while( !q.isEmpty( ) )
    {
        Vertex v = q.dequeue( );
        for each Vertex w adjacent to v
            if( w.dist == INFINITY )
            {
                w.dist = v.dist + 1;
                w.path = v;
                q.enqueue( w );
            }
    }
}
```
Why a plain queue is enough: at any time the queue holds vertices of distance currDist, followed by vertices of distance currDist + 1 (new ones go to the rear). So vertices leave the queue in distance order. `known` is not needed: a vertex enters the queue only when its dist changes from ∞, i.e. once. Unreachable vertices keep dist = ∞. **O(|E| + |V|)** with adjacency lists, same analysis as topological sort.

**Check yourself**: from Fig 9.10 with s = v1, what are the distances? <details><summary>Answer</summary>v1 0; v2 1, v4 1; v3 2, v5 2, v6 2, v7 2 (all from v4 except v5 from v2: v2 is dequeued before v4, so v5 gets pv = v2).</details>

---

## 3. Dijkstra's algorithm (9.3.2)

"Dijkstra's algorithm is just BFS on weights rather than on hops" (slides): same table, but the next vertex is the unknown one with the **smallest dv** (a priority queue instead of a queue), and dw is lowered whenever v offers a cheaper path: **dw = dv + cv,w if that is an improvement**. dv is always "the shortest path from s to v using only known vertices as intermediates"; pv is the last vertex that caused a change to dv.

### 3.1 Worked example: Fig 9.20 from v1 (Figs 9.21-9.27)

Edges `v1>v2:2, v1>v4:1, v2>v4:3, v2>v5:10, v3>v1:4, v3>v6:5, v4>v3:2, v4>v5:2, v4>v6:8, v4>v7:4, v5>v7:6, v7>v6:1`:

```
                  2
         v1 ------------> v2
       ^    \           /    \
     4/     1\        3/      \10
     /         v      v         v
   v3 <---2---- v4 ----2-----> v5
     \        /    \           /
     5\     8/      \4       6/
       v    v        v       v
         v6 <-------1------ v7
```

```
Initial configuration        After v1 is declared known   After v4 is declared known   After v2 is declared known
v   known  dv  pv            v   known  dv  pv            v   known  dv  pv            v   known  dv  pv
v1  F      0   0             v1  T      0   0             v1  T      0   0             v1  T      0   0
v2  F      ∞   0             v2  F      2   v1            v2  F      2   v1            v2  T      2   v1
v3  F      ∞   0             v3  F      ∞   0             v3  F      3   v4            v3  F      3   v4
v4  F      ∞   0             v4  F      1   v1            v4  T      1   v1            v4  T      1   v1
v5  F      ∞   0             v5  F      ∞   0             v5  F      3   v4            v5  F      3   v4
v6  F      ∞   0             v6  F      ∞   0             v6  F      9   v4            v6  F      9   v4
v7  F      ∞   0             v7  F      ∞   0             v7  F      5   v4            v7  F      5   v4

After v5 is declared known   After v3 is declared known   After v7 is declared known   After v6 is declared known
v   known  dv  pv            v   known  dv  pv            v   known  dv  pv            v   known  dv  pv
v1  T      0   0             v1  T      0   0             v1  T      0   0             v1  T      0   0
v2  T      2   v1            v2  T      2   v1            v2  T      2   v1            v2  T      2   v1
v3  F      3   v4            v3  T      3   v4            v3  T      3   v4            v3  T      3   v4
v4  T      1   v1            v4  T      1   v1            v4  T      1   v1            v4  T      1   v1
v5  T      3   v4            v5  T      3   v4            v5  T      3   v4            v5  T      3   v4
v6  F      9   v4            v6  F      8   v3            v6  F      6   v7            v6  T      6   v7
v7  F      5   v4            v7  F      5   v4            v7  T      5   v4            v7  T      5   v4
```

Narration (what you would say for each table):
- **v1** (0): v2 = 0 + 2, v4 = 0 + 1.
- **v4** (1): v3 = 1 + 2 = 3, v5 = 1 + 2 = 3, v6 = 1 + 8 = 9, v7 = 1 + 4 = 5.
- **v2** (2): v4 is known (skip); v5 via v2 = 2 + 10 = 12 > 3: no change.
- **v5** and **v3** tie at 3 (book: v5 first). v5: v7 via v5 = 9 > 5, no change. v3: v6 = 3 + 5 = 8 < 9 -> **dv6 = 8, pv6 = v3** (the path v1 -> v4 -> v3 -> v6 replaces v1 -> v4 -> v6).
- **v7** (5): v6 = 5 + 1 = 6 < 8 -> **dv6 = 6, pv6 = v7**.
- **v6** (6): done.

**printPath(v6)** (Fig 9.30) prints **v1 to v4 to v7 to v6**:

```cpp
void Graph::printPath( Vertex v )      // Fig 9.30
{
    if( v.path != NOT_A_VERTEX )
    {
        printPath( v.path );
        cout << " to ";
    }
    cout << v;
}
```

### 3.2 A second example with letters (bank `paths-004`)

Edges `A>B:4, A>C:1, C>B:2, B>D:1, C>D:6, C>E:9, D>E:3, D>F:7, E>F:1, B>F:12`:

```
Initial configuration       After A is declared known   After C is declared known   After B is declared known
v   known  dv  pv           v   known  dv  pv           v   known  dv  pv           v   known  dv  pv
A   F      0   0            A   T      0   0            A   T      0   0            A   T      0   0
B   F      ∞   0            B   F      4   A            B   F      3   C            B   T      3   C
C   F      ∞   0            C   F      1   A            C   T      1   A            C   T      1   A
D   F      ∞   0            D   F      ∞   0            D   F      7   C            D   F      4   B
E   F      ∞   0            E   F      ∞   0            E   F      10  C            E   F      10  C
F   F      ∞   0            F   F      ∞   0            F   F      ∞   0            F   F      15  B

After D is declared known   After E is declared known   After F is declared known
v   known  dv  pv           v   known  dv  pv           v   known  dv  pv
A   T      0   0            A   T      0   0            A   T      0   0
B   T      3   C            B   T      3   C            B   T      3   C
C   T      1   A            C   T      1   A            C   T      1   A
D   T      4   B            D   T      4   B            D   T      4   B
E   F      7   D            E   T      7   D            E   T      7   D
F   F      11  D            F   F      8   E            F   T      8   E
```

Path to F: A to C to B to D to E to F, cost 8. Note how B (first 4 via A) is improved to 3 via C before B is ever declared known: a vertex's dv can drop several times while it is unknown, but **never after** it is known.

### 3.3 The rule (textbook pseudocode)

```cpp
void Graph::dijkstra( Vertex s )       // Fig 9.31
{
    for each Vertex v
    {
        v.dist = INFINITY;
        v.known = false;
    }
    s.dist = 0;

    while( there is an unknown distance vertex )
    {
        Vertex v = smallest unknown distance vertex;
        v.known = true;

        for each Vertex w adjacent to v
            if( !w.known )
            {
                DistType cvw = cost of edge from v to w;
                if( v.dist + cvw < w.dist )
                {
                    // Update w
                    decrease( w.dist to v.dist + cvw );
                    w.path = v;
                }
            }
    }
}
```

### 3.4 Why the greedy choice works (and why it fails with negative edges)

Dijkstra is a **greedy algorithm**: in each stage it does what looks best (commit to the smallest tentative distance) and never reconsiders. Greedy algorithms don't always work (the textbook's 12-cent coin breaks greedy change-making for 15 cents), so it needs a proof:

> Suppose v is the first vertex declared known with a wrong dv. Take a true shortest path s -> v and its first unknown vertex u. u's known predecessor relaxed the edge into u, so du is already correct. All edges are **nonnegative**, so du <= (true distance of v) < dv. But v was chosen as the unknown vertex with the smallest dv, so dv <= du. Contradiction.

**Negative edges break exactly the step "the rest of the path costs >= 0".** Example (Exercise 9.7a style, bank `paths-010`): `A>B:2, A>C:3, C>B:-2, B>D:1`.

```
Initial configuration       After A is declared known   After B is declared known   After C is declared known   After D is declared known
v   known  dv  pv           v   known  dv  pv           v   known  dv  pv           v   known  dv  pv           v   known  dv  pv
A   F      0   0            A   T      0   0            A   T      0   0            A   T      0   0            A   T      0   0
B   F      ∞   0            B   F      2   A            B   T      2   A            B   T      2   A            B   T      2   A
C   F      ∞   0            C   F      3   A            C   F      3   A            C   T      3   A            C   T      3   A
D   F      ∞   0            D   F      ∞   0            D   F      3   B            D   F      3   B            D   T      3   B
```

Dijkstra declares B known with 2, then finds A -> C -> B costs 3 - 2 = 1, but B is already known and is never updated (and D = 3 is wrong too; true: B = 1, D = 2). Textbook: "once a vertex u is declared known, it is possible that from some other unknown vertex v there is a path back to u that is very negative."

### 3.5 Implementations and their cost

Each of the |V| stages does three things (slides "Dijkstra's and Prim's Algorithms"): **find the min-distance unknown vertex**, **look at all its neighbors**, **update** the unknown ones. The cost of each depends on the data structures:

| | find min | update dw | total |
|---|---|---|---|
| Update table (array of dv), list or matrix | O(|V|) scan × |V| stages | O(1) each, ≤ |E| | **O(|V|^2)** |
| Binary heap + decreaseKey (needs position map) | deleteMin O(log |V|) × |V| | decreaseKey O(log |V|) × ≤ |E| | **O(|E| log |V|)** |
| Binary heap, insert duplicates (lazy deletion) | deleteMin O(log |E|) × ≤ |E| | insert O(log |E|) × ≤ |E| | O(|E| log |E|) = **O(|E| log |V|)** |
| (Fibonacci heap, not covered) | | | O(|E| + |V| log |V|) |

- **log |E| = O(log |V|)** because |E| <= |V|^2, so log |E| <= 2 log |V|.
- **decreaseKey** needs to know where w sits in the heap (heaps have no efficient find): keep and update a position for every vertex - "messy" with a binary heap.
- **Lazy insertion** (what `std::priority_queue` forces - it has no decreaseKey): push (dw, w) every time dw drops; when a popped vertex is already known, discard it. Simpler to code; heap can grow to |E| entries, so more space and |E| deleteMins instead of |V| ("likely slower in practice"), same O(|E| log |V|).
- **Dense** graphs (|E| = Θ(|V|^2)): the table is O(|V|^2) - "not only simple but also essentially optimal, since it runs in time linear in the number of edges"; the heap would be O(|V|^2 log |V|). **Sparse** graphs (|E| = Θ(|V|)): the heap is O(|V| log |V|), much better. Crossover around |E| ≈ |V|^2 / log |V|.

Lazy-deletion trace on the letter example (bank `paths-008`): 11 pushes, 11 pops, 5 stale pops.

```
push (0,A)
pop (0,A) -> A known; push (4,B), (1,C)   heap now: {(1,C), (4,B)}
pop (1,C) -> C known; push (3,B), (7,D), (10,E)   heap now: {(3,B), (4,B), (7,D), (10,E)}
pop (3,B) -> B known; push (4,D), (15,F)   heap now: {(4,B), (4,D), (7,D), (10,E), (15,F)}
pop (4,B) -> stale, skip
pop (4,D) -> D known; push (7,E), (11,F)   heap now: {(7,D), (7,E), (10,E), (11,F), (15,F)}
pop (7,D) -> stale, skip
pop (7,E) -> E known; push (8,F)   heap now: {(8,F), (10,E), (11,F), (15,F)}
pop (8,F) -> F known; push nothing   heap now: {(10,E), (11,F), (15,F)}
pop (10,E) -> stale, skip
pop (11,F) -> stale, skip
pop (15,F) -> stale, skip
```

### 3.6 The professor's model answer (practice question 2) - learn this shape

> **(a)** With an update table, which is essentially a lookup table, finding the next node to visit requires iterating through the table and looking for the unvisited node with the shortest potential path, in O(|V|). Marking that node (N) as visited takes O(1). We then look at all edges going out from N and possibly update all unvisited nodes that have an incoming edge from N. Updating each node takes O(1) since we get O(1) lookup and O(1) modify with a lookup table. All of these steps are done each iteration, and there are V iterations. Searching for the unvisited node with the potential shortest path is the most expensive operation at O(|V|). V iterations at O(|V|) = **O(|V|^2)**. Additionally, the total of looking at all edges outgoing from all nodes using an adjacency list is O(|E|) total, which is not more than O(|V|^2). We could also use an adjacency matrix without increasing the complexity, since this will simply add another O(|V|^2).
>
> **(b)** If we use a min heap to keep track of the next shortest path, we reduce the time for a deleteMin operation to O(log N), which takes the place of the O(|V|) findMin with an update table. However, heaps aren't efficient for modifying elements. We get around this by simply pushing an unvisited node onto the heap each time we find a new path to it, with the information relevant to that particular path, rather than searching for and modifying any existing path to that node. Using a min heap, we will always pop a node with its shortest path information first, and if we pop a node already visited, we discard it. This makes the size of the heap O(|E|), due to inserting and removing a node for each edge, rather than only having each node once. Thus we have O(|E|) heap operations, each costing O(log |E|), for a total of O(|E| log |E|). Since |E| is at most |V|^2, **O(|E| log |E|) = O(|E| log |V|)**. This method requires an adjacency list, since an adjacency matrix will use O(|V|^2) just to iterate through.
>
> Min heaps are better for **sparse** graphs, since if |E| = O(|V|), then O(|E| log |V|) is more efficient than O(|V|^2).

What earns the points: each step's cost **and why** (scan = O(V), update = O(1) table lookup, heap op = O(log)), the number of iterations, multiplication/addition to the total, the log |E| -> log |V| step, the representation needed, and the sparse/dense comparison with |E| substituted.

### 3.7 C++ (STL) version you should be able to write

```cpp
// adj[v] = {w, cost} pairs; costs >= 0
void dijkstra(const vector<vector<pair<int,int>>>& adj, int s, vector<int>& dist, vector<int>& path) {
    int n = adj.size();
    dist.assign(n, INT_MAX);
    path.assign(n, -1);
    vector<bool> known(n, false);
    priority_queue<pair<int,int>, vector<pair<int,int>>, greater<pair<int,int>>> pq;  // MIN-heap
    dist[s] = 0;
    pq.push({0, s});
    while (!pq.empty()) {
        int v = pq.top().second;
        pq.pop();
        if (known[v]) continue;              // stale entry
        known[v] = true;
        for (const auto& e : adj[v]) {
            int w = e.first, cvw = e.second;
            if (!known[w] && dist[v] + cvw < dist[w]) {
                dist[w] = dist[v] + cvw;
                path[w] = v;
                pq.push({dist[w], w});
            }
        }
    }
}
```
(`priority_queue` is a **max**-heap by default: the `greater<...>` third argument is mandatory. Compiled and tested: bank `paths-026`.)

---

## 4. Graphs with negative edge costs (9.3.3)

Dijkstra fails; "a tempting solution is to add a constant to each edge cost" - **does not work**, because a path with k edges gets k times the constant: paths with many edges are penalized. (Example: A->B -2, B->C -2, A->C -3; adding 3 makes A->C (0) look better than A->B->C (2), but originally A->B->C = -4 < -3.)

The fix combines the weighted and unweighted algorithms and **forgets the concept of known vertices** ("our algorithm needs to be able to change its mind"):

```cpp
void Graph::weightedNegative( Vertex s )        // Fig 9.32
{
    Queue<Vertex> q;
    for each Vertex v
        v.dist = INFINITY;
    s.dist = 0;
    q.enqueue( s );
    while( !q.isEmpty( ) )
    {
        Vertex v = q.dequeue( );
        for each Vertex w adjacent to v
            if( v.dist + cvw < w.dist )
            {
                // Update w
                w.dist = v.dist + cvw;
                w.path = v;
                if( w is not already in q )
                    q.enqueue( w );
            }
    }
}
```
("A bit can be set for each vertex to indicate presence in the queue.")

**Worked example** `A>B:5, A>C:2, C>B:-4, B>D:3, C>D:6`:

Start: dA = 0, others ∞, Q = [A].

| dequeued | updates | Q afterwards | dA | dB | dC | dD |
|---|---|---|---|---|---|---|
| A | dB=5, dC=2 | B, C | 0 | 5 | 2 | ∞ |
| B | dD=8 | C, D | 0 | 5 | 2 | 8 |
| C | dB=-2 | D, B | 0 | -2 | 2 | 8 |
| D | - | B | 0 | -2 | 2 | 8 |
| B | dD=1 | D | 0 | -2 | 2 | 1 |
| D | - | empty | 0 | -2 | 2 | 1 |

B and D are dequeued twice: B was first reached directly (5), then more cheaply through C's negative edge (-2), so D had to be recomputed.

- **Running time O(|E| · |V|)**: a vertex can dequeue up to |V| times (without negative cycles), and each dequeue scans its adjacency list. "Quite an increase from Dijkstra's algorithm, so it is fortunate that, in practice, edge costs are nonnegative."
- **Negative-cost cycle:** the algorithm as written **loops forever**. Stop after any vertex has dequeued |V| + 1 times and report the cycle.
- (This is the queue-based form of the Bellman-Ford algorithm; Johnson's algorithm uses it once.)

---

## 5. All-pairs shortest paths (9.3.5; HW8 Q5)

Options for the shortest path between **every** pair:

| Method | Time | Notes |
|---|---|---|
| |V| × unweighted BFS (unweighted graphs) | O(|V|(|V| + |E|)) | |
| |V| × Dijkstra with a table | O(|V|^3) | |
| |V| × Dijkstra with a binary heap | O(|V||E| log |V|) | no negative edges |
| Floyd-Warshall (Ch 10, dynamic programming) | **Θ(|V|^3)** | very tight loops; negative edges OK (no negative cycles) |
| Johnson | O(|V|^2 log |V| + |V||E|) | one negative-edge pass (O(|V||E|)) to reweight edges to nonnegative, then |V| Dijkstras |

Textbook: for **dense** graphs Floyd-Warshall has the same O(|V|^3) bound as |V| simple Dijkstras but "the loops are so tight that the specialized all-pairs algorithm is likely to be faster in practice"; on **sparse** graphs it is faster to run |V| priority-queue Dijkstras (or Johnson).

**Method for HW8 Q5-type questions:** translate the description into |E| as a function of n = |V|, substitute, compare.
Example (not the HW numbers): each vertex has about 5 neighbors -> |E| ≈ 5n -> Johnson O(n^2 log n + 5n^2) = O(n^2 log n) < Θ(n^3): Johnson. Each vertex adjacent to half the vertices -> |E| ≈ n^2/2 -> Johnson O(n^3) = Floyd's bound: choose Floyd-Warshall (same bound, smaller constant, simpler). Each vertex has log n neighbors -> |E| = n log n -> Johnson O(n^2 log n): Johnson.

---

## 6. Complexity summary

| Problem / algorithm | Time | Space | Needs |
|---|---|---|---|
| Unweighted, Fig 9.16 (scan by currDist) | O(|V|^2) | O(|V|) | |
| Unweighted, Fig 9.18 (queue) = BFS | **O(|E| + |V|)** | O(|V|) | adjacency list |
| Dijkstra, update table (array) | **O(|V|^2)** | O(|V|) | best for dense; list or matrix |
| Dijkstra, binary heap + decreaseKey | O(|E| log |V|) | O(|V|) + positions | adjacency list |
| Dijkstra, binary heap + lazy insert (`priority_queue`) | O(|E| log |E|) = **O(|E| log |V|)** | O(|E|) heap | adjacency list; best for sparse |
| Negative edges, Fig 9.32 | **O(|E| · |V|)** | O(|V|) | no negative cycles (else stop at |V|+1 dequeues) |
| printPath | O(path length) | recursion depth | |
| All pairs: Floyd-Warshall | Θ(|V|^3) | Θ(|V|^2) | |
| All pairs: Johnson | O(|V|^2 log |V| + |V||E|) | | |
| All pairs: |V| × heap Dijkstra | O(|V||E| log |V|) | | nonnegative edges |

---

## 7. How it's graded / common mistakes

- **Table format.** A trace answer is the sequence of (v, known, dv, pv) tables - initial + one per vertex declared known (HW8: "the full sequence of tables as shown on pages 394-396"). Writing only the final distances, or only a path, loses most of the points.
- **Updating a known vertex.** Known vertices are final: never lower their dv (that is exactly why negative edges fail).
- **Wrong selection.** Always pick the unknown vertex with the smallest dv **in the whole table**, not the smallest neighbor of the last vertex (that is "nearest neighbor", a TSP heuristic - wrong algorithm).
- **pv on ties.** The update is strict `<`: an equally short new path does not change pv.
- **Prim's rule in a Dijkstra trace** (dw = cv,w instead of dv + cv,w) or vice versa - a classic.
- **Unweighted trace:** only vertices with dw = ∞ are updated; the queue is FIFO; show Q under each table if the question uses the Fig 9.19 format.
- **Complexity answers without justification** get little credit. Name each step's cost (scan O(|V|), update O(1), heap op O(log)), multiply by the count, add the parts, and state the representation (heap version needs adjacency lists).
- Claiming Dijkstra's heap version is O(|V| log |V|) (forgets the edges) or O(|E| log |E|) without simplifying when asked for the tight form in |V|.
- **Negative edges:** "Dijkstra works if there's no negative cycle" is **false** (it needs no negative *edges*). "Add a constant" is false.
- **Coding:** `priority_queue` default is a max-heap; `pop()` returns void; check `known` after popping (lazy deletion); never add to INT_MAX (overflow); a single-destination early exit is correct only when t is **popped**, not when first pushed.
- An AI-style Dijkstra that pre-loads every vertex into a `set` and uses erase/insert as decreaseKey is a valid implementation, but in a trace or analysis use the textbook's description (table / heap with decreaseKey or duplicates).

---

## 8. What the exam asks

| Likely question | Answer shape |
|---|---|
| Dijkstra trace (Ex 9.5a, HW8 Q2) | Initial table + table after each vertex becomes known; final paths via pv. |
| Unweighted trace (Ex 9.5b) | Fig 9.19 tables with Q, or dequeue order + final table. |
| "Analyze Dijkstra: table vs heap; which for sparse graphs?" | Section 3.6 model answer. |
| Why does Dijkstra fail with negative edges? / give an example (Ex 9.7a, HW8 Q3) | Known vertices are final; 3-vertex counterexample. |
| Negative edges algorithm / negative cycles | Fig 9.32, O(E·V), stop after |V|+1 dequeues. |
| All-pairs choice (HW8 Q5) | Substitute |E| in terms of n; Floyd Θ(n^3) vs Johnson O(n^2 log n + n|E|). |
| Coding | BFS path with `queue` + `unordered_map`; Dijkstra with `priority_queue<pair<int,int>, vector<...>, greater<...>>`. |
| Design (GPS, flights, network latency) | Model as a graph, choose BFS/Dijkstra/negative-edge algorithm by edge weights, adjacency list for sparse graphs, complexity with |E| substituted. |

Practice: `bank/paths.json` (30 questions: 10 traces, 6 coding, 8 analysis/design, short answer, 1 proof). Check traces with `python tools/study.py graph dijkstra fig9.20`, `graph unweighted fig9.10`, `graph negative "A>B:5, A>C:2, C>B:-4"` (add `--show` for pictures); drill with `study graph random --kind dijkstra`.
