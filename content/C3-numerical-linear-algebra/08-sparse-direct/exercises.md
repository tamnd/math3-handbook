---
title: Exercises
---

::: exercise exr:spm-csr-4x4 {level=1}
Let $A = \begin{pmatrix} 5 & 0 & 1 & 0 \\ 0 & 2 & 0 & 0 \\ 3 & 0 & 4 & 7 \\ 0 & 6 & 0 & 8 \end{pmatrix}$.

1. Write the three arrays `Val`, `Col` and `RowPtr` of the CSR form of $A$, with the indices counted from 0.
2. Follow @alg:spm-csr-matvec for $x = (1, 1, 1, 1)^{\mathsf T}$ and check the result against the row sums of $A$.
:::

::: exercise exr:spm-five-point-count {level=1}
1. Count the points of the $k \times k$ grid with 4, 3 and 2 neighbours. Show that the 5-point matrix has $k^{2} + 4k(k - 1)$ nonzero entries.
2. Show that its lower triangle, the diagonal included, has $3k^{2} - 2k$ nonzero entries. Check the values 21 for $k = 3$ and 2,640 for $k = 30$.
3. For which $k$ is the fraction of nonzero entries of $A$ below 1%?
:::

::: exercise exr:spm-arrow-orders {level=1}
Let $A$ be the symmetric matrix of order 4 with $a_{jj} = 4$ for all $j$, $a_{1j} = a_{j1} = 1$ for $j = 2, 3, 4$, and zeros elsewhere.

1. Find the structure of $L$ in this order and in the order $2, 3, 4, 1$. How many entries are fill in each case?
2. Compute $L$ in the order $2, 3, 4, 1$.
:::

::: exercise exr:spm-etree-tridiagonal {level=2}
Let $A$ be a tridiagonal symmetric positive definite matrix of order $n$ with $a_{i,i+1} \ne 0$ for all $i$.

1. Show that $L$ has no fill and that the elimination tree is the path $1, 2, \dots, n$.
2. For $n = 7$, number the points of the path in the order $1, 3, 5, 7, 2, 4, 6$. Find the fill, the number of nonzeros of $L$ and the elimination tree. How many levels does the tree have?
3. Explain why this order is better for a computer with many processors, although it has more nonzeros.
:::

::: exercise exr:spm-etree-arrow-star {level=2}
Let $A$ be the arrow matrix of order $n$ with the dense row and column last: the nonzeros are the diagonal and the entries $a_{nj}$ and $a_{jn}$.

1. Show that $L$ has no fill and that the elimination tree is a star with the root $n$.
2. Now put the dense row first. Show that the tree is the path $1, 2, \dots, n$ and that $L$ is full.
3. Check @thm:spm-etree-rows for row $n$ in both orders.
:::

::: exercise exr:spm-half-bandwidth {level=2}
1. Show that the 5-point matrix of the $k \times k$ grid in the natural order has the half-bandwidth $\beta = k$.
2. The grid has two points at the distance $2k - 2$ in the graph. Show that every order of the grid has the half-bandwidth $\beta \ge (k + 1)/2$.
3. Number the grid by diagonals: first the points with $i + j = 2$, then those with $i + j = 3$, and so on. What is the half-bandwidth of this order?
:::

::: exercise exr:spm-rcm-hand {level=2}
Take the graph of @fig:spm-graph: the cycle $1, 2, \dots, 8$ with the chord $\{1, 5\}$.

1. Run the Cuthill-McKee order by hand. Start at the vertex of least degree with the lowest number, and take the new neighbours in the order of increasing degree, the lowest number first on ties. Write the levels of the search.
2. Reverse the order. Find the half-bandwidth, the envelope and the number of nonzeros of $L$ in the new order.
3. Compare with the natural order, and check @thm:spm-envelope-fill in both orders.
:::

::: exercise exr:spm-min-degree-grid {level=2}
Run @alg:spm-min-degree by hand on the $3 \times 3$ grid, with the points numbered row by row and ties broken by the lowest number.

1. Write the order and the fill entries.
2. Find the number of nonzeros of $L$ and compare it with the natural order and with the nested dissection order of @fig:spm-etree (b).
:::

::: exercise exr:spm-transpose {level=2}
1. Write an algorithm that computes the CSC form of a matrix from its CSR form in $O(n + \operatorname{nnz}(A))$ operations. Show that the row indices in each column come out in increasing order.
2. Apply it to the matrix of @exr:spm-csr-4x4.
3. Explain why the CSC form of $A$ is the CSR form of $A^{\mathsf T}$.
:::

::: exercise exr:spm-tree-order {level=2}
Let $G(A)$ be a tree $T$, and choose a root $r$ of $T$.

1. Number the vertices so that each vertex comes before its parent in $T$, for example in postorder. Show that $L$ has no fill and that the elimination tree is $T$.
2. Show that when the root of a star comes first, every entry of $L$ is nonzero.
3. Show that a matrix whose graph is a tree always has an order without fill. Is the same true for a graph with one cycle?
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
3. Show that the marks of the program visit each vertex of $S$ once, so the time of line 2 is $O(\lvert S \rvert)$.
:::

::: exercise exr:spm-prove-envelope {level=3}
Prove @thm:spm-envelope-fill in a second way, by induction on the rows. Use the formula for row $i$ of $L$ from the up-looking factorization: $L_{11} \ell_{12} = a_{12}$, where $a_{12}$ holds the entries of row $i$ of $A$ to the left of the diagonal.
:::

::: exercise exr:spm-prove-nd-grid {level=3}
Let $A$ be the 7-point matrix of the $k \times k \times k$ grid, with $k = 2^{p} - 1$ and $n = k^{3}$. Nested dissection cuts each box by the middle plane across its longest side.

1. Show that a separator of a box of side about $m$ has about $m^{2}$ points and a border of at most $6m^{2}$ points.
2. Show that $\operatorname{nnz}(L) = O(n^{4/3})$ and $W = O(n^{2})$.
3. Show that the first separator alone gives a dense block of order $k^{2}$, so these bounds cannot be improved for this order.
:::

::: exercise exr:spm-hmr {level=4 source=hoffmanmartinrose1973}
Prove @thm:spm-hmr-lower. Consider the first step of the elimination at which some row or column of the grid has all its $k$ points eliminated. Show that at this step at least about $k$ points that are not eliminated are joined to the eliminated set, and that they form a clique of the elimination graph. Conclude that the work is at least $c k^{3}$.
:::

::: exercise exr:spm-planar {level=4 source=lipton1979}
Prove @prop:spm-planar-separator with a weaker constant. Take a breadth-first search tree of a connected planar graph and its levels $L_0, L_1, \dots$. Find a middle level, and two levels near it of size at most $\sqrt{n}$. Then use a fundamental cycle of a triangulation of the part between them to split it.
:::

::: exercise exr:spm-compute-orders {level=2 compute=true}
Use the package `examples/C3/sparse` or your own program.

1. For the $k \times k$ grid with $k = 10, 30, 50$ and $100$, compute $\operatorname{nnz}(L)$ and the work $W$ for the natural, reverse Cuthill-McKee, minimum degree and nested dissection orders.
2. Fit $\operatorname{nnz}(L) \approx c k^{\alpha}$ for each order on the values $k = 50$ and $100$. Compare $\alpha$ with the theory of the chapter.
3. Which order is best for which $k$? Does the answer change if you compare the work instead of the nonzeros?
:::

::: exercise exr:spm-lean-count {level=2 lean=true}
In Lean with Mathlib, define the 5-point matrix of the $3 \times 3$ grid as `gridA : Matrix (Fin 9) (Fin 9) ℤ`, with 4 on the diagonal and $-1$ for each pair of neighbours, the points numbered row by row from 0. Prove that `gridA` has exactly 33 nonzero entries and that it is symmetric.
:::

## Talk about it

- A colleague stores a matrix of order $10^{6}$ with 5 nonzeros per row as a dense array "to keep the code simple". What would you say about the memory, the time and the code?
- Minimum degree usually gives fewer nonzeros than nested dissection, but nested dissection has a proven bound and a short tree. Which would you choose for a library, and why?
- The symbolic phase uses only the structure of $A$. When does it pay to do the symbolic phase once and the numeric phase many times?
- The fill path theorem ignores cancellation. Find a small matrix where cancellation makes an entry of $L$ zero although the theorem predicts fill. Should a program use this zero?
- Small project: write a program that reads a matrix in the Matrix Market format, reorders it by reverse Cuthill-McKee and by minimum degree, and draws the spy plots of $A$ and $L$ for both orders.
