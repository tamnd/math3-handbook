---
title: Positive semidefinite matrices and the Loewner order
---

For real numbers, $0 \le a \le b$ gives $a^2 \le b^2$. For positive semidefinite matrices this rule fails, although the square root still keeps the order. To see the order, we draw each positive semidefinite $2 \times 2$ matrix $M$ as the image of the unit disc under $M^{1/2}$. Then $A \preceq B$ means that the set of $A$ lies inside the set of $B$. @fig:psdm-opening shows a pair $A \preceq B$ whose squares are not in order.

::: figure fig:psdm-opening {fig=a17-psdm-opening width=0.95}
Each matrix $M$ is drawn as the set $E(M) = \{M^{1/2}u : \lvert u \rvert \le 1\}$, the image of the unit disc under $M^{1/2}$. On the left, $A = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ is singular, so $E(A)$ is a segment, and it lies inside the ellipse $E(B)$ of $B = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$. This shows $A \preceq B$. On the right, the segment $E(A^2)$ leaves the ellipse $E(B^2)$ at both ends, so $A^2 \preceq B^2$ fails.
:::

The chapter asks which operations respect the order, and it builds the tools for the answers. Section 7.1 gives the example and the basic facts. Section 7.2 tests a block matrix by its Schur complement, and Section 7.3 proves that the inverse reverses the order and that $t \mapsto t^r$ keeps it for $0 \le r \le 1$. Section 7.4 multiplies matrices entry by entry, and Section 7.5 proves the classical inequalities for determinants. Section 7.6 builds positive semidefinite matrices from functions and from distances. Section 7.7 defines the geometric mean and the parallel sum of two matrices, and Section 7.8 studies the linear maps that keep positivity.

## Goals

After this chapter you can:

- decide if a block matrix is positive semidefinite with its Schur complement, also when its corners are singular;
- prove order relations with congruences, inverses and the powers $A^r$ for $0 \le r \le 1$, and find counterexamples for $r > 1$;
- use the Schur product theorem and the inequalities of Fischer, Hadamard, Oppenheim and Minkowski;
- test a matrix of distances for points of a Euclidean space with conditionally negative definite matrices;
- compute the geometric mean and the parallel sum of two positive definite matrices, and compare the harmonic, geometric and arithmetic means;
- decide if a linear map between matrix spaces is positive or completely positive with its Choi matrix.

## Prerequisites

From A1 you need [[positive-definite|positive definite]] and [[positive-semidefinite|positive semidefinite]] matrices (@def:positive-definite, @def:positive-semidefinite). You also need the spectral theorem for real symmetric matrices (@thm:spectral-real), the tests of definiteness for them (@thm:positive-definite-tests) and the Cholesky factorization (@thm:cholesky). From A2 you need positive operators and their [[operator-square-root|square roots]] (@def:spec-positive-operator, @thm:spec-square-root), the complex spectral theorem (@thm:spec-complex) and commuting normal operators (@thm:spec-commuting). You also need the [[kronecker-product|Kronecker product]] and its rules (@def:tp-kronecker, @prop:tp-kronecker-rules), Sylvester's law of inertia (@thm:form-hermitian-inertia) and the determinant of a block triangular matrix (@lem:inv-block-det). The norms come from A2 too: the operator norm (@def:man-operator-norm, @prop:man-norm-formulas) and the bound of the spectral radius by the norm (@prop:man-rho-norm). From N1 you need the theorem of Bolzano and Weierstrass (@thm:bolzano-weierstrass) and Jensen's inequality (@prop:jensen-finite). One exercise uses [[euler-phi|Euler's phi function]] (@def:euler-phi).

From Chapter 2 you need the order $A \preceq B$ and its effect on the eigenvalues (@prop:wmin-monotone).

Sections 7.1 to 7.5 are the core, and Chapter 8 rests on Sections 7.2, 7.3, 7.4 and 7.7. Section 7.6 needs only Section 7.4, and Section 7.8 needs only Section 7.2, besides Section 7.1. On a first reading you can skip the stated theorem of Schoenberg at the end of Section 7.4, since no proof uses it.
