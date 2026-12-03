# 16 — Splay Trees, Amortized Cost, Tree Traversals, B-Trees, STL set/map

> **For the final.** Most likely: **complexity** ("insert into a splay tree: average / worst / worst-case amortized" = O(log N) / O(N) /
> O(log N); B-tree disk accesses O(log_{M/2} N); set/map O(log N) worst) and **short answer** (what amortized means, why B-trees suit disks,
> what grows a B-tree, what `lower_bound` returns). `set`/`map` also appear inside **design** and **coding** answers (ordered data, range queries).

Scope reminder (professor, still true for the final): textbook **§4.5–4.8 are HIGH-LEVEL ONLY**. You will NOT be asked to draw a splay or B-tree
insertion/deletion step by step or to code them. You WILL be asked for general knowledge and complexities
("list the complexity of inserting into a splay tree in a) average case, b) worst case, c) worst-case amortized").
Sources: Weiss 4th ed. §4.5–4.8; slides "Splay Trees/B-trees" (Stamos); HW4 Q5; slides "C++ STL".

Contents: 1 Amortized cost · 2 Splay trees · 3 Traversals revisited (§4.6) · 4 B-trees · 5 STL set/map (§4.8) · 6 Red-black note · 7 Master checklist

---

## 1. Amortized cost vs average case vs worst case

### Definition (book §4.5 and slides)
Suppose a sequence of **M** operations (insert / delete / find) has total worst-case cost **O(M · f(N))**
**irrespective of which sequence** it is. Then the **amortized running time is O(f(N))** per operation.

- It is a **worst-case guarantee over a whole sequence**: *no* sequence of M operations can cost more than O(M f(N)).
- **Caveat (slide):** *individual operations in the sequence can be expensive.* One operation may cost Θ(N); the
  expensive ones are paid for by many cheap ones.
- Book: for a splay tree the bound holds for "any M consecutive operations **starting from an empty tree**".
- Same word you already know from `vector::push_back`: one push_back can cost O(N) (reallocation) but M push_backs cost
  O(M), so push_back is **amortized O(1)**.

### Three different guarantees — do not mix them up

| Guarantee | What is bounded | Needs randomness? | Can one op be bad? |
|---|---|---|---|
| **Worst-case per operation** (AVL: O(log N)) | every single op | no | no |
| **Worst-case amortized** (splay: O(log N)) | total of any M ops divided by M, for the worst possible sequence | no | **yes** (one op may be Θ(N)) |
| **Average case** (plain BST: O(log N)) | expected cost over a *distribution of inputs* (e.g. random insertion order) | **yes** (assumes "random" data) | yes, and an adversarial input breaks it |

Strength ordering: worst-case per-op O(f) ⇒ amortized O(f) ⇒ (nothing about) average on adversarial data.
A per-operation worst-case bound is stronger than an amortized bound with the same function.

### HW4 Q5 — model answer
*"Splay trees guarantee logarithmic worst-case amortized insertions, deletions, and searches. Explain what this means,
and how it differs from logarithmic average-case insertions, deletions, and searches in a regular BST."*
(The official HW4 solutions only say "discussed in class"; this answer is built from the slides and book §4.5.)

> **Amortized, worst case:** For **every** sequence of M operations (starting from an empty tree), the **total** time is
> O(M log N), so the cost *per operation, averaged over the sequence,* is O(log N). The guarantee holds for the worst
> possible sequence — there are no bad input sequences. It does **not** say each operation is O(log N): a single
> splay operation can still take Θ(N) (e.g. accessing the deepest node of a long chain), but then the restructuring
> (rotations to the root, roughly halving the depth of the nodes on the access path) makes the tree better and pays
> for it with later cheap operations.
>
> **Average case in a regular BST:** the O(log N) is an *expected* cost that assumes the input is random (e.g. keys
> inserted in random order, so the tree is typically of height O(log N)). It is a statement about *typical data*, not about
> every input. If the input is adversarial, e.g. keys inserted in sorted order 1,2,…,N, the BST degenerates into a
> linked list: each operation is Θ(N) and M operations cost Θ(M·N). Nothing in a plain BST repairs itself, so the
> bad sequence can be repeated forever.
>
> **Difference:** amortized-worst-case is a guarantee about *all* sequences (no probability involved, but single
> operations may be slow); average-case is a statement about *random/typical* inputs (no guarantee for bad inputs).
> Splay: never worse than O(M log N) total; plain BST: O(M log N) only on average over random data, Θ(M N) in the worst case.

### Slide quirk to be aware of
The slide "Amortized cost" lists for a regular BST: "M operations can cost O(M·N) in the worst case; each operation
no more than O(N); *on average* each operation costs O(N)" — there "on average" means averaged over the *bad sequence*
(i.e. the amortized cost of a BST on the worst sequence is Θ(N)). The textbook's "average case" (§4.3.5) is over
random inputs and is O(log N). On HW/exam say which one you mean: "average case over random inputs: O(log N);
worst case / worst-case amortized: Θ(N)".

---

## 2. Splay trees (§4.5)

### Idea
A splay tree is an ordinary BST (no extra fields: **no height or balance info is stored**) plus one rule:
**after any access (find/insert/delete), move the accessed node to the root using rotations along the access path.**

Why must the node move? If a deep node stayed where it was, you could access it M times at Θ(N) each → Θ(M·N). So a
structure that allows O(N) single operations but wants O(log N) amortized **must restructure on every access**.

Consequences (slides/book):
- Recently accessed items are near the root: repeated finds of the same item are fast ("temporal locality").
- Long access path ⇒ expensive now, but the rotations make the tree much shallower for the future.
- Cheap access (node already near the top) ⇒ rotations don't help much (and can slightly hurt) — but that op was cheap.
- Much simpler to program than AVL (fewer cases) and no balance info stored (saves space).

### The simple idea that does NOT work: single rotations bottom-up
"After find, rotate the node with its parent repeatedly until it is at the root." This brings the node up but pushes other
nodes on the path just as deep (book: pushes k3 "almost as deep as k1 used to be").
**Counterexample (slides + book):** insert 1,2,3,…,N into an empty tree, rotating the new node to the root each time.
- Result: a tree of only left children (a chain). Building it is O(N) total (each insert costs O(1)) — not bad.
- Access 1: N units (path length N). After the rotations the chain is rebuilt in the other direction; access 2 costs N,
  access 3 costs N−1, …, access N costs 2. Total for accessing 1..N in order = N + Σ_{i=2}^{N} i = **Θ(N²)**.
- After the sequence the tree is back to its original shape, so the sequence can be repeated: Θ(M·N) forever.
- ⇒ single rotations give Θ(N) amortized, but we want O(log N).

### Splaying (the right way): zig / zig-zag / zig-zig
Let X be the accessed node, P its parent, G its grandparent. Work bottom-up along the access path; each step is one of:

| Case | Shape | Action |
|---|---|---|
| **zig** | P is the root | one single rotation of X with P (last step) |
| **zig-zag** | X is a right child and P is a left child (or mirror) | **double rotation**, exactly the AVL double rotation (rotate X with P, then X with G) |
| **zig-zig** | X and P are both left children (or both right children) | rotate **G with P first (the top pair), then P with X** — NOT two ordinary bottom-up single rotations |

The zig-zig order (grandparent-side first) is the whole point: it is what keeps the path from just being flipped,
and it is what makes the depth of the nodes on the path roughly **halve**.

Effect (book): splaying moves the accessed node to the root **and roughly halves the depth of most nodes on the access
path** (some shallow nodes get pushed down by at most two levels).
Example from slides/book: after inserting 1..N (a chain), access 1 costs N; access 2 then costs only about N/2, the next
about N/4, …, until depths are about log N. (The book notes accessing 1..N in order on such a tree actually totals O(N), a
"very good case" whose proof is hard.)

### Deletion (concept only)
1. Splay the node to be deleted to the root (access it).
2. Remove it: two subtrees T_L and T_R remain.
3. Splay the **largest element of T_L** to the root of T_L (it has no right child afterwards).
4. Attach T_R as the right child of that new root.
(Slide example: deletion of 8.)

### Complexities (MEMORIZE — appeared verbatim on the Exam 1 sample and the Exam 2 practice sheet)
| Operation on a splay tree with N nodes | Complexity |
|---|---|
| Single find / insert / delete, **worst case** | **O(N)** (Θ(N) possible, e.g. deepest node of a chain) |
| **Worst-case amortized** (any M consecutive ops from empty tree: O(M log N) total) | **O(log N)** |
| **Average** (random operations / typical data) | **O(log N)** |
| Space overhead per node | none (no height/balance field) |

- The O(log N) amortized proof is hard (book defers it to Chapter 11) — you only need the statement.
- A splay tree never "falls behind a pace of O(log N) per operation" (book).
- A `find`/`contains` **modifies the tree** (it splays). So it cannot be a `const` operation and lookups aren't "free".

### Splay vs AVL vs plain BST (one-liners)
| | find/insert/delete worst per op | worst-case amortized | average | extra node data |
|---|---|---|---|---|
| Plain BST | O(N) | O(N) (M·N total on a bad sequence) | O(log N) (random input only) | none |
| AVL | O(log N) | O(log N) | O(log N) | height (or balance) |
| Splay | O(N) | O(log N) | O(log N) | none |

### Common mistakes / traps — splay
- Writing "splay worst case O(log N)". The worst case of ONE operation is **O(N)**; O(log N) is the *amortized* worst case.
- Thinking amortized = average over random inputs. No randomness is involved in amortized analysis.
- Saying zig-zig is "two single rotations from the bottom". The grandparent is rotated first.
- Saying single rotations to the root give O(log N) amortized — they give Θ(N) (the 1..N example, Θ(N²) for N accesses).
- Forgetting the guarantee is for M operations *starting from an empty tree*.

### You must be able to…
- [ ] State the definition of amortized cost and the caveat (individual operations may be expensive).
- [ ] Explain HW4 Q5 (amortized worst-case vs average-case in a BST), with the sorted-insertion counterexample.
- [ ] Give splay avg / worst / worst-case-amortized: O(log N) / O(N) / O(log N).
- [ ] Explain why a plain rotate-to-root fails (1..N example, Θ(N²) total) and what zig, zig-zag, zig-zig do at a conceptual level.
- [ ] Say what splay trees do NOT store (heights) and why that is an advantage; what the recency property is.
- [ ] Describe deletion (splay, remove, splay max of left subtree, attach right subtree).

---

## 3. Tree traversals revisited (§4.6)

All traversals visit each node once with constant work per node ⇒ **O(N)** time (N = number of nodes).

| Traversal | Order | Typical use | Implementation |
|---|---|---|---|
| **Inorder** | left, node, right | list a BST in **sorted order** | recursion |
| **Postorder** | left, right, node | compute heights; delete the tree; sizes | recursion |
| **Preorder** | node, left, right | label nodes with depth; copy/serialize a tree | recursion |
| **Level-order** | all nodes of depth d before depth d+1 | BFS; print level by level | **queue** (not recursion) |

Textbook code (Figures 4.60, 4.61):
```cpp
void printTree( BinaryNode *t, ostream & out ) const      // inorder: sorted output
{
    if( t != nullptr )
    {
        printTree( t->left, out );
        out << t->element << endl;
        printTree( t->right, out );
    }
}

int height( BinaryNode *t )                               // postorder: need subtrees first
{
    if( t == nullptr )
        return -1;
    else
        return 1 + max( height( t->left ), height( t->right ) );
}
```
- Height of a leaf = 0; of an empty tree = −1 (the base case `return -1`).
- Book advice: handle the `nullptr` case first; pass only the node pointer, no extra variables.
- Recursion uses the implied stack: extra space O(height) (O(log N) balanced, O(N) degenerate).
- Inserting N items into a (balanced) search tree then doing an inorder traversal sorts in O(N log N) (book summary).

Level-order with a queue (the book only describes it; this is a standard version):
```cpp
void levelOrder( BinaryNode *root )
{
    if( root == nullptr ) return;
    std::queue<BinaryNode *> q;
    q.push( root );
    while( !q.empty( ) )
    {
        BinaryNode *t = q.front( );  q.pop( );
        std::cout << t->element << ' ';
        if( t->left  != nullptr ) q.push( t->left );
        if( t->right != nullptr ) q.push( t->right );
    }
}
```
O(N) time; the queue holds at most about two adjacent levels (up to ≈ N/2 nodes for a perfect tree's bottom level) ⇒ O(N) worst-case space.

### You must be able to…
- [ ] Say all four traversals are O(N) and justify ("constant work per node, each node visited once").
- [ ] Say which traversal computes height (postorder) / sorted order (inorder) / needs a queue (level-order).

---

## 4. B-trees (§4.7)

### Motivation
- The data is too big for main memory and lives on **disk**. Big-O assumes all operations cost the same; with disks that is
  false: a disk access is *mechanical* (≈ 8.3 ms for a 7200 RPM disk in the book; slide: **one disk access ≈ 4M instructions**).
- So **the number of disk accesses dominates the running time**; we will happily do lots of CPU work to save a disk access.
- Book's example: 10,000,000 records, 32-byte keys, 256-byte records. Unbalanced BST: worst case 10,000,000 accesses, ~32
  on average (1.38 log N); AVL: ~25. Far too many. Goal: **3 or 4 disk accesses**.
- Idea: more branching ⇒ less height. A complete binary tree has height ≈ log₂ N; a complete **M-ary** tree has height
  ≈ **log_M N**. (5-ary tree with 31 nodes: 3 levels; binary with 31 nodes: 5 levels.) A binary tree can never beat log₂ N, so we
  need M ≫ 2.
- **Each B-tree node = one disk block**, so one disk access reads a whole node.

### Definition (slides; book: "B-tree of order M", which is really a **B+ tree**)
An M-ary tree such that:
1. **Data items are stored only at the leaves.**
2. Non-leaf nodes store up to **M − 1 keys** to guide searching; key i = the smallest key in subtree i+1.
3. The **root** is either a leaf or has between **2 and M** children.
4. All non-leaf nodes (except the root) have between **⌈M/2⌉ and M** children (at least half full).
5. **All leaves are at the same depth** and hold between **⌈L/2⌉ and L** data items (L chosen from the disk block).
(Book footnote: rules 3 and 5 must be relaxed for the first L insertions. Book footnote 3: "what is described is popularly known as a B+ tree".)

Counts: a non-leaf with c children holds c − 1 keys. In an order-5 tree (Fig 4.63) non-leaf nodes have 3–5 children
(2–4 keys); the root may have only 2.
Half-full requirement is what stops the tree degenerating into a binary tree (depth stays about log_{M/2} N).

### Choosing M and L from the block size (slide + book example — exam favourite)
- Block = 8,192 bytes, key = 32 bytes, branch (block pointer) = 4 bytes.
- Internal node: M − 1 keys + M branches = 32(M − 1) + 4M = **36M − 32** bytes. Need 36M − 32 ≤ 8192 ⇒ M ≤ 228.4 ⇒ **M = 228**.
  (Check: 36·228 − 32 = 8,176 ≤ 8,192; M = 229 gives 8,212 > 8,192.)
- Record = 256 bytes ⇒ ⌊8192 / 256⌋ = 32 records per block ⇒ **L = 32**.
- Guarantees: each leaf has **16 to 32** records; each internal node (except root) has **at least 114 children** (⌈228/2⌉).
- 10,000,000 records ⇒ at most 10,000,000 / 16 = **625,000 leaves**.
- **Depth in the worst case** (count the root as level 1): level 2 has ≥ 2 nodes, level 3 ≥ 2·114 = 228, level 4 ≥ 2·114² = 25,992,
  level 5 would need ≥ 2·114³ = 2,963,088 nodes — more than the 625,000 possible leaves, so leaves are at **level 4 at worst**.
  (Even a perfectly full tree needs 4 levels: 228² = 51,984 < 312,500 = 10M/32.) ⇒ about **4 disk accesses** per search; and the
  root + second level can be cached in memory, leaving ≈ 2.
- Book: worst-case accesses ≈ log_{M/2} N, give or take 1.
Recipe: `M = floor((block + key) / (key + pointer))` (from key·(M−1) + ptr·M ≤ block); `L = floor(block / record)`.

### Insertion (concept)
1. Search down to the correct leaf; put the item in it (shift items within the leaf — CPU cost negligible vs a disk access).
2. If the leaf now has L + 1 items: **split** it into two leaves (each ≥ ⌈L/2⌉ items) and add a child to the parent
   (≈ 3 disk writes: two leaves + parent).
3. If the parent now has M + 1 children, **split the parent**, recursively **upward**.
4. If the **root** must split, create a **new root** with the two halves as its two children. **This is the only way a B-tree gains
   height** (hence the root's "2 children" exemption).
- Splits are rare: after a split of a full leaf (L=32) into 16 + 17, about L/2 inserts happen before the next split.
- Alternative: instead of splitting, **adopt**: move an item to a neighbour that has room (keeps nodes fuller).

### Deletion (concept)
1. Find and remove the item from its leaf.
2. If the leaf drops below ⌈L/2⌉: **adopt** an item from a neighbour that is above its minimum; else **merge** with the
   neighbour (parent loses a child).
3. If the parent drops below its minimum number of children, repeat (adopt/merge) **upward**.
4. If the root is left with one child, remove the root; the child becomes the root. **This is the only way a B-tree loses height.**

### Complexities
| Quantity | Value |
|---|---|
| Height | O(log_{M/2} N) = O(log N / log M) — logarithmic in N |
| **Disk accesses** per find / insert / delete | O(log_M N) (worst ≈ log_{M/2} N); splits/merges add a constant number of extra writes per level but are rare |
| CPU work per node | O(M) with linear scan of keys (O(log M) with binary search); inserting into a leaf shifts O(L) items |
| CPU per operation | O(M log_M N) with linear scan inside nodes (= O(log N) if binary search is used in nodes) |
| Which dominates? | disk accesses (≈ millions of instructions each) |

### Common mistakes / traps — B-trees
- Putting the data in internal nodes (here it is only in leaves; internal nodes are guide keys). Leaves ARE the data.
- Using M keys per internal node: it is **M − 1 keys, M branches**.
- Saying the root must be half full: the root only needs 2 children (or may be a leaf).
- Forgetting that leaves are all at the **same depth** (a B-tree grows/shrinks only at the root).
- Mixing up M (branching of internal nodes) and L (items per leaf). M comes from key+pointer size, L from record size.
- Using ⌈ ⌉ instead of ⌊ ⌋ when computing M or L from the block size (it must **fit**).
- Claiming the B-tree beats AVL in CPU instructions: it doesn't — it wins because it needs far fewer **disk** accesses.

### You must be able to…
- [ ] Explain why B-trees are used (disk ≫ CPU; minimize height/disk accesses; one node = one block).
- [ ] List the five defining properties; give min/max children and keys for internal nodes and root; items per leaf.
- [ ] Compute M and L from block/key/branch/record sizes and the worst-case number of levels for N records.
- [ ] Describe insertion (split upward; new root = only way to grow) and deletion (adopt/merge; root with one child removed).
- [ ] State height / disk-access / CPU complexities.

---

## 5. Sets and maps in the STL (§4.8) — used in coding and design questions

`vector` and `list` are inefficient for searching, so the STL adds `set` and `map`, which **guarantee O(log N) worst case** for
insert, erase, and find. They are **ordered** containers, implemented as **balanced BSTs** (typically red-black trees;
slides: "typically self-balancing BSTs, more specifically typically red-black trees"). They do **not** have random access
(no `s[i]`, no `it + 3`); iterators are **bidirectional** and traverse in **sorted (in-order) order**.

### 5.1 `std::set<Object>`
Ordered container of **unique** elements; ordering by `std::less<Object>` (i.e. `operator<`) unless you pass a comparator
(book: `set<string, CaseInsensitiveCompare>`; "Hello" and "HeLLo" then count as the same element, size 1).
Equality is *equivalence* under the order: a and b are the same iff `!(a<b) && !(b<a)`.

| Method | Meaning | Complexity |
|---|---|---|
| `pair<iterator,bool> insert(const Object& x)` | inserts if absent. `.first` = iterator to x (new element **or the existing one that blocked it**), `.second` = `true` iff inserted | O(log N) |
| `insert(hint, x)` | hint = position where x should go; correct hint ⇒ often O(1) amortized; wrong hint ⇒ normal cost. e.g. `s.insert(s.end(), i)` in a loop of increasing i (the book writes the return type as `pair<iterator,bool>`; the real STL hint version returns just an `iterator`) | O(log N) (amortized O(1) with a good hint) |
| `size_t erase(const Object& x)` | removes x if present; returns number removed (**0 or 1**) | O(log N) |
| `iterator erase(iterator it)` | removes element at `it`; returns iterator to the **next** element; `it` becomes stale | amortized O(1) |
| `iterator erase(first, last)` | removes [first, last) | O(log N + k) (k = number removed) |
| `iterator find(const Object& x) const` | iterator to x, or **`end()`** if absent (more useful than a `contains` returning bool, at no extra cost) | O(log N) |
| `count(x)` | 0 or 1 | O(log N) |
| `lower_bound(x)` | iterator to the first element **not less than x** (≥ x) or `end()` | O(log N) |
| `upper_bound(x)` | iterator to the first element **greater than x** (> x) or `end()` | O(log N) |
| `begin()`, `end()`, `size()`, `empty()` | like vector/list | O(1) |
| iterate all (range-for) | in sorted order | O(N) |

- `lower_bound`/`upper_bound` give **range search**: all elements in [a, b] are `[s.lower_bound(a), s.upper_bound(b))`.
  HW4 Q1 (sliding window "contains nearby almost duplicate"): `lb = last_k.lower_bound(x - valueDiff); if (lb != end && *lb <= x + valueDiff) return true;`
  Each iteration does O(1) lower_bound/insert/erase on a set of size ≤ k ⇒ **O(n log k)** total (HW4 Q2: documentation says
  "logarithmic in size" under *Complexity* on the method's page).
- Set elements are effectively **const**: you cannot modify a key through an iterator (it would break the ordering). To "change"
  an element: erase and insert.
- Erasing while iterating: `for (auto it = s.begin(); it != s.end(); ) { if (cond) it = s.erase(it); else ++it; }`
  (never use `it` after `erase(it)` — stale; the standard idiom uses the returned iterator).
- Range-for with `auto & x : s` is fine when not inserting/deleting.
- **multiset**: duplicates allowed; `insert` always succeeds and returns just an iterator; `count(x)` = number of copies
  (O(log N + count)); `erase(x)` removes **all** copies and returns how many; to remove one copy use `erase(find(x))`.

### 5.2 `std::map<Key, Value>`
Ordered collection of **unique keys**, each with a value (values need not be unique). Behaves like a `set` of
`pair<const Key, Value>` ordered **by key only**. `*it` is a `pair<const Key,Value>`: `it->first` (key), `it->second` (value).
Iteration is in sorted key order.

| Operation | Behavior | Complexity |
|---|---|---|
| `m[key]` | returns a reference to the value; **if key is absent, inserts it with a default value** (0 for primitives, default ctor otherwise) and returns that | O(log N) |
| `m.at(key)` | returns a reference to the value; **throws `std::out_of_range`** if absent; never inserts; works on a const map | O(log N) |
| `m.insert({k, v})` / `insert(make_pair(k,v))` | inserts only if key absent (**does not overwrite**); returns `pair<iterator,bool>` | O(log N) |
| `m.find(key)` | iterator or `end()`; no insertion | O(log N) |
| `m.erase(key)` / `erase(it)` | as for set | O(log N) / amortized O(1) |
| `m.count(key)` | 0 or 1 | O(log N) |
| `m.size()`, `empty()`, `begin()`, `end()` | | O(1) |

`operator[]` pitfalls (book Fig 4.68):
```cpp
map<string,double> salaries;
salaries[ "Pat" ] = 75000.00;        // operator[] inserts "Pat" with 0.0, then assigns 75000
cout << salaries[ "Pat" ] << endl;   // 75000
cout << salaries[ "Jan" ] << endl;   // INSERTS "Jan" with 0.0 and prints 0   <-- side effect!

map<string,double>::const_iterator itr = salaries.find( "Chris" );
if( itr == salaries.end( ) )
    cout << "Not an employee of this company!" << endl;
else
    cout << itr->second << endl;
```
- A **lookup with `[]` can insert** (size grows, later iteration includes garbage entries). Use `find` (or `at`, or `count`) when
  you must not insert or must distinguish "absent" from "default".
- `operator[]` cannot be used on a **const map** (no accessor version) — e.g. a `const map<...>&` parameter. Use `find`/`at`.
- Value type needs a default constructor for `operator[]`.
- Idiom (book): `adjWords[ str ].push_back( x );` — `[]` creates an empty vector the first time, so it works for "map to a collection".
- Book §4.8.4: maps for grouping words by length/representative; the program never uses the sortedness of the keys, so an
  `unordered_map` (hash-based) runs a bit faster (2 s → 1.5 s) — a structure that doesn't promise sorted order is asked to do less.
- **multimap**: duplicate keys allowed; **no `operator[]`** (slide: "for obvious reasons" — which value would it return?).

### 5.3 Ordered vs unordered (slides)
`set/map/multiset/multimap` = balanced BST (red-black), **O(log N)**, sorted iteration, range queries, findMin/findMax (`begin()`,
`prev(end())`), lower_bound. `unordered_set/map` = hash tables, **O(1) average** (O(N) worst), no ordering, no range
queries (hashing details: `01-hashing.md`).

### 5.4 How iterators find the "next" node (§4.8.3) — high level
The iterator holds a pointer to the current node; the hard part is `++` (in-order successor). The book lists options:
1. Store an array of all items in the iterator — **doesn't work** (can't implement iterator-returning insert/erase efficiently).
2. Iterator keeps a **stack** of the path to the current node (next = minimum of the right subtree, else the nearest ancestor whose left subtree contains the current node) — iterator is large and clumsy.
3. Each node stores a **parent pointer** (successor found by walking up) — extra memory per node.
4. Each node stores links to next smaller / next larger node (a linked list through the tree) — simple, extra space.
5. **Threaded tree**: reuse null left/right links as pointers to predecessor/successor, with boolean flags saying which meaning a link has — "used in many STL implementations" (book).
Successor rule (options 2/3): if the node has a right child, go there then all the way left; otherwise go up until you arrive from a left child.
Each `++` can cost up to O(log N) in a single step but a full traversal of N elements is O(N) (≈ O(1) amortized per step).
Because every node is visited in-order, `begin()` is the minimum and iterating `begin()..end()` gives sorted order.
(Aside beyond the book: GCC's libstdc++ red-black nodes store parent pointers.)

### Common mistakes / traps — set/map
- `s.insert(x)` returns **`pair<iterator,bool>`**, not `bool` and not `iterator`. Duplicate ⇒ `.second == false`; the iterator points at the existing element.
- `m[k]` on a missing key inserts it. `m.at(k)` throws. `m.find(k)` returns `end()`.
- `lower_bound` is "≥", `upper_bound` is "> " (**not** symmetric counterparts; HW4 says upper_bound isn't needed in Q1).
- `std::find(s.begin(), s.end(), x)` is **O(N)** (linear, ignores the tree); use `s.find(x)` which is **O(log N)**.
- Using `it + 1` / `it[2]` on a set/map iterator: not allowed (bidirectional only; use `++it`, `std::next`).
- Using an iterator after `erase(it)` — stale; capture the returned iterator.
- Saying set operations are O(1) — they are O(log N); only the hash-based `unordered_set` is O(1) average.

### You must be able to…
- [ ] Give each set/map method's semantics and complexity; know what `insert` returns.
- [ ] Explain `operator[]` vs `at` vs `find`, and why `[]` can't be used on a const map.
- [ ] Say set/map are ordered, balanced-BST (red-black) based, bidirectional iterators, in-order traversal, O(log N).
- [ ] Describe at a high level how `++` finds the next node (right-subtree minimum or nearest ancestor from the left; parent links / threading).

---

## 6. Red-black trees — what you need to know
The slides only say the STL ordered containers are "typically red-black trees" (book: top-down red-black trees, §12.2, not covered).
A red-black tree is another **self-balancing BST** (each node is coloured red or black and colour rules keep the tree balanced;
its height is at most about 2 log₂(N+1) — that figure is from outside the slides/book §4). Insert, erase and find are
O(log N) **worst case** (like AVL), using a bounded number of rotations/recolourings. AVL is not usually used for the STL because
red-black trees do less rebalancing work on insert/erase. You will not be asked to implement or trace them.

---

## 7. Master checklist for this chapter (§4.5–4.8)
- [ ] Amortized = O(M f(N)) total for ANY sequence ⇒ O(f(N)) per op; individual ops can be expensive.
- [ ] Amortized worst-case (any sequence, no probability) vs average case (random data) — HW4 Q5.
- [ ] Splay: avg O(log N), worst single op O(N), worst-case amortized O(log N); no balance info; accessed node → root.
- [ ] Why single rotations fail (1..N, Θ(N²)); zig / zig-zag / zig-zig; depth of access path roughly halves.
- [ ] Traversals O(N); height by postorder; level-order uses a queue.
- [ ] B-tree: definition, M/L computation (M = 228, L = 32 example), ≥ 4 levels for 10M records, split-upward insertion, adopt/merge deletion, height changes only at the root.
- [ ] set/map: ordered, O(log N), insert returns pair<iterator,bool>, `[]` inserts, iterators bidirectional.
