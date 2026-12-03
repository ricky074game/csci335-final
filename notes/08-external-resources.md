# 08 - External resources linked in the slides and homework (whole course, for the final)

All of these open in the study browser (`study view <url>`). Part 1 = Ch 9-10 slides (graphs, MST, vertex cover, DP) and HW8-HW9;
Part 2 = the Exam 2 material (hashing, STL, heaps, sorting; HW5-HW7); Part 3 = the Exam 1 material (iterators, STL containers, Big-O,
trees; HW1-HW4), followed by the content extracted from those Exam 1 pages and the slide images the text conversion lost.
Move-semantics links are listed for completeness only: **classes and move semantics are not on the final**.

# Part 1 - Ch 9-10: graphs, shortest paths, MST, vertex cover, dynamic programming

## Slides "Graph Algorithms 1", "Graph Algorithms 2", "Minimum Spanning Trees", "Vertex Cover"

| Link | Slide | What it is for |
|---|---|---|
| https://www.boardinfinity.com/blog/graphs-in-data-structure/ | GA1 "Graph Algorithms" (definition G = (V, E)) | vocabulary: vertex, edge, directed/undirected, weighted, adjacent |
| https://simplesnippets.tech/what-is-a-graph-data-structure-important-graph-terms-properties/ | GA1 "Types of Graphs" (image) | directed/undirected, weighted, cyclic/acyclic, connected, complete |
| https://en.wikipedia.org/wiki/Graph_theory#Problems | GA1 "Graph Problems" | list of classic graph problems; the course focuses on routing/path-finding |
| https://www.simplilearn.com/tutorials/data-structure-tutorial/graphs-in-data-structure#representation_of_graphs_in_data_structures | GA1 "Adjacency Matrixes" (image) | matrix: Θ(V²) space, O(1) edge test |
| https://notes.shichao.io/clrs/ | GA1 "Adjacency List (and Matrix)" (image, CLRS Fig 22.1/22.2) | the same graph as a list and a matrix; list space O(V + E) |
| https://www.educative.io/answers/how-to-implement-a-graph-in-python | GA1 "Adjacency List for Weighted Graphs" (image) | each list entry stores (neighbour, weight) |
| https://en.wikipedia.org/wiki/Shortest_path_problem#Algorithms | GA1 "Shortest Path Problems" | which algorithm for which graph: BFS (unweighted), Dijkstra (non-negative), Bellman-Ford (negative edges, O(VE)), Floyd-Warshall (all pairs, O(V³)) |
| https://en.wikipedia.org/wiki/Travelling_salesman_problem#Heuristic_and_approximation_algorithms | GA2 "TSP and NP-Hardness" | heuristics vs approximation algorithms (Christofides = 1.5-approximation; nearest neighbour = heuristic) |
| https://commons.wikimedia.org/wiki/File:SampleVertexCover.gif | Vertex Cover slide 1 | animated examples of vertex covers (and minimum ones) |

Exam-relevant points from these pages are already in the notes: graph terms/representations (`09-graphs-topo.md`), shortest paths
(`10-shortest-paths.md`), MST (`11-mst.md`), vertex cover/NP (`12-np-vertex-cover.md`), greedy/DP (`13-greedy-dp.md`), costs (`00-cheatsheet.md` §2).

Visualizers **not linked in the slides** (same site as the sorting/heap ones; check every step against the textbook tables, tie-breaking may differ):
https://www.cs.usfca.edu/~galles/visualization/Dijkstra.html ·
https://www.cs.usfca.edu/~galles/visualization/Prim.html ·
https://www.cs.usfca.edu/~galles/visualization/Kruskal.html ·
https://www.cs.usfca.edu/~galles/visualization/TopoSortIndegree.html ·
https://www.cs.usfca.edu/~galles/visualization/BFS.html

## Slides "Dynamic Programming" and HW9 (LeetCode)

| Problem | Where | Recurrence / cost |
|---|---|---|
| https://leetcode.com/problems/climbing-stairs/ | DP slide "Example 1 - Fibonacci" | f(n) = f(n−1) + f(n−2); O(n) table (exponential if naive recursion) |
| https://leetcode.com/problems/unique-paths/description/ | DP slide "Example 2 - Basic 2d DP Array" | f(i, j) = f(i−1, j) + f(i, j−1), first row/column = 1; O(m·n) |
| https://leetcode.com/problems/triangle/description/ | DP slide "Example 3 - 2d non-rectangular" | t[i][j] += min(t[i−1][j−1], t[i−1][j]) (edges have one parent); O(#entries) |
| https://leetcode.com/problems/edit-distance/description/ | DP slides "Example 4 - Edit Distance" | d[i][j] = d[i−1][j−1] if chars match, else 1 + min(d[i−1][j−1], d[i−1][j], d[i][j−1]); row/col 0 = i / j; O(m·n) |
| https://leetcode.com/problems/pascals-triangle/description/ | HW9 Q1 | row[i][j] = row[i−1][j−1] + row[i−1][j]; O(n²) |
| https://leetcode.com/problems/perfect-squares/description/ | HW9 Q2 | f(n) = 1 + min over squares s ≤ n of f(n − s); O(n√n) |
| https://leetcode.com/problems/count-square-submatrices-with-all-ones/description/ | HW9 Q4 (optional; hint: overwrite each 1 with the size of the largest square it completes) | d[i][j] = 1 + min(up, left, diag) when the cell is 1; answer = Σ d; O(m·n) |
| https://leetcode.com/problems/minimum-cost-for-tickets/description/ | HW9 Q5 (optional) | f(day) = min(f(day−1)+c1, f(day−7)+c7, f(day−30)+c30) on travel days; O(last day) |
| https://leetcode.com/problems/find-minimum-time-to-reach-last-room-i/description/ | HW9 Q3 ("explain why it can NOT be solved with DP") | moves can go in all 4 directions, so subproblems have no order to fill a table in (the dependency graph has cycles); use **Dijkstra** on the grid (arrival = max(t, moveTime) + 1), O(nm log(nm)) |

(Full HW9 solutions: see the HW8/HW9 solution notes when they exist; the recurrences above are the one-line versions. HW8 links no external pages.)

# Part 2 - Exam 2 material: hashing, STL, heaps, sorting (HW5-HW7)

## Visualizations (watch the textbook algorithm, then check it against `--show`)

| Link | Use it for | Caveat |
|---|---|---|
| https://www.cs.usfca.edu/~galles/visualization/ComparisonSort.html | insertion, merge, heap, quick sort animations (Sorting slides) | its quicksort partition is **not** the textbook 7.7.2 one, so use `study sort partition ... --show` for exam traces |
| https://www.cs.usfca.edu/~galles/visualization/Heap.html | min-heap insert / removeSmallest | it is 1-indexed like the textbook but doesn't show index 0 as the temp |
| https://www.cs.usfca.edu/~galles/visualization/OpenHash.html | separate chaining | may insert at the **front** of the list; the textbook (and HW5) append at the **end**, so trust the engine |
| https://www.cs.usfca.edu/~galles/visualization/ClosedHash.html | linear / quadratic / double hashing | its second hash function may differ from hash2(x) = R − (x mod R); check before trusting it |
| https://opendsa-server.cs.vt.edu/embed/quicksortAV | quicksort visualization (Sorting slides) | different partition variant; trust the engine for the exam |

## C++ reference pages (complexities to cite in analysis answers)

| Page | What to read |
|---|---|
| https://cplusplus.com/reference/unordered_map/unordered_map/ | member list; "Complexity" sections: average constant, worst linear |
| https://cplusplus.com/reference/unordered_map/unordered_map/operator[]/ | creates a default element if the key is missing (HW5 hint) |
| https://cplusplus.com/reference/unordered_set/unordered_set/ | same costs for sets |
| https://cplusplus.com/reference/set/set/ and https://cplusplus.com/reference/set/set/lower_bound/ | O(log n); range search with lower_bound / upper_bound |
| https://cplusplus.com/reference/queue/priority_queue/ | max-heap by default; `priority_queue<int, vector<int>, greater<int>>` for a min-heap |
| https://cplusplus.com/reference/algorithm/make_heap/ · https://cplusplus.com/reference/algorithm/pop_heap/ | HW7 C (myHeapSort): make_heap up to 3n comparisons, pop_heap up to 2 log n |
| https://cplusplus.com/reference/algorithm/sort/ · https://cplusplus.com/reference/algorithm/stable_sort/ | O(n log n); stable_sort keeps equal keys in order |
| https://cplusplus.com/reference/string/string/substr/ | HW5 Part 3b (Repeated DNA Sequences) |

## LeetCode problems (slides + homework)

| Problem | Where | Notes / bank |
|---|---|---|
| https://leetcode.com/problems/contains-duplicate/ | Leetcode Hashing slide | `notes/02` |
| https://leetcode.com/problems/two-sum/ | slide + Hashing slides "classic problem" | naive O(n²) / sort O(n log n) / hash O(n) avg |
| https://leetcode.com/problems/intersection-of-two-linked-lists/ | slide | hash set of nodes |
| https://leetcode.com/problems/valid-anagram/ | slide | counting map |
| https://leetcode.com/problems/longest-substring-without-repeating-characters/ | slide | map of last position |
| https://leetcode.com/problems/contains-duplicate-ii/ | slide + HW5 Part 3a | map value → last index |
| https://leetcode.com/problems/contains-duplicate-iii/ | slide + HW4 | sliding-window `set` + lower_bound, O(n log k) |
| https://leetcode.com/problems/repeated-dna-sequences/ | HW5 Part 3b | O(n) with unordered_map, O(n log n) with map |
| https://leetcode.com/problems/kth-largest-element-in-a-stream/ | HW6 Q3 | size-k min-heap |

## Background reading

| Link | Why |
|---|---|
| https://en.wikipedia.org/wiki/Lazy_deletion | HW5 5.7b answer cites it |
| https://www.javatpoint.com/counting-sort | Sorting slides, counting sort (light topic) |
| https://stackoverflow.com/questions/8269916/what-is-sliding-window-algorithm-examples | HW4 sliding-window hint |

# Part 3 - Exam 1 material: iterators, STL containers, Big-O, trees (HW1-HW4)

## Links

| Link | Where | Use |
|---|---|---|
| https://cplusplus.com/reference/stl/ | Exam 1 topics, C++ STL slides | container table (sequence / adaptors / associative / unordered) |
| https://cplusplus.com/reference/iterator/ | Exam 1 topics, Iterators slides | iterator categories table |
| https://cplusplus.com/reference/iterator/RandomAccessIterator/ · https://cplusplus.com/reference/iterator/BidirectionalIterator/ | Iterators slides, HW2 solutions | what random access adds: `+ n`, `- n`, `[]`, `<`, `it1 - it2` |
| https://cplusplus.com/reference/vector/vector/push_back/ · https://cplusplus.com/reference/vector/vector/insert/ · https://cplusplus.com/reference/vector/vector/erase/ · https://cplusplus.com/reference/list/list/insert/ | Iterators slides | return values, complexity, iterator validity (B4 below) |
| https://cplusplus.com/reference/set/set/ | HW4 | set members; `lower_bound` / `upper_bound` |
| https://en.wikipedia.org/wiki/Iterator | Iterators slides | why iterators (B1 below) |
| https://en.wikipedia.org/wiki/Big_O_notation#Matters_of_notation | HW1 solutions | why the professor writes ∈ O(g) (C1 below) |
| https://en.wikipedia.org/wiki/Time_complexity | Asymptotic Complexity Addendum | table of common classes (C2 below) |
| https://leetcode.com/problems/remove-element/description/ | HW2 | two-pointer overwrite, O(n) (`18-stl-iterators.md` §10.1) |
| https://leetcode.com/problems/remove-duplicates-from-sorted-array/description/ | HW3 | iterators only, O(n) |
| https://leetcode.com/problems/contains-duplicate-iii/description/ | HW4 | sliding-window `set` + `lower_bound`, O(n log k) |
| http://btv.melezinek.cz/binary-search-tree.html | Self-Balancing Trees slides | BST/AVL visualiser (check AVL traces) |
| https://visualgo.net/en/bst | AVL Tree Simulator slide | pick the "AVL Tree" tab first |
| https://www.cs.usfca.edu/~galles/visualization/SplayTree.html | Splay/B-trees slides | watch splaying (concept only) |
| https://visualgo.net/en/heap | HW6 solutions | heap insert / extract / buildHeap (1-indexed) |
| https://en.cppreference.com/w/cpp/utility/hash | Project 2 | `std::hash` for unordered containers |
| (not on the final) https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2006/n2027.html · https://cplusplus.com/reference/utility/move/ · https://en.cppreference.com/w/cpp/utility/move · https://en.cppreference.com/w/cpp/language/move_constructor · https://en.cppreference.com/w/cpp/algorithm/swap · https://en.wikipedia.org/wiki/C%2B%2B11#Rvalue_references_and_move_constructors · https://learn.microsoft.com/en-us/cpp/cpp/move-constructors-and-move-assignment-operators-cpp?view=msvc-170 · https://www.cprogramming.com/c++11/rvalue-references-and-move-semantics-in-c++11.html · https://www.geeksforgeeks.org/stdmove-in-utility-in-c-move-semantics-move-constructors-and-move-assignment-operators | Move Semantics slides | classes / move semantics: excluded from the final |

What follows was extracted from those pages and from slide images when the Exam 1 coach was built. Facts marked **[own knowledge]**
could not be fetched; pages were summarised by a small model, so verbatim wording is not guaranteed (rules and complexities were
cross-checked). The move-semantics part (Part A of the Exam 1 version) was dropped for the final.

## PART B - ITERATORS AND THE STL

### B1. Wikipedia "Iterator"
- Definition: an object that progressively provides access to each item of a collection, in order
  (like a database cursor). Operations: element access, traversal (move to next), initialise to first,
  report when exhausted. A collection may offer several iterators (forward/backward).
- C++ iterators generalise pointers: `*`, `->`, `++`. A range is `[begin(), end())`; `end()` is one
  *past* the last element, can be compared but not dereferenced. Distance between the bounds = number
  of items.
- Iterator type is separate from the container: `iterator`, `const_iterator`, `reverse_iterator`.
  `insert()`/`erase()` are container members that **take iterators**.
- **Categories** (increasing power): input, output, forward, bidirectional, random access (contiguous
  added in C++17). Arrays/vectors -> random access; sets (linked structure) -> bidirectional.
- Why iterators instead of index loops: counting loops do not suit structures with no or slow
  random access (lists, trees); uniform interface across containers (readability, reuse, resilience
  to changing the container); can enforce restrictions; can allow modification with predictable results.
- **Invalidation:** modifying structure can invalidate iterators; using an invalid one is undefined
  behaviour and need not be diagnosed. Keeping iterators valid costs efficiency; if you need stable
  iterators use a different container (list instead of vector).

### B2. cplusplus.com iterator categories (the table the slide asks about)

| Category | Adds | Expressions |
|---|---|---|
| all | copy-constructible, copy-assignable, destructible, incrementable | `X b(a); b = a; ++a; a++` |
| Input | `==`, `!=`, dereference as rvalue | `a == b`, `a != b`, `*a`, `a->m` |
| Output | dereference as lvalue (assign) | `*a = t`, `*a++ = t` |
| Forward | default-constructible, **multi-pass** | `X a; X()` |
| Bidirectional | can be decremented | `--a`, `a--`, `*a--` |
| Random access | arithmetic, ordering, compound assignment, offset deref | `a + n`, `n + a`, `a - n`, `a - b`, `a < b`, `a > b`, `a <= b`, `a >= b`, `a += n`, `a -= n`, `a[n]` |

- Each category includes all the requirements of the ones before it; every random-access iterator is a
  valid bidirectional, forward and input iterator. **Pointers are random-access iterators.**
- Constant iterators do not satisfy output-iterator requirements (deref gives a const reference).
- Container -> category: `vector`, `deque`, `array`: random access. `list`, `set`/`multiset`/`map`/
  `multimap`: bidirectional. `forward_list`: forward. (`set` iterators additionally point to **const**
  elements - you cannot modify a key in place.)
- Consequences you can be asked about:
  - `it + 3`, `it += 2`, `it[2]`, `it1 - it2`, `it1 < it2`, `std::sort` -> need random access (compile
    for `vector`, **not** for `list`/`set`). On a `list`, use `std::next(it, 3)` / `std::advance` (O(n)).
  - Loop conditions on non-vector containers must use `it != c.end()`, not `it < c.end()`.
  - `--it` needs bidirectional: fine for list/set/vector, not for forward_list.
- Other functions on that page: `advance`, `distance`, `begin/end`, `prev/next` (C++11), `back_inserter`,
  `front_inserter`, `inserter`, `make_move_iterator`, `reverse_iterator`, `move_iterator`, tags
  `random_access_iterator_tag` etc., `iterator_traits`.

### B3. cplusplus.com container table (stl/)
- Sequence: `array`, `vector`, `deque`, `forward_list`, `list`. Adaptors: `stack`, `queue`,
  `priority_queue` (use an underlying container). Associative: `set`, `multiset`, `map`, `multimap`.
  Unordered: `unordered_set/multiset/map/multimap`.
- Slides: array = fixed-size contiguous; vector = dynamic array; forward_list = singly linked; list =
  doubly linked; deque = blocks (a "map" array of pointers to chunks - see the Deque diagram: `map`
  -> `chunk 0/1/2`, `begin()` points into the first chunk past unused slots, `end()` into the last
  chunk). stack/queue default to `deque`; priority_queue defaults to `vector` (heap in an array;
  needs random access so it cannot use list). Ordered associative containers = BST, typically red-black.
  Unordered = hash tables (O(1) average, no ordered iteration, no efficient findMin/findInRange).
  `map::operator[]` exists; `multimap` has no `operator[]`.
- The member map shows list-only operations (`splice, remove, unique, merge, sort, reverse`) and
  associative-only operations (`count, find, equal_range, lower_bound, upper_bound`).

### B4. cplusplus.com method pages - the "section by section" comparison

#### vector::push_back (C++11: `push_back(const T&)` and `push_back(T&&)`; C++98 only the first)
- Appends after the last element; size +1; reallocation only if new size > capacity.
- **Return value: none.**
- **Complexity: constant amortized** (a reallocation step is linear in size).
- **Iterator validity: if a reallocation happens, ALL iterators, pointers and references are
  invalidated; otherwise only the `end()` iterator is** (references/pointers to existing elements stay valid).
- Exception safety: no realloc -> strong; with realloc -> strong if the type is copyable or no-throw
  movable, otherwise basic. (Ties to `noexcept` moves.)

#### vector::insert (signatures: single `const T&`, fill `(n, val)`, range `(first,last)`, move `T&&`, init-list)
- Inserts **before** `position` (a random-access iterator); size grows by the number inserted;
  inserting not at the end shifts later elements ("slower than a list or forward_list").
- **Return value: iterator to the first newly inserted element.**
- **Complexity: linear in the number of elements inserted PLUS the number of elements after `position`
  that must be moved** (plus a linear reallocation if capacity is exceeded; range insertion with only
  input iterators adds log overhead).
- **Iterator validity: if reallocation occurs, all iterators/pointers/references are invalidated;
  otherwise those at `position` and after are invalidated; those before `position` stay valid.**
- cplusplus example: `vector<int> v(3,100)`; `it = v.insert(it, 200)`; `v.insert(it,2,300)`;
  "`it` no longer valid, get a new one" `it = v.begin()`; `v.insert(it+2, other.begin(), other.end())`;
  `v.insert(v.begin(), myarray, myarray+3)` -> `501 502 503 300 300 400 400 200 100 100 100`.

#### vector::erase (single `position`, or range `[first,last)`)
- Removes and destroys; size shrinks. Erasing not at the end shifts later elements.
- **Return value: iterator to the element that now occupies the position of the last erased element;
  `end()` if the last element was erased.**
- **Complexity: linear in the number of erased elements (destruction) plus the number of elements after
  the last erased one (moving).**
- **Iterator validity: iterators, pointers and references at or after the erase point (position/first)
  are invalidated; those before remain valid.**
- Exception safety: erasing the last element never throws; otherwise basic guarantee.
- Slide "stale iterators": the return values of `insert` and `erase` are how you avoid stale iterators
  (`it = v.erase(it);`).

#### list::insert (compare each section with vector::insert)
- Same signatures, same parameters, **same return value** (iterator to the first inserted element);
  `position` is a **bidirectional** iterator (vector: random access).
- **Complexity: linear in the number of elements inserted only** (no shifting) - inserting one element
  at a known position is O(1).
- **Iterator validity: no changes - existing iterators stay valid.**
- Exception safety (cplusplus.com): **strong guarantee** for `list::insert` (no changes to the container if an exception is thrown); `vector::insert`/`erase` give only the basic guarantee (erasing the last element never throws).
- Slide moral: identical syntax/semantics, very different efficiency and invalidation rules.

#### set (cplusplus.com/set/set)
- Unique keys, ordered by strict weak ordering (`Compare = less<T>`); two elements are equivalent
  if neither precedes the other (equivalent elements cannot coexist). Elements are **const** once
  inserted (can be inserted/removed, not modified). "Typically implemented as binary search trees."
  `iterator` and `const_iterator` are **bidirectional**; all point to const elements.
  Properties: associative, ordered, set, unique keys, allocator-aware.
  Slower than `unordered_set` for single-key lookup but supports direct iteration over ordered subsets.
- **set::insert:** `pair<iterator,bool> insert(const value_type&)` (+ `T&&`); hint version
  `iterator insert(const_iterator hint, val)`; range and init-list versions return void.
  `pair.first` = iterator to the new or the already-present equivalent element; `pair.second` = true iff
  inserted. **Complexity: logarithmic in size** (amortized constant with an optimal hint); range:
  N log(size+N) (linear if the range is already sorted). **Iterator validity: no changes.**
- **set::erase:** (1) `erase(position)` returns iterator to the next element (C++11; **void in C++98**);
  (2) `erase(const value_type& val)` returns the **number of elements erased** (0 or 1);
  (3) `erase(first,last)` returns iterator following the last removed (void in C++98).
  **Complexity: (1) amortized constant; (2) logarithmic in size; (3) linear in distance(first,last).**
  **Iterator validity: only iterators/pointers/references to the erased elements are invalidated.**
- **set::find:** iterator to the element or `end()`. **Logarithmic.** No iterator changes.
- **set::lower_bound(val):** iterator to the first element that is **not less than** `val` (>= val) or
  `end()`. **set::upper_bound(val):** iterator to the first element **greater than** `val` (> val) or
  `end()`. Both **logarithmic**, no iterator changes. (For a set, `lower_bound` returns the element itself
  if present, `upper_bound` never does.)
- cplusplus example: insert 10,20,...,90; `itlow = lower_bound(30)` (points to 30), `itup = upper_bound(60)`
  (points to 70, not 60); `erase(itlow, itup)` removes 30..60 -> `10 20 70 80 90`.
  Deleting all keys in [a,b] from a set: **O(log n + k)** (two logarithmic bounds + linear range erase),
  not O(k log n).

### B5. Slide demo: erase inside a loop (Iterator Demo slide)
Slide code: `for (auto it = nums.begin(); it != nums.end(); ++it) if (*it % 5 == 0) it = nums.erase(it);`
- **Bug:** `erase` already returns the iterator to the *next* element; the loop's `++it` then skips it.
  If the erased element was the last, `it == end()` and `++it` is undefined behaviour. It "works" on the
  demo data only because the element after every multiple of 5 is never itself a multiple of 5 and 9999
  is not removed. "Print every number that's not erased" exposes it (the element after each erased one is
  never printed).
- **Fix:** `for (auto it = nums.begin(); it != nums.end(); ) { if (*it % 5 == 0) it = nums.erase(it); else ++it; }`
- **Not reassigning `it`** (just `nums.erase(it)`): vector - `it` is stale (UB; may seem to work until
  a bad moment, as the slide warns); list - the erased node is freed, `it` dangles (UB, often a crash).
- Timing moral: for vector each erase is O(n) (shift) -> Theta(n^2) total for removing a constant fraction;
  for list each erase is O(1) -> Theta(n). (Idiomatic O(n) for vector: erase-remove. [own knowledge])
- Other slide rules: prefix `++it` (postfix must copy the old iterator); `rbegin()` is the last element,
  `rend()` is one before the first, `++` on a reverse iterator moves backwards; range-for when not
  inserting/erasing (by value for cheap types, `const auto&` for expensive, `auto&` to modify); iterators
  when inserting/erasing, going backwards (pre-C++20), advancing >1, using STL algorithms, looking at two
  elements per iteration; loop index only for pointer arithmetic such as binary search midpoint.

### B6. Possible exam questions from these sources (STL)
- Fill a table comparing `vector::insert` vs `list::insert` (return, complexity, iterator validity,
  iterator category of `position`).
- Which iterators are invalidated by `push_back` / `insert` / `erase` on a vector? On a list/set?
- What does `erase` return in vector/list/set; what does `set::erase(val)` return?
- Trace code mixing `insert`/`erase` return values; find the stale-iterator bug.
- Complexity of erasing a range from a set / vector / list.
- `lower_bound` vs `upper_bound` on a set; give outputs for a small set.
- Which containers support `it + n`, `it < it2`, `--it`? Why can't `std::sort` run on a list?
- Why is `++it` preferred? Why do `rbegin()/rend()` work as they do?
- Name the iterator category and the underlying structure for vector/list/deque/set.

---

## PART C - BIG-O RESOURCES AND SLIDE IMAGES

### C1. Wikipedia "Big O notation"
- Formal: `f(x) = O(g(x))` iff there is a constant M > 0 with `|f(x)| <= M g(x)` for all x in the domain
  (implied constant M; only its existence matters). Properties: product `O(g1)O(g2)=O(g1 g2)`; sum
  `O(g1)+O(g2)=O(max(g1,g2))`; constant factors irrelevant `O(k g) = O(g)`.
- **Matters of notation (why the professor writes ∈):**
  - The "=" in `f(x) = O(g(x))` is an abuse of notation: it suggests a symmetry the statement does not
    have. De Bruijn: `O(x) = O(x^2)` is true but `O(x^2) = O(x)` is false. Knuth calls these
    **"one-way equalities"** (reading them backwards would let us "deduce ridiculous things" such as
    n = n^2). Knuth: mathematicians use "=" like English "is" ("Aristotle is a man", not vice versa).
  - **Set notation** `f(x) ∈ O(g(x))` ("f is an element of O(g)") treats `O(g)` as the *class of all
    functions h with h = O(g)*, which removes the asymmetry problem. The "=" remains customary and is
    handier for chains like `f = g + O(h) = O(k)`.
  - Vinogradov's `≪` / `≫` are symmetric-safe alternatives, rare in CS.
  - Big-O is an italic capital O (some authors use calligraphic).
- **Bachmann-Landau family** (Wikipedia table; formal definitions):

| Symbol | Name | Informal | Formal |
|---|---|---|---|
| O | Big O | bounded above by a constant multiple of g | ∃k>0 ∀n: \|f(n)\| ≤ k·g(n) (equivalently sup \|f\|/g < ∞) |
| o | Little o | dominated by g (grows strictly slower) | ∀k>0 ∃n0 ∀n>n0: \|f(n)\| ≤ k·g(n) (equivalently lim f/g = 0) |
| Θ | Big Theta | bounded above and below by constant multiples of g (same order) | ∃k1,k2>0: k1 g(n) ≤ f(n) ≤ k2 g(n); equivalently f=O(g) and g=O(f) |
| Ω (Knuth, CS use) | Big Omega | bounded below by a constant multiple of g | ∃k>0: f(n) ≥ k·g(n) (equivalently inf f/g > 0) |
| ω | Little omega | dominates g (grows strictly faster) | ∀k>0 ∃n0 ∀n>n0: f(n) > k·g(n) (equivalently lim f/g = ∞) |
| ∼ | Asymptotic equivalence | equal asymptotically | lim f/g = 1 (equivalently f - g ∈ o(g)) |
| Ω (Hardy-Littlewood, number theory) | | **not** dominated by g (negation of o) | ∃k>0 ∀n0 ∃n>n0: \|f(n)\| ≥ k g(n) |

  Watch out: Weiss/the professor use the **Knuth/CS** Ω (lower bound). Hardy-Littlewood's Ω is the
  negation of o (infinitely-often lower bound) - different. Also Ω+/Ω-/Ω± variants exist.
- The page's list of orders (slowest first): O(1), O(α(n)) inverse Ackermann, O(log log n), O(log n),
  O((log n)^c) polylog, O(n^c) with 0<c<1 fractional power, O(n), O(n log* n), O(n log n),
  O(n^2), O(n^c) polynomial, sub-exponential (L-notation), O(c^n), O(n!).

### C2. Wikipedia "Time complexity" - table of common classes (addendum links here)
| Name | T(n) | Example algorithms |
|---|---|---|
| constant | O(1) | array access, median of sorted array |
| inverse Ackermann | O(α(n)) | amortized union-find |
| iterated log | O(log* n) | |
| log-log | O(log log n) | |
| logarithmic | O(log n) | binary search |
| polylogarithmic | (log n)^k | |
| fractional power | O(n^c), 0<c<1 (√n, n^(2/3)) | k-d tree range search |
| linear | O(n) | linear search, min/max of unsorted array |
| linearithmic | O(n log n) | merge sort, heap sort, FFT, optimal comparison sorts |
| quasilinear | n·(log n)^k | |
| quadratic | O(n^2) | bubble/insertion/selection sort |
| cubic | O(n^3) | naive matrix multiply |
| polynomial (P) | n^k | |
| exponential | 2^poly(n) (e.g. 2^n) | TSP by DP, brute-force subsets |
| factorial | O(n!) | brute-force TSP, permutations |
- Definitions: logarithmic - **base does not matter** (differs by a constant factor); linear - at most
  c·n; quasilinear = n log^k n (linearithmic is k = 1); polynomial = bounded by n^k for some constant k;
  **superpolynomial** = not bounded by any polynomial (exponentials qualify). Worst case = max over
  inputs of size n; average case = mean.
- The slide hierarchy (consistent with the table): `1 < log* n < log log n < log n < log^2 n < sqrt(n) < n
  < n log log n < n log n < n log^2 n < n sqrt(n) < n^2 < n^3 < 2^n` (and n! beyond 2^n).

### C3. Slide images in the Algorithm Analysis / Addendum PDFs

**"Complexity Class Growth" (Algorithm Analysis slide 4)** - a spreadsheet; all logs base 2.
Notes on the slide: (1) `log n^2 = 2 log n = O(log n)`; (2) `log^2 n` is another way to write `(log n)^2`;
(3) "All logs are base 2".

| N | 1 | log*n | log log n | log n | log n^2 | log^2 n | sqrt(n) | n |
|---|---|---|---|---|---|---|---|---|
| thousand (10^3) | 1 | 3.79 | 3.32 | 9.97 | 19.93 | 99.32 | 31.6 | 1000 |
| million (10^6) | 1 | 4.11 | 4.32 | 19.93 | 39.86 | 397.27 | 1000.0 | 10^6 |
| billion (10^9) | 1 | 4.26 | 4.90 | 29.90 | 59.79 | 893.85 | 31622.8 | 10^9 |
| trillion (10^12) | 1 | 4.34 | 5.32 | 39.86 | 79.73 | 1589.07 | 10^6 | 10^12 |
| quadrillion (10^15) | 1 | 4.40 | 5.64 | 49.83 | 99.66 | 2482.92 | 31622776.6 | 10^15 |

| N | n log log n | n log n | n log^2 n | n sqrt(n) | n^2 | n^3 | 2^n |
|---|---|---|---|---|---|---|---|
| thousand | 3317 | 9966 | 99317 | 31623 | 10^6 | 10^9 | 1.07E+301 |
| million | 4316983 | 19931569 | 397267426 | 10^9 | 10^12 | 10^18 | #NUM! |
| billion | 4901945847 | 29897352854 | 8.94E+11 | 3.16E+13 | 10^18 | 10^27 | #NUM! |
| trillion | 5.32E+12 | 3.99E+13 | 1.59E+15 | 10^18 | 10^24 | 10^36 | #NUM! |
| quadrillion | 5.64E+15 | 4.98E+16 | 2.48E+18 | 3.16E+22 | 10^30 | 10^45 | #NUM! |

Reading it: `#NUM!` is the spreadsheet overflowing (2^1000 = 1.07E+301 still fits a double; 2^1024 does
not) - i.e. 2^n is hopeless beyond tiny n. `log*n` in the slide is not the usual integer iterated log
(the slide shows 3.79 for 1000 where the integer value is 4) - it is just slowly increasing; don't
compute it. Takeaways: log n is ~20 at a million; n log n at 10^6 is ~2x10^7 (fine); n^2 at 10^6 is
10^12 (minutes-hours at 10^9 ops/s); n^3 at 10^6 is 10^18 (decades).

**"Other Formal Definitions" (Algorithm Analysis slide 12, from Weiss ch. 2):**
- **Def 2.1** `T(N) = O(f(N))` if there are positive constants c and n0 such that `T(N) ≤ c f(N)` when `N ≥ n0`.
- **Def 2.2** `T(N) = Ω(g(N))` if there are positive constants c and n0 such that `T(N) ≥ c g(N)` when `N ≥ n0`.
- **Def 2.3** `T(N) = Θ(h(N))` if and only if `T(N) = O(h(N))` **and** `T(N) = Ω(h(N))`.
- **Def 2.4** `T(N) = o(p(N))` if, **for all** positive constants c, there exists an n0 such that
  `T(N) < c p(N)` when `N > n0`. Less formally, `T(N) = o(p(N))` if `T(N) = O(p(N))` and
  `T(N) ≠ Θ(p(N))`.
- Slide 11 (text): "`f(n) = O(g(n))` if for some positive constant c there exists N0 such that
  `f(n) ≤ c·g(n)` for all values ≥ N0" - and "technically O(n^3) for a single pass over an array is
  correct, but not credit-worthy; you are assumed to state the tightest bound you know".

**Addendum symbols (lost in text conversion):** the informal-definitions paragraph reads:
- **o** is slower-growing (faster algorithm).
- **ω** is faster-growing (slower algorithm); typically used for lower bounds rather than for actual algorithms.
- **Θ** is the same asymptotic growth rate. There is no "big theta" and "little theta", only theta.
- **O** is an upper bound, "no slower than" / "at least as fast as".
- **Ω** is a lower bound, similar to ω; used for "can't do better than".
- Faster growth = higher runtime = slower algorithm. `O(n)` is "faster than `O(n^2)`" but also
  "slower-growing than `O(n^2)`".
- For logarithmic, polynomial, exponential functions (and combinations) the hierarchy is strict: any two
  classes are related by o, ω or Θ, and tight Big-O = Θ. **This fails for periodic/piecewise functions**
  (e.g. f(n) = n for even n, 1 for odd n is O(n) but not Θ(n), not o(n) and not ω(n)).
- Worked example: selection sort is O(n^2) -> the *problem* of sorting is O(n^2) (maybe not tight); the
  lower-bound proof (Weiss 7.8) gives Ω(n log n) for comparison sorting; merge sort is O(n log n) -> the
  problem is Θ(n log n). The complexity of a problem = complexity of the most efficient solution.

### C4. Possible exam questions from these sources (Big-O)
- Why does the professor write `f ∈ O(g)` instead of `f = O(g)`? Give the O(x)=O(x^2) argument.
- Define O, Ω, Θ, o formally (Defs 2.1-2.4); decide o/ω/Θ/O/Ω relations between given functions.
- Is "merge sort is O(n^2)" correct? Would it get credit? Why?
- Order a list of functions by growth and name the classes; estimate run time for n = 10^6 from the table.
- Prove a Θ / little-o claim with explicit constants; show `2n ∉ o(n)` (take c = 1).
- Given an upper bound from an algorithm and a lower bound from a proof, what is known about the problem?

---

## PART D - TREE SLIDES (images) AND SIMULATORS

### D1. Simulators (one line each)
- **btv.melezinek.cz/binary-search-tree.html** [own knowledge: interactive BST/AVL visualiser used on the
  slides] type a value and insert/delete; pick AVL mode so it rotates; use it to check hand traces.
- **visualgo.net/en/bst** (read) - **select the "AVL Tree" tab first** (the default makes a plain BST). Create
  a random or minimum-height AVL tree, then `Insert(v)`/`Remove(v)` with step playback (Spacebar,
  left/right arrows). A duplicate is shown as `-2` on a node (frequency count) - the slide mentions it.
  Removal of a two-child node uses the successor. Balance factor = left height - right height; +-2 triggers
  one of four rotation cases; removal can chain rotations.
- **cs.usfca.edu/~galles/visualization/SplayTree.html** [own knowledge] Insert/Delete/Find boxes with
  animation speed slider; watch the node splayed to the root (find, insert and delete all splay).

### D2. Self-Balancing Trees slides (diagrams)
**Trees vocabulary slides:** a tree is empty or a root plus zero or more non-empty subtrees joined by an edge
from the root. Depth of a node = length of the unique root-to-node path (root depth 0). Height of a node =
length of the longest path down to a leaf (leaves height 0). Height of a tree = height of the root = depth of
the deepest leaf. Length of a path = number of **edges**. Siblings = same parent; ancestors = parent,
grandparent, ...; descendants = child, grandchild, ....
(Exam convention: empty tree height = -1.)

**BST insertion (Weiss Fig 4.22):** before `6(2(1,4(3,)),8)`; insert 5 -> goes right of 4 (dashed edge):
`6(2(1,4(3,5)),8)`.
```
      6                6
     / \              / \
    2   8            2   8
   / \              / \
  1   4            1   4
     /                / \
    3                3   5
```
**BST deletion (Figs 4.24, 4.25):**
- Node with one child (4, child 3): the child moves up: `6(2(1,4(3,)),8)` -> `6(2(1,3),8)`.
- Node with two children (2): before `6(2(1,5(3(,4),)),8)`; replace 2 by **3 = the smallest key in its right
  subtree**, then remove 3 from where it was (its right child 4 moves up under 5): `6(3(1,5(4,)),8)`.
```
     6                 6
    / \               / \
   2   8     ==>     3   8
  / \               / \
 1   5             1   5
    /                 /
   3                 4
    \
     4
```
**Wording trap:** the slide text says "replace it with the next lowest element", but the figure and the
textbook (`findMin(t->right)`) use the smallest element of the **right** subtree, i.e. the in-order
*successor*. (The in-order predecessor, largest in the left subtree, would also be a valid BST rule, but
use the textbook's.) The successor has 0 or 1 children because it has no left child (otherwise that child
would be smaller).

**AVL Trees slide:** AVL = self-balancing BST where the heights of the two child subtrees of any node
differ by at most one. Lookup/insert/delete O(log n) in average **and worst** cases. Insertion: at most one
single or double rotation at the lowest imbalanced node on the path from the inserted node up to the root.
Deletion: may need several rotations. Check the balance of every node on the path from the inserted/deleted
position back to the root (for a two-child deletion: from the original position of the node moved up) and
update heights.

**"AVL Tree Nodes and Height" table (image):** `S(h) = S(h-1) + S(h-2) + 1` (min nodes), max = `2^(h+1) - 1`.

| h | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| min nodes | 1 | 2 | 4 | 7 | 12 | 20 | 33 | 54 | 88 | 143 | 232 | 376 | 609 | 986 | 1596 | 2583 |
| max nodes | 1 | 3 | 7 | 15 | 31 | 63 | 127 | 255 | 511 | 1023 | 2047 | 4095 | 8191 | 16383 | 32767 | 65535 |

| nodes n | min height | max height |
|---|---|---|
| 100 | 6 | 8 |
| 300 | 8 | 10 |
| 1000 | 9 | 13 |
| 3000 | 11 | 15 |

(Reason: min height = smallest h with 2^(h+1)-1 >= n; max height = largest h with S(h) <= n.
We also computed 5000 -> min 12, max 16.) This is why we care that a height-h AVL tree has a *minimum*
size: it bounds the maximum height for n nodes (about `1.44 log2(n+2)`).

**"Balancing AVL Trees" slide:** tree `2(1,4(3,5))`. "How much can one insertion/deletion imbalance it?" -
one update changes the height of a subtree by at most 1, so a balance difference can reach 2 and no more
(never 3). Verified with tools/avl.py: insert 6 or 7 -> checked 5,4,2 -> imbalance at 2 (right-right) ->
`4(2(1,3),5(,6))`; delete 1 -> only node 2 is checked, imbalance at 2, **4's children are equal height
so a single (right-right) rotation** -> `4(2(,3),5)`; insert 0 -> no rotation (checked 1, 2).

### D3. AVL Tree Rotations slides - reconstructed and verified with tools/avl.py

#### D3a. Single rotation (right-right): insert 95
Start tree (notation; all balanced, verified):
```
59(33(16(5(4,14(9,)),25(21,30(27,))),50(47,54(52,))),78(63(62,72(66,76)),90(87(84(,85),88),97(92(91,94),98(,99)))))
```
Insert 95: it becomes a leaf, the right child of 94 (search path 59 -> 78 -> 90 -> 97 -> 92 -> 94 -> right).
- **Nodes checked** (parent upward): 94, 92, 97, 90, **78**, 59. 94/92/97/90 are balanced (heights
  1, 2, 3, 4 respectively after the insert; 90's children 87 (h2) and 97 (h3) differ by 1).
- **78 is the lowest imbalanced node**: left child 63 has height 2; right child 90 has height 4 (difference 2).
- The insertion went into the **right subtree of the right child** of 78 (via 90 -> 97 ...), so it is
  **right-right** = one single **counter-clockwise** rotation of the subtree rooted at 78
  (textbook `rotateWithRightChild`).
- Slide's list of changes (k1 = 78, k2 = 90; X = 63-subtree, Y = 87-subtree, Z = 97-subtree):
  1. 90 replaces 78 as root of the subtree, so **59's right child becomes 90**;
  2. **78 becomes 90's left child**;
  3. **87** (90's old left child, whose key is between 78 and 90) **becomes 78's right child** - the slot
     90 vacated;
  4. 78's left subtree (63...) and 90's right subtree (97...) stay where they are; recompute the heights
     of 78 and 90 (the two moved nodes) from their children. (The textbook code orders these steps
     differently for efficiency.)
- Result: `59(33(...unchanged...),90(78(63(62,72(66,76)),87(84(,85),88)),97(92(91,94(,95)),98(,99))))`.
  Heights after: 78 -> 3, 90 -> 4 (= the height of 33, root 59 balanced).

Subtree at 78 BEFORE the rotation (after inserting 95; imbalance at 78):
```
            78
        /           \
  63                      90
  /   \                 /         \
62     72            87                 97
       /  \        /    \           /      \
     66   76    84      88     92           98
                   \           /  \            \
                   85        91    94          99
                                      \
                                      95
```
Subtree AFTER (90 is the new subtree root; 59's right child):
```
                          90
                    /             \
            78                          97
        /         \                 /      \
  63                 87        92           98
  /   \            /    \      /  \            \
62     72       84      88   91    94          99
       /  \        \                  \
     66   76       85                 95
```
Slide's last exercise: **delete 50** from the first tree. 50 has two children (47, 54(52)); replace with
the min of its right subtree = **52** (54's left child). Checked path (from 54, the original position of
the moved node): 54, 52, 33, 59. At 33: left child 16 has height 3, right child (52) has height 1 ->
imbalance; 16's children 5 and 25 have **equal** heights (2, 2), so it is a **left-left single rotation**
(case 1), not a double one (the "tie" case on deletion). Result:
`59(16(5(4,14(9,)),33(25(21,30(27,)),52(47,54))),78(...unchanged...))`.

#### D3b. Double rotation (right-left): insert 26
Start tree (verified balanced):
```
34(19(4(3,5),27(23(21,25),30(,33))),75(47(35(,38),58(,74)),89(83(,84),97(,98))))
```
Insert 26: path 34 -> 19 -> 27 -> 23 -> 25, and 26 > 25 so it becomes the **right child of 25**.
- **Nodes checked:** 25, 23, 27, **19**, 34. Lowest imbalanced = **19** (left child 4 has height 1, right
  child 27 has height 3).
- From 19 the insertion went **right** (to 27) and then **left** (to 23, inside 27's left subtree) - i.e. into the
  **left subtree of 19's right child** -> **right-left** = double rotation (textbook `doubleWithRightChild`: rotate 27 with
  its left child 23 (clockwise), then 19 with its new right child 23 (counter-clockwise)).
- After the **first** rotation (clockwise at 27): `19(4(3,5),23(21,27(25(,26),30(,33))))` - now a
  **right-right** imbalance, which the second rotation (counter-clockwise at 19) fixes.
- Slide's net list of changes:
  1. **23 becomes the subtree root** (34's left child) - 23 is 19's right-left grandchild;
  2. **19 becomes 23's left child**;
  3. 23's old left child **21 becomes 19's right child**;
  4. **27** (19's old right child) **becomes 23's right child** - it "stays where it is" because it moved
     clockwise in rotation 1 and counter-clockwise in rotation 2;
  5. 23's old right child **25 becomes 27's left child** (26 still under 25).
- Result: `34(23(19(4(3,5),21),27(25(,26),30(,33))),75(...unchanged...))`.
```
BEFORE (subtree at 19)             AFTER
        19                              23
      /    \                          /    \
     4      27                      19      27
    / \    /   \                   /  \    /   \
   3   5  23    30                4    21 25    30
         /  \     \              / \      \       \
       21    25    33           3   5     26      33
               \
               26
```

### D4. Splay Trees and B-Trees slides (concept level only - step-by-step is NOT tested)

#### Splay (professor: knowledge + complexities)
- Amortized cost: for M operations with total O(M·f(N)) regardless of the sequence, the average per
  operation is O(f(N)) = **amortized running time**; individual operations can still be expensive.
  Plain BST: M ops O(M·N) worst case. AVL: M ops O(M log N), every op O(log N) worst case.
- **Splay tree: amortized O(log N) per operation (worst-case single op O(N)); no height/balance information
  stored.** Idea: after every `find` (and insert/delete) bring the accessed node to the root with rotations,
  so repeated accesses are fast and other nodes move closer to the root.
- **A simple idea that fails:** after find, do single rotations bottom-up. Counter-example: insert 1,2,...,N
  (each insert becomes the root by a single rotation, building a left-going chain; total only O(N)); then
  access 1, 2, 3, ... : each access costs O(N) to find and O(N) to rotate up, so the sequence is Theta(N^2) -
  not logarithmic amortized.
  Slide figure (Access 1 in the chain `6-5-4-3-2-1`): 1 is rotated up one step at a time and the chain
  just flips to the other side (`1 - 6 - 5 - 4 - 3 - 2`).
- **The right way:** bottom-up along the access path, rotating at X (non-root, with parent P, grandparent G):
  - P is the root -> single rotation (**zig**);
  - X is the opposite-side child of P and P is the opposite-side child of G -> **zig-zag** (a standard AVL
    double rotation): `G(P(A,X(B,C)),D)  ->  X(P(A,B),G(C,D))`;
  - X and P are same-side children (left-left or right-right) -> **zig-zig**: rotate G-P first, then P-X:
    `G(P(X(A,B),C),D)  ->  X(A,P(B,G(C,D)))`.
  Figure ("Roughly halving depth of most nodes"): splaying k1 in a 5-deep tree does one zig-zag then one
  zig-zig and ends with k1 at the root and the path nodes at about half their old depth.
- Example slide: insert 1..7 (chain `7(6(5(4(3(2(1,),),),),),)`), access 1 -> final
  `1(,6(4(2(,3),5),7))` (verified by simulation). The long path is roughly halved in depth; the slide's
  remark: later accesses to 2, 3, ... cost about N/4 of the root and so on, shrinking to about log N.
- Analysis: "hard (later chapter)". It can be proved O(log N) amortized per operation. Long access path =
  expensive now but rotations help future operations; cheap access = rotations matter less.
- **Deletion:** splay the node to the root; remove it (two subtrees); splay the largest element of the left
  subtree to its root (it then has no right child); attach the right subtree as its right child.
  Slide example (Univ. of Washington) delete 8 from `10(5(2,8(6,9)),15(13,20))`: splay 8 (zig-zag) ->
  `8(5(2,6),10(9,15(13,20)))`; remove 8; splay 6 in the left tree (zig) -> `6(5(2,),)`; attach right
  -> `6(5(2,),10(9,15(13,20)))`. (Verified.)
- Splay is "much simpler to program with fewer cases" and needs no balance info.
- Exercise slides: 4.26 (double rotation without two single rotations), 4.27, 4.28; find 3, 9, 1, 5 and
  delete 6 in the tree `10(4(2(1,3),6(5,8(7,9))),11(,12(,13)))`.

#### B-trees (concept level)
- Motivation: tree too large for memory; disk I/O is far slower than instructions (one access ~ 4M
  instructions). Example: 10M records of 256 bytes, 32-byte keys. AVL worst case 1.44 log N levels with each
  access costly -> need smaller trees: an M-ary tree has height log_M N (figure: 5-ary tree with 31 nodes =
  1 + 5 + 25).
- **Definition (slide):** M-ary tree where data is stored **at the leaves**; non-leaf nodes store up to M-1
  keys to guide search (key i = smallest key in subtree i+1); root is a leaf or has between 2 and M children;
  every other non-leaf has between ceil(M/2) and M children (at least half full); all leaves are at the same
  depth and hold between ceil(L/2) and L items. M and L are chosen from the disk block size.
- Sizing example: block 8192 B, key 32 B, branch 4 B -> internal node = 32(M-1) + 4M = 36M - 32 <= 8192
  -> **M = 228**; record 256 B -> 32 per block -> **L = 32**, so leaves hold 16-32 records; internal nodes
  have >= 114 branches; 10M records -> 625,000 leaves (10M/16 worst case); depth about log_{M/2} N
  (worst case leaves on level 4); root and first level can be cached.
- Figure "Example B-tree of order 5" (M=5, L=5): root keys `41 66 87`; second level
  `[8 18 26 35] [48 51 54] [72 78 83] [92 97]`; leaves
  `[2 4 6] [8 10 12 14 16] [18 20 22 24] [26 28 30 31 32] [35 36 37 38 39] | [41 42 44 46] [48 49 50]
  [51 52 53] [54 56 58 59] | [66 68 69 70] [72 73 74 76] [78 79 81] [83 84 85] | [87 89 90] [92 93 95] [97 98 99]`.
- **Insertion:** put it in the leaf; if the leaf is full split it in two (parent gains a child); if the parent
  overflows split upward recursively; splitting the root adds a new root with two children - **the only way
  the tree gets deeper**. Slide examples: insert 57 (fits in leaf `54 56 58 59`, which becomes full);
  insert 55 (leaf full -> split `54 55 56 | 57 58 59`, parent becomes `48 51 54 57`); insert 40 (leaf
  `35..39` splits `35 36 37 | 38 39 40`, its parent had 5 children -> splits into `[8 18]` and `[35 38]`, the
  root gains key 26: `26 41 66 87`).
- **Deletion:** delete from the leaf; if the leaf drops below its minimum, adopt an item from a neighbour if
  possible, otherwise **merge** with the neighbour (parent loses a branch; continue upward recursively).
  Slide example: delete 99 -> leaf `97 98` is below the minimum and the neighbour `92 93 95` has no spare ->
  merged into `92 93 95 97 98`; the parent `[87 92]` now has too few children and **adopts** a child
  (`83 84 85`) from its neighbour, so keys shift: parent `[87 92]`, neighbour `[72 78]`, root key 83.
- B-tree complexity (high level): depth O(log_{M/2} N) disk accesses; **[own knowledge]** insert/delete/find
  O(log N) with the logarithm base ~M/2, and within a node O(log M) or O(M) work.

### D5. Possible exam questions from these sources (Trees)
- Reproduce and justify the right-right and right-left rotation examples (name nodes checked, lowest
  imbalanced node, rotation, final tree); list the pointer changes.
- Delete 50 from the 59-tree: why a single rotation? Why does the check start at 54?
- For n = 5000 nodes, give the min and max possible AVL height.
- Why is splaying with single rotations only not O(log N) amortized? (insert 1..N then access 1..N)
- State the splay amortized/worst complexities; describe zig-zig vs zig-zag at concept level.
- Describe B-tree structure/invariants, why disk-based, and what makes it grow deeper; compute M, L from sizes.
