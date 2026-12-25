---
title: Tensor products
---

The dot product, the product of two matrices and the product of two polynomials are linear in each factor when the other factor is fixed. Such a map is bilinear, and it is not a linear map on the pairs: if you double both factors, the product grows by a factor of four.

The tensor product repairs this. For two spaces $V$ and $W$ it gives a new space $V \otimes W$ and one bilinear map $(v, w) \mapsto v \otimes w$ such that every bilinear map on $V \times W$ becomes a linear map on $V \otimes W$. If $V$ has a basis $e_1, \dots, e_m$ and $W$ has a basis $f_1, \dots, f_n$, then the $mn$ tensors $e_i \otimes f_j$ form a basis of $V \otimes W$, and an element of $V \otimes W$ is a table of $mn$ numbers. @fig:tp-opening shows the nine basis tensors for $m = n = 3$, and the table of one tensor $v \otimes w$.

::: figure fig:tp-opening {fig=a2-tp-opening width=0.95}
(a) The nine basis tensors $e_i \otimes f_j$ of $F^3 \otimes F^3$: row $i$ belongs to $e_i$ and column $j$ to $f_j$. (b) The coefficients of $v \otimes w$ for $v = (1, 2, -1)$ and $w = (2, 0, 3)$: the cell $(i, j)$ holds $v_i w_j$. Each row is a multiple of $w$ and each column is a multiple of $v$, so the table is a matrix of rank 1. Darker cells hold larger numbers.
:::

The first theme of the chapter is the rank of a tensor, the least number of terms $v \otimes w$ whose sum it is. For tables with two indices it is the rank of a matrix. For tables with three indices it is a harder number, and it measures the cost of a bilinear map. The product of two $2 \times 2$ matrices has a tensor of rank 7, not 8, and this is how Strassen multiplied $n \times n$ matrices with about $n^{2.81}$ operations in 1969.

The second theme is that the tensor product unifies constructions of this book. A linear map from $V$ to $W$ is a tensor in $V^{*} \otimes W$, and the Kronecker product of two matrices is the matrix of a tensor product of maps. A tensor product with $\mathbb{C}$ turns a real space into a complex one.

## Goals

After this chapter you can:

- state the universal property of the tensor product, construct $V \otimes W$ as a quotient of a free space, and prove that it is unique up to one isomorphism;
- compute with the basis $e_i \otimes f_j$, read a tensor in $V \otimes W$ as a matrix, and find its rank;
- form the Kronecker product of two matrices, and compute its determinant, trace, inverse and eigenvalues from those of the factors;
- rewrite $AXB = C$ or $AX + XB = C$ as a linear system with a Kronecker matrix;
- identify $V^{*} \otimes W$ with $\operatorname{Hom}(V, W)$, and compute the trace as a contraction;
- form the complexification of a real space and of a real operator, and find the real invariant planes that its complex eigenvalues give;
- write the product of two $2 \times 2$ matrices with seven multiplications, and explain how the rank of a tensor bounds the exponent $\omega$.

## Prerequisites

From Chapter 1 you need [[vector-space|vector spaces]] over a [[field]], [[basis|bases]] and [[dimension]]. You also need the space $\operatorname{Hom}(V, W)$ of [[linear-map|linear maps]] with its dimension (@prop:fld-dim-hom), and the fact that a linear map can take any values on a basis (@thm:fld-free-on-basis). @sec:tp-construction builds the tensor product as a quotient space, with the universal property of the quotient from Chapter 2 (@def:quo-quotient-space, @thm:quo-universal). @sec:tp-bases and @sec:tp-hom use the dual space and the dual basis of Chapter 3 (@def:dual-space, @thm:dual-basis). From Chapter 4 you need the triangular form of a complex matrix (@thm:inv-triangularization) and the invariant planes of a real operator (@prop:inv-real-invariant).

From A1 you need the [[matrix-product|product of matrices]] and the product by blocks (@prop:block-product), the [[rank-of-matrix|rank]] of a matrix, [[determinant|determinants]] with the product rule (@thm:det-product), the [[trace]], [[permutation-matrix|permutation matrices]], and the complex eigenvalues of a real matrix (@prop:eig-conjugate). @sec:tp-rank counts operations with the big O notation of D1 and solves a recurrence of the kind that divide and conquer gives.
