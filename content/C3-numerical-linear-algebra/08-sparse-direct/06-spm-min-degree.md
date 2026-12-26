---
title: Minimum degree
---

The orders of @sec:spm-rcm look at the whole graph. A different idea looks only at the next step. Elimination of a vertex with $d$ neighbours makes at most $d(d - 1)/2$ fill edges and costs $d^{2}$ flops. A greedy order eliminates at each step a vertex that makes this small.

## Markowitz, Tinney and Walker

H. M. Markowitz met the problem in 1957, in the sparse matrices of linear programming [@markowitz1957]. At each step of LU he chose the pivot $a_{ij}$ that makes $(r_i - 1)(c_j - 1)$ small. Here $r_i$ and $c_j$ are the numbers of nonzeros in row $i$ and column $j$ of the remaining matrix. The product bounds the fill of the step. This is the [Markowitz rule]{.idx}, still the rule of sparse LU.

For a symmetric positive definite matrix the pivots stay on the diagonal, and $r_i = c_i = d_i + 1$, with $d_i$ the degree of $i$ in the elimination graph. So the rule becomes: eliminate a vertex of least degree. W. F. Tinney and J. W. Walker used this order for power networks in 1967 [@tinneywalker1967]. The **minimum degree ordering** is the order that this rule gives, with some rule for ties.

::: algorithm alg:spm-min-degree (Minimum degree on the elimination graph)
1. $G \leftarrow G(A)$
2. for $t = 1, \dots, n$
3. | $v \leftarrow$ a vertex of $G$ of least degree, the lowest number on ties
4. | give $v$ the number $t$
5. | join the neighbours of $v$ in pairs, and remove $v$ from $G$
:::

The program `MinDegree` of the package keeps the elimination graph with a set of neighbours for each vertex, and a heap of pairs (degree, vertex). It skips old pairs when they come out of the heap.

Example: take the graph of @fig:spm-graph. The vertices 1 and 5 have degree 3, the others degree 2. The rule takes 2 and joins 1 and 3, then takes 3 and joins 1 and 4. Then 4 has the neighbours 1 and 5, which are already joined. The rule continues with 1, 5, 6, 7, 8. The order $2, 3, 4, 1, 5, 6, 7, 8$ has 4 fill edges, and $L$ has 21 nonzeros, against 24 in the natural order.

::: proposition prop:spm-arrow (The arrow matrix) {lean="none: the counts of fill assume no cancellation, and the statement about minimum degree is about an algorithm in pseudocode"}
Let $A$ be symmetric positive definite of order $n \ge 3$, with nonzeros on the diagonal and in one row and column, and zeros elsewhere. If the dense row and column come first, $L$ is full, with $(n - 1)(n - 2)/2$ fill entries. If they come last, $L$ has the $2n - 1$ nonzeros of the lower triangle of $A$ and no fill. Minimum degree gives an order without fill.
:::

::: proof
The graph is a star with the centre $h$. If $h = 1$, every pair $i > j \ge 2$ is joined by the fill path $i, 1, j$. These are $\binom{n - 1}{2}$ fill entries. If $h = n$ and $j < i < n$, every path from $i$ to $j$ goes through $n > j$, so $l_{ij} = 0$. For the last part, every vertex other than $h$ has degree 1. Eliminating one of them makes no fill and leaves a smaller star. So the rule removes the other vertices first, until two vertices are left.
:::

@fig:spm-arrow shows the two extreme orders.

::: figure fig:spm-arrow {fig=c3-spm-arrow width=0.95}
The arrow matrix of order 8. (a) The dense row and column first: $L$ is full, with 36 nonzeros, 21 of them fill (accent), and the elimination tree is the path $1, 2, \dots, 8$. (b) The dense row and column last: $L$ has the 15 nonzeros of $A$ and no fill, and the elimination tree is a star, with 8 the parent of every other vertex.
:::

The path in (a) allows no parallel work. The star in (b) allows the first seven columns to be computed at the same time. On a tree, minimum degree makes no fill: a leaf has degree 1, and its removal leaves a tree. On the grid every order makes fill, and minimum degree is a heuristic. On the $30 \times 30$ grid it gives 10,351 nonzeros, the fewest of our four orders (@fig:spm-orderings). On the $100 \times 100$ grid it gives 221,032 nonzeros and 15,328,720 flops, again the best of the four.

## Quotient graphs and approximate degrees

The program above has two costs that grow badly. The elimination graph gains the fill edges, so its storage grows. And the degrees of all the neighbours change after each step.

The neighbours of an eliminated vertex form a clique. A clique of $d$ vertices has $d(d - 1)/2$ edges, but a list of its $d$ vertices describes it. The quotient graph keeps such lists, called elements, and two vertices are joined when they are joined in $G(A)$ or share an element. It never needs more storage than $G(A)$ [@georgeliu1981, Chapter 5].

Approximate minimum degree, by P. Amestoy, T. Davis and I. Duff, replaces each degree by an upper bound that is cheap to update [@amestoy1996]. It also eliminates vertices with the same neighbours together. Its orders are almost as good as exact minimum degree, and it is much faster. AMD and its variants are the default orders of many sparse solvers.

Why not compute the best order? M. Yannakakis proved in 1981 that this problem is NP-complete: given a pattern and a number $m$, is there an order with at most $m$ fill entries [@yannakakis1981]? So sparse solvers use heuristics. The next section gives one that is provably good for the grid.

::: check chk:spm-min-degree
1. Which vertex does minimum degree take first in the $3 \times 3$ grid, and which fill edge does it make?
2. Show that the Markowitz product $(r_i - 1)(c_j - 1)$ bounds the number of fill entries of one step of LU.
3. Minimum degree takes vertex 2 first in @fig:spm-graph. Which fill edges would it make if it took vertex 1 first?
:::
