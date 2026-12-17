---
title: Minimum degree
---

The orders of @sec:spm-rcm look at the whole graph and then number it level by level. A different idea looks only at the next step. Elimination of a vertex with $d$ neighbours joins them in pairs, so the step makes at most $d(d - 1)/2$ fill edges and costs $d^{2}$ flops. A greedy order eliminates at each step a vertex that makes this small.

## Markowitz, Tinney and Walker

H. M. Markowitz met the problem in 1957, in the sparse matrices of linear programming [@markowitz1957]. His matrices were not symmetric, and he chose the pivot $a_{ij}$ of each step of LU to make the product $(r_i - 1)(c_j - 1)$ small. Here $r_i$ and $c_j$ are the numbers of nonzeros in row $i$ and column $j$ of the remaining matrix. The product is the number of entries that the step changes, so it bounds the fill of the step. This is the [Markowitz rule]{.idx}. It is still the rule of sparse LU, with a test on the size of the pivot that @sec:spm-nested-dissection explains.

For a symmetric positive definite matrix the pivots stay on the diagonal, and $r_i = c_i = d_i + 1$, where $d_i$ is the degree of $i$ in the current elimination graph. The Markowitz product is then $d_i^{2}$, and the rule becomes: eliminate a vertex of least degree. W. F. Tinney and J. W. Walker used this order for the equations of power networks in 1967 [@tinneywalker1967]. The **minimum degree ordering** is the order that this rule gives, with some rule for ties.

::: algorithm alg:spm-min-degree (Minimum degree on the elimination graph)
1. $G \leftarrow G(A)$
2. for $t = 1, \dots, n$
3. | $v \leftarrow$ a vertex of $G$ of least degree, the lowest number on ties
4. | give $v$ the number $t$
5. | join the neighbours of $v$ in pairs, and remove $v$ from $G$
:::

```go file=examples/C3/sparse/sparse.go region=min-degree
@@min-degree@@
```

The program keeps the elimination graph explicitly, with a set of neighbours for each vertex, and a heap of pairs (degree, vertex). When the degree of a vertex changes, it pushes a new pair and leaves the old one in the heap; an old pair is recognized and skipped when it comes out. So the heap always gives a vertex of least current degree.

Example: take the graph of @fig:spm-graph, the cycle $1, \dots, 8$ with the chord $\{1, 5\}$. The vertices 1 and 5 have degree 3, the others degree 2. The rule takes vertex 2 and joins its neighbours 1 and 3. Now 3 has degree 2 again, with the neighbours 1 and 4, which the next step joins. Then 4 has the neighbours 1 and 5, which are already joined. Now every remaining vertex has degree 2, and the rule takes 1 with the neighbours 5 and 8, then 5 with 6 and 8, then 6, 7, 8. The order is $2, 3, 4, 1, 5, 6, 7, 8$, with the 4 fill edges $\{1, 3\}$, $\{1, 4\}$, $\{5, 8\}$ and $\{6, 8\}$. So $L$ has 21 nonzeros, against 24 in the order of @fig:spm-fill-path.

The rule does well on the arrow matrix of C1 too. @fig:spm-arrow shows the two extreme orders.

::: proposition prop:spm-arrow (The arrow matrix)
Let $A$ be symmetric positive definite of order $n \ge 3$, with nonzeros on the diagonal and in one row and column, and zeros elsewhere. If the dense row and column come first, $L$ is a full lower triangle with $n(n + 1)/2$ nonzeros, of which $(n - 1)(n - 2)/2$ are fill. If they come last, $L$ has the $2n - 1$ nonzeros of the lower triangle of $A$ and no fill. Minimum degree gives an order without fill.
:::

::: proof
The graph is a star: the vertex $h$ of the dense row is joined to all others, and there are no other edges. If $h = 1$, every pair $i > j \ge 2$ is joined by the fill path $i, 1, j$, so every entry of the lower triangle is nonzero. The entries $(i, 1)$ and the diagonal are in $A$, which leaves $\binom{n - 1}{2}$ fill entries. If $h = n$, let $i > j$ with $i < n$. The only neighbour of $j$ is $n > j$, so a path from $i$ to $j$ ends with the step from $n$ to $j$ and has the inner vertex $n$ above $j$. So $l_{ij} = 0$. The row $n$ is in $A$ already. For the last part, every vertex other than $h$ has degree 1, and $h$ has degree $n - 1 \ge 2$. Eliminating a vertex of degree 1 makes no fill and leaves a smaller star. So the rule removes the other vertices first, as long as $h$ has at least two neighbours left. When two vertices are left, they are joined by an edge, and neither order of them makes fill.
:::

::: figure fig:spm-arrow {fig=c3-spm-arrow width=0.95}
The arrow matrix of order 8. (a) The dense row and column first: $L$ is full, with 36 nonzeros, 21 of them fill (accent), and the elimination tree is the path $1, 2, \dots, 8$. (b) The dense row and column last: $L$ has the 15 nonzeros of $A$ and no fill, and the elimination tree is a star, with 8 the parent of every other vertex.
:::

The two trees of @fig:spm-arrow show the second gain of a good order. The path in (a) allows no parallel work at all. The star in (b) allows the first seven columns to be computed at the same time.

On a tree, the same argument shows that minimum degree makes no fill at all: a leaf has degree 1, and its removal leaves a tree. On the grid there is no order without fill, and minimum degree is a heuristic. @fig:spm-orderings in @sec:spm-nested-dissection shows its factor for the $30 \times 30$ grid: 10,351 nonzeros, the fewest of our four orders, with a work of 198,771 flops. On the $100 \times 100$ grid it gives 221,032 nonzeros and 15,328,720 flops, again the best of the four.

## Quotient graphs and approximate degrees

The program above has two costs that grow badly. The explicit elimination graph gains the fill edges, so its storage grows to $\operatorname{nnz}(L)$ and more. And the degree of every neighbour of the eliminated vertex must be computed again after each step.

The first problem has an exact answer. The neighbours of an eliminated vertex form a clique of the elimination graph. A clique of $d$ vertices needs $d(d - 1)/2$ edges, but it can be stored as a list of its $d$ vertices. The quotient graph keeps the eliminated vertices as such lists, called elements, and stores the edges of the current graph implicitly: two vertices are joined when they are joined in $G(A)$ or when they belong to the same element. When a new vertex is eliminated, the elements next to it merge into one. One can show that the quotient graph never needs more storage than $G(A)$ [@georgeliu1981, Chapter 5].

The second problem has a practical answer. Approximate minimum degree, by P. Amestoy, T. Davis and I. Duff, replaces each exact degree by an upper bound that is cheap to update from the sizes of the elements [@amestoy1996]. It also eliminates groups of vertices with the same neighbours together. The order is almost as good as that of exact minimum degree, and it is found much faster. AMD and its variants are the default orders of many sparse direct solvers.

Why not compute the best order? Because it is hard. M. Yannakakis proved in 1981 that the following problem is NP-complete: given a symmetric pattern and a number $m$, is there an order with at most $m$ fill entries [@yannakakis1981]? So no polynomial algorithm is known that finds the order with the least fill, and none is expected. Sparse solvers use heuristics, and the next section gives one whose result is provably good for the grid.

::: check chk:spm-min-degree
1. Which vertex does minimum degree take first in the $3 \times 3$ grid, and which fill edge does it make?
2. Show that the Markowitz product $(r_i - 1)(c_j - 1)$ bounds the number of fill entries of one step of LU.
3. Minimum degree takes vertex 2 first in @fig:spm-graph. Which fill edge would it make if it took vertex 1 first?
:::
