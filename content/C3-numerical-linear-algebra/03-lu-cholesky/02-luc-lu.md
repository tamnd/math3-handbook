---
title: LU organized
---

A1 defined the LU factorization (@def:lu-factorization), proved that elimination without row exchanges produces it (@thm:lu) and wrote it as @alg:lu. Elimination on an $n \times n$ matrix costs about $\frac{2}{3} n^{3}$ flops (@prop:elimination-count). This section keeps the arithmetic and changes the order in which it is done. The order does not change the result, even in floating point when no fused multiply-adds are used, but it changes the speed.

## The outer product form

Split off the first row and column of $A$, with $a_{11} \ne 0$:
$$ A = \begin{pmatrix} a_{11} & w^{\mathsf T} \\ v & A_{22} \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ v / a_{11} & I \end{pmatrix} \begin{pmatrix} a_{11} & w^{\mathsf T} \\ 0 & A_{22} - v w^{\mathsf T} / a_{11} \end{pmatrix} . $$ {#eq:luc-outer}
Multiplying out checks the block $(2, 2)$. The first column of $L$ is $(1, v/a_{11})$, the first row of $U$ is $(a_{11}, w^{\mathsf T})$, and the rest of the factorization is the factorization of the matrix $A_{22} - v w^{\mathsf T}/a_{11}$ of order $n - 1$. This matrix is the Schur complement of $a_{11}$, the subject of @sec:luc-schur. Each step subtracts an outer product, a matrix of rank one, from the active block.

The function `Factor` of the package `lu` runs this step for every pivoting strategy and keeps the largest entry for the growth factor.

## Three orders of the loops

The entry $u_{ij}$ with $i \le j$ is $a_{ij} - \sum_{k < i} l_{ik} u_{kj}$, and the entry $l_{ij}$ with $i > j$ is $(a_{ij} - \sum_{k < j} l_{ik} u_{kj})/u_{jj}$. Elimination is a triple loop over $i$, $j$ and $k$, and it can run in any order that computes each $l_{ik}$ and $u_{kj}$ before it uses them. Three orders have names.

- The order $kij$ is the outer product form above. It is right-looking: at step $k$ it updates the whole block to the right of column $k$.
- The order $jki$ is left-looking. It computes column $j$ of $L$ and $U$ from the columns to its left, and it touches no column to the right of $j$. It suits a matrix stored by columns.
- The order $ijk$ computes each entry as one inner product. It is the form of Doolittle and Crout, and it suits a computer with a fast accumulator for inner products.

In all three orders, each entry receives the subtractions $- l_{ik} u_{kj}$ in the order $k = 1, 2, \dots$, one at a time. So without fused multiply-adds the three orders perform the same floating point operations on the same numbers, and they give the same factors bit for bit. They differ in the way they move data, and this is the subject of the rest of the section.

## Blocks

A modern processor does arithmetic much faster than it moves data from its main memory, and it keeps recent data in caches, small fast memories near the core. An algorithm is fast when it does many flops on each number that it brings into a cache.

::: definition def:luc-blocked (Blocked algorithm) {lean="none: a definition of a way to arrange the computation for the memory, with no mathematical content to state"}
A **blocked algorithm** works on blocks of $b$ rows or columns at a time, with $1 < b \ll n$, so that most of its flops are matrix products of blocks. The number $b$ is the block size.
:::

Right-looking blocked LU splits $A$ into a block column of width $b$ and the rest:
$$ A = \begin{pmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{pmatrix} = \begin{pmatrix} L_{11} & 0 \\ L_{21} & I \end{pmatrix} \begin{pmatrix} U_{11} & U_{12} \\ 0 & A_{22} - L_{21} U_{12} \end{pmatrix} , $$ {#eq:luc-blocked}
where $A_{11}$ is $b \times b$. The algorithm has three parts.

1. Factor the panel $\begin{pmatrix} A_{11} \\ A_{21} \end{pmatrix} = \begin{pmatrix} L_{11} \\ L_{21} \end{pmatrix} U_{11}$ by the unblocked loops, with partial pivoting inside the panel. Apply the row exchanges to the whole rows.
2. Solve $L_{11} U_{12} = A_{12}$ for the block row $U_{12}$, by forward substitution with $b$ rows and $n - b$ right sides.
3. Update the trailing block, $A_{22} \leftarrow A_{22} - L_{21} U_{12}$, by one matrix product, and factor it in the same way.

@fig:luc-blocked shows one step, and the function `Blocked` runs the three parts.

::: figure fig:luc-blocked {fig=c3-luc-blocked width=0.9}
One step of right-looking blocked LU with block size $b$. The panel (accent) is factored by the unblocked loops. The block row $U_{12}$ (light) comes from a triangular solve with $L_{11}$. The trailing block $A_{22}$ (grey) receives the update $-L_{21} U_{12}$, a matrix product with an inner dimension $b$. The first block row and block column (white) are final.
:::

The blocked form changes when each subtraction happens, not which subtractions happen or in what order they reach an entry. The test `TestBlocked` factors a random matrix of order 200 with $b = 1, 8, 32, 64$ and $200$, and the factors agree with those of `Factor` to the last bit (@exr:luc-blocked-order).

## The BLAS

::: definition def:luc-blas (The BLAS) {lean="none: a definition of a software interface, with no mathematical content to state"}
The **BLAS**, the Basic Linear Algebra Subprograms, are a standard set of operations on vectors and matrices in three levels. Level 1 has the operations on vectors, such as $y \leftarrow \alpha x + y$ and $x^{\mathsf T} y$. Level 2 has the operations of a matrix with vectors, such as $y \leftarrow A x + y$, the update $A \leftarrow A + x y^{\mathsf T}$ and the solve $T x = b$ with a triangular $T$. Level 3 has the operations of matrices with matrices, such as $C \leftarrow A B + C$ and the solve $T X = B$.
:::

The unblocked outer product form spends its flops in level 2, in the update of rank one. Blocked LU spends them in level 3. The next proposition measures the difference.

::: proposition prop:luc-blas-ratio (Flops per number moved)
For vectors of length $n$ and matrices of order $n$, count the numbers that an operation reads or writes once each. Then $y \leftarrow \alpha x + y$ does $2n$ flops on $3n$ numbers, $y \leftarrow A x + y$ does $2n^{2}$ flops on $n^{2} + 3n$ numbers, and $C \leftarrow A B + C$ does $2n^{3}$ flops on $4n^{2}$ numbers. So the ratios of flops to numbers moved are $\frac{2}{3}$, less than 2, and $\frac{n}{2}$.
:::

::: proof
The update $\alpha x + y$ does one multiplication and one addition per entry, reads $x$ and $y$ and writes $y$. The product $A x + y$ does one multiplication and one addition per entry of $A$; it reads $A$, $x$ and $y$ and writes $y$, which are $n^{2} + 3n$ numbers, and $2n^{2}/(n^{2} + 3n) < 2$. The product $A B + C$ does $n$ multiplications and $n$ additions for each of the $n^{2}$ entries of $C$; it reads $A$, $B$ and $C$ and writes $C$.
:::

::: lean prop:luc-blas-ratio
:::

Only level 3 has a ratio that grows with $n$. If $A$, $B$ and $C$ are blocks of order $b$ that fit together in a cache, the product does $b/2$ flops per number brought from memory. With $b$ in the tens or hundreds, the processor runs near its peak speed.

How much of blocked LU is level 3? The panels and the triangular solves of the diagonal blocks do about $\frac{1}{2} n^{2} b$ flops each over the whole factorization, and the panel is level 2. The rest, all but $O(n^{2} b)$ of the $\frac{2}{3} n^{3}$ flops, is the update of the trailing blocks. So the fraction outside level 3 is about $3b/(4n)$, which is under 5 percent for $n = 1000$ and $b = 64$ (@exr:luc-blocked-cost). The BLAS of level 3 were defined in 1990 for this purpose [@dongarra1990], and LAPACK builds its LU, Cholesky and QR on them.

::: check chk:luc-lu
1. Do one step of the outer product form @eq:luc-outer on the matrix with rows $(2, 1, 1)$, $(4, 3, 3)$ and $(8, 7, 9)$. What is the active block of order 2?
2. Count the flops of the update $A \leftarrow A - x y^{\mathsf T}$ for an $n \times n$ matrix, and the numbers that it moves. Which level of the BLAS is it?
3. Solving $T X = B$ with $T$ triangular of order $n$ and $B$ of size $n \times n$ costs $n^{3}$ flops. Which level is it, and what is its ratio of flops to numbers moved?
:::
