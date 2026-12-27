---
title: Exercises
---

::: exercise exr:spm-csr-4x4 {level=1}
Let $A = \begin{pmatrix} 5 & 0 & 1 & 0 \\ 0 & 2 & 0 & 0 \\ 3 & 0 & 4 & 7 \\ 0 & 6 & 0 & 8 \end{pmatrix}$.

1. Write the CSR arrays of $A$, counting from 0.
2. Follow @alg:spm-csr-matvec for $x = (1, 1, 1, 1)^{\mathsf T}$ and compare with the row sums of $A$.
:::

::: exercise exr:spm-five-point-count {level=1}
1. Show that the 5-point matrix of the $k \times k$ grid has $k^{2} + 4k(k - 1)$ nonzero entries.
2. Show that its lower triangle, the diagonal included, has $3k^{2} - 2k$ nonzero entries, 21 for $k = 3$ and 2,640 for $k = 30$.
3. For which $k$ is the fraction of nonzero entries of $A$ below 1%?
:::

::: exercise exr:spm-arrow-orders {level=1}
Let $A$ be the symmetric matrix of order 4 with $a_{jj} = 4$ for all $j$, $a_{1j} = a_{j1} = 1$ for $j = 2, 3, 4$, and zeros elsewhere.

1. Find the structure of $L$ in this order and in the order $2, 3, 4, 1$, and count the fill.
2. Compute $L$ in the order $2, 3, 4, 1$.
:::

::: exercise exr:spm-etree-tridiagonal {level=2}
Let $A$ be a tridiagonal symmetric positive definite matrix of order $n$ with $a_{i,i+1} \ne 0$ for all $i$.

1. Show that $L$ has no fill and that the elimination tree is the path $1, 2, \dots, n$.
2. For $n = 7$, number the points of the path in the order $1, 3, 5, 7, 2, 4, 6$. Find the fill, the number of nonzeros of $L$ and the elimination tree. How many levels does the tree have?
3. Why is this order better for many processors, although it has more nonzeros?
:::

::: exercise exr:spm-etree-arrow-star {level=2}
Let $A$ be the arrow matrix of order $n$ (@prop:spm-arrow).

1. With the dense row last, show that the elimination tree is a star with the root $n$.
2. With the dense row first, show that the tree is the path $1, 2, \dots, n$.
3. Check @thm:spm-etree-rows for row $n$ in both orders.
:::

::: exercise exr:spm-half-bandwidth {level=2}
1. Show that the 5-point matrix of the $k \times k$ grid in the natural order has the half-bandwidth $\beta = k$.
2. The grid has two points at the distance $2k - 2$ in the graph. Show that every order of the grid has the half-bandwidth $\beta \ge (k + 1)/2$.
3. Number the grid by diagonals, first the points with $i + j = 2$, then $i + j = 3$, and so on. What is the half-bandwidth?
:::

::: exercise exr:spm-rcm-hand {level=2}
Take the graph of @fig:spm-graph: the cycle $1, 2, \dots, 8$ with the chord $\{1, 5\}$.

1. Run Cuthill-McKee by hand, with ties broken by the lowest number. Write the levels of the search.
2. Reverse the order. Find the half-bandwidth, the envelope and $\operatorname{nnz}(L)$.
3. Compare with the natural order, and check @thm:spm-envelope-fill in both orders.
:::

::: exercise exr:spm-min-degree-grid {level=2}
Run @alg:spm-min-degree by hand on the $3 \times 3$ grid, with the points numbered row by row and ties broken by the lowest number.

1. Write the order and the fill entries.
2. Compare $\operatorname{nnz}(L)$ with the two orders of @fig:spm-etree.
:::

::: exercise exr:spm-transpose {level=2}
1. Write an algorithm that computes the CSC form from the CSR form in $O(n + \operatorname{nnz}(A))$ operations. Show that the row indices in each column come out in increasing order.
2. Apply it to the matrix of @exr:spm-csr-4x4.
:::

::: exercise exr:spm-tree-order {level=2}
Let $G(A)$ be a tree $T$, and choose a root $r$ of $T$.

1. Number the vertices so that each vertex comes before its parent in $T$. Show that $L$ has no fill and that the elimination tree is $T$.
2. Is there always an order without fill for a graph with one cycle?
:::

::: exercise exr:spm-prove-fill-path {level=3}
Prove @thm:spm-fill-path in a second way, without elimination graphs. Use the formula

$$l_{ij} = \frac{1}{l_{jj}} \Big( a_{ij} - \sum_{t < j} l_{it} l_{jt} \Big), \quad i > j,$$

and induction on $j$. Assume, as in the chapter, that no cancellation occurs.
:::

::: exercise exr:spm-prove-etree-rows {level=3}
Let $S$ be the set of line 2 of @alg:spm-sparse-cholesky for the row $k$.

1. Show that $S$ is the set of columns $j < k$ with $l_{kj} \ne 0$.
2. Let $j \in S$ and $l_{ij} \ne 0$ with $j < i < k$. Show that $i \in S$. This is the fact that line 7 needs.
3. Show that the time of line 2 is $O(\lvert S \rvert)$.
:::

::: exercise exr:spm-prove-envelope {level=3}
Prove @thm:spm-envelope-fill in a second way, from the system $L_{11} \ell_{12} = a_{12}$ for row $i$ of $L$ in the up-looking factorization.
:::

::: exercise exr:spm-prove-nd-grid {level=3}
Let $A$ be the 7-point matrix of the $k \times k \times k$ grid, with $k = 2^{p} - 1$ and $n = k^{3}$. Nested dissection cuts each box by the middle plane across its longest side.

1. Show that a separator of a box of side about $m$ has about $m^{2}$ points and a border of at most $6m^{2}$ points.
2. Show that $\operatorname{nnz}(L) = O(n^{4/3})$ and $W = O(n^{2})$.
3. Show that the first separator gives a dense block of order $k^{2}$, so these bounds are sharp for this order.
:::

::: exercise exr:spm-hmr {level=4 source=hoffmanmartinrose1973}
Prove @thm:spm-hmr-lower. Consider the first step at which some row or column of the grid is fully eliminated. Show that about $k$ remaining points are joined to the eliminated set and form a clique. Conclude that the work is at least $c k^{3}$.
:::

::: exercise exr:spm-planar {level=4 source=lipton1979}
Prove @prop:spm-planar-separator with a weaker constant. Take the levels of a breadth-first search tree of a connected planar graph. Find two levels of size at most $\sqrt{n}$ near the middle. Split the part between them by a fundamental cycle of a triangulation.
:::

::: exercise exr:spm-compute-orders {level=2 compute=true}
Use the package `examples/C3/sparse` or your own program.

1. For the $k \times k$ grid with $k = 10, 30, 50, 100$, compute $\operatorname{nnz}(L)$ and $W$ in the four orders of the chapter.
2. Fit $\operatorname{nnz}(L) \approx c k^{\alpha}$ on $k = 50$ and $100$, and compare $\alpha$ with the theory.
3. Which order is best for which $k$? Does the answer change for the work?
:::

::: exercise exr:spm-lean-count {level=2 lean=true}
In Lean with Mathlib, define the 5-point matrix of the $3 \times 3$ grid as `gridA : Matrix (Fin 9) (Fin 9) ℤ`, with the points numbered row by row from 0. Prove that it has exactly 33 nonzero entries and that it is symmetric.
:::

::: lean exr:spm-lean-count
:::

## Talk about it

- A colleague stores a matrix of order $10^{6}$ with 5 nonzeros per row as a dense array "to keep the code simple". What would you say?
- Minimum degree usually gives fewer nonzeros, but nested dissection has a proven bound and a short tree. Which would you choose for a library?
- The fill path theorem ignores cancellation. Find a small matrix where cancellation makes a predicted fill entry zero. Should a program use this zero?
- Small project: read a matrix in the Matrix Market format, reorder it by reverse Cuthill-McKee and by minimum degree, and draw the spy plots of $A$ and $L$.
