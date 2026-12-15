---
title: Notes
---

## History

Issai Schur proved the triangular form in 1909 [@schur1909], and used it to bound the sum of the squares of the eigenvalues, as in @exr:spec-schur-inequality. Otto Toeplitz [@toeplitz1918] defined normal bilinear forms in 1918 and showed that they are the ones with an orthonormal basis of eigenvectors. Léon Autonne [@autonne1902] wrote an invertible real matrix as an orthogonal matrix times a positive symmetric matrix in 1902, and the complex case followed in the next decades. Francis Murnaghan and Aurel Wintner [@murnaghan1931] proved the real form of the Schur theorem in 1931, which contains @cor:spec-real-normal-form.

John von Neumann [@vonneumann1932] carried the spectral theorem to operators on infinite-dimensional spaces in his book on quantum mechanics. There the self-adjoint operators are the observables and the positive operators of trace 1 are the states. Nicholas Higham [@higham1986] made the Newton iteration for the polar factor a standard method in 1986, with the scaling that removes its slow start.

## Where it goes

Chapter 10 drops the positivity of the inner product and studies symmetric bilinear forms. Sylvester's law of inertia counts their positive and negative directions, and the spectral theorem gives one way to find them. In P1 the square root of a covariance matrix turns independent standard normal samples into correlated ones. In C4 the Hessian at a critical point is a self-adjoint operator, and its eigenvalues decide the type of the point. In N7 the spectral theorem holds for compact self-adjoint operators on Hilbert space, with a sequence of eigenvalues that tends to 0.

## Other books

Axler [@axler2024] proves the spectral theorems with Schur's theorem as here, and also treats the polar decomposition and the SVD of an operator. Halmos [@halmos1958] gives the view without coordinates. Horn and Johnson [@hornjohnson2013] collect the matrix facts, with many tests for normal matrices. Golub and Van Loan [@golubvanloan2013] and Higham [@higham2002] cover the QR algorithm, the Jacobi method and the computation of the polar decomposition.
