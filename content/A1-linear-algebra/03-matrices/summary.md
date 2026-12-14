---
title: Summary
---

- An $m \times n$ matrix $A$ is a table of numbers, and it acts on $\mathbb{R}^n$. The vector $A\mathbf{x}$ is the combination of the columns of $A$ with the entries of $\mathbf{x}$ as weights. The columns are the images of $\mathbf{e}_1, \dots, \mathbf{e}_n$, so they fix the map.
- Rotations, reflections, shears, stretches and projections of the plane are matrices. Each one keeps grid lines straight, parallel and evenly spaced.
- The product $AB$ is the matrix of "first $B$, then $A$" (@thm:product-composition). Its columns are $A\mathbf{b}_j$, and it can also be computed by entries, by rows, or as a sum of columns times rows. In general $AB \neq BA$.
- A square matrix $A$ is invertible when some $B$ has $AB = BA = I$. For square matrices one of the two equations is enough (@thm:one-sided-inverse). The inverse of a product is $(AB)^{-1} = B^{-1}A^{-1}$, in the reverse order.
- Each row operation is a product with an elementary matrix on the left. A square matrix is invertible exactly when it is a product of elementary matrices, exactly when its reduced echelon form is $I$, and Gauss-Jordan on $[\,A \;\, I\,]$ finds the inverse.
- The transpose turns rows into columns, and $(AB)^{\mathsf T} = B^{\mathsf T}A^{\mathsf T}$. The matrix $A^{\mathsf T}A$ is symmetric for every $A$.
- Matrices can be cut into blocks and multiplied block by block, when the cuts match. Tiled products use the memory of the computer well.
- If elimination needs no row exchange, then $A = LU$, with the multipliers in $L$ and the result of elimination in $U$. With row exchanges, $PA = LU$. One factorization solves many systems, each with two triangular solves.
- The entry $(i, j)$ of $A^k$, for the adjacency matrix $A$ of a graph, counts the walks of length $k$ from $i$ to $j$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a_{ij}$ | the entry of $A$ in row $i$ and column $j$ | @sec:matrices-as-maps |
| $m \times n$ | the size of a matrix with $m$ rows and $n$ columns | @sec:matrices-as-maps |
| $R_\theta$ | the rotation of the plane by the angle $\theta$ | @sec:matrices-as-maps |
| $AB$ | the product of matrices | @sec:product |
| $I$, $I_n$ | the identity matrix | @sec:product |
| $A^{-1}$ | the inverse of $A$ | @sec:inverses |
| $P_{ij}$, $D_i(c)$, $E_{ij}(c)$ | the elementary matrices for a swap, a scaling and $R_i \to R_i + cR_j$ | @sec:elementary-matrices |
| $A^{\mathsf T}$ | the transpose of $A$ | @sec:transpose |
| $L$, $U$, $P$ | the factors in $A = LU$ and $PA = LU$ | @sec:lu |
