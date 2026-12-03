# 15 - AVL Trees (Textbook 4.4, slides "Self Balancing Trees" + "AVL Tree Rotations", HW3, HW4)

> **For the final.** Most likely: **short answer** - the final's own sample knowledge question is *"What is the balance condition (the defining
> property) of an AVL tree?"* (every node's left and right subtree heights differ by at most 1) - plus "why at most one rotation on insert",
> and **complexity** (O(log N) worst for every operation, height ≤ 1.44 log N, min nodes S(h)). Possible: an AVL routine as a pre-Ch-9 **coding** question.

> **(Exam 1 priority, for reference.)** The professor's Exam 1 sample questions included an AVL insertion trace (1 of the 5 sample types), a
> debugging question about a double rotation, and "size of the smallest AVL tree of height 6"; HW3/HW4 add 4.19, 4.22, 4.23,
> an efficient double rotation, and commenting `remove`. AVL traces were an Exam 1 staple; the final's traces are Ch 9-10 only, but tracing is still the best way to understand the code.

Conventions used everywhere (textbook + professor):

- `height(nullptr) = -1`, a single node has height 0, the height of a tree is the height of its root.
- Rotation names (professor): **left-left** = single clockwise rotation (`rotateWithLeftChild`, book case 1);
  **right-right** = single counter-clockwise (`rotateWithRightChild`, case 4); **left-right** = double (`doubleWithLeftChild`, case 2);
  **right-left** = double (`doubleWithRightChild`, case 3).
- Trace answers list the nodes **checked for balance from the inserted node's PARENT up to the root, in order** (the new leaf itself is
  not listed), name the **lowest imbalanced node** and the rotation, then give the whole tree after.

---

## 1. Definition

An **AVL tree** is a binary search tree in which, for **every** node, the heights of the left and right subtrees differ by **at most 1**
(Adelson-Velskii and Landis). The height of an empty tree is -1. Each node stores its own height.

- Balance must hold at *every* node, not just the root (Fig. 4.31 in the book shows a root-balanced tree that is not shallow).
- Also required: it must be a valid BST first.
- "Balance factor" = height(left) - height(right) must be in {-1, 0, +1}. A violation means the difference is exactly **2** after one
  insertion/deletion (never 3).

Not required: being perfectly balanced. Only perfect trees satisfy "every node has equal subtree heights" (that rule is too rigid, p.145).

---

## 2. Why O(log N): size versus height (slides + book pp.145-146)

Let **S(h)** = the minimum number of nodes in an AVL tree of height h.

- The sparsest AVL tree of height h has a root, a *minimum* AVL tree of height h-1 on one side and a *minimum* AVL tree of height h-2 on the other
  (the other side must be at least h-2 tall to be allowed; to use as few nodes as possible it is exactly h-2).
- **S(h) = S(h-1) + S(h-2) + 1**, with **S(0) = 1, S(1) = 2** (the +1 is the root). (Also S(-1) = 0.)
- Maximum nodes for height h (perfect tree): **2^(h+1) - 1**.

| h | S(h) min nodes | max nodes 2^(h+1)-1 |
|---|---|---|
| 0 | 1 | 1 |
| 1 | 2 | 3 |
| 2 | 4 | 7 |
| 3 | 7 | 15 |
| 4 | 12 | 31 |
| 5 | 20 | 63 |
| 6 | **33** (sample question 5) | 127 |
| 7 | 54 | 255 |
| 8 | 88 | 511 |
| 9 | 143 (book Fig. 4.33) | 1023 |
| 10 | 232 | 2047 |
| 11 | 376 | 4095 |
| 12 | 609 | 8191 |
| 13 | 986 | 16383 |
| 14 | 1596 | 32767 |
| 15 | 2583 (book exercise 4.18b) | 65535 |

(Slide table: the same numbers.) Recompute them quickly: 1, 2, then each = previous + one before + 1.

**Min / max height for a given N** (slide second table):

- min height = smallest h with 2^(h+1) - 1 >= N (as full as possible);
- max height = largest h with S(h) <= N (as sparse as the balance rule allows).

| N | min height | max height |
|---|---|---|
| 100 | 6 | 8 |
| 300 | 8 | 10 |
| 1000 | 9 | 13 |
| 3000 | 11 | 15 |

**Why do we care that a given height has a *minimum* size?** The cost of every operation is proportional to the height. A tree of height h
has at least S(h) nodes, and S(h) grows exponentially, so N >= S(h) forces h to be only logarithmic in N: the minimum size per height is exactly what
bounds the height from above. Technically we are more interested in the **maximum height for a given size N** (we are *given* N and want the
worst-case running time): it is the largest h with S(h) <= N.

**Fibonacci connection and the book's bound.** S(h) + 1 satisfies T(h) = T(h-1) + T(h-2) with T(0) = 2, T(1) = 3, so **S(h) = F(h+3) - 1**
(F(1) = F(2) = 1; e.g. S(15) = F(18) - 1 = 2584 - 1 = 2583). Since F(n) ~ phi^n/sqrt(5), phi = 1.618..., the height of an AVL tree is at most
about **1.44 log2(N+2) - 1.328** (book p.145), "in practice only slightly more than log N".

**Easy self-contained proof that h = O(log N):** claim S(h) >= 2^(h/2). Base S(0) = 1, S(1) = 2 >= sqrt 2. Step: S(h) = S(h-1) + S(h-2) + 1 > 2 S(h-2)
>= 2 * 2^((h-2)/2) = 2^(h/2). So N >= S(h) >= 2^(h/2) => h <= 2 log2 N.

**Proof of the recurrence (if asked):** an AVL tree of height h >= 2 has one subtree of height exactly h-1; by the balance condition the other has height h-1 or h-2; subtrees of
AVL trees are AVL trees, so the sizes are at least S(h-1) and S(h-2) (S is increasing), giving |T| >= 1 + S(h-1) + S(h-2); a tree built from minimal subtrees of heights h-1 and h-2 meets
this exactly. Hence equality.

**Worked example (the real sample question 5): size of the smallest AVL tree of height 6.**
S(0) = 1, S(1) = 2, S(2) = 2+1+1 = 4, S(3) = 4+2+1 = 7, S(4) = 7+4+1 = 12, S(5) = 12+7+1 = 20, **S(6) = 20+12+1 = 33**. Explanation to write: "A minimal AVL tree of height 6 has
minimal subtrees of heights 5 and 4 (in either order), so S(h) = S(h-1) + S(h-2) + 1 where the +1 is the root; base cases S(0) = 1, S(1) = 2."

---

## 3. Where can an imbalance occur, and how bad?

- **Only on the path from the inserted/deleted position to the root**, because only those nodes have a subtree whose height changed.
- One insertion/deletion changes one subtree's height by at most 1, so a node's two subtrees can then differ by **at most 2**.
- **The inserted node's parent can never be imbalanced.** The new leaf goes into an *empty* link of its parent P; before the insertion P was balanced, so P's other subtree had height -1 or 0.
  After: heights (0, -1) or (0, 0): difference <= 1. (P's *height* may still change, so P is still checked/updated. The HW3 solution says this explicitly about node 31.)
  The first node that can be imbalanced is the grandparent.
- **Insertion needs at most ONE rotation** (single or double) at the *lowest* imbalanced node on the path. After it, the subtree has exactly the height it had **before** the insertion, so all ancestors are balanced and
  need no height change. (The textbook version of `insert` still calls `balance` on every ancestor up to the root; they just do nothing. A hand-coded version could stop after the first rotation.)
- **Deletion may need several rotations**, one per level in the worst case (up to O(log N)): after a deletion the rotation can leave the subtree one level *shorter* than before, which can unbalance the next ancestor.
- **Deleting a node with two children:** its element is overwritten by the smallest element of its right subtree, and the node that *originally held that smallest element* is physically removed. Rebalancing therefore starts from the **original position of that successor** (its old parent), going up to the root through the node that now holds the copied value.
- Every checked node also gets its **height updated**.

### Finding the case (the lowest imbalanced node = call it the "bad node")

Look at the bad node's **taller child**, then at **that child's taller subtree** (the subtree where the new key went):

| where the extra depth is | case (professor's name) | textbook | fix |
|---|---|---|---|
| left subtree of the left child ("outside") | **left-left** | case 1 | single rotation, clockwise: `rotateWithLeftChild` |
| right subtree of the left child ("inside") | **left-right** | case 2 | double rotation: `doubleWithLeftChild` |
| left subtree of the right child ("inside") | **right-left** | case 3 | double rotation: `doubleWithRightChild` |
| right subtree of the right child ("outside") | **right-right** | case 4 | single rotation, counter-clockwise: `rotateWithRightChild` |

Outside (same direction twice) -> single. Inside (zig-zag) -> double. For deletion, when the child is balanced (tie) always choose single.

### The four cases, with subtrees (book Figs 4.34-4.39, 4.43, 4.45)

Before the fix (just after the insertion) the heights are marked with `h`. X, Y, Z, A, B, C, D are (possibly empty) subtrees.

**Case 1: left-left. Single clockwise rotation (`rotateWithLeftChild`).** X has just grown to h+1; Y and Z have height h.

```
          k2 (bad: left h+2, right h)                 k1
         /  \                                        /  \
       k1    Z            ===== rotate ====>       X     k2
      /  \                                              /  \
    X     Y                                            Y     Z
```
Changes: k1 takes k2's place; k2 becomes k1's *right* child; k1's old right subtree Y becomes k2's *left* subtree. New heights: k2 = h+1, k1 = h+2 (the same height the subtree had before the insertion).

**Case 4: right-right. Single counter-clockwise rotation (`rotateWithRightChild`).** Mirror image.

```
      k1 (bad: left h, right h+2)                       k2
     /  \                                              /  \
    X    k2          ===== rotate ====>             k1     Z
        /  \                                       /  \
       Y    Z                                     X    Y
```
k2 takes k1's place; k1 becomes k2's *left* child; k2's old left subtree Y becomes k1's *right* subtree.

**Case 2: left-right. Double rotation (`doubleWithLeftChild`).** Single rotation does not work (Y would stay too deep, Fig 4.37). A = D = h; k2 has height h+1 (one of B, C has height h, the other h or h-1; if all are empty k2 is the new node).

```
          k3 (bad)                                    k2
         /  \                                       /    \
       k1    D                                    k1      k3
      /  \             ===== double ====>        /  \    /  \
    A     k2                                    A    B  C    D
         /  \
        B    C
```
Equivalent to: rotate k1 with k2 (counter-clockwise, making a left-left shape), then rotate k3 with its new left child (clockwise). **k2 (the left-right grandchild) becomes the root.**

**Case 3: right-left. Double rotation (`doubleWithRightChild`).**

```
      k1 (bad)                                        k2
     /  \                                           /    \
    A     k3                                      k1      k3
         /  \          ===== double ====>        /  \    /  \
       k2    D                                  A    B  C    D
      /  \
     B    C
```
**k2 (the right-left grandchild) becomes the root.** Both double rotations end in exactly the same picture: k2 on top, k1 (with A, B) on the left, k3 (with C, D) on the right.

Why the double rotation fixes it: in the final tree the heights of k1 and k3 are both h+1, so k2 has two subtrees of equal height and the whole subtree has height h+2 = its height before the insertion.

---

## 4. The textbook code (Weiss 4th ed., Figs 4.40-4.47, pp.154-157)

### Node and height

```cpp
struct AvlNode
{
    Comparable element;
    AvlNode   *left;
    AvlNode   *right;
    int        height;

    AvlNode( const Comparable & ele, AvlNode *lt, AvlNode *rt, int h = 0 )
      : element{ ele }, left{ lt }, right{ rt }, height{ h } { }

    AvlNode( Comparable && ele, AvlNode *lt, AvlNode *rt, int h = 0 )
      : element{ std::move( ele ) }, left{ lt }, right{ rt }, height{ h } { }
};

/**
 * Return the height of node t or -1 if nullptr.
 */
int height( AvlNode *t ) const
{
    return t == nullptr ? -1 : t->height;
}
```

### insert and balance (Fig. 4.42, p.155)

```cpp
/**
 * Internal method to insert into a subtree.
 * x is the item to insert.
 * t is the node that roots the subtree.
 * Set the new root of the subtree.
 */
void insert( const Comparable & x, AvlNode * & t )
{
    if( t == nullptr )
        t = new AvlNode{ x, nullptr, nullptr };
    else if( x < t->element )
        insert( x, t->left );
    else if( t->element < x )
        insert( x, t->right );

    balance( t );
}

// (the textbook also has an rvalue-reference overload of insert with exactly the same logic)

static const int ALLOWED_IMBALANCE = 1;

// Assume t is balanced or within one of being balanced
void balance( AvlNode * & t )
{
    if( t == nullptr )
        return;

    if( height( t->left ) - height( t->right ) > ALLOWED_IMBALANCE )
        if( height( t->left->left ) >= height( t->left->right ) )
            rotateWithLeftChild( t );
        else
            doubleWithLeftChild( t );
    else
    if( height( t->right ) - height( t->left ) > ALLOWED_IMBALANCE )
        if( height( t->right->right ) >= height( t->right->left ) )
            rotateWithRightChild( t );
        else
            doubleWithRightChild( t );

    t->height = max( height( t->left ), height( t->right ) ) + 1;
}
```

How to read it: the recursion goes down to the null link, creates the leaf, and on the way back *every node on the path* calls `balance(t)`, bottom-up. `t` is a **reference to the
pointer** (`AvlNode * & t`), i.e. to the actual `left`/`right`/`root` field in the parent, so a rotation that assigns `t = k1` re-links the parent automatically. The first node
whose test `> ALLOWED_IMBALANCE` fires is the lowest imbalanced node.

**The `>=` tie rule (lines 28 and 34).** If the taller child's two subtrees have *equal* height, a single rotation is the correct fix (a double rotation would leave the tree unbalanced).
This situation **cannot arise after an insertion** (so insertion alone would work with `>`), but **can arise after a deletion**, which is why the book says it uses `>=` "specifically to ensure that single rotations are done in these cases rather than double rotations".
Example (deleting 7): `21(7(2,),34(31(25,),47(35,51)))` -> 21 is imbalanced and its right child 34 has two subtrees of equal height 1. Single right-right at 21 gives the valid tree
`34(21(2,31(25,)),47(35,51))`; the double rotation (what `>` would pick) gives `31(21(2,25),34(,47(35,51)))` where 34 is imbalanced.

### Single rotations (Fig. 4.44, p.156)

```cpp
/**
 * Rotate binary tree node with left child.
 * For AVL trees, this is a single rotation for case 1.
 * Update heights, then set new root.
 */
void rotateWithLeftChild( AvlNode * & k2 )
{
    AvlNode *k1 = k2->left;
    k2->left = k1->right;
    k1->right = k2;
    k2->height = max( height( k2->left ), height( k2->right ) ) + 1;
    k1->height = max( height( k1->left ), k2->height ) + 1;
    k2 = k1;
}

/**
 * Rotate binary tree node with right child.
 * For AVL trees, this is a single rotation for case 4.   (symmetric; not printed in the book)
 */
void rotateWithRightChild( AvlNode * & k1 )
{
    AvlNode *k2 = k1->right;
    k1->right = k2->left;
    k2->left = k1;
    k1->height = max( height( k1->left ), height( k1->right ) ) + 1;
    k2->height = max( height( k2->right ), k1->height ) + 1;
    k1 = k2;
}
```
Notes: (1) the order of the height updates is **demoted node first, then the new root** (children before parents); (2) `k2 = k1` at the end assigns through the reference and re-links the parent; (3) the slide lists the pointer changes in a more intuitive order; the book's order is for efficiency.

### Double rotations: the book's version (Fig. 4.46, p.157)

```cpp
/**
 * Double rotate binary tree node: first left child
 * with its right child; then node k3 with new left child.
 * For AVL trees, this is a double rotation for case 2.
 * Update heights, then set new root.
 */
void doubleWithLeftChild( AvlNode * & k3 )
{
    rotateWithRightChild( k3->left );
    rotateWithLeftChild( k3 );
}

void doubleWithRightChild( AvlNode * & k1 )          // symmetric (case 3)
{
    rotateWithLeftChild( k1->right );
    rotateWithRightChild( k1 );
}
```
The first call rotates k1 with its right child k2 (the argument `k3->left` is a reference to k3's `left` field, so k3->left becomes k2); the second rotates k3 with that new left child.

### Double rotation done efficiently (HW4 Q3 official answer; book exercise 4.26)

```cpp
void doubleWithLeftChild( AvlNode * & k3 )
{
    AvlNode *k1 = k3->left;
    AvlNode *k2 = k1->right;
    k1->right = k2->left;        // B -> k1
    k3->left  = k2->right;       // C -> k3   (BEFORE k2->right = k3 !)
    k2->left  = k1;
    k2->right = k3;
    k1->height = max( height( k1->left ), height( k1->right ) ) + 1;
    k3->height = max( height( k3->left ), height( k3->right ) ) + 1;
    k2->height = max( k1->height, k3->height ) + 1;
    k3 = k2;
}

void doubleWithRightChild( AvlNode * & k1 )          // mirror image, case 3
{
    AvlNode *k3 = k1->right;
    AvlNode *k2 = k3->left;
    k1->right = k2->left;        // B -> k1
    k3->left  = k2->right;       // C -> k3
    k2->left  = k1;
    k2->right = k3;
    k1->height = max( height( k1->left ), height( k1->right ) ) + 1;
    k3->height = max( height( k3->left ), height( k3->right ) ) + 1;
    k2->height = max( k1->height, k3->height ) + 1;
    k1 = k2;
}
```
Why it is better: the two-single-rotation version writes `k3->left = k2` and immediately overwrites it, computes k2's height twice, and does about 6 pointer assignments and 4 height computations versus 5 and 3 here.
The slide's description of the net effect (for a right-left example): the grandchild becomes the root, the old parent becomes its left child, the grandchild's former left subtree becomes the old parent's right subtree, the old child stays on the right, and the grandchild's former right subtree becomes the old child's left subtree.

### remove (Fig. 4.47, p.157)

```cpp
/**
 * Internal method to remove from a subtree.
 * x is the item to remove.
 * t is the node that roots the subtree.
 * Set the new root of the subtree.
 */
void remove( const Comparable & x, AvlNode * & t )
{
    if( t == nullptr )
        return; // Item not found; do nothing

    if( x < t->element )
        remove( x, t->left );
    else if( t->element < x )
        remove( x, t->right );
    else if( t->left != nullptr && t->right != nullptr ) // Two children
    {
        t->element = findMin( t->right )->element;
        remove( t->element, t->right );
    }
    else
    {
        AvlNode *oldNode = t;
        t = ( t->left != nullptr ) ? t->left : t->right;
        delete oldNode;
    }

    balance( t );
}
```

### HW4 Q4: `remove` fully commented (what each line does and how it fits)

```cpp
// Removes x from the subtree whose root LINK is t.  The parameter is AvlNode * & (reference to the pointer):
// t is the actual parent->left / parent->right / root field, so assigning to t re-links the parent.
void remove( const Comparable & x, AvlNode * & t )
{
    // BASE CASE: empty subtree => x is not in the tree, nothing to do.  Return WITHOUT balancing:
    // nothing changed here.
    if( t == nullptr )
        return;

    // SEARCH (as in an ordinary BST): x smaller -> left, larger -> right.  Recursion remembers the path, so the
    // balance( t ) at the bottom of this function runs on EVERY node of the path, bottom-up, on the way back.
    if( x < t->element )
        remove( x, t->left );
    else if( t->element < x )
        remove( x, t->right );

    // FOUND x, node has TWO children: cannot just unlink it.  Overwrite its element with the smallest element of
    // its right subtree (inorder successor; keeps the BST order) ...
    else if( t->left != nullptr && t->right != nullptr )
    {
        t->element = findMin( t->right )->element;
        // ... then remove that successor value from the right subtree.  The successor has no left child, so this is
        // one of the easy cases below.  Because it is a recursive call, every node from the successor's ORIGINAL
        // position up to t->right is rebalanced on the way back, then control returns here and t is rebalanced too.
        remove( t->element, t->right );
    }

    // FOUND x, node has 0 or 1 children: splice it out.  The left child replaces it if present, otherwise the right
    // child (nullptr for a leaf).  Writing to t re-links the parent.
    else
    {
        AvlNode *oldNode = t;                              // remember the node so it can be freed
        t = ( t->left != nullptr ) ? t->left : t->right;   // parent now points to the child (or nullptr)
        delete oldNode;                                    // no memory leak
    }

    // REBALANCE: the only addition to the plain BST removal of Fig. 4.26.  Runs for each node on the path back to
    // the root (and, right after the splice, on the replacement child, where it just recomputes a correct height).
    // balance() recomputes t's height and, if the subtree heights differ by more than ALLOWED_IMBALANCE (1), does a
    // single/double rotation (using >= so a tie picks the single rotation).  A deletion can shorten a subtree, so
    // rotations may be needed at several levels (an insertion needs at most one).
    balance( t );
}
```
How it fits: `insert` = BST insert + `balance(t)`; `remove` = BST remove + `balance(t)`. `balance` uses `height()` (-1 for nullptr) and the four rotation routines, and keeps every `height` field correct.
The only inefficiency: `findMin` then `remove` walk the right subtree twice (a `removeMin` would fix it).

---

## 5. Exam sample 1c: debugging the double rotation (know this one cold)

Given (picture = Fig. 4.45: k3 with left child k1 whose right child is k2; subtrees A, B, C, D):

```cpp
void doubleWithLeftChild( AvlNode * & k3 )
{
    AvlNode *k1 = k3->left;
    AvlNode *k2 = k1->right;
    k1->right = k2->left;          // ok: B goes to k1
    k2->left = k1;                 // ok
    k2->right = k3;                // BUG: overwrites k2->right, the only pointer to C
    k3->left = k2->right;          // BUG: k2->right is now k3, so k3->left = k3
    ...heights...
    k3 = k2;
}
```
**The official answer:** "Problems include losing the pointer to subtree C, which is a problem in itself and also causes a memory leak, and also k3 becomes its own left child."

Full explanation: after `k2->right = k3`, the pointer to C is gone. `k3->left = k2->right` then reads `k3`, so k3->left == k3 (a cycle): any traversal/contains/insert that goes left at k3 loops or recurses forever; subtree C (all its keys) is lost from the tree and
can never be deleted (memory leak); k3's height is computed from its own stale height, so heights are wrong too.
**Correct order** (HW4 official): `k1->right = k2->left; k3->left = k2->right; k2->left = k1; k2->right = k3;`. Rule: **save/relink a subtree before you overwrite the pointer that holds it.**

### Other classic AVL coding bugs (all fair game)

| bug | what goes wrong |
|---|---|
| rotation parameter passed by value (`AvlNode *k2` instead of `AvlNode * & k2`) | `k2 = k1` only changes the local copy; the parent still points to the old root of the subtree, which is now a child of k1: k1 and its other subtree become unreachable (lost nodes, memory leak). Example: inserting 3, 2, 1 leaves only the node 3 reachable from the root. The book warns about this on p.148. |
| heights not updated after a rotation | demoted nodes keep stale, too-large heights; later balance tests see wrong numbers (e.g. inserting 1..6 produces `2(1,4(3,5(,6)))` where node 2 is truly imbalanced) |
| heights updated in the wrong order (new root's height before the demoted node's) | the new root is computed from a stale child height (too large). Hidden by the last line of `balance()` in this book's code (it recomputes `t->height`), but the rotation is still wrong on its own. Always: **children before parents**. |
| `>` instead of `>=` in `balance` | insertion still works; deletion breaks when the taller child is balanced (tie): a double rotation is applied where a single is needed and the result is still imbalanced |
| B and C swapped in a double rotation (`k1->right = k2->right; k3->left = k2->left`) | heights look fine but the BST order is destroyed (keys in B/C are in the wrong subtree; `contains` fails) |
| forgetting `balance` on ancestors / stopping after the parent | imbalances higher up are not detected |
| `balance` not handling `nullptr` | crash when called on an empty link (e.g. after splicing out a leaf) |
| using the *taller subtree of the bad node itself* instead of the taller subtree **of the taller child** to pick the case | wrong rotation type |

---

## 6. Deletion in detail (slides + book p.156-158)

1. Find the node (BST search). 2. If it has two children, copy the min of its right subtree into it and delete that successor node instead (it has no left child). 3. Splice out a node with <= 1 child. 4. Walk back up: for every node on the path, update the height and, if imbalanced, rotate.

- Rebalancing starts from the **original position of the physically removed node** (for two children: the successor's old parent), not from the node that was named in the request.
- **Several rotations may be needed.** After a rotation the subtree may be one level shorter (the case when the taller child's outer subtree is strictly taller, or when the inner subtree is the taller one); then the ancestors have to be checked and may need rotations too. If the taller child was perfectly balanced (tie), the single rotation keeps the subtree's height and the propagation stops.
- Which rotation? Same rule as insertion, but with the tie going to the **single** rotation (`>=`).
- Slide exercise: "what happens if, from the first slide, we delete 50?" Use the same procedure.

**Convention for the "nodes checked" list in a deletion** (the professor's solutions only show the insertion format, so this is our extension of it, consistent with the verifier tool): list the nodes
from the original position of the physically removed node's *parent* up to the root, in order. For a two-children deletion the node that received the successor's key is listed under **that new key** (the key it holds when `balance` runs). The book's code technically also calls `balance` on the *replacement child* right after a splice (where `t` has just been assigned the child); that call is a no-op on an already balanced subtree, and we do not list it.

---

## 7. Homework problems (HW3, HW4)

### HW3 4.22: linear-time verification of heights and balance

Official answer: for each node check that its height is 1 greater than the maximum of its children's heights, and that its children's heights are within 1 of each other. If you only need to know whether there is an error anywhere,
the order does not matter; if you want to **fix** errors (which needs recalculating heights), check **bottom-up** (recursive calls on both children before the node itself). Each node is visited once: **O(N)**.

```cpp
// true iff every node of the subtree stores the correct height and satisfies the AVL balance condition;
// trueHeight is set to the real height of t.
bool verifyAvl( const AvlNode *t, int & trueHeight )
{
    if( t == nullptr ) { trueHeight = -1; return true; }

    int hl, hr;
    if( !verifyAvl( t->left, hl ) || !verifyAvl( t->right, hr ) )   // children first
        return false;
    if( t->height != max( hl, hr ) + 1 )  return false;              // stored height wrong
    if( hl - hr > 1 || hr - hl > 1 )      return false;              // balance violated

    trueHeight = t->height;
    return true;
}
```

### HW3 4.23: nonrecursive insert (with a stack)

The official solution sketch (stack of node pointers, walk down pushing, attach the leaf, then pop and `balance`) is the right idea, but as written it has implementation slips:

1. `path->top` should be **`path.top()`** (a member function call).
2. `t` is a **reference** to the caller's pointer; `t = t->left` therefore *moves the caller's root pointer*, and the final `t = new AvlNode{...}` overwrites `root`. Walk with a separate variable.
3. `stack<AvlNode*>` stores *copies*; `balance( path.top() )` binds its `AvlNode * &` parameter to the stack's copy, so a rotation never changes the parent's `left`/`right` field (or `root`) - the parent still points at the old subtree root. The stack must hold pointers to the **links**.

Correct version:

```cpp
void insert( const Comparable & x, AvlNode * & t )
{
    stack<AvlNode **> path;      // addresses of the links (root / left / right fields) on the search path
    AvlNode **link = &t;         // t refers to the real root pointer: do NOT assign to t itself

    while( *link != nullptr )    // find where x goes, remembering every link passed
    {
        path.push( link );
        if( x < (*link)->element )
            link = &( (*link)->left );
        else if( (*link)->element < x )
            link = &( (*link)->right );
        else
            return;              // duplicate: nothing to insert or rebalance
    }

    *link = new AvlNode{ x, nullptr, nullptr };    // attach the new leaf at the null link

    while( !path.empty( ) )      // rebalance from the leaf's parent up to the root
    {
        balance( *path.top( ) ); // *path.top() IS the real link, so rotations re-link the parent
        path.pop( );
    }
}
```
O(log N) time and O(log N) extra space. (Optional optimization: stop after the first rotation / when a node's height did not change.)

### HW3 4.19: insert 2, 1, 4, 5, 9, 3, 6, 7 into an empty AVL tree (verified)

| insert | nodes checked (parent -> root) | rotation | tree after |
|---|---|---|---|
| 2 | - | - | `2` |
| 1 | 2 | none | `2(1,)` |
| 4 | 2 | none | `2(1,4)` |
| 5 | 4, 2 | none | `2(1,4(,5))` |
| 9 | 5, 4, 2 | at **4**: right-right (single) | `2(1,5(4,9))` |
| 3 | 4, 5, 2 | at **2**: right-left (double; k1=2, k3=5, k2=4) | `4(2(1,3),5(,9))` |
| 6 | 9, 5, 4 | at **5**: right-left (double; k1=5, k3=9, k2=6) | `4(2(1,3),6(5,9))` |
| 7 | 9, 6, 4 | none | `4(2(1,3),6(5,9(7,)))` |

Final tree:

```
      4
    /   \
  2       6
 / \     /  \
1   3   5     9
             /
            7
```

---

## 8. Worked traces (all verified with `tools/avl.py`; fresh auto-graded ones: `python3 tools/study.py avl random`)

Answer format (HW3): *where the key was inserted; the nodes checked in order (mark the imbalanced one); which node is rebalanced and which rotation; the whole tree after.*

### 8.1 The real sample/HW3 question: insert 25

Tree `38(5(1,22(12,31)),56(,79))`:

```
           38
       /      \
  5            56
 /   \            \
1     22          79
      /  \
    12   31
```
25 is inserted as the left child of 31. Nodes checked: **31, 22, 5, 38**. 31: heights (0, -1) fine, height becomes 1. 22: heights (0, 1) fine, height 2. **5: left height 0, right height 2 -> imbalanced** (right-right: 25 went into the right subtree of 5's right child 22).
Single counter-clockwise rotation (`rotateWithRightChild`) on 5: 22 goes up, 5 becomes 22's left child, 22's old left subtree (12) becomes 5's right subtree. 38: balanced, nothing to do. Result `38(22(5(1,12),31(25,)),56(,79))`:

```
               38
           /      \
      22           56
    /     \           \
  5        31         79
 /  \      /
1   12   25
```
(31 cannot be imbalanced because an insertion can't imbalance the new leaf's parent, but its height must be updated. After the rotation all nodes above are balanced and unchanged, but the book's `insert` still checks up to the root.)

### 8.2 Left-left (single clockwise): insert 5 into `30(20(10,25),40)`

Nodes checked: **10, 20, 30**. 10 gets height 1; 20: heights (1, 0) fine; **30: left height 2, right height 0 -> imbalanced**, left child 20 is left-heavy (10's side has the new node) -> **left-left**.
`rotateWithLeftChild(30)`: k2 = 30, k1 = 20; 20 goes up, 30 becomes its right child, 20's old right subtree (25) becomes 30's left subtree.

```
before the fix:        30                        after:        20
                      /  \                                    /  \
                    20    40                                10     30
                   /  \                                    /      /  \
                 10    25                                 5      25   40
                 /
                5
```
Result `20(10(5,),30(25,40))`. (The imbalanced node was the root.)

### 8.3 Right-right (single counter-clockwise): insert 60 into `30(20,40(35,50))`

Checked **50, 40, 30**; 30 is imbalanced (left height 0, right height 2), its right child 40 is right-heavy -> **right-right**, `rotateWithRightChild(30)`: 40 goes up, 30 becomes its left child, 40's old left subtree (35) becomes 30's right subtree.
Result `40(30(20,35),50(,60))`.

```
        40
      /    \
   30        50
  /  \          \
20    35         60
```

### 8.4 Left-right (double): insert 25 into `30(10(5,20),40)`

Checked **20, 10, 30**. 20: height becomes 1. 10: heights (0, 1) fine. **30: left height 2, right height 0 -> imbalanced.** Its left child 10 is *right*-heavy (the new key went into 10's right subtree) -> **left-right**, `doubleWithLeftChild`:
k3 = 30, k1 = 10, k2 = 20 (the left-right grandchild). 20 becomes the root of the subtree; 10 its left child (keeping 5 and 20's old left subtree, which is empty); 30 its right child (keeping 40 and 20's old right subtree 25 as its left child).
Result `20(10(5,),30(25,40))`. Note: a single rotation at 30 would have produced `10(5,30(20(,25),40))`, which is still imbalanced - that is why the inside case needs the double rotation.

```
before:      30                              after:      20
            /  \                                        /  \
          10    40                                    10    30
         /  \                                         /     /  \
        5    20                                      5    25    40
               \
                25
```

### 8.5 Right-left (double): insert 45 into `30(10,50(40,60))`

Checked **40, 50, 30**; 30 is imbalanced (left height 0, right height 2); its right child 50 is left-heavy -> **right-left**, `doubleWithRightChild` with k1 = 30, k3 = 50, k2 = 40.
Result `40(30(10,),50(45,60))`.

```
        40
      /    \
   30        50
  /         /  \
10        45    60
```

### 8.6 No rotation: insert 10 into `50(30(20,40),70(60,80))`

Checked **20, 30, 50**. 20: heights (0, -1) fine -> height 1. 30: (1, 0) fine -> height 2. 50: (2, 1) fine -> height 3. **No rebalancing necessary**; only heights are updated.
Result `50(30(20(10,),40),70(60,80))`.

### 8.7 Deletion with TWO rotations (and a two-children node): remove 3 from `5(3(1(,2),4),8(7(6,),11(9(,10),12)))`

```
          5
        /     \
      3           8
    /  \        /      \
  1     4     7           11
   \         /          /    \
    2       6         9      12
                        \
                        10
```
3 has two children, so its key is replaced by the smallest key of its right subtree, **4** (a leaf), and the old node 4 is removed. Rebalancing starts at the successor's original position and goes up through the node that now holds 4, to the root. Nodes checked: **4, 5**.

- the node now holding 4: left subtree 1(,2) has height 1, right subtree is empty (-1) -> imbalanced by 2. Its left child 1 is *right*-heavy -> **left-right** double rotation (k3 = 4, k1 = 1, k2 = 2): result `2(1,4)`. This subtree's height dropped from 2 to 1.
- 5: left subtree height 1 (the new `2(1,4)`), right subtree 8 has height 3 -> imbalanced. 8's left subtree `7(6,)` has height 1, right subtree 11(...) has height 2 -> **right-right** single rotation at 5.

Result `8(5(2(1,4),7(6,)),11(9(,10),12))`:

```
              8
          /        \
      5               11
    /   \           /    \
  2       7       9      12
 / \     /          \
1   4   6           10
```
This is a small example where a deletion needs two rotations: fixing the lower node made its subtree one level shorter, which unbalanced the root.

### 8.8 Deletion where the tie rule (`>=`) matters: remove 7 from `21(7(2,),34(31(25,),47(35,51)))`

7 has one child (2), so 2 takes its place; rebalancing starts at 21. Nodes checked: **21** only (it is the root). 21: left height 0, right height 2 -> imbalanced; its right child 34 has two subtrees of **equal** height 1 (tie) -> `>=` selects the **single** right-right rotation.
Result `34(21(2,31(25,)),47(35,51))`:

```
          34
      /       \
 21            47
 /   \         /  \
2     31     35   51
      /
    25
```

### 8.9 Building a tree by insertions (no rotation / rotation each step)

Insert 10, 20, 30, 40, 50, 25:

- 10; 20 (checked 10: none); 30 (checked 20, 10: **right-right at 10** -> `20(10,30)`); 40 (checked 30, 20: none); 50 (checked 40, 30, 20: **right-right at 30** -> `20(10,40(30,50))`); 25 (checked 30, 40, 20: **right-left at 20** -> `30(20(10,25),40(,50))`).

The textbook's long example (p.147-153, verified): insert 3, 2, 1, 4, 5, 6, 7 -> left-left at 3 (inserting 1), right-right at 3 (inserting 5), right-right at 2 (inserting 6, the root), right-right at 5 (inserting 7); then 16 (none), 15 (**right-left** at 7), 14 (**right-left** at 6), 13 (right-right at the root 4), 12 (left-left at 14), 11 (left-left at 15), 10 (left-left at 12), 8 (none), 9 (**left-right** at 10). Final tree `7(4(2(1,3),6(5,)),13(11(9(8,10),12),15(14,16)))`.

---

## 9. How to run a trace on paper (exam procedure)

1. Draw the tree; write the height next to each node (leaf 0, empty -1).
2. Insert the key exactly like a BST (go left/right until the empty link). Mark the new leaf.
3. Walk **up** from the leaf's *parent* to the root. For each node write: heights (left, right), difference, new height. This is your "nodes checked" list (in order).
4. The first node with difference 2 is the **bad node** (stop looking for rotations after the first one in an insertion, but still list the rest of the path).
5. Decide the case from the bad node's taller child and *its* taller side: outside -> single, inside -> double. Name it (left-left, right-right, left-right, right-left).
6. Do the rotation: draw the subtrees A/B/C/D (or X/Y/Z) as whole pieces, re-hang them following the in-order sequence (nothing in a subtree changes internally).
7. Redraw the **entire** tree; recompute heights of the moved nodes; double-check every node's balance and the BST order (in-order must still be sorted).
For deletion: do the BST removal first (two children -> successor), then walk up from the successor's *original* parent; rotations may be needed repeatedly; ties choose the single rotation.

---

## 10. Complexities (know them cold)

| operation | BST average | BST worst | AVL worst (= average) |
|---|---|---|---|
| contains / findMin / findMax | O(log N) | O(N) | **O(log N)** |
| insert | O(log N) | O(N) | **O(log N)** (at most one rotation, O(1)) |
| remove | O(log N) (with caveats) | O(N) | **O(log N)** (up to O(log N) rotations) |
| copy / makeEmpty / inorder print | O(N) | O(N) | O(N) |
| build from N sorted keys | O(N^2) | | O(N log N) |

Space: one extra `int` per node (the book notes 2 bits or an 8-bit char would do).

---

## 11. Exam traps

- Listing the new leaf in the "checked" list (it is not listed); or stopping at the lowest imbalanced node (the textbook version checks up to the root: list all of them, as in the HW3 answer: 31, 22, 5, 38).
- Picking the rotation from the *bad node's* heavy side only; you must look at the taller child's heavy side (outside vs inside).
- Rotating at the wrong node (always the **lowest** imbalanced node on the path from the inserted node upward).
- Forgetting to recompute the heights of the moved nodes in the final drawing, or breaking the in-order order of the subtrees when re-hanging.
- For deletions: using the predecessor instead of the successor (the textbook / professor use the **minimum of the right subtree**); forgetting that rebalancing starts at the successor's *old* position; forgetting that more than one rotation may be needed; choosing a double rotation on a tie.
- Saying an insertion may need more than one rotation (false), or that a deletion needs only one (false).
- In code: pointer by value; lost subtree C; wrong order of the height updates; forgetting to update the parent's link.
- Writing S(h) with the wrong base cases (S(0) = 1, S(1) = 2), or using height of a single node = 1 (the course uses 0).

## 12. You must be able to...

- [ ] Define AVL; compute heights with leaf = 0, empty = -1; check a tree at *every* node.
- [ ] Write S(h) = S(h-1) + S(h-2) + 1, S(0) = 1, S(1) = 2; compute S(h) for any h <= 15; state max nodes 2^(h+1) - 1; find the min/max height for a given N; explain why this gives O(log N) (and that Fibonacci appears).
- [ ] State where imbalances occur, why the inserted node's parent can't be imbalanced, why one rotation suffices for insertion but not deletion, and where deletion rebalancing starts for a two-children node.
- [ ] Trace insertions and deletions in the HW3 format (nodes checked in order, node rebalanced, rotation name, whole tree after); build a tree from a key sequence.
- [ ] Draw and apply all four cases with subtrees A-D / X-Y-Z; name them left-left / right-right / left-right / right-left.
- [ ] Write (from memory) `height`, `insert`, `balance` (with `ALLOWED_IMBALANCE` and the `>=` rule), `rotateWithLeftChild`, `rotateWithRightChild`, `doubleWithLeftChild` (both ways), `doubleWithRightChild`, and `remove`; explain every line of `remove`.
- [ ] Find the bug in a given rotation (lost subtree, cycle, by-value pointer, wrong height order, missing height update, tie rule, swapped B/C).
- [ ] Write a linear-time `verify`/`isBalanced`, and a non-recursive insert with a stack of *links*.
- [ ] Give all operation complexities for BST vs AVL (average and worst).
