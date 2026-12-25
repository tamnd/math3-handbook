---
title: Binary search trees
---

A sorted array searches in $O(\log n)$ steps, but an insertion moves up to $n$ keys. A binary search tree keeps the order of the keys in the links between its nodes, so it can insert a key without moving the others.

## The search-tree order

A [binary tree]{.idx} is a [[rooted-tree|rooted tree]] in which each node has at most two children, a left child and a right child, as in D1. The left subtree of a node is the subtree under its left child. The height of a node is the number of edges on the longest path from it down to a leaf, as in Chapter 2, and the empty tree has height $-1$.

::: definition def:dst-bst (Binary search tree)
A **binary search tree** is a binary tree with a key at each node, where the keys are distinct and come from a totally ordered set. For each node $x$, every key in the left subtree of $x$ is less than the key of $x$, and every key in its right subtree is larger.
:::

::: lean def:dst-bst
:::

To search for $k$, start at the root. At a node $x$ with the key $k$, stop. If $k$ is less than the key of $x$, go to the left child, and else to the right child. If the child is missing, $k$ is absent. The search visits one node on each level, so it costs $O(h)$ steps in a tree of height $h$. The minimum is the leftmost node: follow left children from the root. The successor of a node $x$ is the leftmost node of its right subtree, if $x$ has a right child. Else it is the lowest ancestor of $x$ whose left subtree holds $x$ (@exr:dst-successor). To insert $k$, search for it. If the search ends at a missing child, put a new node with the key $k$ there.

::: proposition prop:dst-inorder (In-order traversal)
The in-order traversal visits the left subtree, then the root, then the right subtree, each subtree in the same way. In a binary search tree it lists the keys in increasing order. A binary tree with distinct keys is a binary search tree if and only if its in-order traversal lists the keys in increasing order.
:::

::: proof
By strong induction on the number of nodes. The claim holds for the empty tree. Let $r$ be the root with the key $k$. By induction the traversal of the left subtree lists its keys in increasing order, and all of them are less than $k$. The same holds for the right subtree, whose keys are larger than $k$. So the whole list is increasing. Conversely, if the list is increasing, then each key of the left subtree comes before $k$ in it and so is less than $k$, and each key of the right subtree is larger. The subtrees have increasing lists too, so they are search trees by induction.
:::

::: lean prop:dst-inorder
:::

A tree with $n$ nodes lists its keys in $O(n)$ steps, since the traversal visits each node once. So a search tree sorts its keys, and a sort with $n$ insertions makes at least $\log_2 n!$ comparisons by the lower bound of Chapter 2.

## Deletion

A node with at most one child is removed by linking its child, or nothing, to its parent. A node with two children cannot be removed this way. Its key is replaced by the key of its successor $y$, which is the leftmost node of its right subtree, and $y$ is removed. The node $y$ has no left child, so its removal is the easy case.

::: algorithm alg:dst-bst-delete (Delete from a binary search tree)
Input: a binary search tree and a key $k$.

1. search for $k$; if it is absent, stop; else let $x$ be its node
2. if $x$ has no left child, replace $x$ by its right subtree
3. else if $x$ has no right child, replace $x$ by its left subtree
4. else:
5. $\quad$ let $y$ be the leftmost node of the right subtree of $x$
6. $\quad$ replace $y$ by its right subtree, and copy the key and the value of $y$ into $x$
:::

The order holds after line 6. The key of $y$ is the smallest key in the right subtree of $x$, so it is larger than each key in the left subtree and less than each other key in the right subtree. @fig:dst-bst-delete shows line 6 on a tree of height 4. The Go method `Delete` keeps a pointer $p$ to the link that holds the current node, so that line 2 is one assignment `*p = x.right`.

::: figure fig:dst-bst-delete {fig=d12-dst-bst-delete width=1.0}
Deleting the key 50 at the root, which has two children. Its successor 60 is the leftmost node of the right subtree. The key 60 moves to the root, and the right subtree of 60, with the root 65, takes the place of 60 as the left child of 70. The height drops from 4 to 3.
:::

```go file=examples/D12/dict/bst.go region=bst-delete
func (t *BST) Delete(k int) bool {
    p := &t.root // p points to the link that holds the current node
    for *p != nil && (*p).key != k {
        if k < (*p).key {
            p = &(*p).left
        } else {
            p = &(*p).right
        }
    }
    x := *p
    if x == nil {
        return false
    }
    switch {
    case x.left == nil:
        *p = x.right
    case x.right == nil:
        *p = x.left
    default: // two children: take the successor y, the leftmost node of the right subtree
        q := &x.right
        for (*q).left != nil {
            q = &(*q).left
        }
        y := *q
        *q = y.right // y has no left child
        x.key = y.key
    }
    t.n--
    return true
}
```

Search, Insert, Delete, Min and Successor all walk along one path from the root, or two for Delete. So each costs $O(h)$ steps. The height depends on the order of the insertions. The sorted order $1, 2, \dots, n$ gives a path of height $n - 1$, as in @fig:dst-tree-heights.

## Random search trees

Insert $n$ distinct keys in a random order, with all $n!$ orders equally likely. The depth of a node is the number of edges from the root to it, and a search for a key in the tree visits its depth plus 1 nodes.

::: proposition prop:dst-random-bst-depth (Depth of a random search tree) {lean="none: the statement uses search trees built from a random order of insertion, which this library has not stated yet"}
Let the keys $1, \dots, n$ be inserted in a random order. The sum of the depths of the nodes has the mean $2(n + 1)H_n - 4n$. So the mean depth of a node is $2(1 + 1/n)H_n - 4 = 2 \ln n + O(1)$.
:::

::: proof
Fix two keys $i \ne j$. All the keys from $\min(i, j)$ to $\max(i, j)$ follow the same path from the root until the first of them is inserted, since every node on that path holds a key outside this interval. Let $\ell$ be the first key of the interval to be inserted. If $\ell = j$, the later search for $i$ passes through $j$, so $j$ is an ancestor of $i$. If $\ell$ lies strictly between $i$ and $j$, the two keys go to different sides of $\ell$, and neither is an ancestor of the other. If $\ell = i$, then $j$ is not an ancestor of $i$. So $j$ is an ancestor of $i$ exactly when $j$ is first among the $|i - j| + 1$ keys of the interval, and this has the probability $1/(|i - j| + 1)$.

The depth of $i$ is its number of proper ancestors, so by the linearity of expectation (@thm:linearity-expectation-finite) the sum of the depths has the mean
$$
\sum_{i \ne j} \frac{1}{|i - j| + 1} = 2 \sum_{d=1}^{n-1} \frac{n - d}{d + 1} = 2 \sum_{k=2}^{n} \frac{n + 1 - k}{k} = 2(n + 1)(H_n - 1) - 2(n - 1) .
$$
This is $2(n + 1)H_n - 4n$. Divide by $n$, and use $H_n = \ln n + O(1)$ (@prop:harmonic-log).
:::

The sum is the same as the mean number of comparisons of quicksort in @thm:srt-quicksort-expected. This is no accident. The first key inserted is the root, and it splits the other keys into the left and the right subtree, as a pivot does. Each key is compared with its ancestors on the way down, and quicksort compares each key with the pivots above it. For $n = 1000$ the mean depth is $10.99$, while the tree of @fig:dst-tree-heights has height 19. Over 100 random orders the final height had the mean $21.17$. The height is larger than the mean depth, but in these runs it stays near twice the mean depth.

::: pitfall pit:dst-sorted-input (Sorted input makes a path)
@prop:dst-random-bst-depth is an average over random orders. Real data often arrive sorted, for example records by date or by an increasing number. Then each insertion adds a node at the end of a path, and $n$ insertions cost $1 + 2 + \dots + n = \Theta(n^2)$ steps. Shuffling the keys before the insertions helps only when all keys are known in advance. The balanced trees of the next two sections give $O(\log n)$ steps for every order.
:::

::: check chk:dst-bst
1. Insert $8, 3, 10, 1, 6, 14, 4, 7, 13$ into an empty search tree. What is its height, and which node is the successor of 7?
2. Delete 3 from this tree with @alg:dst-bst-delete. Which key takes its place?
3. Which orders of the keys $1, 2, 3$ give a tree of height 1?
:::
