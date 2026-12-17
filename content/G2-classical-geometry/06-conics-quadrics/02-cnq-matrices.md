---
title: Conics as quadratic equations
---

Each curve of @sec:cnq-conics is the zero set of a polynomial of degree two in $x$ and $y$. We now take such polynomials as the main objects, and we attach a symmetric matrix to each.

::: definition def:cnq-conic-matrix (Conic and its matrix)
A **conic** is a polynomial
$$F(x, y) = a x^2 + 2b xy + c y^2 + 2d x + 2e y + f$$
with real coefficients and $(a, b, c) \ne (0, 0, 0)$, up to a nonzero factor: $F$ and $\mu F$ with $\mu \ne 0$ are the same conic. The points of the conic are the solutions of $F(x, y) = 0$. The matrix of the conic and its quadratic part are
$$\hat{A} = \begin{pmatrix} a & b & d \\ b & c & e \\ d & e & f \end{pmatrix}, \qquad A = \begin{pmatrix} a & b \\ b & c \end{pmatrix}.$$
:::

The factors $2$ in the definition make the entries of $\hat{A}$ the coefficients themselves. Write $x = (x, y)^T$, $k = (d, e)^T$ and $\hat{x} = (x, y, 1)^T$. Then
$$F(x) = x^T A x + 2 k^T x + f = \hat{x}^T \hat{A} \hat{x}.$$
So $F$ is the [[quadratic-form]] of $\hat{A}$ at the point $\hat{x}$. We take polynomials, and not sets of points, because different polynomials can have the same points. The conics $x^2 + y^2 + 1$ and $x^2 + 2y^2 + 1$ both have no real points, and $x^2$ has the same points as the line $x = 0$. The polynomial keeps the information that the set loses.

::: example ex:cnq-matrices (Matrices of the normal forms)
The ellipse $x^2/a^2 + y^2/b^2 = 1$ is the conic with matrix $\operatorname{diag}(1/a^2, 1/b^2, -1)$, and the hyperbola has the matrix $\operatorname{diag}(1/a^2, -1/b^2, -1)$. For the parabola $y^2 = 4px$, or $y^2 - 4px = 0$,
$$\hat{A} = \begin{pmatrix} 0 & 0 & -2p \\ 0 & 1 & 0 \\ -2p & 0 & 0 \end{pmatrix}, \qquad \det \hat{A} = -4p^2.$$
:::

## Change of coordinates

Let $x = P x' + t$ with an invertible $2$ by $2$ matrix $P$ and a vector $t$. In the coordinates $\hat{x}' = (x', y', 1)^T$ this is $\hat{x} = T \hat{x}'$ with
$$T = \begin{pmatrix} P & t \\ 0 & 1 \end{pmatrix}.$$
So $F(P x' + t) = \hat{x}'^T (T^T \hat{A} T) \hat{x}'$, and the new conic has the matrix $\hat{A}' = T^T \hat{A} T$. Its quadratic part is $A' = P^T A P$. Both matrices change to congruent matrices, in the sense of @def:form-congruent, and $\det \hat{A}' = (\det P)^2 \det \hat{A}$. When $P$ is orthogonal the map is an isometry, $\det P = \pm 1$, and $\det \hat{A}$ does not change.

## Degenerate conics

The conic $x^2 - y^2$ is the product $(x - y)(x + y)$, and its points form two lines. The conic $x^2 + y^2$ is the product $(x + iy)(x - iy)$ of two lines with complex coefficients, and its only real point is the origin.

::: definition def:cnq-degenerate (Degenerate conic)
A conic $F$ is a **degenerate conic** when $F = L M$ for two polynomials $L$ and $M$ of degree $1$ with complex coefficients. Otherwise $F$ is nondegenerate.
:::

::: proposition prop:cnq-degenerate-det (Degenerate conics and the determinant)
A conic is degenerate if and only if $\det \hat{A} = 0$.
:::

::: proof
Let $F = LM$ with $L = l_1 x + l_2 y + l_3$ and $M = m_1 x + m_2 y + m_3$. Put $\hat{l} = (l_1, l_2, l_3)^T$ and $\hat{m} = (m_1, m_2, m_3)^T$. Then $F = (\hat{l}^T \hat{x}) (\hat{m}^T \hat{x})$, and comparing the coefficients gives
$$\hat{A} = \tfrac12 \bigl( \hat{l} \hat{m}^T + \hat{m} \hat{l}^T \bigr).$$
This matrix has rank at most $2$, so $\det \hat{A} = 0$.

Conversely, let $\det \hat{A} = 0$. By the spectral theorem (@thm:spectral-real) there is an orthonormal basis $w_1, w_2, w_3$ of $\mathbb{R}^3$ with $\hat{A} = \lambda_1 w_1 w_1^T + \lambda_2 w_2 w_2^T + \lambda_3 w_3 w_3^T$, and one eigenvalue is $0$, say $\lambda_3$. With $u = w_1^T \hat{x}$ and $v = w_2^T \hat{x}$, which are polynomials of degree at most $1$, we get $F = \lambda_1 u^2 + \lambda_2 v^2$. If $\lambda_1 \ne 0$, pick a complex $\nu$ with $\nu^2 = -\lambda_2 / \lambda_1$; then $F = \lambda_1 (u - \nu v)(u + \nu v)$. If $\lambda_1 = 0$, then $F = \lambda_2 v \cdot v$. Neither factor is a constant, since the quadratic part of $F$ is not zero.
:::

::: example ex:cnq-two-lines (A pair of lines)
The conic $x^2 - xy - 2y^2 + x + 4y - 2$ has the matrix
$$\hat{A} = \begin{pmatrix} 1 & -1/2 & 1/2 \\ -1/2 & -2 & 2 \\ 1/2 & 2 & -2 \end{pmatrix}.$$
The third row is $-1$ times the second, so $\det \hat{A} = 0$ and the conic is degenerate. In fact it is $(x - 2y + 2)(x + y - 1)$, and its points are two lines that meet at $(0, 1)$.
:::

The degenerate conics with real points are a pair of crossing lines, a pair of parallel lines, a double line and a single point. They are the sections of a cone by a plane through the vertex, together with the parallel lines, which are the sections of a cylinder.

::: check chk:cnq-matrices
1. Write the matrix of the conic $x^2 + 4xy + y^2 - 2x + 6$.
2. Is the conic $x^2 - y^2 + 2y - 1$ degenerate? If so, find the lines.
3. Find the matrix of $x^2 + y^2 - 1$ after the translation $x = x' + 1$, $y = y'$, and compare the two determinants.
:::
