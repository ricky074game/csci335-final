# 18 - Lists, Stacks, Queues, STL Containers and Iterators

> **For the final.** Most likely: **complexity** of every vector/list/deque/stack/queue/set operation and of iterator operations
> (`it + n` O(1) vs `std::next` O(n) on a list) and **short answer** (iterator categories, which operations invalidate iterators, what
> `lower_bound`/`erase` return). These containers are also the building blocks of every **coding** question (graph adjacency lists = `vector<list<…>>`,
> BFS queue) and every **design** answer.

Sources: Weiss Ch 3 (3.1-3.7), Ch 4 §4.8.1 (set); slides "Iterators", "Iterator Demo", "Iterators and range based loops", "C++ STL"; HW2, HW3 Part 3, HW4 Q1-2 and their solutions; Exam 1 sample questions 1a, 3, 4a.

Exam 1 scope was: vector, list, set and their methods; random-access and bidirectional iterators. Ch 3 is "mostly review", but the Exam 1 sample had a coding question (ReversePrintMultiples), an analysis question (printLots) and a knowledge question (iterator invalidation) from exactly this material. Hash containers: `01-hashing.md` and `02-stl-hash-coding.md`.

---

## 0. One-page cheat sheet

| | vector | list (doubly linked) | set (red-black tree) | deque |
|---|---|---|---|---|
| Iterator category | random access | bidirectional | bidirectional | random access |
| `v[i]`, `at(i)` | O(1) | not available | not available | O(1) |
| `front()`, `back()` | O(1) | O(1) | not available (use `*begin()`, `*rbegin()`) | O(1) |
| `push_back` / `pop_back` | amortized O(1) / O(1) | O(1) / O(1) | n/a | O(1) / O(1) |
| `push_front` / `pop_front` | NOT available | O(1) / O(1) | n/a | O(1) / O(1) |
| `insert(pos, x)` | O(n) (O(1) amortized at `end()`) | O(1) | `insert(x)`: O(log n) | O(n) middle, O(1) ends |
| `erase(pos)` | O(n) (O(1) at last element) | O(1) | O(1) amortized | O(n) middle |
| search by value | O(n) (`std::find`) | O(n) | `find`, `count`, `lower_bound`: O(log n) | O(n) |
| `size()`, `empty()`, `begin()`, `end()` | O(1) | O(1) | O(1) | O(1) |
| `clear()` | O(n) | O(n) | O(n) | O(n) |
| invalidation | see §8 | only erased element | only erased element | see §8 |

Iterator rules to memorize:
- Random access (vector, deque, array): everything bidirectional can do, PLUS `it+n`, `it-n`, `it1-it2`, `it[n]`, `<`, `>`, `<=`, `>=`, `+=`, `-=`, all O(1).
- Bidirectional (list, set, map): `++`, `--`, `*`, `->`, `==`, `!=`, copy. Nothing that jumps.
- `rbegin()` = last element, `rend()` = position before the first element, `++` on a reverse iterator moves backward.
- Prefix `++it` preferred over `it++` (postfix must copy the iterator).
- `it = c.erase(it)` is the ONLY safe way to keep iterating after an erase; then do NOT also `++it`.

---

## 1. Abstract data types and the List ADT (Weiss 3.1, 3.2)

**ADT** = a set of objects together with a set of operations. It says nothing about how the operations are implemented. Lists, sets, graphs are ADTs. C++ classes implement ADTs and hide the implementation; which operations an ADT supports is a design decision (not a rule).

**List ADT**: A0, A1, ..., A(N-1), size N; Ai "follows" A(i-1). Operations: `printList`, `makeEmpty`, `find` (position of first occurrence), `insert`, `remove`, `findKth`, optionally `next`/`previous`.

### 1.1 Array (vector) implementation vs linked list implementation

| Operation | Array/vector | Linked list (doubly linked, head+tail pointers) |
|---|---|---|
| `printList`, `find(x)` | O(N) | O(N) (bigger constant) |
| `findKth(i)` | **O(1)** | O(i) (walk the links) |
| insert/remove at the END | O(1) amortized | O(1) (with tail pointer; removing the last needs `prev`, hence DOUBLY linked) |
| insert/remove at the FRONT | O(N) (shift everything) | **O(1)** |
| insert/remove in the middle *given the position* | O(N) (shift on average half) | **O(1)** (a constant number of pointer changes) |
| insert/remove in the middle given only the *index or value* | O(N) | O(N): O(N) to FIND the spot, then O(1) |
| memory | contiguous, cache-friendly, no per-element pointers | a node per element (data + prev + next), `new`/`delete` per element |

Weiss: "if we know where a change is to be made, inserting or removing an item from a linked list does not require moving lots of items." The array is a good choice when the list is built by insertions at the high end and then mostly `findKth`. The linked list is better when insertions/deletions occur throughout, especially at the front. Both are inefficient for searching.

Why the last-element removal needs a doubly linked list: in a singly linked list, a pointer to the last node tells you nothing about the next-to-last node, which you must update (set its next to nullptr).

---

## 2. std::vector (Weiss 3.3, 3.4)

A vector is a growable array: contiguous memory, `size` (elements stored) vs `capacity` (elements it can hold without reallocating). `size() <= capacity()` always.

### 2.1 Methods and complexity

| Method | What it does | Complexity |
|---|---|---|
| `size()`, `empty()`, `capacity()` | | O(1) |
| `operator[](i)` | element i, **no bounds check** (UB if out of range) | O(1) |
| `at(i)` | element i, bounds-checked (throws `std::out_of_range`) | O(1) |
| `front()`, `back()` | reference to first/last element (UB if empty) | O(1) |
| `push_back(x)` | append | **amortized O(1)**; O(n) on the call that reallocates |
| `pop_back()` | remove last (does not return it!) | O(1) |
| `insert(pos, x)` | insert x BEFORE `pos`, returns iterator to the new element | O(n): shifts everything from `pos` right. At `end()` it is like push_back |
| `insert(pos, n, x)`, `insert(pos, first, last)` | insert several | O(n + k) |
| `erase(pos)` | remove element at `pos`, returns iterator to the element that FOLLOWED it (the new element at that position, or `end()`) | O(n): shifts everything after `pos` left (O(1) if `pos` is the last element) |
| `erase(first, last)` | remove [first, last), returns iterator to the element following the last erased | O(n) |
| `clear()` | remove all elements (size 0; capacity unchanged) | O(n) |
| `resize(n)` | change size to n (new elements value-initialized, extra elements dropped) | O(n) worst case |
| `reserve(c)` | make capacity at least c (never changes size); a reallocation if c > capacity | O(n) if it reallocates, else O(1) |
| `begin()`, `end()`, `rbegin()`, `rend()`, `cbegin()`, `cend()` | iterators | O(1) |
| NOT available | `push_front`, `pop_front` (they would be O(n)) | |

Remember (exam trap): `pop_back()`, `pop_front()` and stack/queue `pop()` return **void**. Use `back()` first.

`insert` returns an iterator to the inserted element; `erase` returns an iterator to the element after the erased one. These return values are what let you keep iterating (Section 8).

### 2.2 How a vector grows (amortized analysis)

When `push_back` finds `size == capacity`, it allocates a new array of bigger capacity (Weiss: `2*theCapacity + 1`; libstdc++ doubles; some libraries use 1.5x - the growth factor is implementation-defined but is always a constant factor > 1), copies/moves all `size` elements, frees the old array. That one call costs O(n), but the next ~n calls cost O(1) each.

**Why doubling gives amortized O(1)**: n push_backs starting from capacity 1 reallocate at sizes 1, 2, 4, ..., 2^k < n. Total copying = 1 + 2 + ... + 2^k < 2n. Add n for the actual writes: total < 3n = O(n), so O(1) per push_back on average. If instead you grew by a fixed amount c, you would reallocate n/c times copying about n each time: O(n²/c) = O(n²) total, i.e. O(n) per push_back. A *constant factor* growth is what matters.

`reserve(n)` up front, when you know the final size, avoids all reallocations (and avoids invalidating iterators later).

### 2.3 Weiss's Vector class (Fig 3.7/3.8) - know it at code level

Data members: `int theSize; int theCapacity; Object * objects;` and `static const int SPARE_CAPACITY = 16;`

```cpp
explicit Vector( int initSize = 0 ) : theSize{ initSize },
       theCapacity{ initSize + SPARE_CAPACITY }
   { objects = new Object[ theCapacity ]; }

~Vector( )
   { delete [ ] objects; }

void resize( int newSize )
{
   if( newSize > theCapacity )
       reserve( newSize * 2 );
   theSize = newSize;
}

void reserve( int newCapacity )
{
   if( newCapacity < theSize )
       return;

   Object *newArray = new Object[ newCapacity ];
   for( int k = 0; k < theSize; ++k )
       newArray[ k ] = std::move( objects[ k ] );

   theCapacity = newCapacity;
   std::swap( objects, newArray );
   delete [ ] newArray;
}

Object & operator[]( int index )
   { return objects[ index ]; }

void push_back( const Object & x )
{
   if( theSize == theCapacity )
       reserve( 2 * theCapacity + 1 );
   objects[ theSize++ ] = x;
}

void pop_back( )
   { --theSize; }

const Object & back ( ) const
   { return objects[ theSize - 1 ]; }

typedef Object * iterator;
typedef const Object * const_iterator;

iterator begin( )
   { return &objects[ 0 ]; }
iterator end( )
   { return &objects[ size( ) ]; }
```

Key points the exam can ask:
- **An iterator is just a pointer** (`typedef Object * iterator`). `begin()` = address of first element, `end()` = address one past the last. Pointers already support `*`, `++`, `--`, `+n`, `-`, `<`: that is exactly why vector iterators are *random access* and O(1) to jump.
- `reserve` allocates a new array, **moves** old elements, swaps pointers, `delete[]`s the old array. After that, every old iterator/pointer points into freed memory -> stale. THAT is why a reallocating `push_back`/`insert` invalidates all iterators.
- `reserve(newCapacity)` with `newCapacity < theSize` is ignored (cannot shrink below size).
- `push_back` calls `reserve(2*theCapacity+1)` only when `theSize == theCapacity`; `objects[theSize++] = x` uses the OLD size as index then increments (postfix). `objects[++theSize]` would be a bug.
- `pop_back` just decrements `theSize`; the memory stays (capacity unchanged).
- Weiss's book adds `SPARE_CAPACITY` (16) so a few push_backs need no reallocation; the real `std::vector` default-constructs with capacity 0.
- Exercise 3.8 (adding `insert`/`erase`) is a good coding exercise: see bank question on it. Key details: `insert` must compute the index BEFORE calling `reserve` (since `reserve` invalidates `pos`), shift elements right from the back, write x, increment `theSize`, return `begin() + idx`. `erase` shifts elements left starting at `pos`, decrements `theSize`, returns `pos`.

---

## 3. std::list (Weiss 3.3, 3.5)

A doubly linked list. No random access. `O(1)` insert/erase anywhere **if you already hold an iterator to the spot**.

| Method | Complexity |
|---|---|
| `size()` (C++11 and later), `empty()`, `front()`, `back()`, `begin()`, `end()`, `rbegin()`, `rend()` | O(1) |
| `push_back`, `push_front`, `pop_back`, `pop_front` | O(1) |
| `insert(pos, x)` (returns iterator to the new element, inserts BEFORE pos) | O(1) |
| `erase(pos)` (returns iterator to the following element) | O(1) |
| `erase(first, last)` | O(k) for k elements removed |
| `clear()` | O(n) |
| `remove(value)`, `remove_if(pred)`, `unique()`, `reverse()` | O(n) |
| `sort()` | O(n log n) (member function: `std::sort` needs random access, list does not have it) |
| `splice(pos, other)` (move whole list in) | O(1) |
| `merge(other)` (both sorted) | O(n + m) |
| NO `operator[]`, no `at`, no `capacity`/`reserve` | |
| Reaching the k-th element (`std::next(l.begin(), k)`) | **O(k)** - the key cost of a list |

Common trap: `list::size()` was allowed to be O(n) before C++11; in C++11+ it is O(1). (Weiss's List stores `theSize` so it is O(1).)

### 3.1 Weiss's List class (Fig 3.9-3.20) - know it at code level

Four classes: `List`, nested private `Node`, nested public `const_iterator`, nested public `iterator` (which `: public const_iterator`, "iterator IS-A const_iterator", so an iterator can be used where a const_iterator is required, not vice versa).

**Sentinel nodes**: a **header node** (`head`) before the first element and a **tail node** (`tail`) after the last element; they hold no data. `begin()` returns `head->next`, `end()` returns `tail` (this is why `end()` is a valid "position after the last item"). An empty list is `head <-> tail`. Sentinels remove special cases: inserting/removing at the front or back is the same code as in the middle, because every real node always has a non-null `prev` and `next`.

```cpp
struct Node
{
    Object data;
    Node *prev;
    Node *next;

    Node( const Object & d = Object{ }, Node * p = nullptr,
                                        Node * n = nullptr )
    : data{ d }, prev{ p }, next{ n } { }
    Node( Object && d, Node * p = nullptr, Node * n = nullptr )
    : data{ std::move( d ) }, prev{ p }, next{ n } { }
};

void init( )
{
   theSize = 0;
   head = new Node;
   tail = new Node;
   head->next = tail;
   tail->prev = head;
}

~List( )
{
   clear( );
   delete head;
   delete tail;
}

// Insert x before itr.
iterator insert( iterator itr, const Object & x )
{
   Node *p = itr.current;
   theSize++;
   return { p->prev = p->prev->next = new Node{ x, p->prev, p } };
}

// Erase item at itr.
iterator erase( iterator itr )
{
   Node *p = itr.current;
   iterator retVal{ p->next };
   p->prev->next = p->next;
   p->next->prev = p->prev;
   delete p;
   theSize--;

   return retVal;
}

iterator erase( iterator from, iterator to )
{
   for( iterator itr = from; itr != to; )
       itr = erase( itr );

   return to;
}
```

Derived operations (all one-liners built on `insert`/`erase`):
```cpp
void push_front( const Object & x ) { insert( begin( ), x ); }
void push_back( const Object & x )  { insert( end( ), x ); }
void pop_front( )                   { erase( begin( ) ); }
void pop_back( )                    { erase( --end( ) ); }
Object & back( )                    { return *--end( ); }
void clear( ) { while( !empty( ) ) pop_front( ); }
```

The insert pointer dance (new node between `p->prev` and `p`):
1-2. `new Node{ x, p->prev, p }` (sets the new node's `prev` and `next`)
3. `p->prev->next = newNode;`
4. `p->prev = newNode;`

Remove node `p`: `p->prev->next = p->next; p->next->prev = p->prev; delete p;` (two pointer changes).

Other details:
- Each iterator holds ONE data member: `Node *current`. `operator++` is `current = current->next; return *this;` (prefix), and postfix is `const_iterator old = *this; ++(*this); return old;` - **the postfix version makes a copy**, which is why prefix is faster/preferred (slide "Iterator Syntax").
- Prefix and postfix `operator++` have the same name; the postfix version takes a dummy `int` parameter to differ in signature.
- `erase(from, to)` uses `itr = erase(itr)` - "we cannot simply use itr++ ... The value of itr is stale immediately after the call to erase, which is why erase returns an iterator."
- Destructor: `clear()` deletes real nodes, then delete head and tail.
- The book has no error checking (iterators can be uninitialized, wrong list, past end). Figure 3.21/3.22 sketch adding a `theList` pointer and `assertIsValid` to catch these. Exercise 3.13 adds `operator-` (the book's wording) to the List iterators; 3.15 asks for O(1) `splice`; 3.16 reverse iterators.
- Why `erase` on a list invalidates only the erased node's iterators: other nodes never move; only their `prev`/`next` pointers change. An iterator is a pointer to a node.

---

## 4. std::set (Weiss 4.8.1, slide "C++ STL")

An **ordered** container of **unique** elements, stored in a balanced BST (typically a red-black tree; Weiss: "top-down red-black trees"). Elements are accessed by VALUE, not position. No `operator[]`, no `push_back`, no random access. Iterators are bidirectional and iterate in **sorted (in-order) order**. Default ordering `std::less<T>` (uses `operator<`).

| Method | Behaviour | Complexity |
|---|---|---|
| `insert(x)` | returns `pair<iterator,bool>`: `.first` = iterator to x (new, or the existing equal element), `.second` = true iff inserted | O(log n) |
| `insert(hint, x)` | position hint; fast (amortized O(1)) if the hint is right | O(log n) worst |
| `erase(x)` (by value) | returns number of elements removed (0 or 1) | O(log n) |
| `erase(it)` (by iterator) | returns iterator to the next element; `it` becomes stale | amortized O(1) |
| `erase(first, last)` | | O(log n + k) |
| `find(x)` | iterator to x or `end()` | O(log n) |
| `count(x)` | 0 or 1 | O(log n) |
| `lower_bound(x)` | iterator to the FIRST element that is **>= x** (not less than x), or `end()` | O(log n) |
| `upper_bound(x)` | iterator to the first element that is **> x**, or `end()` | O(log n) |
| `begin()`, `end()`, `rbegin()`, `rend()`, `size()`, `empty()` | | O(1) |
| `++it` / `--it` | in-order successor / predecessor | amortized O(1), worst O(log n) |
| `clear()` | | O(n) |

`*s.begin()` is the minimum, `*s.rbegin()` is the maximum, both O(1) to reach. This is the advantage over a hash set (unordered_set cannot do range queries, min/max, ordered iteration).

Traps:
- **Set elements are const**: `*it = 5` or `for (auto& x : s) ++x;` does not compile (changing a key could break the BST order). To "change" an element: `erase` it and `insert` the new value.
- Inserting a duplicate does nothing (and returns `.second == false`). A set of size n has n DISTINCT values.
- `erase(value)` returns a count (`size_t`/`int`), `erase(iterator)` returns an iterator. Different return types!
- `s.lower_bound(x)` (member) is O(log n). `std::lower_bound(s.begin(), s.end(), x)` (free algorithm) is correct but, because set iterators are only bidirectional, it takes O(n) iterator steps. Always use the member function on a set.
- `std::distance(s.lower_bound(a), s.upper_bound(b))` is **O(log n + m)** where m = number of elements in the range: `distance` on bidirectional iterators walks m steps. A set cannot count a range in O(log n) (it does not store subtree sizes).
- `std::next(it, k)` / `std::advance(it, k)` on a set or list: O(k).

### 4.1 lower_bound and upper_bound - why upper_bound is NOT the mirror image of lower_bound

For sorted data and a value x:
- `lower_bound(x)` = first element with `element >= x` ("first not less than x").
- `upper_bound(x)` = first element with `element > x` ("first greater than x").

Example, `s = {10, 20, 30, 40}`:

| call | result |
|---|---|
| `lower_bound(20)` | 20 (x is present: lower_bound finds it) |
| `upper_bound(20)` | 30 |
| `lower_bound(25)` | 30 |
| `upper_bound(25)` | 30 (not present: both agree) |
| `lower_bound(5)`, `upper_bound(5)` | 10, 10 |
| `lower_bound(45)`, `upper_bound(45)` | `end()`, `end()` |

Both search *upward* from x. Neither returns "the last element <= x" (the floor), which is what a "symmetric" counterpart would be. To get it: `auto it = s.upper_bound(x); if (it != s.begin()) floor = *std::prev(it);`. HW4 Q1 states exactly this: "upper_bound is not the symmetric counterpart of lower_bound, and is not needed in this problem". The sliding-window problem needs "smallest element >= x - d, and check it is <= x + d": that is a single `lower_bound(x - d)`.

Range [a, b] in a set = `[s.lower_bound(a), s.upper_bound(b))`.

---

## 5. Other containers from the "C++ STL" slides

**Sequence containers**: `array` (fixed size, contiguous, random access); `vector` (dynamic array); `forward_list` (singly linked); `list` (doubly linked); `deque` (double-ended queue: dynamically allocated *blocks* of memory; "a cross between vectors and lists but functions more similarly to vectors").

**deque**: random-access iterators, `[]`/`at` O(1), `push_front/back` and `pop_front/back` O(1), insert/erase in the middle O(n). When it fills, it just allocates another block (no moving of everything, unlike a vector). Not contiguous as a whole. Invalidation: `push_front/push_back` invalidate all iterators (but not references to elements); insert/erase in the middle invalidate all.

**Container adaptors** (modify or restrict an underlying container; no iterators, no traversal):
- `stack` and `queue` use **deque** by default (no per-item allocation like a list; no whole-array move like a vector). You can choose vector or list: `std::stack<int, std::vector<int>>`.
- `priority_queue` uses **vector** by default and behaves as a binary heap in an array. It needs random access, so it cannot use list; deque would be slower in practice.
- `stack<T>`: `push`, `pop` (returns void), `top`, `size`, `empty`; all O(1). `queue<T>`: `push` (enqueue at back), `pop` (dequeue from front, returns void), `front`, `back`, `size`, `empty`; all O(1). `priority_queue<T>`: `push` O(log n), `pop` O(log n), `top` O(1).

**Associative containers**: `set`, `multiset`, `map`, `multimap`: balanced BSTs (typically red-black trees). `set` = unique values, `multiset` allows duplicates; `map` = key-value pairs with `operator[]`; `multimap` has no `[]`. O(log n) insert/erase/find. Iterate in sorted key order. Iterators bidirectional, "elements are accessed by value rather than by position".

**Unordered associative containers** (hash tables, Ch 5): O(1) average, O(n) worst, no ordered iteration, no range queries.

---

## 6. Iterators (slides "Iterators", Weiss 3.3.1)

An **iterator** is an object that enables traversal of a container while isolating the user from the container's internal structure (so a vector and a list can be walked with identical code). An **external iterator** (the C++ kind) is like a smart pointer with two jobs:
1. **element access** (`*it`, `it->member`),
2. **element traversal** (`++it`: "modify itself so it points to the next element").
Also needed: a way to create an iterator at the first element (`begin()`) and a way to detect exhaustion (compare to `end()`).

`begin()` returns an iterator to the first element. `end()` returns an iterator to the **position AFTER the last element** (a one-past-the-end "endmarker"). It is not an element: **never dereference `end()`**. For an empty container `begin() == end()`. That is what makes `for (auto it = c.begin(); it != c.end(); ++it)` work.

Different containers have different iterator classes with different implementations (vector: a pointer, `++` adds one element's size; list: pointer to a node, `++` is `current = current->next`), but the *syntax* is the same.

### 6.1 Iterator categories

| Category | Adds | Typical containers |
|---|---|---|
| **Input** | read-only, single pass: `*it` (read), `++`, `==`, `!=` | `istream_iterator` |
| **Output** | write-only, single pass: `*it = x`, `++` | `ostream_iterator`, `back_inserter` |
| **Forward** | multi-pass input/output: can traverse repeatedly; default-constructible | `forward_list`, (unordered containers) |
| **Bidirectional** | forward + `--it`, `it--` | **`list`, `set`, `multiset`, `map`, `multimap`** |
| **Random access** | bidirectional + jumping/ordering (below) | **`vector`, `deque`, `array`, `string`** |

Each category includes all the abilities of the one before (random access is-a bidirectional is-a forward is-a input). That is why HW3's solution says a vector iterator can do `std::prev(it)`.

**What a random-access iterator can do that a bidirectional one cannot** (HW2 Q3):

| Expression | Meaning |
|---|---|
| `it + n`, `n + it` | iterator n positions ahead |
| `it - n` | iterator n positions back |
| `it += n`, `it -= n` | jump in place |
| `it1 - it2` | number of elements between them (signed `difference_type`) |
| `it[n]` | same as `*(it + n)` |
| `it1 < it2`, `>`, `<=`, `>=` | ordering comparison (bidirectional only has `==` and `!=`) |

**WHY**: a vector's elements are contiguous, so its iterator is (or acts like) a plain pointer and `it + n` is one address computation: `address + n*sizeof(T)` = O(1). A list's nodes are scattered in memory; the only way to get to the n-th node from here is to follow `next` n times = O(n), so the STL simply does not provide `it + n` (it would hide an O(n) cost behind an innocent-looking operator). Likewise `<` and `it1 - it2` need positions to be comparable numbers; for a list you would have to walk to find out which comes first. (HW2 solution: "everything [in RandomAccessIterator] that's not [in BidirectionalIterator]".)

Examples:
```cpp
std::vector<int> v = {1, 2, 3, 4, 5};
auto it = v.begin() + 2;            // OK, points to 3
auto n  = v.end() - v.begin();      // 5
if (it < v.end()) ...               // OK
std::list<int> l = {1, 2, 3, 4, 5};
auto jt = l.begin() + 2;            // COMPILE ERROR
auto jt2 = std::next(l.begin(), 2); // OK, O(2): steps twice
```

### 6.2 Helper functions: `std::next`, `std::prev`, `std::advance`, `std::distance` (`<iterator>`)

| Function | Effect | Random access | Bidirectional / Forward |
|---|---|---|---|
| `std::advance(it, n)` | moves `it` itself n steps (returns void). n may be negative only for bidirectional/random | O(1) | O(\|n\|) |
| `std::next(it, n = 1)` | returns a COPY n steps ahead; `it` unchanged | O(1) | O(n) |
| `std::prev(it, n = 1)` | returns a copy n steps back (needs bidirectional) | O(1) | O(n) |
| `std::distance(first, last)` | number of steps from first to last | O(1) | O(distance) |

They give the same *syntax* for every container, but the cost depends on the category. None of them checks bounds; going past `end()` is undefined behaviour. `std::prev(s.end())` is the last element of a set; `std::prev(l.end())` the last of a list.

### 6.3 `const_iterator`, `cbegin()`, `auto`
`*itr` returns a reference to the element itself, so an iterator can modify it. For a `const` container (e.g. a `const list<int>&` parameter) the compiler gives you a `const_iterator` whose `operator*` returns a const reference, so `*it = 0` is a compile error. `begin()` has two overloads (`iterator begin()` and `const_iterator begin() const`); const-ness is part of the signature. `cbegin()/cend()` always give const_iterators. With `auto it = c.begin();` the compiler picks the right type. Assigning a `const_iterator` to a plain `iterator` does not compile; the reverse is fine (iterator IS-A const_iterator). For a `set`, `iterator` and `const_iterator` both give read-only access.

### 6.4 Reverse iterators (slide "Reverse Iterators")
```cpp
for (std::vector<int>::reverse_iterator it = myvec.rbegin(); it != myvec.rend(); ++it)
    std::cout << *it << ' ';
```
`rbegin()` refers to the **last element**; `rend()` refers to the **position before the first element**; `++` on a reverse iterator moves BACKWARD. Available for vector, list, set (bidirectional is enough). Use `const_reverse_iterator`/`crbegin` for const. Slide: reverse traversal before C++20 needs iterators (no reverse range-for before C++20).
Internally `reverse_iterator(it)` dereferences like `*std::prev(it)`; `rit.base()` gives the forward iterator one position AFTER the element `rit` refers to. To erase through a reverse iterator: `c.erase(std::next(rit).base())` (for a vector `rit` is then invalid, so rebuild it by wrapping the forward iterator that `erase` returns in a `std::reverse_iterator`; for a list only the erased node's iterators die).

### 6.5 Prefix vs postfix `++` (slide "Iterator Syntax")
Incrementing an iterator returns the iterator as a side effect. **Prefix** `++it`: increment, return itself (no copy). **Postfix** `it++`: must return the value *before* the increment, so it makes a copy of itself, increments, returns the copy. The unnecessary copy "may or may not be optimized away by your compiler, thus as a precaution prefix increment is preferred." (Weiss Fig 3.14: `const_iterator old = *this; ++( *this ); return old;`.) `*it++` means "use the current element, then advance" and is a legitimate idiom (`out << *itr++`), as is `objects[theSize++] = x`.

---

## 7. Iterators with STL methods; return values

- **Methods that take positions take iterators**: `insert(pos, x)`, `erase(pos)`, `erase(first, last)`. The slides stress: insert has the same signature and meaning for vector and list, but very different efficiency and iterator-validity rules - read the "Complexity" and "Iterator validity" sections of the reference page.
- `insert(pos, x)` -> iterator to the newly inserted element; inserts BEFORE `pos`. `c.insert(c.end(), x)` appends. `c.insert(c.begin(), x)` prepends.
- `erase(pos)` -> iterator to the element after the erased one (or `end()`). `pos` is now stale.
- `erase(first, last)` erases `[first, last)` (not including `last`) and returns `last`'s replacement position. `c.erase(c.begin(), c.end())` empties the container.
- Slide "Stale Iterators": the return values of `insert` and `erase` "allow us to avoid stale iterators. Also consider that those are the methods you're likely to use while iterating through a vector."

### Weiss Fig 3.5 - removeEveryOtherItem (do not confuse with the buggy pattern)
```cpp
template <typename Container>
void removeEveryOtherItem( Container & lst )
{
    auto itr = lst.begin( ); // itr is a Container::iterator
    while( itr != lst.end( ) )
    {
        itr = lst.erase( itr );
        if( itr != lst.end( ) )
            ++itr;
    }
}
```
This is correct: `erase` returns the next element; the `++itr` is a DELIBERATE skip of the element we want to keep, guarded against `end()`. Lists: O(n). Vectors: each erase is O(n) so O(n²) (the book measured ~5 minutes for 800,000 elements vs 0.039 s for a list).

---

## 8. Stale (invalidated) iterators

A **stale iterator** is one that no longer validly refers to an element (it points to freed memory, a deleted node, or the wrong element). Using it (`*it`, `++it`, `==`) is **undefined behaviour**: it may crash, silently skip, loop forever, or *work correctly for years* until the vector reallocates at just the wrong moment (slide: "a bug that's very hard to find").

### 8.1 Rules (what the standard guarantees)

| Container / operation | Which iterators become invalid |
|---|---|
| **vector** `push_back` | ALL if the vector reallocates (size was == capacity); otherwise only `end()` |
| **vector** `insert(pos, ...)` | ALL if it reallocates; otherwise every iterator **at or after `pos`** (and `end()`) |
| **vector** `erase(pos)` / `erase(first,last)` | every iterator **at or after the erase point** (including `end()`); earlier ones stay valid |
| **vector** `pop_back` | iterators to the last element and `end()` |
| **vector** `resize`, `reserve` (grows), `clear`, `assign` | ALL (if capacity changes / everything removed) |
| **list** `insert`, `push_front`, `push_back` | **none** |
| **list** `erase`, `pop_front`, `pop_back`, `remove` | **only iterators to the erased element(s)** (`end()` stays valid) |
| **list** `clear` | all except `end()` |
| **set** `insert` | none |
| **set** `erase` | only iterators to the erased element(s) |
| **deque** `push_front/push_back` | all iterators (references stay valid); middle `insert`/`erase`: all |

### 8.2 Exam wording (sample Q4a / book 3.9 / HW2 Q1)

The question (verbatim from the exam and book): "According to the C++ standard, for the vector, a call to push_back, pop_back, insert, or erase invalidates (potentially makes stale) all iterators viewing the vector. Why?"

Professor's answer (HW2 solution): "If an element in a vector is inserted or deleted, and the vector is not resized, then all elements after the inserted or deleted position are shifted over, thus invalidating all iterators past that point. But if the vector is resized, then all iterators for the entire vector are invalidated."

Write BOTH cases: (1) **no reallocation**: elements after the point are shifted one slot, so an iterator (a pointer to a slot) now refers to a different element (or past the end); (2) **reallocation** (`size == capacity` on an insert/push_back): the array is copied to a new block and the old one freed, so ALL iterators point to freed memory. Because the caller usually cannot tell whether a reallocation will happen, the book/exam says "potentially all"; precisely, only those at/after the change are invalid when there is no reallocation. Why a list is different: nodes never move, so only the erased node's iterators die.

### 8.3 The erase-in-loop bugs (slide "Iterator Demo")

The demo removes every element divisible by 5 from a container of 0..9999 and shows what happens with `vector` and `list`, then without reassigning, then asks "print every number that's not erased. What's going on, and how can we fix it?"

**Bug A: erase without using the return value**
```cpp
for (auto it = nums.begin(); it != nums.end(); ++it)
    if (*it % 5 == 0)
        nums.erase(it);          // it is stale afterwards, then ++it
```
Undefined behaviour. vector: `it` still holds the old address, which now holds the NEXT element, so `++it` skips an element (and if the last element was erased, `it` ends past `end()` and the loop runs off the end). list: the node was `delete`d; `++it` reads freed memory (`it.current->next`): crash or garbage.

**Bug B: reassign AND increment (skips an element)**
```cpp
for (auto it = nums.begin(); it != nums.end(); ++it)
    if (*it % 5 == 0)
        it = nums.erase(it);     // it now refers to the element after the erased one...
                                 // ...and the loop's ++it moves past it WITHOUT looking at it
```
After `erase`, `it` already points at the next unexamined element, and then `++it` skips it. In the demo this "works" for multiples of 5 only because the skipped element (x+1) is never itself a multiple of 5; if two consecutive elements both qualify (e.g. removing all evens from {2,4,5}: the 4 directly follows the erased 2, is skipped, and survives). In a "print every number not erased" loop (`else cout << *it;`) the element after each erased one is never printed. If the erased element was the LAST one, `erase` returns `end()` and `++it` goes past `end()`: `it != end()` is never false again (UB).

**Correct pattern (increment only in the else branch)**
```cpp
for (auto it = nums.begin(); it != nums.end(); )
{
    if (*it % 5 == 0)
        it = nums.erase(it);     // erase returns the next element; do NOT ++it
    else
        ++it;
}
```
This is HW2 solution 2a. It re-reads `nums.end()` every iteration (never cache `end()` in a variable across an erase/insert in a vector). Cost: list O(n), vector O(n²) worst case (each erase shifts the tail).

**Other ways to remove many elements** (efficient for vector too):
- Two-pointer overwriter (Section 9.1), O(n).
- Erase-remove idiom: `v.erase(std::remove(v.begin(), v.end(), val), v.end());` / `std::remove_if` (O(n); `remove` only shuffles kept elements to the front and returns the new end; the `erase` actually shrinks). Not in the slides but standard.
- For `list`: member `lst.remove(val)` / `lst.remove_if(pred)`.

### 8.4 Insert-while-iterating
- `vector`: `for (int x : v) v.push_back(x);` is undefined behaviour: range-for caches `begin()` and `end()` once; the first reallocation makes them stale.
- `vector` with iterator: `it = v.insert(it, val)` returns a valid iterator to the inserted element; to skip over it and the original element: `it += 2` (or `++it; ++it`).
- `list`: `insert` invalidates nothing, so a loop like "insert after every y" is safe but watch for **infinite loops** if the inserted value also satisfies your condition (you must step past the new element).
- `set`: you cannot insert at a position; elements inserted during iteration may or may not be visited later in the walk.

---

## 9. Range-based for, iterators, loop variables (slides "Best Practices")

Rule of thumb: **range-based for when you can, iterators when you need to, loop control variables only in rare cases.**

Range-based for (`for (auto x : c)`) is for traversing to **read or modify** - **never insert or delete** (it caches `end()`, so insert/erase invalidates it).
- Simple types you don't modify (int, char): iterate **by value** (`for (int x : nums)`; add `const` if you want to prevent modification mistakes).
- Large things you don't modify (long strings, big objects): **by const reference**, `for (const auto& s : words)`.
- To modify: **by non-const reference**, `for (auto& x : nums) ++x;`. By value would only modify copies.
- It works for any container with `begin()/end()`, including `set` (elements read-only: `const auto&` or by value; `auto&` deduces const).

**When to use external iterators** (slide): traversing while inserting/deleting; reverse traversal before C++20; moving more than one position at a time; using APIs/STL algorithms that need iterators; accessing more than one element per iteration (compare with the previous element, two-pointer algorithms).

**When to use loop control variables** (slide): implementing a core algorithm needing pointer arithmetic more complicated than +/- 1 (e.g. binary search's midpoint, doable with iterators but "computationally inefficient and also results in unnecessarily complicated code"), or non-linear containers (2D arrays / vector of vectors).

---

## 10. Algorithm patterns with iterators

### 10.1 Two-pointer "overwriter" (HW2 Q2b, HW3 Part 3)
One iterator `it` reads every element; a second iterator (`overwriter`/`it2`/`first`) marks where the next KEPT element goes. Everything is done in place in O(n) with no erase calls. The container is not shrunk (only the first k elements are meaningful); the problem asks you to return k.

HW2 Q2 (LeetCode remove-element, remove all `val`; return new length k):
```cpp
// naive: erase one at a time - O(n^2) worst case on a vector
int removeElement(vector<int>& nums, int val) {
    auto it = nums.begin();
    while (it != nums.end()) {
        if (*it == val)
            it = nums.erase(it);
        else
            ++it;
    }
    return nums.size();
}
// efficient: overwriter - O(n)
int removeElement(vector<int>& nums, int val) {
    auto overwriter = nums.begin();
    for (int x : nums) {              // range-for OK: we only write via overwriter, never insert/erase
        if (x != val) {
            *overwriter = x;
            ++overwriter;
        }
    }
    return overwriter - nums.begin(); // k = number kept
}
```
HW3 Part 3 (LeetCode remove-duplicates-from-sorted-array; return number of unique values k; **iterators only, no indexes**):
```cpp
// naive: O(n^2) worst case
int removeDuplicates(vector<int>& nums) {
    for (auto it = nums.begin()+1; it != nums.end(); ) {
        if (*it == *std::prev(it))
            it = nums.erase(it);
        else
            ++it;
    }
    return nums.size();
}
// efficient: O(n) - 'first' marks the last unique value found so far
int removeDuplicates(vector<int>& nums) {
    auto first = nums.begin();
    for (auto it = nums.begin()+1; it != nums.end(); ++it) {
        if (*it != *first) {
            ++first;
            *first = *it;
        }
    }
    return std::distance(nums.begin(), first) + 1;
}
```
(Both assume `nums` is non-empty, as in the LeetCode constraints: `nums.begin()+1` on an empty vector is undefined.) Note the efficient version keeps the FIRST copy of each value and relies on the input being sorted (equal values adjacent). Note `std::distance(...)+1` or `(first - nums.begin()) + 1`.

Why the naive one is O(n²): each `erase` shifts the tail, O(n); up to n-1 erases. Why the efficient is O(n): one pass, O(1) work per element.

### 10.2 Sliding window with set + lower_bound (HW4 Q1: LeetCode 220 contains-duplicate-III)
Problem: is there i != j with `|i - j| <= indexDiff` (call it k) and `|nums[i] - nums[j]| <= valueDiff` (call it t)?
Idea: keep an ordered set of the last k elements. For each new value x, ask the set for the smallest element >= x - t using `lower_bound`; if it exists and is <= x + t, answer true. Then insert x and evict the element that fell out of the window.

```cpp
bool containsNearbyAlmostDuplicate(vector<int>& nums, int indexDiff, int valueDiff) {
    std::set<int> last_k;

    for (auto it = nums.begin(); it != nums.end(); ++it) {
        auto lb = last_k.lower_bound(*it - valueDiff);

        if ( (lb != last_k.end()) && (*lb <= *it + valueDiff) )
            return true;

        last_k.insert(*it);

        // these two lines implement a fixed-size sliding window by simply deleting
        // each number that moves out of the window.
        if ( it - nums.begin() >= indexDiff )
            last_k.erase( *(it - indexDiff) );
    }
    return false;
}
```
Why correct: after processing index i the set holds exactly nums[i-k+1 .. i]; the next element i+1 is compared against indices within distance k. (If a duplicate value were erased wrongly by the window removal, the duplicate would already have been detected earlier since diff 0 <= valueDiff.) `lower_bound(x - t)` finds the smallest value >= x - t; if even that is > x + t, nothing is in [x-t, x+t]. No `upper_bound` is needed (and it is not the mirror of lower_bound).

**Complexity (HW4 Q2)**: O(n log k). n iterations; the set has at most k (+1) elements; per iteration: `lower_bound` O(log k), O(1) comparisons and `end()`, `insert` O(log k), `erase` O(log k): a sequence of O(1) and O(log k) operations is O(log k); times n = O(n log k). Documentation: cplusplus.com "std::set::lower_bound": Complexity - logarithmic in size; "std::set::insert": logarithmic in container size; "std::set::erase(value)": log(size) + number erased; "std::set::erase(position)": amortized constant. (If the window were a vector or list, finding a close value would cost O(k) per element: O(nk).)

### 10.3 Sorted-list merge / intersection / union (Weiss ex. 3.4, 3.5)
Walk two iterators, one per list, advancing the one with the smaller value (the "merge" step of merge sort). Each list is traversed once: O(|L1| + |L2|). The key is that sortedness means you never need to go back.

```cpp
template <typename Object>
std::list<Object> intersect(const std::list<Object>& L1, const std::list<Object>& L2) {
    std::list<Object> result;
    auto i = L1.begin(), j = L2.begin();
    while (i != L1.end() && j != L2.end()) {
        if (*i < *j) ++i;
        else if (*j < *i) ++j;
        else { result.push_back(*i); ++i; ++j; }
    }
    return result;
}
```
For the union, additionally copy the smaller element when advancing and then drain whichever list remains.

### 10.4 Other iterator idioms
- Insert x after every y in a list: after `it = lst.insert(std::next(it), x)` the iterator is at the new element; `++it` again so the loop does not revisit it (else infinite loop when x == y).
- Last element of a list: `lst.back()`, `*std::prev(lst.end())`, `*lst.rbegin()` (never `*lst.end()`).
- `std::find(first, last, x)` returns `last` if not found: ALWAYS compare with `end()` before dereferencing (Weiss ex 3.3 asks you to implement it):
```cpp
template <typename Iterator, typename Object>
Iterator find( Iterator start, Iterator end, const Object & x ) {
   for (auto it = start; it != end; ++it) {
      if (*it == x)
         return it;
   }
   return end;
}
```
(The HW2 solution writes the return type as `Iterator`. The textbook signature says `iterator`, which is a typo in the book.)
- Printing a container generically (Fig 3.6): `auto itr = begin(c); out << "[ " << *itr++; while (itr != end(c)) out << ", " << *itr++;` - works for vector, list, set.

### 10.5 printLots (Sample Q3 / Weiss 3.1 / HW2 Q1)
"Print the elements of L at the positions given by the ascending list P. What is the running time, and what if vector?"
- **list L**: walk L once with one iterator and a position counter; each time the counter reaches the next position in P, print. L is traversed once and P once: **O(|L| + |P|) = O(|L|)** (|P| <= |L| since positions are distinct and valid). A list has no `at()`, so you must keep your own position. (If you instead restarted from `begin()` and advanced p steps for each p, it would be O(|P|·|L|).)
- **vector L**: for each p in P, print `L[p]`/`L.at(p)`: random access is O(1), so **O(|P|)** - you never touch L's other elements.
```cpp
void printLots(const std::list<int>& L, const std::list<int>& P) {
    auto itL = L.begin();
    int pos = 0;                                  // index of *itL
    for (auto itP = P.begin(); itP != P.end(); ++itP) {
        while (pos < *itP && itL != L.end()) { ++itL; ++pos; }
        if (itL == L.end()) break;                // position beyond the end of L
        std::cout << *itL << " ";
    }
}
```

---

## 11. Stack and Queue ADTs (Weiss 3.6, 3.7) - mostly review

### Stack (LIFO)
Operations: `push`, `pop` (delete most recent), `top` (examine most recent), `isEmpty`/`makeEmpty`. `pop`/`top` on an empty stack is an ADT error. **Every operation is O(1).**
- **Linked implementation**: singly linked list; push = insert at the front; pop = delete at the front; top = look at the front.
- **Array implementation**: `theArray` and `topOfStack` (-1 = empty). push: `theArray[++topOfStack] = x`. pop: return `theArray[topOfStack--]`. (Or just `push_back/pop_back/back` of a vector.)

Applications:
1. **Balancing symbols** (one pass, O(N), online): push each opening symbol; on a closing symbol, if the stack is empty report an error, else pop and check it is the matching opener; at end of input, a non-empty stack is an error. `[()]` legal, `[(])` not.
2. **Postfix (reverse Polish) evaluation** O(N): number -> push; operator -> pop two (the first popped is the RIGHT operand), apply, push the result. Example `6 5 2 3 + 8 * + 3 + *`: stack 6 5 2 3 -> `+` gives 6 5 5 -> push 8: 6 5 5 8 -> `*`: 6 5 40 -> `+`: 6 45 -> push 3 -> `+`: 6 48 -> `*`: 288. No precedence rules needed.
3. **Infix to postfix** O(N): operand -> output immediately. `(` -> push. `)` -> pop and output until `(`, which is popped and discarded. Operator -> pop and output stack operators of **higher or EQUAL priority** (never pop a `(` except for `)`), then push it (left-associative: `a-b-c` becomes `a b - c -`). End of input -> pop everything to output. Priority: `*` `/` above `+` `-`; `(` is highest as an input symbol but lowest while on the stack. Example: `a+b*c+(d*e+f)*g` -> `a b c * + d e * f + g * +`.
4. **Function calls**: the call stack of activation records (stack frames); recursion depth is limited by stack space (e.g. recursively printing a 200,000 element container (Fig 3.25) can overflow; tail recursion can be turned into a loop).

### Queue (FIFO)
Operations: `enqueue` (insert at the REAR), `dequeue` (delete and return the FRONT). All O(1) with a linked list (singly linked with front and rear pointers works) or a circular array.
**Circular array** (Weiss): `theArray`, `front`, `back`, `currentSize`. enqueue: `++currentSize; back = (back+1) % capacity; theArray[back] = x`. dequeue: `x = theArray[front]; --currentSize; front = (front+1) % capacity`. Wrap-around is needed so the queue does not "fall off" the end while there is free space at the front. Empty: `currentSize == 0`; full: `currentSize == capacity`. (If you don't keep `currentSize`, only `capacity-1` elements fit, since `capacity` states must also include "empty".) Typical initial state: `front = 0, back = -1, currentSize = 0`.
Applications: printer jobs, file server requests, calls to a call center, BFS (Ch 9), simulation.

STL: `std::stack` and `std::queue` are container adaptors over `deque` by default.

---

## 12. Worked mini-examples

**(a) ReversePrintMultiples (Exam 1 sample 1a)**
```cpp
void ReversePrintMultiples (std::list<int> &nums, const int x){
    // using reverse iterators
    for (auto it = nums.rbegin(); it != nums.rend(); ++it){
        if (*it % x == 0)
            std::cout << *it << " ";
    }
    std::cout << std::endl;
}
```
Rubric: reverse iterators (or `--` from `end()`), `rbegin()/rend()` correct, `++it` (not `--`) on the reverse iterator, `%`, no indexing (a list has none).

**(b) Trace of erase-return values**
`v = {10, 20, 30, 40, 50}; auto it = v.begin() + 1; it = v.insert(it, 15);` -> `v = {10,15,20,30,40,50}`, `*it == 15`. `++it; it = v.erase(it);` erases 20 -> `v = {10,15,30,40,50}`, `*it == 30`.

**(c) set insert result**
```cpp
std::set<int> s = {1, 3, 5};
auto r = s.insert(3);        // r.second == false, *r.first == 3, s unchanged
auto q = s.insert(4);        // q.second == true,  *q.first == 4, s = {1,3,4,5}
```

---

## 13. Common mistakes / exam traps (checklist)

1. `it + n`, `it - n`, `it1 < it2`, `it[n]`, `it1 - it2` on a `list`/`set` iterator: compile error. Use `std::next/advance/distance` (O(n)).
2. `erase(it)` without reassigning, or `it = erase(it)` followed by an unconditional `++it` (skips an element / runs past `end()`).
3. Dereferencing `end()` (`*v.end()`, `*s.find(x)` when x is absent, `*std::find(...)` without a check). `end()` is one past the last element; `back()` / `*std::prev(end())` is the last.
4. Calling `back()`/`front()`/`pop_back()` on an empty container: UB.
5. Caching `end()` before a loop that inserts/erases in a vector.
6. `push_back` / `insert` inside a range-based for over a vector.
7. Modifying a set element (`*it = ...`): not allowed; erase + insert instead. `s[i]` does not exist. Do not use `std::lower_bound` on a set (O(n)); use the member.
8. `v.size() - 1` when `v` is empty (unsigned underflow) in index loops. Prefer iterators/range-for.
9. Forgetting that `vector::insert/erase` are O(n), so a loop of them is O(n²); a `list` has O(1) insert/erase but O(n) indexing, so `for (i...) *std::next(l.begin(), i)` is O(n²).
10. Mixing up `lower_bound` (>= x) and `upper_bound` (> x), and thinking upper_bound is the "mirror" (it is not).
11. `set::erase(value)` returns a count, `erase(iterator)` returns an iterator; `insert` returns a `pair<iterator,bool>`.
12. Saying "vector iterators are invalidated only when it reallocates" for insert/erase: iterators at/after the point are also invalid without reallocation (answer both cases).
13. Saying a deque/stack `pop()` returns the element: it returns `void`.
14. Prefix vs postfix: write `++it` in loops.
15. Stating loose Big-O: the professor wants tight bounds (printLots on a list is O(|L|), not O(|L|^2)).

## 14. You must be able to...

- [ ] Define ADT and compare array vs linked implementations of the List ADT for each operation.
- [ ] Give the complexity of every vector/list/set method in the table of Section 0, including push_back's amortization and why doubling works.
- [ ] Explain why vector `insert/erase/push_back` invalidate iterators (both the shifting and reallocation cases) and which list/set operations invalidate anything.
- [ ] State exactly what a random-access iterator can do that a bidirectional one can't, and why (contiguous memory vs links).
- [ ] Name the iterator category of vector, deque, array, list, set, map, forward_list.
- [ ] Use `begin/end/rbegin/rend`, `std::next/prev/advance/distance`, and state their cost per category.
- [ ] Write the correct erase-in-loop pattern and explain both erase-in-loop bugs from the Iterator Demo.
- [ ] Write ReversePrintMultiples, printLots, `find`, removeElement (two ways), removeDuplicates (two ways), containsNearbyAlmostDuplicate, and justify O(n log k).
- [ ] Use `set::insert`'s return pair, `erase` (both forms), `find`, `lower_bound`, `upper_bound`; know why upper_bound is not symmetric.
- [ ] Choose range-for (by value / const& / &) vs iterators vs index variables, and justify.
- [ ] Reproduce Weiss's Vector (`reserve`, `push_back`, iterator typedefs) and List (`Node`, sentinels, `insert`, `erase`, iterator `operator++`) code.
- [ ] Describe stack/queue ADTs, their O(1) implementations (array, linked, circular array), balancing symbols, postfix evaluation and infix-to-postfix conversion; know the STL adaptors and their default underlying containers.
