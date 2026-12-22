---
title: Leaves and induction on trees
---

A tree with many vertices has vertices at its ends, where nothing goes on. These leaves are the handle for proofs by induction: remove a leaf, and what is left is a smaller tree.

## Leaves

::: definition def:leaf (Leaf)
A **leaf** of a graph is a vertex of degree 1. A vertex of a tree that is not a leaf is an [internal vertex]{.idx}.
:::

::: lean def:leaf
:::

::: proposition prop:tree-two-leaves (Two leaves)
Every tree with $n \ge 2$ vertices has at least two leaves.
:::

::: proof
Let $(v_0, v_1, \dots, v_k)$ be a longest path in the tree $T$. Since $T$ is connected and has an edge, $k \ge 1$. Suppose $v_k$ has a neighbour $w \ne v_{k-1}$. If $w$ is on the path, say $w = v_i$ with $i < k - 1$, then $(v_i, v_{i+1}, \dots, v_k, v_i)$ is a cycle, which a tree does not have. If $w$ is not on the path, then $(v_0, \dots, v_k, w)$ is a longer path. Both are impossible, so $\deg v_k = 1$. In the same way $\deg v_0 = 1$, and $v_0 \ne v_k$.
:::

::: lean prop:tree-two-leaves
:::

A second proof counts. By @thm:handshake and $m = n - 1$, the degrees add up to $2n - 2$. Each degree is at least 1, since $T$ is connected and $n \ge 2$. If at most one degree were 1, the sum would be at least $1 + 2(n - 1) = 2n - 1$. The same count gives more: with $\ell$ leaves,
$$ \sum_{v} (\deg v - 2) = 2(n - 1) - 2n = -2 , $$ {#eq:tree-leaf-sum}
and each leaf gives $-1$ to the sum. So the number of leaves is
$$ \ell = 2 + \sum_{\deg v \ge 3} (\deg v - 2) . $$
A tree has exactly two leaves when it has no vertex of degree 3 or more, so when it is a path. @fig:tree-leaves shows a tree with 7 leaves and a longest path.

::: figure fig:tree-leaves {fig=d1-tree-leaves width=0.6}
A tree with 12 vertices. The 7 leaves are hollow. The degrees 3, 3, 4 and 3 of the four vertices of degree at least 3 give $2 + 1 + 1 + 2 + 1 = 7$. A longest path, of length 5, is coloured, and its two ends are leaves.
:::

## Induction on trees

::: proposition prop:tree-remove-leaf (Removing a leaf)
Let $T$ be a tree with $n \ge 2$ vertices and let $v$ be a leaf. Then $T - v$ is a tree with $n - 1$ vertices. Conversely, if $T'$ is a tree and $w$ is a new vertex joined to one vertex of $T'$, the result is a tree.
:::

::: proof
$T - v$ has no cycle, since $T$ has none. Let $x$, $y$ be vertices of $T - v$. The path from $x$ to $y$ in $T$ does not pass $v$, since an inner vertex of a path has two neighbours on it and $v$ has only one. So the path lies in $T - v$, and $T - v$ is connected. For the converse, the new graph is connected, and it has $n' + 1$ vertices and $n'$ edges when $T'$ has $n'$ vertices, so it is a tree by @thm:tree-characterizations.
:::

::: lean prop:tree-remove-leaf
:::

So every tree is built from one vertex by adding leaves one at a time, and a statement about all trees can be proved by induction on $n$. The step takes a tree $T$ with $n + 1$ vertices, removes a leaf $v$, applies the induction hypothesis to the tree $T - v$, and puts $v$ back.

::: example ex:tree-two-colours (A tree is bipartite)
We prove by induction on $n$ that the vertices of a tree $T$ can be coloured black and white so that each edge joins two colours. For $n = 1$ there is nothing to do. For $n \ge 2$ let $v$ be a leaf with the neighbour $u$. Colour $T - v$ by the induction hypothesis, and give $v$ the colour that $u$ does not have. The only new edge is $uv$, and it joins two colours.
:::

::: pitfall pit:tree-build-up (Remove, do not add)
An induction step that starts from a tree with $n$ vertices and adds a leaf proves the statement only for the trees that this step builds. Here these are all trees, by @prop:tree-remove-leaf, but for other classes of graphs the same pattern fails. A safe step starts from an arbitrary object of size $n + 1$ and makes it smaller.
:::

::: check chk:tree-leaves
1. A tree has 3 vertices of degree 3, 2 vertices of degree 4, and all other vertices are leaves. How many leaves does it have, and how many vertices?
2. What is the largest number of leaves of a tree with $n \ge 3$ vertices? Which trees have it?
3. Show that the centre of the star $K_{1,n-1}$ for $n \ge 3$ is the only vertex that is not a leaf.
:::
