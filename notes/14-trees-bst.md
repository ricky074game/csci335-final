# 14 - Trees and Binary Search Trees (Textbook 4.1-4.3, slides "Self Balancing Trees": BST review)

> **For the final.** Most likely: **short answer** (BST property, why the successor has 0 or 1 children, traversal orders, height vs depth)
> and **complexity** (BST average O(log N) vs worst O(N), N sorted inserts O(N^2), traversals O(N)). Possible: a pre-Ch-9 **coding** question
> on a tree routine (`contains`/`insert`/`remove`/a traversal/`isBST`) or a BST inside a **design** answer. No tree traces on the final (traces are Ch 9-10).

Scope: Ch 4 sections 4.1-4.4 were tested in full detail on Exam 1 (concepts, algorithms, code). This file covers 4.1-4.3 (and the properties
from the 4.2 exercises 4.4-4.6 that are fair "proof" questions); AVL (4.4) is in `15-avl.md`.

Conventions: height of an empty tree = -1, height of a single node = 0. Parenthesized notation in this study set:
`38(5(1,22(12,31)),56(,79))` = key, then `(left,right)`, an empty side left blank.

---

## 1. Tree terminology (book 4.1)

A **tree** is a collection of N nodes: either empty, or a distinguished **root** r plus zero or more non-empty subtrees T1...Tk whose roots are connected to r by an edge.
A tree with N nodes has exactly **N - 1 edges** (every node except the root has exactly one parent, and each edge connects a node to its parent).

| term | definition (textbook) |
|---|---|
| root | the distinguished top node (no parent) |
| parent / child | the root of each subtree is a *child* of r, and r is its *parent* |
| leaf | node with no children |
| siblings | nodes with the same parent |
| grandparent / grandchild | defined in the same way |
| path from n1 to nk | sequence n1, ..., nk where ni is the parent of n(i+1) |
| **length of a path** | the number of **edges** on it (k - 1). Every node has a path of length 0 to itself; there is exactly one path from the root to each node |
| **depth** of node n | the length of the unique path from the root to n. The root has depth 0 |
| **height** of node n | the length of the **longest path from n down to a leaf**. All leaves have height 0 |
| height of a tree | the height of its root |
| depth of a tree | the depth of its deepest leaf (= the height of the tree) |
| ancestor / descendant | n1 is an ancestor of n2 (n2 a descendant of n1) if there is a path from n1 to n2; *proper* if n1 != n2 |

Example tree (our own):

```
          A
       /  |  \
      B   C   D
     / \      |
    E   F     G
       / \
      H   I
```
Root A; leaves C, E, G, H, I; siblings: {B, C, D}, {E, F}, {H, I}. Depths: A = 0; B, C, D = 1; E, F, G = 2; H, I = 3. Heights: H = I = E = G = C = 0; F = 1; D = 1; B = 2; A = 3.
The height of the tree is 3 = the depth of the deepest leaf (H or I). The path A -> B -> F -> H has length 3 (4 nodes).

Depth counts edges *down from the root*; height counts edges *down to the deepest leaf*. Depth increases going down; height decreases going down.

### First child / next sibling representation (4.1.1)

If a node can have any number of children we cannot give it a fixed number of child links. Instead every node keeps **a link to its first child** and **a link to its next sibling** (children form a linked list):

```cpp
struct TreeNode
{
    Object    element;
    TreeNode *firstChild;
    TreeNode *nextSibling;
};
```
For the tree above (nullptr = -):

| node | firstChild | nextSibling |
|---|---|---|
| A | B | - |
| B | E | C |
| C | - | D |
| D | G | - |
| E | - | F |
| F | H | - |
| G | - | - |
| H | - | I |
| I | - | - |

Drawn: arrows down = firstChild, arrows right = nextSibling. It is really a binary tree (left = first child, right = next sibling).

### Tree traversals with an application (4.1.2)

- **Preorder:** do the work at a node *before* (pre) processing its children (listing a directory with indentation: print the name with `depth` tabs, then recurse on children with depth + 1).
- **Postorder:** do the work *after* the children (total disk usage of a directory: size of this file + the sizes of all children).
Both are O(N): constant work per node, and the number of child-calls is N - 1.

```cpp
void FileSystem::listAll( int depth = 0 ) const         // preorder
{
    printName( depth );
    if( isDirectory( ) )
        for each file c in this directory (for each child)
            c.listAll( depth + 1 );
}

int FileSystem::size( ) const                           // postorder
{
    int totalSize = sizeOfThisFile( );
    if( isDirectory( ) )
        for each file c in this directory (for each child)
            totalSize += c.size( );
    return totalSize;
}
```

---

## 2. Binary trees (4.2)

A **binary tree** is a tree in which no node has more than two children: a root and a left and right subtree (either may be empty). The depth of an average binary tree is O(sqrt N), of a BST O(log N) on average, but the depth can be N - 1 (a chain, Fig. 4.12).

```cpp
struct BinaryNode
{
    Object      element;   // The data in the node
    BinaryNode *left;      // Left child
    BinaryNode *right;     // Right child
};
```

### Traversals of a binary tree

Example tree (a BST): `38(5(1,22(12,31)),56(,79))`

```
           38
       /      \
  5            56
 /   \            \
1     22          79
      /  \
    12   31
```

| traversal | order | result for the tree |
|---|---|---|
| **preorder** | node, left, right | 38 5 1 22 12 31 56 79 |
| **inorder** | left, node, right | 1 5 12 22 31 38 56 79 (sorted, because it is a BST) |
| **postorder** | left, right, node | 1 12 31 22 5 79 56 38 |
| **level-order** | all nodes of depth d before depth d+1 (queue) | 38 5 56 1 22 79 12 31 |

```cpp
void inorder( BinaryNode *t, ostream & out )       // book Fig. 4.60 (printTree)
{
    if( t != nullptr )
    {
        inorder( t->left, out );
        out << t->element << endl;
        inorder( t->right, out );
    }
}

void preorder( BinaryNode *t, ostream & out )      // node first
{
    if( t != nullptr )
    {
        out << t->element << endl;
        preorder( t->left, out );
        preorder( t->right, out );
    }
}

int height( BinaryNode *t )                        // book Fig. 4.61: POSTORDER (needs the children first)
{
    if( t == nullptr )
        return -1;
    else
        return 1 + max( height( t->left ), height( t->right ) );
}

void levelOrder( BinaryNode *root, ostream & out ) // not recursive: a QUEUE replaces the recursion's stack
{
    if( root == nullptr ) return;
    queue<BinaryNode *> q;
    q.push( root );
    while( !q.empty( ) )
    {
        BinaryNode *t = q.front( ); q.pop( );
        out << t->element << " ";
        if( t->left  != nullptr ) q.push( t->left );
        if( t->right != nullptr ) q.push( t->right );
    }
}
```
Each traversal is **O(N)**: constant work (a nullptr test, two calls, one output) per node. Pre/in/post use the recursion's implicit stack (depth up to the tree height); level-order uses an explicit queue.
Remember: preorder is useful e.g. to label each node with its depth; postorder when you need the children's answers first (height, size); inorder gives sorted order in a BST.

**Reconstructing a tree:** preorder + inorder (or postorder + inorder) determines a binary tree uniquely (preorder's first element is the root; find it in the inorder list: everything to its left is the left subtree). Preorder alone does *not* (but preorder alone does determine a BST).

### Expression trees (4.2.2)

Leaves are operands, internal nodes are operators. Traversals produce the three notations:

- **inorder** (left, node, right) -> infix (needs parentheses; "overly parenthesized");
- **postorder** -> postfix; **preorder** -> prefix.

Book Fig. 4.14: `(a + b * c) + ((d * e + f) * g)` has postfix `a b c * + d e * f + g * +` and prefix `+ + a * b c * + * d e f g`.

**Building an expression tree from a postfix expression (with a stack of tree pointers):**
read one symbol at a time. *Operand:* make a one-node tree, push its pointer. *Operator:* pop two tree pointers **T1 (popped first) and T2**, make a new tree whose root is the operator, with **left child = T2 and right child = T1**, push it. At the end one tree remains on the stack.

Book example: input `a b + c d e + * *`:
```
a b        -> stack: [a] [b]
+          -> pop b (T1), pop a (T2): tree +(a,b)           stack: [+(a,b)]
c d e      -> stack: [+(a,b)] [c] [d] [e]
+          -> pop e, pop d: +(d,e)                          stack: [+(a,b)] [c] [+(d,e)]
*          -> pop +(d,e), pop c: *(c, +(d,e))               stack: [+(a,b)] [*(c,+(d,e))]
*          -> pop *(...), pop +(a,b): *( +(a,b), *(c,+(d,e)) )
```
Final tree:
```
        *
      /   \
    +       *
   / \     / \
  a   b   c   +
             / \
            d   e
```
infix `((a + b) * (c * (d + e)))`, prefix `* + a b * c + d e`, postfix `a b + c d e + * *`. Note the order: the operand popped **first** becomes the **right** child (matters for `-` and `/`).
(Operands in "a b -" mean a - b: stack [a][b]; pop b (T1), pop a (T2); tree -(a, b).)

### Properties of binary trees (book exercises 4.4-4.6; likely "proof" questions)

**(P1) A binary tree with N nodes has N + 1 nullptr child links** (Book 4.4; the book remarks that is why null links are never drawn).
*Proof 1 (counting).* The N nodes have 2N child slots in total. Every node except the root is the child of exactly one parent, i.e. occupies exactly one slot: N - 1 slots are used. So 2N - (N - 1) = **N + 1** slots hold nullptr.
*Proof 2 (induction on N).* N = 0: the empty tree has just the 1 null "link" at the root pointer (or: N = 1: 2 null links = N + 1). Step: a tree with N >= 1 nodes has root + left subtree (i nodes) + right subtree (N - 1 - i nodes). By induction the subtrees contain (i + 1) + (N - i) = N + 1 null links, and the root adds none. QED.

**(P2) The maximum number of nodes in a binary tree of height h is 2^(h+1) - 1** (Book 4.5).
*Proof.* Depth d has at most 2^d nodes: depth 0 has 1; each node has at most 2 children, so depth d + 1 has at most twice as many as depth d (induction). The height is h, so depths 0..h exist: sum_{d=0}^{h} 2^d = 2^(h+1) - 1 (geometric series).
*Induction version.* h = 0: 1 = 2^1 - 1. Assume the claim for height h - 1. A tree of height h has a root and two subtrees of height <= h - 1, each with at most 2^h - 1 nodes: total <= 2(2^h - 1) + 1 = 2^(h+1) - 1; the perfect tree attains it. QED.
Consequence: a binary tree with N nodes has height >= ceil(log2(N + 1)) - 1.

**(P3) In a non-empty binary tree, (number of full nodes) + 1 = (number of leaves)** (a *full node* has two children) (Book 4.6).
*Proof (counting edges).* Let n0 = leaves, n1 = nodes with one child, n2 = full nodes; N = n0 + n1 + n2. The number of edges is N - 1, and also equals n1 + 2 n2 (each node contributes as many edges as it has children). So n0 + n1 + n2 - 1 = n1 + 2 n2, hence **n0 = n2 + 1**.
*Proof (induction on N).* N = 1: 1 leaf, 0 full nodes. Step: take a tree with N > 1 nodes. If the root has one child, the tree has the same leaves and full nodes as that child's subtree: true by induction. If the root is full, with subtrees having l1, f1 and l2, f2 leaves/full nodes (l1 = f1 + 1, l2 = f2 + 1 by induction), the whole tree has l1 + l2 leaves and f1 + f2 + 1 full nodes: l1 + l2 = f1 + f2 + 2 = (f1 + f2 + 1) + 1. QED.

(Book 4.7, harder: if the leaves are at depths d1..dM then sum 2^(-di) <= 1, with equality iff the tree is full, i.e. every node has 0 or 2 children - this is Kraft's inequality; proof by induction on the tree.)

---

## 3. Binary search trees (4.3)

**BST property:** for every node X, all items in X's left subtree are **smaller** than X's item, and all items in its right subtree are **larger** (distinct items assumed; duplicates can be handled with a count field). It is a property of the **whole subtrees**, not only of the children.
The tree on the right of Fig. 4.15 is not a BST because a 7 is in the left subtree of 6 (the root), even though 7 is the right child of 4.

Searching uses only `operator<`: x matches y when both `x < y` and `y < x` are false. (A function object `Comparator` can replace `<`, Fig. 4.19.)

### The class (Fig. 4.16-4.17)

```cpp
template <typename Comparable>
class BinarySearchTree
{
  public:
    BinarySearchTree( );
    BinarySearchTree( const BinarySearchTree & rhs );
    BinarySearchTree( BinarySearchTree && rhs );
    ~BinarySearchTree( );

    const Comparable & findMin( ) const;
    const Comparable & findMax( ) const;
    bool contains( const Comparable & x ) const;
    bool isEmpty( ) const;
    void printTree( ostream & out = cout ) const;

    void makeEmpty( );
    void insert( const Comparable & x );
    void insert( Comparable && x );
    void remove( const Comparable & x );

    BinarySearchTree & operator=( const BinarySearchTree & rhs );
    BinarySearchTree & operator=( BinarySearchTree && rhs );

  private:
    struct BinaryNode
    {
        Comparable element;
        BinaryNode *left;
        BinaryNode *right;

        BinaryNode( const Comparable & theElement, BinaryNode *lt, BinaryNode *rt )
          : element{ theElement }, left{ lt }, right{ rt } { }

        BinaryNode( Comparable && theElement, BinaryNode *lt, BinaryNode *rt )
          : element{ std::move( theElement ) }, left{ lt }, right{ rt } { }
    };

    BinaryNode *root;

    void insert( const Comparable & x, BinaryNode * & t );
    void insert( Comparable && x, BinaryNode * & t );
    void remove( const Comparable & x, BinaryNode * & t );
    BinaryNode * findMin( BinaryNode *t ) const;
    BinaryNode * findMax( BinaryNode *t ) const;
    bool contains( const Comparable & x, BinaryNode *t ) const;
    void makeEmpty( BinaryNode * & t );
    void printTree( BinaryNode *t, ostream & out ) const;
    BinaryNode * clone( BinaryNode *t ) const;
};

// (inside the class) the public functions call the private recursive ones, starting from the root (Fig. 4.17)
bool contains( const Comparable & x ) const { return contains( x, root ); }
void insert( const Comparable & x )         { insert( x, root ); }
void remove( const Comparable & x )         { remove( x, root ); }
```
`root` is a pointer to the root node (`nullptr` for an empty tree). The private functions that may *change* a pointer (`insert`, `remove`, `makeEmpty`) take the pointer **by reference** (`BinaryNode * & t`) so the public function can pass `root` itself and the recursion can change it, and so that `t` is an alias of the parent's `left`/`right` field.

### contains (Fig. 4.18)

```cpp
bool contains( const Comparable & x, BinaryNode *t ) const
{
    if( t == nullptr )
        return false;
    else if( x < t->element )
        return contains( x, t->left );
    else if( t->element < x )
        return contains( x, t->right );
    else
        return true;    // Match
}
```
The `nullptr` test must come first (otherwise dereferencing a null pointer). The remaining tests are ordered with the least likely case last. Both recursive calls are **tail recursions**, so a loop works:

```cpp
bool contains( const Comparable & x, BinaryNode *t ) const     // iterative
{
    while( t != nullptr )
    {
        if( x < t->element )        t = t->left;
        else if( t->element < x )   t = t->right;
        else                        return true;
    }
    return false;
}
```

### findMin / findMax (Figs 4.20, 4.21)

```cpp
BinaryNode * findMin( BinaryNode *t ) const         // recursive
{
    if( t == nullptr )
        return nullptr;
    if( t->left == nullptr )
        return t;
    return findMin( t->left );
}

BinaryNode * findMax( BinaryNode *t ) const         // iterative
{
    if( t != nullptr )
        while( t->right != nullptr )
            t = t->right;
    return t;
}
```
Go left as long as there is a left child (min) / right (max). Handle the empty tree. It is safe to change `t` in `findMax` since it is a *copy* of the pointer; but `t->right = t->right->right` would change the tree. The iterative `findMin` is the mirror of `findMax`; the recursive `findMax` the mirror of `findMin`.

### insert (Fig. 4.23)

```cpp
void insert( const Comparable & x, BinaryNode * & t )
{
    if( t == nullptr )
        t = new BinaryNode{ x, nullptr, nullptr };
    else if( x < t->element )
        insert( x, t->left );
    else if( t->element < x )
        insert( x, t->right );
    else
        ;   // Duplicate; do nothing
}

void insert( Comparable && x, BinaryNode * & t )                // textbook's second overload (same logic)
{
    if( t == nullptr )
        t = new BinaryNode{ std::move( x ), nullptr, nullptr };
    else if( x < t->element )
        insert( std::move( x ), t->left );
    else if( t->element < x )
        insert( std::move( x ), t->right );
    else
        ;   // Duplicate; do nothing
}
```
Search as in `contains`; at the first empty spot attach the new leaf. The only time `t` changes is when the new leaf is created: the call came from a parent p as `insert( x, p->left )` or `insert( x, p->right )`, and because `t` is a **reference** to that field, `p->left` (or `p->right`) is set to the new node ("a slick maneuver"). Insertions always happen at a leaf.

### remove (Fig. 4.26)

```cpp
void remove( const Comparable & x, BinaryNode * & t )
{
    if( t == nullptr )
        return;   // Item not found; do nothing
    if( x < t->element )
        remove( x, t->left );
    else if( t->element < x )
        remove( x, t->right );
    else if( t->left != nullptr && t->right != nullptr )   // Two children
    {
        t->element = findMin( t->right )->element;
        remove( t->element, t->right );
    }
    else
    {
        BinaryNode *oldNode = t;
        t = ( t->left != nullptr ) ? t->left : t->right;
        delete oldNode;
    }
}
```
Three cases once the node is found:

1. **Leaf:** delete it (the parent's link becomes `nullptr`).
2. **One child:** the parent's link bypasses the node (`t = child`), then delete the node.
3. **Two children:** replace its *element* by the **smallest element of its right subtree** (the inorder successor), then recursively delete that node from the right subtree.

**Why is the second removal easy?** The smallest node of the right subtree cannot have a left child (if it had one, the left child would be smaller, contradicting that it is the minimum), so it has **0 or 1 children** (only possibly a right child) and falls into case 1 or 2. (The slides ask: "Note that the next lowest element will be guaranteed to have 0 or 1 children (why is this?)"; the same argument works for the predecessor = largest of the left subtree.)

The code is inefficient: it makes two passes down the right subtree (`findMin`, then `remove`); a `removeMin` would fix this. **Lazy deletion:** instead mark the node as deleted (good when deletions are rare or there are duplicate counts); if the number of real nodes equals the number of deleted nodes the tree is at most twice as large, so the depth increases by only about log 2 = O(1), and re-inserting a deleted item reuses the node.

Example: insert 50, 30, 70, 20, 40, 60, 80, 35, 45, 65 -> `50(30(20,40(35,45)),70(60(,65),80))`

```
            50
        /         \
  30                 70
  /   \            /    \
20     40       60      80
       /  \        \
     35   45       65
```
Each removal below is applied to the tree above (not cumulatively):

- remove 20 (leaf): just unlink it.
- remove 60 (one child, 65): 70's left link now points to 65.
- remove 30 (two children): min of right subtree 40(35,45) is 35 (a leaf), so 30's element becomes 35 and the old 35 leaf is removed: `50(35(20,40(,45)),70(60(,65),80))`.
- remove 50 (root, two children): min of the right subtree is 60 (which has one child, 65, so 60's old node is spliced out): `60(30(20,40(35,45)),70(65,80))`.
- remove 70 (two children): min of the right subtree 80 is 80 itself (a leaf): `50(30(20,40(35,45)),80(60(,65),))`.

### makeEmpty and clone (4.3.5) - two more O(N) traversals

```cpp
void makeEmpty( BinaryNode * & t )          // postorder: delete the children before the node
{
    if( t != nullptr )
    {
        makeEmpty( t->left );
        makeEmpty( t->right );
        delete t;
    }
    t = nullptr;                            // t is a reference: root (or the parent's link) no longer dangles
}

BinaryNode * clone( BinaryNode *t ) const   // deep copy of a subtree (preorder)
{
    if( t == nullptr )
        return nullptr;
    else
        return new BinaryNode{ t->element, clone( t->left ), clone( t->right ) };
}
```
Both visit every node once: **O(N)** (they do not exploit the BST order). `makeEmpty` must be postorder (a node is deleted only after its
children). (How these are wired into the destructor/copy constructor is class design, which is not on the final.)

---

## 4. Analysis (4.3.6)

All the BST operations (contains, findMin/Max, insert, remove) take **O(d)**, d = the depth of the node reached (for remove, possibly the replacement node). So the cost depends on the shape.

**Average case.** The **internal path length** is the sum of the depths of all nodes. Let D(N) be its average over all insertion sequences (all N! orders equally likely). An N-node tree has an i-node left subtree and an (N - i - 1)-node right subtree plus a root at depth 0; all nodes of both subtrees are one level deeper than in their own subtree:

- D(N) = D(i) + D(N - i - 1) + N - 1.
- All subtree sizes i = 0..N-1 are equally likely for BSTs (the size depends only on the rank of the first key inserted), so D(N) = (2/N) * sum_{j=0}^{N-1} D(j) + N - 1, with D(1) = 0.
- Solving (done in Ch 7): **D(N) = O(N log N)**. (Sketch: N D(N) = 2 sum D(j) + N(N-1); subtract the same equation for N-1: N D(N) = (N+1) D(N-1) + 2(N-1); divide by N(N+1): D(N)/(N+1) = D(N-1)/N + 2(N-1)/(N(N+1)) <= D(N-1)/N + 2/(N+1); telescoping gives D(N)/(N+1) = O(log N).)
- Hence the **expected depth of a node is O(log N)** (about 1.39 log2 N); the book's random 500-node tree has expected depth 9.98.

So **contains/insert (and remove, without bad deletion patterns): O(log N) on average, O(N) worst case.**

**Worst case:** a presorted (or reverse sorted) insertion sequence gives a tree where every node has only a right (or left) child: a very expensive linked list, depth N - 1, and the N inserts take O(N^2).

**Why average-case claims need care with deletions.** Because of deletions it is not clear that all BSTs are equally likely: the deletion algorithm always replaces a node by the smallest item of its *right* subtree, which favours making the **left subtrees deeper**. It has been shown that after Theta(N^2) alternating random insert/remove pairs the expected depth becomes Theta(sqrt N) (book Fig. 4.30: average depth 12.51 vs 9.98). Alternating between the min of the right and max of the left (or choosing at random) apparently fixes it, but this has not been proven. The effect does not show up for small trees; with no deletions (or lazy deletion) the average is O(log N).

**Remedies.** (1) a *balance condition* (AVL trees: guaranteed O(log N), more code and slower updates); (2) *self-adjusting* trees (splay trees: any M operations cost O(M log N) amortized, no per-operation guarantee).

### Complexity table (BST)

| operation | average | worst |
|---|---|---|
| contains / findMin / findMax | O(log N) | O(N) |
| insert | O(log N) | O(N) |
| remove | O(log N) (no bad insert/delete patterns) | O(N) |
| makeEmpty, clone (copy) | O(N) | O(N) |
| any traversal (inorder, preorder, postorder, level-order) | O(N) | O(N) |
| N inserts of presorted data | | O(N^2) |

---

## 5. Exam traps

- Height vs depth, and the base cases: empty tree height is **-1**, leaf height **0**, root depth **0**. Path length counts **edges**, not nodes.
- **`isBST` that only compares a node with its immediate children is wrong.** Example: `6(2(1,4(,7)),8)`... each node looks fine locally, but 7 is in the left subtree of 6. Pass down (min, max) bounds, or check that an inorder traversal is strictly increasing.
- Writing `remove` for a node with two children but forgetting to remove the successor's old node (duplicate key stays), or using `remove( t->element, t )` instead of `remove( t->element, t->right )` (infinite recursion).
- Dropping the `&` in `BinaryNode * & t` in `insert`/`remove`/`makeEmpty`: the new node is never attached (memory leak), the parent link is never updated, `makeEmpty` leaves dangling pointers.
- Inorder of a BST is sorted; *preorder/postorder are not*. Level-order needs a queue, not recursion.
- Building an expression tree: the first popped operand is the **right** child.
- "Average case O(log N)" requires random insertions; sorted input gives O(N) per operation and O(N^2) for N inserts; the BST remove biases the tree.
- Comparing with `==` on a `Comparable`: the book only assumes `<` (x matches y when neither x < y nor y < x).

## 6. You must be able to...

- [ ] Define root, parent, child, leaf, sibling, path, path length, depth, height (leaf = 0, empty = -1), and compute them for a drawn tree.
- [ ] Draw the first-child/next-sibling representation of a tree.
- [ ] List preorder, inorder, postorder and level-order traversals; write each recursively (level-order with a queue); state they are O(N).
- [ ] Build an expression tree from postfix with a stack and read off prefix/infix/postfix.
- [ ] Prove: N + 1 null links; max 2^(h+1) - 1 nodes of height h; full nodes + 1 = leaves.
- [ ] State the BST property; write `contains`, `findMin`/`findMax` (recursive and iterative), `insert`, `remove` (three cases) and explain the reference parameter.
- [ ] Explain why the successor has no left child (0 or 1 child) and why remove favours left-deep trees.
- [ ] Write `makeEmpty` (postorder) and `clone` and give their O(N) cost.
- [ ] Build a BST from a key sequence, delete nodes (leaf, one child, two children) and redraw.
- [ ] Explain the average-case analysis (internal path length recurrence -> O(N log N), average depth O(log N)), worst case O(N), and the effect of sorted input.
- [ ] Give the average/worst complexity of every BST operation.
