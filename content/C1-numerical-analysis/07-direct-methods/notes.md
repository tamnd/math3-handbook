---
title: Notes
---

## History

Elimination is far older than matrices, and Gauss used it in his work on least squares; the history is told in the notes to Chapter 9 of Higham [@higham2002]. The question of this chapter, what elimination does with rounding errors, arose with the first electronic computers. In 1947 J. von Neumann and H. H. Goldstine [@vonneumanngoldstine1947] gave a long error analysis of the inversion of positive definite matrices, in which the condition number appears in its modern sense. In 1948 A. M. Turing [@turing1948] wrote elimination as the factorization of a matrix into triangular factors and studied its errors. These analyses bounded the error of the result directly, and their bounds were pessimistic for large systems.

J. H. Wilkinson changed this view. His paper of 1961 [@wilkinson1961] gave the backward error analysis of elimination, with the growth factor, the bound $2^{n - 1}$ for partial pivoting and the much smaller bound for complete pivoting. His book of 1963 [@wilkinson1963] made backward analysis the standard method. C. B. Moler [@moler1967] analysed iterative refinement in 1967. The recurrences for tridiagonal systems are named after the physicist L. H. Thomas.

Sparse elimination began in linear programming and in power networks. H. M. Markowitz [@markowitz1957] chose pivots to reduce fill in 1957, S. Parter [@parter1961] described elimination on the graph of a matrix in 1961, and W. F. Tinney and J. W. Walker [@tinneywalker1967] used the minimum degree order in 1967. For least squares, G. Golub [@golub1965b] proposed Householder QR in 1965, and P. Läuchli [@lauchli1961] had already shown in 1961 how the normal equations lose the information in the matrix.

## Where it goes

Chapter 8 solves the sparse systems for which the fill-in of @sec:dls-sparse is too large, with methods that only multiply by $A$. Chapter 9 computes eigenvalues with the QR factorization, and Chapter 12 solves a linear system with the Jacobian matrix at every step of an implicit method, often a band system. The volume C3, Numerical Linear Algebra, gives the full treatment: blocked algorithms, condition estimation, the error analysis of QR and of the SVD, and sparse direct solvers with nested dissection.

## Other books

Higham [@higham2002] is the reference for the rounding errors of every algorithm in this chapter, with the proofs of the bounds that we only cite. Trefethen and Bau [@trefethenbau1997] cover LU, Cholesky, least squares and stability in short lectures. Golub and Van Loan [@golubvanloan2013] give the algorithms in their blocked forms, with band, sparse and structured systems. Björck [@bjorck1996] is the standard reference on least squares.
