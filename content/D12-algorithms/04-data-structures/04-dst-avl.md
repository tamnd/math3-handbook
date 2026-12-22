---
title: AVL trees
---

A search tree of $n$ nodes has height at least $\log_2(n + 1) - 1$ (@prop:tree-binary-height), and a path has height $n - 1$. A balanced search tree keeps its height $O(\log n)$ after each insertion and deletion. It changes its shape with rotations, which keep the order of the keys. The AVL tree of Adelson-Velsky and Landis [@adelson1962] was the first balanced search tree.

## Rotations

Let $y$ be a node of a search tree with a left child $x$. Let $A$ and $B$ be the left and the right subtree of $x$, and $C$ the right subtree of $y$. A right rotation at $y$ puts $x$ in the place of $y$, makes $y$ the right child of $x$, and makes $B$ the left subtree of $y$. A left rotation at $x$ undoes it. Each of the two is a **tree rotation**. @fig:dst-rotation shows both.

::: figure fig:dst-rotation {fig=d12-dst-rotation width=0.85}
A right rotation at $y$ and the left rotation at $x$ that undoes it. The subtrees $A$, $B$ and $C$ move as blocks. The in-order sequence is $A, x, B, y, C$ on both sides. In the right rotation the nodes of $A$ move up one level, and the nodes of $C$ move down one level.
:::

::: proposition prop:dst-rotation (Rotations keep the order)
A rotation changes three links, in $O(1)$ steps. It keeps the in-order sequence of the tree. So a rotation in a binary search tree gives a binary search tree with the same keys.
:::

::: proof
A right rotation changes the parent link of $y$ to $x$, the right link of $x$ to $y$, and the left link of $y$ to $B$. Before it, the in-order sequence of the subtree is $A, x, B, y, C$: the left subtree of $y$ lists $A, x, B$. After it, $x$ comes after its left subtree $A$ and before its right subtree, whose sequence is $B, y, C$. So it is $A, x, B, y, C$ again, and the rest of the tree does not change. The last claim follows from @prop:dst-inorder.
:::

::: lean prop:dst-rotation
:::

## The balance condition

::: definition def:dst-avl (AVL tree)
An **AVL tree** is a binary search tree in which, at each node, the heights of the left and the right subtree differ by at most 1. The empty subtree has height $-1$.
:::

::: lean def:dst-avl
:::

Each node stores its height, so that the balance at a node takes $O(1)$ steps to check. The question is how small an AVL tree of height $h$ can be. Let $N(h)$ be the least number of nodes of an AVL tree of height $h$. Then $N(0) = 1$ and $N(1) = 2$. A smallest tree of height $h \ge 2$ has one subtree of height $h - 1$ and, to be small, the other of height $h - 2$, and both are smallest AVL trees of their heights. So
$$
N(h) = N(h - 1) + N(h - 2) + 1 \quad (h \ge 2) .
$$
The values are $1, 2, 4, 7, 12, 20, 33, \dots$, and @fig:dst-avl-fibonacci shows the trees for $h \le 4$.

::: figure fig:dst-avl-fibonacci {fig=d12-dst-avl-fibonacci width=1.0}
The smallest AVL trees of heights 0 to 4, with $n = 1, 2, 4, 7, 12$ nodes. For $h \ge 2$ the root has the tree of height $h - 1$ on the left and the tree of height $h - 2$ on the right. The root of each tree is shaded. The sizes are $F_{h+3} - 1$.
:::

::: theorem thm:dst-avl-height (Height of an AVL tree)
An AVL tree of height $h$ has at least $F_{h+3} - 1$ nodes, where $F_k$ is the $k$-th [[fibonacci-number|Fibonacci number]]. So an AVL tree of $n$ nodes has the height
$$
h < 1.4405 \log_2(n + 2) - 1.3277 < 1.45 \log_2(n + 2) .
$$
:::

::: proof
Add 1 to both sides of the recurrence: $N(h) + 1 = (N(h-1) + 1) + (N(h-2) + 1)$. With $N(0) + 1 = 2 = F_3$ and $N(1) + 1 = 3 = F_4$, induction gives $N(h) + 1 = F_{h+3}$. Let the [[golden-ratio|golden ratio]] be $\phi = (1 + \sqrt5)/2$ and $\psi = (1 - \sqrt5)/2$. By Binet's formula (@thm:binet), $F_k = (\phi^k - \psi^k)/\sqrt5 > \phi^k/\sqrt5 - 1$, since $|\psi| < 1$. So
$$
n + 2 \ge N(h) + 2 = F_{h+3} + 1 > \phi^{h+3}/\sqrt5 .
$$
Take logarithms to the base $\phi$: $h < \log_\phi(n + 2) + \log_\phi \sqrt5 - 3$. Now $\log_\phi x = \log_2 x / \log_2 \phi$ with $1/\log_2 \phi = 1.44042\ldots$, and $\log_\phi \sqrt5 - 3 = -1.32772\ldots$. This gives the bound.
:::

::: lean thm:dst-avl-height
:::

The bound is close to the truth: the trees of @fig:dst-avl-fibonacci have the height $h$ and $F_{h+3} - 1$ nodes. So an AVL tree can be about 44 percent higher than a perfect tree, but no higher. Search, Min and Successor cost $O(\log n)$ steps.

## Insertion

An insertion adds a leaf and can raise the heights of the nodes on the path from the new leaf to the root. At such a node the two subtrees can then differ by 2. One or two rotations repair the lowest such node, and then the whole tree is balanced again.

::: algorithm alg:dst-avl-insert (Insert into an AVL tree)
Input: an AVL tree with the height stored at each node, and a key $k$.

1. insert $k$ as in a binary search tree, as a new leaf of height 0
2. for each node $x$ on the path from the new leaf up to the root:
3. $\quad$ recompute the height of $x$ from the heights of its children
4. $\quad$ if the left subtree of $x$ is higher by 2, let $\ell$ be the left child of $x$:
5. $\quad\quad$ if the right subtree of $\ell$ is higher than the left one, rotate left at $\ell$
6. $\quad\quad$ rotate right at $x$, and stop
7. $\quad$ if the right subtree of $x$ is higher by 2, do lines 4 to 6 with left and right exchanged
:::

Let $x$ be the lowest node that is out of balance after line 1, with the higher subtree on the left. Before the insertion, the left subtree had some height $h + 1$ and the right subtree $R$ the height $h$. Now the left child $\ell$ has the height $h + 2$. One subtree of $\ell$ has the height $h + 1$ and the other has the height $h$, since $\ell$ is in balance and its height grew. If the higher one is the left subtree of $\ell$, the right rotation at $x$ puts $\ell$ on top. Its left subtree has the height $h + 1$, and its new right child $x$ holds two subtrees of height $h$. If the higher one is the right subtree, with the root $g$, the two rotations put $g$ on top. Its children $\ell$ and $x$ each get two subtrees of heights $h$ and $h$ or $h - 1$. In both cases each node is in balance and the subtree has the height $h + 2$, as before the insertion. So the nodes above it keep their heights, and the insertion makes at most one single or one double rotation.

```go file=examples/D12/dict/avl.go region=avl-insert
func (t *AVL) insert(x *avlNode, k int) *avlNode {
    if x == nil {
        t.n++
        return &avlNode{key: k}
    }
    switch {
    case k < x.key:
        x.left = t.insert(x.left, k)
    case k > x.key:
        x.right = t.insert(x.right, k)
    default:
        return x
    }
    return t.rebalance(x)
}

func (t *AVL) rebalance(x *avlNode) *avlNode {
    fix(x)
    switch ht(x.left) - ht(x.right) {
    case 2: // the left side is too high
        if ht(x.left.left) < ht(x.left.right) {
            x.left = t.rotateLeft(x.left) // first half of a double rotation
        }
        return t.rotateRight(x)
    case -2: // the right side is too high
        if ht(x.right.right) < ht(x.right.left) {
            x.right = t.rotateRight(x.right)
        }
        return t.rotateLeft(x)
    }
    return x
}
```

The Go method calls `rebalance` at each node on the way back up, and a node in balance only gets its height recomputed. By @thm:dst-avl-height and @prop:dst-rotation, an insertion costs $O(\log n)$ steps and keeps a search tree. The test inserts 20000 sorted keys and 20000 random keys. After each insertion it checks the order, the balance and the stored heights, it checks that at most 2 rotations were made, and it checks $n \ge F_{h+3} - 1$. Deletion removes a node as in @alg:dst-bst-delete and repairs the path to the root in the same way. A deletion can lower the height of the repaired subtree, so the repair can go on up the path, with $O(\log n)$ rotations in all (@exr:dst-avl-paper).

::: check chk:dst-avl
1. Is the tree with the root 5, the children 3 and 8, and the leaves 1 under 3 and 9 and 10 under 8 an AVL tree? Is it a search tree?
2. What is the least number of nodes of an AVL tree of height 6?
3. Insert 3, 2, 1 into an empty AVL tree. Which rotation happens, and at which node?
:::
