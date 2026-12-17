---
title: The elimination tree
---

The fill path theorem describes each entry of $L$, but a program needs more: the pattern of whole columns and rows, found fast, and an order of the work. All of this comes from one tree.

::: definition def:spm-elimination-tree (Elimination tree)
Let $A = LL^{\mathsf T}$. For each column $j$ with a nonzero below the diagonal, the parent of $j$ is

$$\operatorname{parent}(j) = \min \{ i > j : l_{ij} \ne 0 \}.$$

A column with no nonzero below the diagonal has no parent and is a root. The **elimination tree** of $A$ is the graph on the vertices $1, \dots, n$ with an edge from each $j$ to its parent.
:::

Since $\operatorname{parent}(j) > j$, following the parents from any vertex goes up through larger numbers and stops at a root. So the elimination tree has no cycles: it is a forest, a tree for each root. If $G(A)$ is connected, every $j < n$ has a parent. Indeed, take a path in $G(A)$ from $j$ to $n$, and let $i$ be the first vertex on it after $j$ with $i > j$. The part of the path from $j$ to $i$ is a fill path, so $l_{ij} \ne 0$. So for a connected graph the elimination tree is a tree with the root $n$. The vertices on the way from $j$ up to its root are the ancestors of $j$, and $j$ is their descendant. We count $j$ as an ancestor and a descendant of itself.

::: figure fig:spm-etree {fig=c3-spm-etree width=0.95}
The elimination trees of the $3 \times 3$ grid in two orders, with the number of each point. (a) In the natural order the tree is the path $1, 2, \dots, 9$, and $L$ has 29 nonzeros. (b) In a nested dissection order, with the middle column last (7, 8, 9 from the top) and the middle points of the two sides before it (3 and 6), the tree has two branches of the same shape below the chain $7, 8, 9$, and $L$ has 26 nonzeros.
:::

Example: in @fig:spm-etree (b) the factor has nonzeros below the diagonal in column 1 in the rows 3 and 7, so $\operatorname{parent}(1) = 3$. The parents of $1, \dots, 8$ are $3, 3, 7, 6, 6, 7, 8, 9$. The two trees of @fig:spm-etree have the same number of vertices, but (b) has 5 levels instead of 9.

## The structure of the rows

One step of elimination joins all the neighbours of the eliminated vertex. This makes the tree a record of where the fill can go.

::: lemma lem:spm-etree-climb (Climbing the tree)
Let $i > j$ with $l_{ij} \ne 0$, and let $p = \operatorname{parent}(j)$. Then $p \le i$, and if $p < i$ then $l_{ip} \ne 0$.
:::

::: proof
$p \le i$ by the definition of the parent. Let $p < i$. Both $i$ and $p$ are neighbours of $j$ in $G_{j-1}$, since $l_{ij} \ne 0$ and $l_{pj} \ne 0$. Step $j$ joins them, so $\{i, p\}$ is an edge of $G_j$. The steps $j + 1, \dots, p - 1$ remove other vertices and remove no edge between $i$ and $p$. So $\{i, p\}$ is an edge of $G_{p-1}$, which means $l_{ip} \ne 0$.
:::

::: corollary cor:spm-etree-ancestor (Nonzeros lie on the way up)
If $l_{ij} \ne 0$ for $i > j$, then $i$ is an ancestor of $j$.
:::

::: proof
Let $p_0 = j$ and $p_{s+1} = \operatorname{parent}(p_s)$. By @lem:spm-etree-climb, as long as $p_s < i$ we have $l_{i p_s} \ne 0$, so $p_s$ has a parent, and $p_{s+1} \le i$. The numbers $p_s$ increase and stay at most $i$, so they reach $i$.
:::

So the nonzeros of column $j$ below the diagonal are all ancestors of $j$, and the first of them is the parent. The rows of $L$ have a stronger form, which a program uses to compute row $i$ of $L$.

::: theorem thm:spm-etree-rows (The rows of L are subtrees)
For each row $i$, the set of columns $j \le i$ with $l_{ij} \ne 0$ is the union, over the $k < i$ with $a_{ik} \ne 0$, of the vertices on the path from $k$ up to $i$ in the elimination tree, together with $i$. So it is a subtree with the root $i$, and its leaves are among the $k$ with $a_{ik} \ne 0$.
:::

::: proof
First let $a_{ik} \ne 0$ with $k < i$. Then $l_{ik} \ne 0$, since an edge of $G(A)$ is a fill path. By @cor:spm-etree-ancestor, $i$ is an ancestor of $k$, and by @lem:spm-etree-climb, applied to $k$, to its parent, and so on, every vertex on the path from $k$ up to $i$ is a column with a nonzero in row $i$.

Next we show that $j$ is an ancestor of $k$ when $G(A)$ has a path $k = w_0, w_1, \dots, w_r = j$ with $w_s < j$ for $s < r$. We use induction on $r$. For $r = 1$ the path is an edge, $l_{jk} \ne 0$, and @cor:spm-etree-ancestor applies. For $r \ge 2$, let $m$ be the largest of $w_0, \dots, w_{r-1}$. The part of the path from $m$ to $j$ has its inner vertices below $m$, so it is a fill path and $l_{jm} \ne 0$; so $j$ is an ancestor of $m$. If $m \ne k$, the part from $k$ to $m$ is a shorter path of the same kind, so $m$ is an ancestor of $k$ by the hypothesis. In both cases $j$ is an ancestor of $k$.

Now let $l_{ij} \ne 0$ with $j < i$. By @thm:spm-fill-path there is a path $i, v_1, \dots, v_t = j$ with $v_s < j$ for $s < t$. Its second vertex $k = v_1$ has $a_{ik} \ne 0$, and $k \le j$. The path $v_1, \dots, v_t$ is of the kind above, so $j$ is an ancestor of $k$ (or $j = k$). And $i$ is an ancestor of $j$ by @cor:spm-etree-ancestor. So $j$ is on the path from $k$ up to $i$.
:::

We call this set the row subtree of $i$. The theorem gives a way to find the pattern of row $i$ from $A$ and the tree alone: start at each $k$ with $a_{ik} \ne 0$ and climb the tree, marking the vertices, until you reach $i$ or a vertex already marked. Each vertex of the row subtree is marked once, so the time is proportional to the number of nonzeros of row $i$ of $L$.

Example: in @fig:spm-etree (b), row 7 of $A$ has nonzeros in the columns 1 and 4, the neighbours of the point 7 that come before it. The paths $1, 3, 7$ and $4, 6, 7$ give row 7 of $L$ the nonzeros in the columns 1, 3, 4, 6 and 7; the entries $l_{73}$ and $l_{76}$ are fill. Row 9 of $A$ has nonzeros in the columns 2, 5 and 8. The paths $2, 3, 7, 8, 9$ and $5, 6, 7, 8, 9$ give row 9 of $L$ its 7 nonzeros, in the columns 2, 3, 5, 6, 7, 8 and 9. Only the columns 1 and 4 are missing.

## Finding the tree

The definition of the tree uses $L$. Liu's algorithm finds it from $A$ alone, row by row [@liu1990]. The tree of the leading $i \times i$ block of $A$ is the tree of $A$ restricted to $1, \dots, i$, because the leading block of $L$ is the factor of the leading block of $A$. Assume that the algorithm knows this tree for the first $i - 1$ vertices, a forest. By @thm:spm-etree-rows, the path from a neighbour $k < i$ of $i$ up to $i$ goes through the root of the tree of $k$ in this forest, and then to $i$. So the roots reached from the neighbours $k$ get the parent $i$. To make the climbs short, a second array `anc` stores for each vertex a shortcut to a later vertex on its way up. This is path compression.

::: algorithm alg:spm-etree (Elimination tree, Liu's algorithm with path compression)
1. for $i = 1, \dots, n$
2. | $\mathrm{parent}(i) \leftarrow 0$, $\mathrm{anc}(i) \leftarrow 0$
3. | for each $k < i$ with $a_{ik} \ne 0$
4. | | $r \leftarrow k$
5. | | while $r \ne 0$ and $r < i$
6. | | | $t \leftarrow \mathrm{anc}(r)$, $\mathrm{anc}(r) \leftarrow i$
7. | | | if $t = 0$ then $\mathrm{parent}(r) \leftarrow i$
8. | | | $r \leftarrow t$
:::

Here 0 means "none". In the program the vertices count from 0, and $-1$ means none.

```go file=examples/C3/sparse/sparse.go region=etree
@@etree@@
```

The shortcut $\mathrm{anc}(r) = t$ always points to an ancestor of $r$ in the forest of the vertices seen so far, and a vertex whose shortcut is 0 is a root of this forest. The climb from $k$ stops at a vertex that was already sent to $i$ in this row, or at a root, which then gets the parent $i$. With path compression alone the time is $O(\operatorname{nnz}(A) \log n)$, and in practice it is close to $\operatorname{nnz}(A)$ [@liu1990].

## Symbolic factorization

A sparse Cholesky program runs in two phases. The **symbolic factorization** finds the structure of $L$, or at least the column counts $c_j$, from the pattern of $A$ alone. It allocates the storage of $L$ and plans the work. The numeric factorization then computes the values. When a program solves many systems with the same pattern and different values, as in Newton's method or in time stepping, it does the symbolic phase once. The tree makes the symbolic phase fast.

::: proposition prop:spm-symbolic (Columns from the children)
For each column $j$, the structure of column $j$ of $L$ below the diagonal is

$$\{ i > j : a_{ij} \ne 0 \} \cup \bigcup_{c :\, \operatorname{parent}(c) = j} \{ i > j : l_{ic} \ne 0 \}.$$

So the structure of all of $L$ can be found in $O(\operatorname{nnz}(A) + \operatorname{nnz}(L))$ operations.
:::

::: proof
The first set is in the structure, since an edge of $G(A)$ is a fill path. If $c$ is a child of $j$ and $l_{ic} \ne 0$ with $i > j$, then @lem:spm-etree-climb with $p = j$ gives $l_{ij} \ne 0$. So the union is in the structure.

Conversely, let $l_{ij} \ne 0$ with $i > j$ and $a_{ij} = 0$. By @thm:spm-etree-rows, $j$ lies on the path from some $k$ with $a_{ik} \ne 0$ up to $i$, and $k \ne j$ since $a_{ij} = 0$. The vertex just before $j$ on this path is a child $c$ of $j$, and it is in the row subtree of $i$ too. So $l_{ic} \ne 0$.

For the cost, compute the columns in the order $1, \dots, n$. Column $j$ reads the entries of column $j$ of $A$ below the diagonal and the lists of its children. A mark array, set to $j$ for each row that enters the list of $j$, keeps out repeats. Each list of a child is read once, by its parent, so all the reading costs $O(\operatorname{nnz}(A) + \operatorname{nnz}(L))$.
:::

::: algorithm alg:spm-symbolic (Column counts of the factor)
1. find the elimination tree by @alg:spm-etree
2. for $j = 1, \dots, n$
3. | $S_j \leftarrow \{ i > j : a_{ij} \ne 0 \}$
4. | for each child $c$ of $j$: $S_j \leftarrow S_j \cup (S_c \setminus \{j\})$, and free $S_c$
5. | $c_j \leftarrow \lvert S_j \rvert + 1$
:::

```go file=examples/C3/sparse/sparse.go region=symbolic
@@symbolic@@
```

The program frees the list of a child once its parent has read it. So it holds only the lists of the columns whose parent has not yet come, not all of $L$. Faster methods find the column counts without the lists, in time close to $\operatorname{nnz}(A)$ [@davis2006, Chapter 4]. The figure programs of this chapter use @alg:spm-symbolic and check its counts against the factor computed by a dense program.

## The tree as a schedule

Column $j$ of $L$ needs the columns $t < j$ with $l_{jt} \ne 0$, because their outer products change column $j$. By @cor:spm-etree-ancestor these are descendants of $j$. So two columns of which neither is an ancestor of the other do not depend on each other, and their subtrees can be computed at the same time. With enough processors, the factorization can work up the tree level by level, and the number of levels, the height of the tree, bounds the number of steps.

Example: in the natural order of the $30 \times 30$ grid the elimination tree is a path of 900 vertices, so every column waits for the one before. Reverse Cuthill-McKee also gives a path. Minimum degree gives a tree with 109 levels, and nested dissection a tree with 82. The orders that make $L$ sparse also make the tree short and wide, and @sec:spm-nested-dissection shows why.

## Up-looking Cholesky

The rows of $L$ give a simple numeric factorization. Write the leading block of order $k$ as

$$\begin{pmatrix} A_{11} & a_{12} \\ a_{12}^{\mathsf T} & a_{kk} \end{pmatrix} = \begin{pmatrix} L_{11} & 0 \\ \ell_{12}^{\mathsf T} & l_{kk} \end{pmatrix} \begin{pmatrix} L_{11}^{\mathsf T} & \ell_{12} \\ 0 & l_{kk} \end{pmatrix}.$$

Then $L_{11} \ell_{12} = a_{12}$ and $l_{kk} = \sqrt{a_{kk} - \ell_{12}^{\mathsf T} \ell_{12}}$. So row $k$ of $L$ is the solution of a triangular system with the rows above. The right side $a_{12}$ is sparse, and the solution $\ell_{12}$ is sparse with the pattern of the row subtree of $k$. The program finds this pattern by climbing the tree, and then solves only for these unknowns, in increasing order.

::: algorithm alg:spm-sparse-cholesky (Up-looking sparse Cholesky)
1. for $k = 1, \dots, n$
2. | $S \leftarrow$ the vertices on the paths from each $j < k$ with $a_{kj} \ne 0$ up to $k$, without $k$
3. | $x_j \leftarrow a_{kj}$ for $j \in S$
4. | $d \leftarrow a_{kk}$
5. | for $j \in S$ in increasing order
6. | | $l_{kj} \leftarrow x_j / l_{jj}$, $d \leftarrow d - l_{kj}^{2}$
7. | | for each $i$ with $j < i < k$ and $l_{ij} \ne 0$: $x_i \leftarrow x_i - l_{ij} l_{kj}$
8. | $l_{kk} \leftarrow \sqrt{d}$
:::

```go file=examples/C3/sparse/sparse.go region=sparse-cholesky
@@sparse-cholesky@@
```

The program stores $L$ by columns. Row $k$ adds one entry at the end of each column $j \in S$, so the rows in each column stay in increasing order. In line 7 the rows $i$ of column $j$ are all in $S$, since $i$ is an ancestor of $j$ below $k$ (@exr:spm-prove-etree-rows). The test of the package compares the factor with a dense Cholesky factor of the same matrix in three orders.

::: check chk:spm-etree
1. What is the elimination tree of a diagonal matrix?
2. In @fig:spm-etree (b), which entries does row 8 of $L$ have?
3. A tree has height 12 and 1,000 vertices. With unlimited processors, how many steps does the factorization need at least, if each column takes one step?
:::
