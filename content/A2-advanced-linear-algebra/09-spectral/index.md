---
title: Normal operators and the spectral theorem
---

The two matrices of @fig:spec-opening have the same eigenvalues, 1 and 3, and both are diagonalizable. But they act on the plane in different ways. The eigenvectors of $N$ are orthogonal, and they are the axes of the ellipse that $N$ makes from the unit circle. The eigenvectors of $M$ meet at 45 degrees, and the axes of its ellipse lie on neither of them.

::: figure fig:spec-opening {fig=a2-spec-opening width=0.95}
The unit circle (grey) and its image (coloured) under two matrices with the eigenvalues 1 and 3. The dashed lines are the eigenlines. Left: $N$ is symmetric, its eigenlines are orthogonal and they are the axes of the ellipse. Right: the eigenlines of $M$ meet at 45 degrees, and the ellipse is tilted away from both.
:::

A1 proved that a real matrix has an orthonormal basis of eigenvectors exactly when it is symmetric. Over $\mathbb{C}$ the answer is larger. A complex operator has an orthonormal basis of eigenvectors exactly when it commutes with its adjoint, $T^*T = TT^*$. Such an operator is normal. Self-adjoint, skew-adjoint and unitary operators are normal, so one theorem covers all three. The route goes through Schur's theorem, which puts every complex operator in triangular form in an orthonormal basis.

The second half of the chapter builds on the spectral theorem. Positive operators have unique positive square roots. Every operator is a unitary operator times a positive one, as $z = e^{i\theta}r$ for a complex number. This polar decomposition gives the singular value decomposition of A1 in a form free of coordinates.

## Goals

After this chapter you can:

- put a complex matrix in Schur form with a unitary matrix;
- test an operator for being normal, and use the norm test $\lVert Tv \rVert = \lVert T^*v \rVert$;
- state and prove the complex spectral theorem, and diagonalize a normal matrix by a unitary matrix;
- find the real normal form of a real normal operator;
- diagonalize a commuting family of normal operators with one orthonormal basis;
- find the positive square root of a positive operator;
- find the polar decomposition and the singular value decomposition of an operator, and compute the unitary factor by Newton's method.

## Prerequisites

From A1 you need the [[spectral-decomposition|spectral theorem]] for symmetric matrices, [[positive-semidefinite|positive semidefinite]] matrices and the [[svd|singular value decomposition]]. From this book you need Chapter 8 (adjoints, unitary and self-adjoint operators, the Cartesian decomposition), triangularization (@thm:inv-triangularization) and commuting operators (@thm:inv-simultaneous-diagonal) from Chapter 4.
