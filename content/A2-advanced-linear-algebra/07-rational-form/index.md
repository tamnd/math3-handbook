---
title: Modules over F[x] and the rational canonical form
---

The Jordan form of Chapter 6 needs the roots of the characteristic polynomial. Over $\mathbb{Q}$ or $\mathbb{R}$ the roots may not exist, and over $\mathbb{C}$ we cannot compute them exactly. Take the two real $4 \times 4$ matrices
$$ A = \begin{bmatrix} 0 & -1 & 0 & 0 \\ 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & -1 \\ 0 & 0 & 1 & 0 \end{bmatrix}, \qquad B = \begin{bmatrix} 0 & 0 & 0 & -1 \\ 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & -2 \\ 0 & 0 & 1 & 0 \end{bmatrix}. $$
Both have $\chi = (x^2 + 1)^2$ and no real eigenvalue. But $A^2 = -I$, so $m_A = x^2 + 1$, while $m_B = (x^2 + 1)^2$. So $A$ and $B$ are not similar. Each of them is block diagonal with companion matrices on the diagonal, and the polynomials of the blocks divide each other (@fig:rcf-opening).

::: figure fig:rcf-opening {fig=a2-rcf-opening width=1.0}
The rational canonical forms of $A$ and $B$. At the right of each block is the polynomial whose companion matrix the block is. For $A$ the two blocks have the polynomial $x^2 + 1$, and the first divides the second. For $B$ there is one block, for $(x^2 + 1)^2 = x^4 + 2x^2 + 1$.
:::

This chapter proves that each square matrix over a field $F$ is similar to exactly one matrix of this shape: $C(d_1) \oplus \dots \oplus C(d_s)$, with monic $d_1 \mid d_2 \mid \dots \mid d_s$. This is the rational canonical form. The polynomials $d_i$ are the invariant factors of $A$. They come from the matrix $xI - A$ by row and column operations over $F[x]$, with no roots and no search for a basis. So the test for similarity runs over each field, and exactly over $\mathbb{Q}$.

The tool is a change of view. An operator $T$ on $V$ lets each polynomial act on $V$, so $V$ becomes a module over the ring $F[x]$. Invariant subspaces become submodules, and similar operators give isomorphic modules. The structure of the module is the structure of $T$. At the end, the factors of the $d_i$ into irreducible polynomials give the Jordan form again, by a second path.

## Goals

After this chapter you can:

- see an operator $T$ on $V$ as a module over $F[x]$, and translate between the two languages;
- find cyclic subspaces, and write the companion matrix of a monic polynomial;
- reduce a matrix over $F[x]$ to its Smith form, and find it from the gcds of the minors;
- find the invariant factors and the rational canonical form of a square matrix;
- decide whether two matrices are similar over any field, with exact arithmetic;
- go from the invariant factors to the elementary divisors and back, and get the Jordan form from them;
- show that two real matrices that are similar over $\mathbb{C}$ are similar over $\mathbb{R}$.

## Prerequisites

From A1 we use [[similar-matrices|similar matrices]], [[row-operation|row operations]], [[elementary-matrix|elementary matrices]] and [[determinant|determinants]]. From Chapter 4 we use [[invariant-subspace|invariant subspaces]], [[direct-sum-family|direct sums]] and the smallest invariant subspace that contains a vector. From Chapter 5 we use the [[minimal-polynomial|minimal polynomial]], the minimal polynomial $m_{T,v}$ of a vector, the gcd and unique factorization of polynomials, and the [[characteristic-polynomial|characteristic polynomial]]. From Chapter 6 we use the [[jordan-form|Jordan form]].
