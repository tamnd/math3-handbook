---
title: Where to go next
---

You can now measure the size of a vector, a matrix and an error, find the condition number of a problem, and tell a backward stable algorithm from an unstable one. You can solve a linear system with LU or Cholesky, a least squares problem with QR, and an ill-posed problem with the SVD and Tikhonov regularization. You can bound how far an eigenvalue moves when the matrix changes, and you know how the QR algorithm finds all the eigenvalues of a dense matrix. You can store a sparse matrix, order it so that its factors stay sparse, and solve a large sparse system with an iteration: a classical one, GMRES, or conjugate gradients with a preconditioner. You can prove the bound of conjugate gradients by Chebyshev polynomials and use it to predict a count of steps. These skills open several roads.

## C10 Numerical PDE

The model problem of Chapters 8, 9, 12 and 13 is the discrete Laplacian on a square grid. C10 builds such systems from many partial differential equations, with finite differences, finite elements and spectral methods, and proves that their solutions converge to the solution of the equation. Its chapter on the discrete system solves them with conjugate gradients and multigrid. Multigrid is named in Chapters 9 and 13 of this book, and it gives a count of steps that does not grow with the size of the grid. The saddle point systems of Chapter 13 come back in C10 as mixed finite element methods. C10 needs N11 Elliptic Equations as well as this book.

## C5 Data Analysis

A table of data is a matrix, and the methods of C5 are the factorizations of this book applied to it. Least squares regression is Chapter 4, and principal component analysis is the truncated SVD of Chapter 5, with the theorem of Eckart and Young as its foundation. Ridge regression is the Tikhonov regularization of Chapter 5, and spectral clustering uses the eigenvectors of a graph Laplacian, which the Lanczos method of Chapter 10 finds. C5 needs P2 Statistics, C4 Optimization and D3 Graph Theory as well as this book.

## C6 Signal Processing

A filter is a matrix with a structure: a Toeplitz matrix, or a circulant matrix that the fast Fourier transform diagonalizes. C6 uses these structures to apply a filter in $O(n \log n)$ operations, and it uses the least squares and the SVD of Chapters 4 and 5 to design filters and to remove noise. Its milestone, the exact recovery of a sparse vector by $\ell_1$ minimization, needs the singular values of a matrix with many more columns than rows, and the bounds of Chapter 5. C6 is a book of the fourth year, and it needs N8 Fourier Analysis, P1 Probability and C4 Optimization as well as this book.

## C26 Randomized Numerical Linear Algebra

Chapter 5 states the randomized SVD of A2, Section 14.5, and Chapter 10 builds the Krylov subspaces that a block method uses. C26 proves why a random sketch of a large matrix keeps the information that we need. It proves the bound of Halko, Martinsson and Tropp for the randomized range finder, uses subspace embeddings to solve least squares problems faster than QR, and gives the fast solvers for Laplacian systems. It is a research volume, and it needs P8 High-Dimensional Probability as well as this book.

## Alongside this book

C4 Optimization is a book of the same year. Newton's method and the interior point methods of C4 solve a linear system at each step, often a positive definite one or a saddle point system. They use the methods of Chapters 3, 12 and 13. The bound of conjugate gradients and the rate of Nesterov's method in C4 depend on the condition number $\kappa$ in the same way. In both, the number of steps grows like $\sqrt{\kappa}$, not like $\kappa$. D3 Graph Theory studies graphs such as those that Chapter 8 draws from the pattern of a sparse matrix. Its chapter on graphs and matrices bounds the eigenvalues of a graph Laplacian, a close relative of the matrix of the model problem.
