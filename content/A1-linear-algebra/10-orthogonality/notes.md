---
title: Notes
---

## History

The method of @sec:gram-schmidt is older than its name. Pierre-Simon Laplace used a form of it in 1820, in a treatise on probability, to separate the effects of several unknowns in a problem of least squares. In modern terms his steps are close to those of the modified process [@leon2013]. Jørgen Pedersen Gram, a Danish actuary, met the problem in the fitting of series to data. In a thesis of 1879, printed in German in 1883 [@gram1883], he built functions that are orthogonal for a sum or an integral, one at a time, and expanded a function in them. Erhard Schmidt gave the process its modern form in 1907 [@schmidt1907], for functions with the inner product $\int f g$, as one step in his work on integral equations. Schmidt himself wrote that the procedure was in essence that of Gram. The name "Gram-Schmidt" came later, and the matrix form $A = QR$ came with computers.

The abstract inner product space came from the study of functions. David Hilbert worked with infinite sequences whose squares have a finite sum, and Schmidt and Frigyes Riesz described the space of these sequences in the language of geometry, with lengths, angles and projections. The axioms of @def:inner-product were set down for spaces of any dimension in the 1920s and 1930s, by John von Neumann among others.

Alston Householder introduced his reflections for the factorization of matrices in 1958 [@householder1958]. He showed that a sequence of reflections reduces a matrix to triangular form, and he compared the cost and the accuracy with other methods. Wallace Givens had used plane rotations for the same purpose a few years before. The Householder method became the standard way to compute $A = QR$, and through it to solve problems of least squares, after Gene Golub used it for this purpose in 1965. That the modified Gram-Schmidt process is accurate enough for least squares, although its $Q$ is not orthogonal to the last digits, was proved by Åke Björck in 1967 [@leon2013].

## Where it goes

Chapter 11 projects a vector $\mathbf{b}$ that is not in $C(A)$ onto $C(A)$, and so finds the best solution of a system $A\mathbf{x} = \mathbf{b}$ that has no solution. The normal equations and the factorization $A = QR$ of this chapter are the two ways to compute it, and the loss of accuracy of @fig:loss-of-orthogonality returns there as the difference between them. Chapter 11 also projects functions onto polynomials and onto trigonometric sums, with the orthogonal functions of @ex:orth-orthonormal-lists.

Chapter 12 proves that each symmetric matrix $S$ has an orthonormal basis of eigenvectors, so that $S = Q\Lambda Q^{\mathsf T}$ with an orthogonal $Q$. The proof uses orthogonal complements. Chapter 13 finds, for each matrix $A$, orthonormal bases of the row space and of the column space that $A$ matches up, which is the singular value decomposition. In numerical linear algebra, the QR algorithm for eigenvalues repeats the factorization $A = QR$ and the product $RQ$ many times. A2 studies inner products over the complex numbers, where $\langle \mathbf{u}, \mathbf{v} \rangle$ and $\langle \mathbf{v}, \mathbf{u} \rangle$ are conjugate. In spaces of infinite dimension, such as the space of square-integrable functions, the projection onto a closed subspace is the base of Fourier analysis and of quantum mechanics.

## Other books

[@axler2024, Chapter 6] develops inner product spaces, orthonormal bases, Gram-Schmidt, orthogonal complements and the minimization problem in the abstract setting of this chapter, with complex scalars from the start. [@strang2023, Chapter 4] treats orthogonality of the four subspaces, projections, least squares and Gram-Schmidt with many pictures and examples in $\mathbb{R}^n$. [@trefethenbau1997, Lectures 7 to 10] gives the QR factorization, Gram-Schmidt, its modified form and Householder triangularization from the point of view of computation, with the operation counts. [@higham2002, Chapter 19] proves the error bounds for Householder QR and for modified Gram-Schmidt. [@gallier2011, Chapter 8] proves that each orthogonal map is a product of reflections, the theorem of @exr:orth-cartan-dieudonne.
