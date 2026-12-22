---
title: Rooted trees and binary trees
---

The search trees of Chapter 10 have a start vertex, and every other vertex has a parent. A tree with a chosen vertex at the top is the shape of a family tree, of the folders on a disk, and of most data structures. This section names its parts and counts the binary trees.

## Roots, parents and children

::: definition def:rooted-tree (Rooted tree)
A **rooted tree** is a tree $T$ with one chosen vertex $r$, the root. For a vertex $v \ne r$, the [parent]{.idx} of $v$ is the vertex after $v$ on the path from $v$ to $r$, and $v$ is a [child]{.idx} of its parent.
:::

::: lean def:rooted-tree
:::

Each vertex other than the root has exactly one parent, and the root has none. The [depth]{.idx} of $v$ is the length of the path from $v$ to $r$, and the [height]{.idx} of the tree is the largest depth. The vertices on the path from $v$ to $r$ are the [ancestors]{.idx} of $v$, and $v$ is a [descendant]{.idx} of each of them. Each vertex $v$ is the root of the subtree of its descendants. In a rooted tree one often calls a vertex with no child a leaf. This differs from @def:leaf only at the root: a root of degree 1 has a child.

Any vertex of a tree can serve as the root, so a tree with $n$ vertices gives $n$ rooted trees. The parent function determines the tree: the edges are the pairs $\{v, \mathrm{parent}(v)\}$. This is how programs store a rooted tree, as in the union-find structure of @alg:union-find. When the children of each vertex are put in an order, from left to right, the tree is an [ordered tree]{.idx}.

## Binary trees

A [binary tree]{.idx} is defined by recursion: it is either empty, or it is a root with a left subtree and a right subtree, each of which is a binary tree. The root of a nonempty subtree is a child of the root, the left child or the right child. So each vertex has at most two children, and a single child is either a left or a right child. The two binary trees with two vertices are a root with a left child and a root with a right child.

::: proposition prop:tree-binary-count (Counting binary trees)
Let $b_n$ be the number of binary trees with $n$ vertices. Then $b_0 = 1$ and
$$ b_n = \sum_{k=0}^{n-1} b_k \, b_{n-1-k} \quad (n \ge 1) . $$ {#eq:tree-binary-recurrence}
So $b_n = \frac{1}{n+1} \binom{2n}{n}$, the Catalan number $C_n$.
:::

::: proof
The only binary tree with no vertex is the empty tree. A binary tree with $n \ge 1$ vertices consists of the root, a left subtree with some number $k$ of vertices, $0 \le k \le n - 1$, and a right subtree with $n - 1 - k$ vertices. The two subtrees can be chosen independently, so the product rule and the sum rule give @eq:tree-binary-recurrence. The Catalan numbers satisfy the same recurrence with the same start, by @thm:catalan-formula, so $b_n = C_n$ by induction.
:::

::: lean prop:tree-binary-count
:::

The first values are $1, 1, 2, 5, 14, 42$. A direct bijection explains the formula. Map the empty tree to the empty word, and a tree with the left subtree $L$ and the right subtree $R$ to the word $U \, w(L) \, D \, w(R)$. A tree with $n$ vertices gives a word of $n$ letters $U$ and $n$ letters $D$, and no prefix of it has more $D$ than $U$. These are the paths of @cor:bin-paths-below, of which there are $\frac{1}{n+1}\binom{2n}{n}$. @exr:tree-dyck asks for the details.

## Height and size

::: proposition prop:tree-binary-height (Height of a binary tree)
A binary tree of height $h$ has at most $2^{h+1} - 1$ vertices. So a binary tree with $n$ vertices has height at least $\log_2(n + 1) - 1$.
:::

::: proof
At depth $d$ there are at most $2^d$ vertices, since each vertex has at most two children. So there are at most $1 + 2 + \dots + 2^h = 2^{h+1} - 1$ vertices.
:::

::: lean prop:tree-binary-height
:::

This bound is behind the speed of search trees: a binary tree that stores $n$ keys can have height close to $\log_2 n$, and a search follows one path from the root. It is also behind a bound on sorting. A sorting method that compares two keys at each step follows a binary tree whose leaves are the $n!$ possible orders, so some order needs at least $\log_2 n!$ comparisons, which is about $n \log_2 n$.

::: example ex:tree-full-binary (Full binary trees)
A binary tree is full when each vertex has 0 or 2 children. A full binary tree with $i$ internal vertices has $i + 1$ leaves. Count the edges in two ways: each internal vertex has two edges down, so $m = 2i$, and $m = n - 1 = i + \ell - 1$. So $\ell = i + 1$. A knockout tournament of $\ell$ players is a full binary tree with the players as leaves, and it has $\ell - 1$ games.
:::

::: check chk:tree-rooted
1. In the tree of breadth-first search from $s$ in @fig:spanning-tree, which vertices have depth 2? What is the height?
2. Draw the five binary trees with three vertices.
3. A binary tree has 100 vertices. What is the smallest height it can have?
:::
