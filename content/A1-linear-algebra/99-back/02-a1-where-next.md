---
title: Where to go next
---

You can now solve a linear system by elimination and say when it has one solution, none or infinitely many. You can find a basis and the dimension of a subspace, write the matrix of a linear map, and compute a determinant by elimination. You can find the eigenvalues and eigenvectors of a matrix, diagonalize it when that is possible, and use its powers and its exponential. You can project onto a subspace, fit a line by least squares, and factor a matrix as $QR$, as $LU$, by the spectral theorem and by the singular value decomposition. These skills open several roads. All the books named below are written.

## A2 Advanced Linear Algebra

A1 asked when a matrix is diagonalizable and found that some are not. A2 gives the full answer. Over the complex numbers, two matrices are similar exactly when they have the same Jordan form, and over any field, exactly when they have the same rational canonical form. A2 works with vector spaces over any field, such as the field of two elements of the Hamming code in Section 4.7, and it uses a basis only when a basis helps. It adds quotients and duals, complex inner products with the spectral theorem in its full form, bilinear forms, tensor products and exterior powers. Its Chapter 13 returns to matrices, with norms, Gershgorin discs and the Perron-Frobenius theorem, which Chapter 9 used for Markov chains without proof. Its Chapter 14 is a first look at computation: rounding, stability, the QR algorithm and Krylov methods. A2 needs all of this book and F1 Proofs, and its Chapter 13 uses the sequences and series of N1 Calculus. Many of the later books that use linear algebra start from A2.

## N2 Multivariable Calculus

The derivative of a function from $\mathbb{R}^n$ to $\mathbb{R}^m$ is a linear map, so N2 uses this book on almost every page. Its first chapter works in the space $\mathbb{R}^n$ of Chapter 1, with the spectral norm of Section 13.4. The chain rule of N2 says that the matrix of a composite is the product of the matrices, as in Section 6.4. The second derivative test for a minimum uses the quadratic forms and the positive definite matrices of Sections 12.3 and 12.4. The inverse function theorem needs an invertible matrix, and Lagrange multipliers use the orthogonal complement of Section 10.3. The change of variables in a multiple integral uses the determinant as a volume, as in Section 7.8. N2 needs N1 Calculus as well as this book.

## A3 Groups

The invertible matrices of size $n$ form a group under the product, and so do the orthogonal matrices and the permutations. A3 starts from the eight symmetries of a square and goes on to subgroups, quotients, group actions and the theorems of Sylow. Its last chapter lists all groups with at most 15 elements and proves that the list is complete. You need Chapters 2 to 4, 6, 7 and 10 of this book: matrices and their products, subspaces, kernels and images, determinants, the sign of a permutation and orthogonal matrices. A3 needs F1 Proofs as well.

## D2 Combinatorics and D3 Graph Theory

Both books need D1 Discrete Mathematics as well as this book. D2 counts families of objects with a structure. The Lindström-Gessel-Viennot lemma of its Chapter 2 counts paths that do not cross by a determinant. The transfer matrix method of its Chapter 6 counts walks and tilings by the powers of a matrix, as Section 3.8 counts walks in a graph. From this book it uses Chapters 3, 4, 7 and 8: matrices and their powers, vector spaces, determinants with the sign of a permutation, and eigenvalues.

D3 proves the main theorems about graphs. Its Chapter 10 counts the spanning trees of a graph by a determinant of the Laplacian of Section 9.3, and bounds the chromatic number of a graph by its eigenvalues. Its Chapter 11 uses the eigenvalues of a symmetric matrix to prove the friendship theorem. From this book it uses Chapters 3, 7, 8 and 12 and Section 9.3: matrices and walks, determinants, eigenvalues, the spectral theorem for symmetric matrices and the Laplacian of a graph.

## F4 Formal Mathematics

The "In Lean" boxes of this book show what a statement looks like in the proof assistant Lean. F4 teaches you to write such proofs yourself, in Lean 4 with its library Mathlib. Its Part III is one chapter, Chapter 9, which formalizes Chapter 6 of this book in Lean, from the definitions to the rank-nullity theorem of Section 6.3 and its corollaries. It takes vector spaces, bases and dimension from Mathlib, so it uses Chapters 4 to 6 of this book. F4 needs F1 Proofs as well.

## Books after A2 and N2

Sections 2.7, 11.6 and 13.4 showed that a computer can lose digits when it solves a linear system. C1 Numerical Analysis studies the errors of the methods of computation. Its milestone is a pair of theorems of Dahlquist on the methods that solve differential equations step by step. C1 needs N2 and A2. C3 Numerical Linear Algebra continues Chapters 2, 3 and 10 to 13 of this book. It proves when the factorizations $LU$, $QR$ and the singular value decomposition are stable, finds eigenvalues of large matrices, and solves large systems by conjugate gradients. C3 starts from C1.

P2 Statistics uses Chapters 10 to 12 of this book: projections, least squares, the spectral theorem and positive definite matrices. Its chapters on regression and on the normal linear model give the line fits of Chapter 11 a measure of their error. N4 Ordinary Differential Equations starts from the matrix exponential of Chapter 9 and the Jordan form of A2. C4 Optimization solves least squares problems and uses positive definite matrices and the singular value decomposition. P2 needs P1 Probability, N2 and A2. N4 needs N2 and N3 Real Analysis as well as A2, and so does C4.

## Other books

Three textbooks at the level of this book are Strang's Introduction to Linear Algebra, Axler's Linear Algebra Done Right and Hefferon's Linear Algebra, which is free to read. Strang starts from vectors and matrices and works with numbers, as this book does. Axler starts from linear maps and keeps determinants until late. Halmos's Finite-Dimensional Vector Spaces is an older book in the style of A2. For computation, the books of Trefethen and Bau, of Golub and Van Loan and of Higham go further than Chapters 11 and 13. Horn and Johnson's Matrix Analysis collects the inequalities of eigenvalues and norms. Grcar's paper tells how elimination got the name of Gauss, and Hawkins tells the part of Cauchy in the history of the spectral theorem. The notes of each chapter name these and other books and papers.
