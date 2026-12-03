# 00 - FINAL exam cheat sheet (read the morning of Thu Dec 17)

> **Final: Thu Dec 17 2026, 1:45-3:45 PM, 120 min, closed book, handwritten, cumulative.**
> **Use the textbook algorithms only**: other "valid" variants (AI-style) are graded wrong. A tight bound is always implied.

## 0. What is on the paper (`material/text/final_Question_List.txt`)

| Question type | How many | From where |
|---|---|---|
| Algorithm **analysis / design** ("state and prove the complexity", "which is better for sparse graphs and why") | 2-3 | at least 1 from Ch 9-10 **and** at least 1 from before (Ch 2-7) |
| **Coding** (complete C++, e.g. the sample: `percDown` with the value in index 0, no temp) | 2-3 | at least 1 from Ch 9-10 **and** at least 1 from before |
| Algorithm **trace** (e.g. the sample: partial MST after each step of Prim) | 1-2 | **Ch 9-10 only** (no hashing/heap/sort traces as separate questions) |
| **Complexity** questions | several | "any algorithm or data structure we covered or used, or any of their parts or basic operations" = the table below |
| **Short answer** (e.g. "What is the balance condition of an AVL tree?") | several | any topic **except classes and move semantics** |

Analysis/design + coding ≈ half the exam; Ch 9-10 ≈ half the exam (the two halves overlap).
Scope: Ch 9 all **except 9.3.4 (acyclic), 9.3.6 (example), 9.4 (network flow), 9.6 (DFS applications)**; Ch 10 **10.1 intro (greedy
in general), 10.3 intro, 10.3.1 (table instead of recursion)**; vertex cover slides instead of the last 5 TSP slides of "Graph Algorithms 2".
Budget ≈ 1.2 min per point (120 min / ~100 pts). Front of the page only; only as many examples as asked.

## 1. Master complexity table: containers and trees

n = number of elements. "avg" = average over random input; "amort." = amortized (any sequence, total ÷ count).

| Structure | Operation | Tight bound | One-line reason |
|---|---|---|---|
| vector | `v[i]`, `back()`, `size()` | O(1) | address arithmetic |
| vector | `push_back` | **amort. O(1)**, single call O(n) | capacity doubles; a reallocation copies all n |
| vector | insert/erase at front / middle | O(n) (O(n − pos)) | shift the tail |
| vector | `find` unsorted / binary search sorted | O(n) / O(log n) | scan / halve (needs random access) |
| list (doubly linked) | insert/erase **given an iterator**, push/pop front/back | O(1) | relink 2 neighbours |
| list | reach k-th, `find` | O(k), O(n) | follow pointers |
| deque | `[i]`, push/pop front/back | O(1) | blocks of arrays; middle insert O(n) |
| stack / queue (adaptors, default deque) | push, pop, top/front | O(1) | (a vector "queue" that erases the front is O(n)) |
| iterators | `it + n`, `it1 - it2`, `<` | O(1) random access only (vector, deque) | list/set iterators are bidirectional: no `+ n` |
| iterators | `std::next/advance/distance` | O(1) random access, **O(n)** bidirectional | step one at a time |
| set / map (red-black BST) | insert, find, erase(key), `lower_bound`, `upper_bound`, `m[k]` | **O(log n) worst** | balanced height |
| set / map | `erase(it)`, `++it` | amort. O(1) | |
| set / map | iterate all (sorted order) | O(n) | in-order walk |
| set | `std::lower_bound` / `std::find` over set iterators | **O(n)** | no random access; use the member `s.lower_bound` |
| unordered_set / map | insert, find, erase, count, `[]` | **avg O(1), worst O(n)** | hash to a bucket; all keys in one bucket |
| unordered_* | one insert that rehashes | O(n) once, **amort. O(1)** | re-insert everything into nextPrime(2·size) |
| unordered_* | min/max, range query, sorted output | O(n) (sorted output O(n log n)) | no order |
| BST (plain) | contains / insert / remove / findMin | **avg O(log n), worst O(n)** | depth; sorted input → chain |
| BST | n inserts of sorted keys | O(n²) | 0 + 1 + … + (n−1) |
| BST / any tree | traversal (pre/in/post/level), height, makeEmpty, clone | O(n) | visit each node once |
| AVL | find / insert / remove | **O(log n) worst** | height ≤ 1.44 log n |
| AVL | rotations | insert ≤ 1 (single **or** double), O(1) each; remove up to O(log n) | |
| splay | any op | **amort. O(log n)**; single op worst **O(n)**; avg O(log n) | M ops from empty = O(M log n) |
| B-tree (order M, leaf L) | find / insert / remove | O(log_{M/2} n) **disk accesses**; CPU O(M log_M n) | wide nodes ⇒ few levels |
| binary heap / priority_queue | insert / push | **worst O(log n), avg O(1)** (~2.6 compares) | percolate up |
| binary heap | deleteMin / pop | **O(log n) worst and avg** | the moved last element sinks to the bottom |
| binary heap | findMin / top | O(1) | root |
| binary heap | **buildHeap** / `make_heap` | **O(n)** | Σ heights of nodes < n |
| binary heap | decreaseKey / increaseKey / remove(p) | O(log n) (given the position) | percolate up / down |
| binary heap | find arbitrary value, findMax of a min-heap | O(n) | heap order says nothing about siblings (max is in a leaf) |
| hash table (textbook) | insert/find/remove | avg O(1) with λ ≤ 0.5 (probing) / λ ≤ 1 (chaining); worst O(n) | |

## 2. Master complexity table: algorithms (Ch 2, 7, 9, 10)

| Algorithm | Best | Average | Worst | Extra space / notes |
|---|---|---|---|---|
| insertion sort | O(n) sorted | O(n²) | O(n²) | stable, in place; O(n + inversions); avg inversions n(n−1)/4 |
| mergesort | O(n log n) | O(n log n) | O(n log n) | stable, **O(n) extra**; merge = O(n) |
| heapsort (7.5) | O(n log n) | O(n log n) | O(n log n) | in place O(1), not stable; buildHeap O(n) + n deleteMax O(log n) |
| quicksort (median-of-3, Hoare) | O(n log n) | **O(n log n)** | **O(n²)** | in place (O(log n) stack avg), not stable; partition = O(n) |
| quickselect (k-th smallest) | O(n) | **O(n)** | O(n²) | recurse into ONE side |
| introsort (`std::sort`) | | O(n log n) | **O(n log n)** | quicksort → heapsort past ~2 log n depth; insertion sort on small parts |
| counting sort (light) | | O(n + k) | O(n + k) | k = key range; not comparison-based |
| any comparison sort | **lower bound Ω(n log n)** | | | decision tree: n! leaves ⇒ depth ≥ ⌈log₂ n!⌉ |
| heap selection | buildHeap + k deleteMin = **O(n + k log n)**; size-k heap for k-th largest = **O(n log k)** | | | |
| binary search | O(1) | O(log n) | O(log n) | sorted + random access |
| max subarray sum (2.4.3) | brute O(n³) · running sum O(n²) · divide & conquer O(n log n) · linear O(n) | | | |
| gcd (Euclid), fast pow | O(log n) | | | remainder halves every 2 steps / squaring |
| **Fibonacci, plain recursion** (Fig 10.40) | | **exponential** (T(N) grows like F_N ≈ 1.6^N) | | recomputes F(N−2) twice, F(N−3) 3×, … |
| **Fibonacci, table / two variables** (Fig 10.41) | | **O(N)** | O(N) | O(N) table or O(1) with last/nextToLast |
| C(N) = (2/N)ΣC(i) + N: recursion / table (Fig 10.45) | | exponential / **O(N²)** (O(N) with a running sum) | | |
| DP slide examples | climbing stairs O(n) · unique paths O(m·n) · triangle O(#entries) · edit distance O(m·n) | | | time = #table cells × work per cell |

**Graphs** (V = |V|, E = |E|; E ≤ V², so **log E = O(log V)**; "sparse" E = Θ(V), "dense" E = Θ(V²); linear time = O(E + V)):

| Algorithm (textbook section) | Implementation | Bound | Why |
|---|---|---|---|
| topological sort (9.2) | scan the vertex array for indegree 0 each time (Fig 9.5) | O(V²) | V scans × O(V) |
| topological sort | **queue of indegree-0 vertices** (Fig 9.7), adjacency lists | **O(E + V)** | each edge decrements once; computing indegrees also O(E + V) |
| BFS / unweighted shortest path (9.3.1) | doubly nested loop over distances (Fig 9.16) | O(V²) | |
| BFS / unweighted shortest path | **queue** (Fig 9.18), adjacency lists | **O(E + V)** | each vertex enqueued once, each edge looked at once |
| BFS or DFS with an adjacency **matrix** | | O(V²) | finding neighbours of each vertex costs Θ(V) |
| DFS (9.6 apps not on the final) | adjacency lists | O(E + V) | |
| **Dijkstra** (9.3.2) | **table**: scan for min unknown d_v | **O(V²)** (= O(E + V²)) | V × O(V) findMin; ≤ 1 update per edge O(1). Optimal for **dense** graphs |
| Dijkstra | **binary heap + decreaseKey** | **O(E log V)** | V deleteMin + ≤ E decreaseKey, each O(log V) |
| Dijkstra | binary heap, **insert a new (w, d_w) every time** (lazy; professor's answer) | **O(E log E) = O(E log V)** | heap holds up to E entries; skip stale ones; best for **sparse** |
| Dijkstra | Fibonacci heap (mention only) | O(E + V log V) | |
| negative edge costs (9.3.3) | queue, vertices re-enqueued ("can change its mind") | **O(E · V)** | each vertex dequeued ≤ V times; negative cycle ⇒ loops forever (stop after V+1 dequeues) |
| all-pairs shortest path (9.3.5; Floyd-Warshall 10.3.4 not assigned) | triple loop | **O(V³)** | dense: same as V × table-Dijkstra but tighter loops; sparse: V × heap-Dijkstra = O(VE log V) is faster |
| **Prim** MST (9.5.1) | table | **O(V²)** | same as Dijkstra; optimal for dense |
| Prim | binary heap | **O(E log V)** | good for sparse; undirected: each edge in 2 lists |
| **Kruskal** MST (9.5.2) | buildHeap of edges O(E) + up to E deleteMin + union/find | **O(E log E) = O(E log V)** | heap ops dominate; usually stops early (V − 1 edges accepted) |
| **vertex cover** brute force (NP-hard) | try all 2^V subsets, check each O(E) | **O(2^V · E)** | exponential |
| vertex cover **2-approximation** | pick any edge, take both ends, delete their edges | **O(V + E)** (adjacency lists) | picked edges share no endpoint ⇒ OPT ≥ #picked ⇒ ours = 2·#picked ≤ 2·OPT |
| vertex cover greedy "most uncovered edges" | repeatedly take the max-degree vertex | O(V² + E) with a scan (O((V + E) log V) with a heap) | a heuristic, **not** a 2-approximation |
| TSP brute force | (n − 1)!/2 distinct tours × O(n) each | O(n!) | NP-hard; heuristics (nearest neighbour) / approx (Christofides 1.5) |
| verify a proposed NP solution (e.g. a vertex cover) | | polynomial (cover check O(V + E)) | that is what "in NP" means |

**Graph representations** (9.1.1): adjacency lists are the standard; matrix only for dense graphs.

| Operation | Adjacency matrix | Adjacency list |
|---|---|---|
| space / initialization | **Θ(V²)** (even to initialize, textbook 9.4) | **O(V + E)** (undirected: each edge stored twice) |
| is (u, v) an edge? | **O(1)** | O(deg(u)) (worst O(V)) |
| list all neighbours of v | Θ(V) | **O(deg(v))** |
| visit all neighbours of all vertices (inside BFS, Dijkstra, Prim…) | Θ(V²) | **O(V + E)** (Σ deg = E directed, 2E undirected) |
| add edge / remove edge | O(1) / O(1) | O(1) push_back / O(deg(u)) |
| add a vertex | O(V²) (rebuild) | O(1) amortized |
| compute all indegrees | Θ(V²) | O(V + E) |

## 3. Professor's conventions (graded by these)

- **Tight bounds only** (a loose bound earns nothing); write `∈ O(…)`; drop constants/lower terms; use every variable the question
  has (V and E; n and k). Justify every step: per-operation cost × how many times; nested = multiply, consecutive = add. Average vs
  worst for hashing, heap insert, BST, quicksort; amortized for push_back, rehash, splay.
- **Analysis answer shape** (the Dijkstra model answer): name each step of one iteration and its cost → × number of iterations → add the
  once-per-edge totals (O(E) with lists) → simplify (log E = O(log V)) → compare (sparse: E log V beats V²; dense: V² wins, heap needs
  lists, a matrix alone costs V²).
- **Heaps (Ch 6)**: min-heap, **index 0 unused** = holds the value being moved; root 1, children 2i/2i+1, parent i/2. Percolate up while
  x < parent (strict); percolate down moves the **smaller child** (ties → left) while it is < the moving value; buildHeap =
  percolateDown(i) for i = n/2 … 1. Final sample `percDown(heap, hole)`: heap.size()−1 = last index, value stays in heap[0] until the
  end (`for (; hole*2 <= heap.size()-1; hole = child)`, pick smaller child, `if (heap[child] < heap[0]) heap[hole] = heap[child]; else break;`
  then `heap[hole] = heap[0];`).
- **Heapsort (7.5)**: a **0-indexed max-heap** (children 2i+1, 2i+2); buildHeap i = n/2−1 … 0; then swap(a[0], a[j]) + percDown(a, 0, j)
  for j = n−1 … 1.
- **Hoare partition (7.7.2 / HW7 / handout)**: median of a[left], a[center], a[right] (center = (left+right)/2) → **swap pivot with
  the LAST element**; i = left, j = right−1; i skips **< pivot**, j skips **> pivot**, **both stop on equal** (balanced splits on
  all-equal input ⇒ O(n log n); not stopping ⇒ O(n²)); swap if i < j; when crossed swap a[i] with the pivot. Cutoff ≤ 3 → insertion
  sort. Quickselect k 1-based: k ≤ i → left, k = i+1 → pivot, else right.
- **Hashing**: hash(x) = x mod size; linear f(i) = i, quadratic i², double i·hash2(x), **hash2(x) = R − (x mod R)**, R prime < size.
  Chaining appends at the **end**. Rehash probing when λ > 0.5, chaining when λ > 1, to **nextPrime(2·old)**, re-insert in old index
  order. Lazy deletion. Linear ⇒ primary clustering, quadratic ⇒ secondary, double ⇒ neither.
- **AVL**: balance condition = **for every node, the heights of the left and right subtrees differ by at most 1** (height(nullptr) = −1,
  leaf 0). Trace answers: list the **nodes checked from the inserted node's PARENT up to the root, in order**, name the **lowest
  imbalanced node** and the case (left-left/right-right = single, left-right/right-left = double), draw the whole tree. Deletion:
  start from the physically removed node's parent; ties in `balance()` (only on delete) → single rotation. Min nodes S(h) =
  S(h−1)+S(h−2)+1, S(0)=1, S(1)=2 → 1, 2, 4, 7, 12, 20, **33** (h = 6).
- **BST remove** with two children: copy **findMin(right subtree)** (successor, has ≤ 1 child), then remove it from the right subtree.
- **Graph traces**: Dijkstra/Prim tables have columns v, known, d_v, p_v; show the table after each vertex is declared known; ties in
  an unspecified order → say which you picked. Prim's p_v is the tree neighbour, d_v the **edge** weight (not the path length).
  Kruskal: list edges in increasing weight, accept/reject (cycle) each, stop at V−1 accepted. Topological sort with a queue: enqueue
  all indegree-0 vertices, dequeue, decrement neighbours.
- **DP recipe** (slides): write the recursive function first (base cases!), then fill a 1-D/2-D table in an order where every needed
  entry already exists (edges = first row/column initialized separately). Use DP when there is **optimal substructure + overlapping
  subproblems**; optimal substructure without overlap = divide and conquer.
- **Greedy** = take the locally best choice each phase (Dijkstra, Prim, Kruskal, coin change in US currency, nearest-neighbour TSP);
  optimal only when you can prove it (MST algorithms by contradiction), otherwise a heuristic.
- **NP**: P = solvable in polynomial time; NP = a proposed solution can be **checked** in polynomial time; NP-complete = in NP and every
  NP problem reduces to it (SAT, Hamiltonian cycle, TSP decision, vertex cover decision); NP-hard = at least as hard (minimum vertex
  cover, TSP optimization). Approximation algorithm = guaranteed ratio (vertex cover 2, Christofides 1.5); heuristic = no guarantee.

## 4. Short-answer one-liners (pre-Ch 9)

- Splay: amortized O(log n) = any M operations cost O(M log n) total; a single access can be O(n). Amortized ≠ average (no randomness).
- B-tree: data at the leaves; internal nodes M−1 keys / M children; root 2..M children, others ⌈M/2⌉..M; leaves ⌈L/2⌉..L items, all at
  the same depth; grows deeper only by splitting the root; used on disk because a node = a disk block and height ≈ log_{M/2} n.
- `s.lower_bound(x)` = first element **≥ x**; `upper_bound(x)` = first **> x**; both O(log n); `end()` if none.
- `unordered_map::operator[]` inserts a default value if the key is missing; `set::insert` returns `pair<iterator,bool>`;
  `set::erase(key)` returns the count removed (0/1); `erase(it)` returns the next iterator.
- Vector `push_back`/`insert` that reallocates invalidates **all** iterators; list/set insert invalidates **none**; erase invalidates only
  the erased element (list/set) or everything at/after it (vector). Use the returned iterator: `it = v.erase(it);`.
- Stable sorts: insertion, merge. In place: insertion, heap, quick. Inversion = pair i < j with a[i] > a[j]; adjacent swaps remove one
  each ⇒ Ω(n²) for such sorts.
- Why heap insert is O(1) average: half the nodes are leaves, ~3/4 within 2 levels of the bottom, so a random new key rises ~1.6 levels.
- Why buildHeap is O(n): percolateDown(i) costs height(i); n/4 nodes of height 1, n/8 of height 2, … sum < n.
- Why prime table sizes: keys with a common factor with the size use few cells; quadratic probing with prime size and λ ≤ 0.5 always
  finds a cell.
- Dijkstra fails with negative edges: a vertex declared known can later be reached more cheaply through an unknown vertex.
- Prim vs Dijkstra: identical loop; Prim's d_v = cheapest edge to the tree, Dijkstra's d_v = whole path length. Both greedy.
