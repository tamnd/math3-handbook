---
title: Polynomials of operators
---

Let $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$. The real $2 \times 2$ matrices form a space of dimension $4$, and $I$, $A$, $A^2$, $A^3$ are four points of this space. They are not independent. A short computation gives
$$ A^2 = \begin{bmatrix} 7 & 10 \\ 15 & 22 \end{bmatrix} = 5A + 2I, \qquad A^3 = \begin{bmatrix} 37 & 54 \\ 81 & 118 \end{bmatrix} = 27A + 10I. $$
So $A^2$ and $A^3$ lie in the plane spanned by $I$ and $A$ (@fig:minp-opening), and so does each power of $A$. The polynomial $m(x) = x^2 - 5x - 2$ kills $A$: $m(A) = A^2 - 5A - 2I = 0$. Its roots $\tfrac{1}{2}(5 \pm \sqrt{33})$ are the eigenvalues of $A$. From $A(A - 5I) = 2I$ we read off the inverse $A^{-1} = \tfrac{1}{2}(A - 5I)$, with no row reduction.

::: figure fig:minp-opening {fig=a2-minp-opening width=0.8}
The coordinates of $I$, $A$, $A^2$ and $A^3$ in the plane that $I$ and $A$ span inside the four-dimensional space of $2 \times 2$ matrices. The powers $A^2 = 5A + 2I$ and $A^3 = 27A + 10I$ do not leave this plane.
:::

Each square matrix behaves like this. The powers of an operator $T$ on a space of dimension $n$ live in a space of dimension $n^2$, so some polynomial kills $T$. The polynomial of least degree that kills $T$ is its minimal polynomial. It holds the eigenvalues of $T$, it tells whether $T$ is diagonalizable, and its factors split $V$ into invariant subspaces. This chapter first proves the arithmetic of polynomials over any field: division with remainder, Euclid's algorithm and unique factorization. Then it applies this arithmetic to operators, and proves the Cayley-Hamilton theorem: the characteristic polynomial kills the operator.

## Goals

After this chapter you can:

- divide polynomials over any field, compute their gcd by Euclid's algorithm, and find the polynomials of Bézout;
- decide whether a polynomial of small degree is irreducible over $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$ or $\mathbb{F}_p$;
- compute $p(A)$, and use the fact that polynomials in $T$ commute with each other;
- find the minimal polynomial of a matrix by hand, and by the Krylov sequence;
- prove and use the Cayley-Hamilton theorem, for inverses and for high powers of a matrix;
- split a space into invariant subspaces by the factors of the minimal polynomial, with projections that are polynomials in $T$;
- decide from the minimal polynomial whether an operator is diagonalizable;
- write an operator as the sum of a diagonalizable and a nilpotent operator that commute.

## Prerequisites

From the school volumes we use polynomials, their degree, long division and the gcd of two polynomials, over the real numbers. Section 5.1 proves these facts again over any field. From F1 we use [[euclidean-algorithm|Euclid's algorithm]] and [[bezout-identity|Bézout's identity]] for integers, since the proofs for polynomials have the same form. From A1 we use the [[determinant]] and the [[adjugate]], the [[eigenvalue|eigenvalues]] and [[eigenvector|eigenvectors]] of a matrix, the [[characteristic-polynomial|characteristic polynomial]], [[diagonalizable]] matrices and the [[matrix-exponential|matrix exponential]]. From Chapter 4 we use [[direct-sum-family|direct sums]] of many subspaces, [[projection-operator|projections]], [[invariant-subspace|invariant subspaces]] and the triangular form of an operator whose characteristic polynomial splits.
