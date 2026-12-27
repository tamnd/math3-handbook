---
title: How to use this book
---

The two equations $x + y = 2$ and $x + (1 + 10^{-10})\,y = 2 + 10^{-10}$ have the solution $(1, 1)$. Change the second right side by $10^{-10}$, to $2$, and the solution is $(2, 0)$. The variance of the four numbers $10^8 + 4$, $10^8 + 7$, $10^8 + 13$ and $10^8 + 16$ is $30$. The formula that makes one pass over the data gives $29.33$ in double precision, and for the numbers $10^9 + 4$, $10^9 + 7$, $10^9 + 13$ and $10^9 + 16$ it gives $-170.67$, a negative variance. Gaussian elimination with partial pivoting, the method of every library, meets a matrix of order 60 whose entries are $1$, $0$ and $-1$ and whose condition number $\kappa_\infty$ is only $60$. Its factor $U$ has an entry equal to $2^{59}$, about $5.8 \cdot 10^{17}$, and the computed solution has no correct digit. A matrix of order 16 with ones above the diagonal has all its eigenvalues at $0$. Change one entry by $10^{-16}$, and the eigenvalues move to a circle of radius $0.1$. The matrix of the Laplace equation on a grid of 100 by 100 points has $10^8$ entries, and only $49\,600$ of them are not zero. This book explains each of these facts. It gives the methods that solve linear systems, least squares problems and eigenvalue problems in practice, with proofs of their accuracy and their cost. Its milestone is the theorem behind the speed of the method of conjugate gradients. For a symmetric positive definite matrix with condition number $\kappa$, put $\sigma = (\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$. After $k$ steps the error in the energy norm is at most $2\sigma^k$ times the first error, and Chebyshev polynomials give the exact best bound of this kind. @fig:c3-chapter-graph shows the five parts of the book and how they depend on each other.

::: figure fig:c3-chapter-graph {fig=c3-front-chapter-graph width=0.95}
The thirteen chapters of this book in five parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. A part also uses every part from which a path of arrows reaches it, so Part V uses Part II through Parts III and IV.
:::

## Why read it

A1 Linear Algebra solved linear systems by elimination, built the QR factorization and the singular value decomposition, and defined the condition number. A2 Advanced Linear Algebra proved the Schur form and the theorems of Gershgorin, Weyl and Bauer and Fike, and gave a first chapter on computation. C1 Numerical Analysis modelled the rounding error of a computer, proved that elimination with pivoting is backward stable in practice, and gave first versions of the iterative methods and of the QR algorithm. This book takes each of these methods to the form in which it is used. It proves the error bounds that the earlier books quoted. It treats the large sparse matrices that come from differential equations, networks and data, and it builds the methods of Krylov subspaces, which solve systems with millions of unknowns. Each method comes with a proof of its accuracy and its cost, with a run with real numbers that shows the proof at work, and with a program that you can run and change.

The book asks two questions about every algorithm. How large is the error of the computed answer, and is the problem or the algorithm to blame for it? And how fast does an iteration converge, and what in the matrix decides the speed? The first question leads to condition numbers and to backward error analysis, the second to polynomials that are small on the spectrum of the matrix.

When you finish the book, you can:

- compute and compare vector and matrix norms, find the normwise and componentwise condition numbers of a linear system, and find the distance of a matrix to the nearest singular matrix;
- prove error bounds for inner products, matrix products and triangular systems, and compute the normwise and componentwise backward errors of a computed solution;
- choose a pivoting strategy for LU, LDLᵀ and Cholesky factorizations, explain the growth factor, estimate a condition number cheaply, and refine a solution in mixed precision;
- prove that Householder QR is backward stable, explain why the classical Gram-Schmidt process loses orthogonality, and solve least squares problems that are ill conditioned or rank deficient;
- compute the singular value decomposition by the method of Golub, Kahan and Reinsch, and use the truncated SVD, Tikhonov regularization and total least squares;
- bound the change of eigenvalues, eigenvectors and invariant subspaces under a perturbation, and draw pseudospectra and fields of values;
- run the QR algorithm with Hessenberg reduction, Francis double shifts and deflation, and the divide and conquer method for symmetric tridiagonal matrices;
- store a sparse matrix, read its graph, predict the fill of a Cholesky factor from the elimination tree, and order the unknowns to reduce the fill;
- prove Young's theorem on successive over-relaxation and the convergence of regular splittings of M-matrices;
- find a few eigenvalues of a large matrix by the Lanczos and Arnoldi processes, and say what happens to them in floating point;
- solve nonsymmetric systems by GMRES and its relatives, and bound their convergence by the eigenvalues, the field of values or the pseudospectra;
- prove the Chebyshev bound for conjugate gradients with its best constant, and explain why the method is often faster than the bound;
- choose and analyse a preconditioner: diagonal scaling, incomplete factorizations, SSOR, sparse approximate inverses, and block preconditioners for saddle point systems.

## Who this book is for

The book is for students in the third year of university who have finished C1 Numerical Analysis, and so N1 Calculus, N2 Multivariable Calculus, A1 Linear Algebra, A2 Advanced Linear Algebra and F1 Proofs. It is also for engineers, scientists and programmers who call LAPACK, a sparse solver or an eigenvalue package. They can learn what the program computes, how accurate the answer is, and why it sometimes fails. C5 Data Analysis, C6 Signal Processing, C10 Numerical PDE and C26 Randomized Numerical Linear Algebra start from this book.

You need C1, and through it N1, N2, A1, A2 and F1. This book uses some chapters of them most. From C1 it uses Chapter 1 on floating point arithmetic and conditioning, Chapter 4 on Chebyshev polynomials, and Chapters 7 to 9 on direct methods, iterative methods and eigenvalues. From A1 it uses Chapters 2 and 3 on elimination and the LU factorization, and Chapters 10 to 13 on orthogonality, least squares, symmetric matrices and the singular value decomposition. From A2 it uses Chapter 9 on the Schur form, Chapter 13 on norms of matrices, the spectral radius and eigenvalue bounds, and Chapter 14 on the first numerical linear algebra. From N2 it uses Chapter 1 on norms. Many readers have also read D1 Discrete Mathematics and N3 Real Analysis, or read C4 Optimization at the same time. This book does not need them, but it says where they meet it. Take the test @sec:c3-are-you-ready first. It takes about 45 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a small computation that you can follow by hand or with a short program: a 2 by 2 system, a reflection in the plane, a sparse matrix of a small grid. Then it gives definitions, algorithms, theorems with full proofs, and more examples. A long proof starts with its plan in numbered steps. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each algorithm is written in pseudocode and as a program in the language Go. The programs are in the folder `examples/C3` of the source of the book. Each package has tests that check the programs against exact answers, against each other and against the error bounds of the theorems. Every number in the text of a chapter comes from these programs or is exact and checked by a test. The programs use only the standard library of Go, so you need nothing else to run them.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics and in software, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Exercises marked (Compute) ask you to run a program of the chapter, change it, and explain what you see. Every exercise has a solution or a hint at the end of its chapter.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Each chapter has one exercise in Lean, a computer program that checks every step of a proof. F1 teaches how to read Lean, from Section 1.6 on. The Lean library Mathlib has norms of matrices, the Schur complement, the Cholesky factorization, Gershgorin's theorem, the spectral theorem, singular values and Chebyshev polynomials. It has no model of floating point arithmetic and no algorithms such as Householder QR, the QR algorithm or conjugate gradients, so many theorems on them have no Lean proof yet.

## How to read

An algorithm of numerical linear algebra has three parts to understand: what it computes, how large its error is, and what it costs. Before you read a proof, run the algorithm on the small example of the section, and watch the numbers. For a factorization, check the product of the factors against the matrix. For an iteration, watch the norm of the residual from step to step, and compare the rate with the one that the theorem predicts. After you read a proof, close the book and write the proof again in your own words.

Then run the Go program, and compare what it measures with what the theorem says. Most figures of this book are plots of real runs. Some show errors and residuals on a logarithmic scale, with the bound of the theorem drawn next to them. Spy plots show where the nonzero entries of a matrix are, and pictures in the plane show reflections, rotations, ellipses and the regions that hold the eigenvalues. An error bound is often far above the measured error. The text says why, and the exercises ask you to find the cases where the bound is reached.

## Notation

The book writes $\operatorname{fl}(x)$ for the floating point number nearest to $x$, $u$ for the unit roundoff, which is $2^{-53}$ in double precision, and $\gamma_n = nu/(1 - nu)$, as in C1. $\lVert x \rVert_p$ is the $p$-norm of a vector and $\lVert A \rVert_p$ is the operator norm of a matrix that it gives. $\lVert A \rVert_F$ is the Frobenius norm, and $\lVert x \rVert_A = (x^{\mathsf{T}} A x)^{1/2}$ is the energy norm of a symmetric positive definite matrix $A$. $\kappa(A) = \lVert A \rVert \lVert A^{-1} \rVert$ is the condition number, as in A1, with a subscript for the norm when it matters, as $\kappa_2(A)$. $\lvert A \rvert$ is the matrix of the absolute values of the entries of $A$, and an inequality between matrices, as $\lvert E \rvert \le \varepsilon \lvert A \rvert$, holds entry by entry. $\operatorname{cond}(A) = \lVert \lvert A^{-1} \rvert \lvert A \rvert \rVert_\infty$ is Skeel's condition number. $\sigma_1 \ge \sigma_2 \ge \dots$ are the singular values of a matrix, and $\sigma_{\min}(A)$ is the smallest one. $\Lambda(A)$ is the set of eigenvalues, $\rho(A)$ the spectral radius, $\Lambda_\varepsilon(A)$ the $\varepsilon$-pseudospectrum and $W(A)$ the field of values. $\mathcal{K}_k(A, b)$ is the Krylov subspace spanned by $b, Ab, \dots, A^{k-1} b$, as in A2. $H_k$ is the Hessenberg matrix of the Arnoldi process, $\widetilde{H}_k$ the same matrix with one more row, and $\theta_1, \dots, \theta_k$ are Ritz values.

Some symbols have a meaning in this book that differs from their meaning in other books of the series. In Chapters 10 and 11, $T_k$ is the tridiagonal matrix of the Lanczos process. In Chapters 9 and 12, as in C1, $T_k$ is the Chebyshev polynomial of degree $k$. The two meanings never meet in one chapter. The letter $\sigma$ is a singular value in Chapters 1 to 5, and in Chapters 9, 12 and 13 it is the rate $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$; each chapter says which. Vectors are lower case and matrices capital letters, and the book does not write vectors in bold. Pseudocode indexes arrays from 1, and the Go programs index them from 0. All computations are in IEEE double precision unless a section says otherwise. A reference such as "C1, Section 7.3" points to a section of C1.

## The five parts

Part I, Chapters 1 and 2, gives the two tools of the book. Chapter 1 measures vectors and matrices with norms and defines the condition of a problem, normwise and entry by entry. Chapter 2 models floating point arithmetic in several precisions, defines backward stability, and proves the error bounds of products and triangular systems on which every later proof of stability rests. Part II, Chapters 3 to 5, gives the three factorizations of dense matrices. They are LU and Cholesky with pivoting, QR by reflections and rotations with least squares, and the singular value decomposition with its uses for problems of low rank and for ill-posed problems. Part III, Chapters 6 and 7, is about eigenvalues. Chapter 6 bounds how far eigenvalues and invariant subspaces move when the matrix moves, and Chapter 7 builds the QR algorithm as it runs in LAPACK. Part IV, Chapters 8 and 9, turns to sparse matrices: their storage and their graphs, orderings that keep the factors sparse, and the classical iterations with Young's theory. Part V, Chapters 10 to 13, builds the methods of Krylov subspaces. They are the Arnoldi and Lanczos processes for eigenvalues, GMRES and its relatives for nonsymmetric systems, and conjugate gradients with the milestone. Preconditioners make all of them fast.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core, for every reader: Chapters 1 to 4.
- Dense eigenvalue problems: Chapters 1, 2, 5, 6 and 7.
- Sparse and iterative methods: Chapter 1, then Chapters 8 to 13.
- The path to C10 Numerical PDE: Chapters 1, 3, 8, 9, 12 and 13.
- The path to C5 Data Analysis and C26 Randomized Numerical Linear Algebra: Chapters 1, 2, 4, 5, 6 and 10.
- For scientists and engineers: Chapters 1, 3, 4, 5, 8, 11, 12 and 13, with every (Compute) exercise.
- A course of one semester: Chapters 1 to 5, 7 and 12.
