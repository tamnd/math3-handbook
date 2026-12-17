---
title: Conics as quadratic equations
---

Each conic of @sec:cnq-conics is the zero set of a polynomial of degree $2$, for example $x^2/a^2 + y^2/b^2 - 1$. We now start from the polynomial. A real polynomial of degree $2$ in $x = (x_1, x_2)$ has the form
$$ q(x) = a_{11} x_1^2 + 2 a_{12} x_1 x_2 + a_{22} x_2^2 + 2 b_1 x_1 + 2 b_2 x_2 + c = x^{\mathsf T} A x + 2 b^{\mathsf T} x + c , $$
with the symmetric matrix $A = (a_{ij}) \ne 0$, the vector $b = (b_1, b_2)$ and the number $c$. The factors $2$ make the formulas below shorter. The quadratic part $x^{\mathsf T} A x$ is a [[quadratic-form|quadratic form]] in the sense of @def:quadratic-form.

In this chapter a conic is such a polynomial $q$ up to a nonzero factor: $q$ and $\lambda q$ give the same conic. The set $Z(q) = \{x \in \mathbb{R}^2 : q(x) = 0\}$ is the set of its points. Two conics can have the same set of points. The polynomials $x_1^2 + x_2^2 + 1$ and $x_1^2 + 1$ both have the empty set of points, but they are different conics. Over $\mathbb{C}$ their sets of points differ.

## The matrix of a conic

Add a third coordinate $1$ to the point $x$, and write $\hat x = (x_1, x_2, 1)$, as for the affine matrices of @sec:graphics.

::: definition def:cnq-conic-matrix (Matrix of a conic)
The **matrix of the conic** $q(x) = x^{\mathsf T} A x + 2 b^{\mathsf T} x + c$ is the symmetric $3 \times 3$ matrix
$$ \hat A = \begin{pmatrix} A & b \\ b^{\mathsf T} & c \end{pmatrix} = \begin{pmatrix} a_{11} & a_{12} & b_1 \\ a_{12} & a_{22} & b_2 \\ b_1 & b_2 & c \end{pmatrix} . $$
:::

Multiply out to check that $q(x) = \hat x^{\mathsf T} \hat A \hat x$. So $q$ is the restriction of the quadratic form of $\hat A$ on $\mathbb{R}^3$ to the plane $x_3 = 1$. Chapter 9 uses the whole form, and gets the projective conics of @def:pmap-projective-conic.

::: example ex:cnq-matrix (A matrix)
The conic $q = x^2 - xy - 2y^2 + x + 4y - 2$ has
$$ A = \begin{pmatrix} 1 & -1/2 \\ -1/2 & -2 \end{pmatrix} , \qquad \hat A = \begin{pmatrix} 1 & -1/2 & 1/2 \\ -1/2 & -2 & 2 \\ 1/2 & 2 & -2 \end{pmatrix} . $$
Here $\det A = -9/4$ and $\det \hat A = 0$. Indeed $q = (x - 2y + 2)(x + y - 1)$, so $Z(q)$ is a pair of lines that cross at $(0, 1)$. The vector $(0, 1, 1)$ lies in the null space of $\hat A$.
:::

## Changes of coordinates

Let $x = M x' + t$ be an affine map with an invertible matrix $M$. In the coordinates with $1$ added, it is $\hat x = \hat M \hat x'$ with
$$ \hat M = \begin{pmatrix} M & t \\ 0 & 1 \end{pmatrix} . $$
So $q(M x' + t) = \hat x'^{\mathsf T} (\hat M^{\mathsf T} \hat A \hat M) \hat x'$. In the new coordinates the conic has the matrix
$$ \hat A' = \hat M^{\mathsf T} \hat A \hat M , \qquad \text{with the quadratic part} \qquad A' = M^{\mathsf T} A M . $$ {#eq:cnq-change}
The new matrices are congruent to the old ones (@def:form-congruent). By Sylvester's law of inertia (@thm:form-sylvester), $A'$ has the signature of $A$, and $\hat A'$ has the signature of $\hat A$. The determinants change by a positive factor: $\det \hat A' = (\det M)^2 \det \hat A$ and $\det A' = (\det M)^2 \det A$. Replacing $q$ by $\lambda q$ multiplies the determinants by $\lambda^3$ and $\lambda^2$. If $\lambda < 0$, it swaps the two numbers of each signature.

A translation $x = x' + t$ changes the linear part to $A t + b$ and the constant to $q(t)$. If $A$ is invertible, the point $t = -A^{-1} b$ removes the linear part. It is the centre of the conic, and $q(t + x') = x'^{\mathsf T} A x' + q(t)$. If $\det A = 0$, there may be no centre: the parabola $x_1^2 - x_2$ has none.

## Degenerate conics

::: definition def:cnq-degenerate (Degenerate conic)
A conic $q$ is a **degenerate conic** if $q = \ell_1 \ell_2$ for two polynomials $\ell_1$, $\ell_2$ of degree $1$ with complex coefficients. Otherwise $q$ is nondegenerate.
:::

The degenerate conics include two crossing lines $x^2 - y^2 = (x - y)(x + y)$, two parallel lines $x^2 - 1$ and the double line $x^2$. They also include $x^2 + y^2 = (x + iy)(x - iy)$, with the single real point $0$, and $x^2 + 1 = (x + i)(x - i)$, with no real point.

::: proposition prop:cnq-degenerate-det (Degenerate conics and the determinant)
A conic $q$ is degenerate if and only if $\det \hat A = 0$.
:::

::: proof
Let $q = \ell_1 \ell_2$, with $\ell_k(x) = u_k^{\mathsf T} \hat x$ for vectors $u_k \in \mathbb{C}^3$. Then
$$ q(x) = \hat x^{\mathsf T} u_1 u_2^{\mathsf T} \hat x = \hat x^{\mathsf T} \tfrac12 (u_1 u_2^{\mathsf T} + u_2 u_1^{\mathsf T}) \hat x . $$
A symmetric matrix that gives $q$ in this way is $\hat A$, since the entries of $\hat A$ are the coefficients of $q$. So $\hat A = \frac12 (u_1 u_2^{\mathsf T} + u_2 u_1^{\mathsf T})$ has rank at most $2$, and $\det \hat A = 0$.

Conversely, let $\hat A w = 0$ for a real vector $w \ne 0$. If $w_3 \ne 0$, scale $w$ to $w = (p, 1)$, and use the translation $x = p + x'$. Its matrix $\hat M$ has the last column $w$, so the last column of $\hat A' = \hat M^{\mathsf T} \hat A \hat M$ is $\hat M^{\mathsf T} \hat A w = 0$. Hence $q(p + x') = x'^{\mathsf T} A x'$, a quadratic form $\alpha x_1'^2 + 2 \beta x_1' x_2' + \gamma x_2'^2$. If $\alpha \ne 0$, it is $\alpha (x_1' - r_1 x_2')(x_1' - r_2 x_2')$, where $r_1$, $r_2$ are the complex roots of $\alpha r^2 + 2 \beta r + \gamma$. If $\alpha = 0$, it is $x_2' (2 \beta x_1' + \gamma x_2')$.

If $w_3 = 0$, then $w = (v, 0)$ with $v \ne 0$, $A v = 0$ and $b^{\mathsf T} v = 0$. Choose an invertible $M$ with the second column $v$, and use $x = M x'$. Now the second row and column of $\hat A'$ are zero, so $q$ does not depend on $x_2'$. It is a polynomial $\alpha x_1'^2 + 2 \beta x_1' + \gamma$ in one variable, with $\alpha \ne 0$ since $A' \ne 0$. Over $\mathbb{C}$ it is $\alpha (x_1' - r_1)(x_1' - r_2)$. In both cases $q$ is a product of two factors of degree $1$, and the change of coordinates keeps this.
:::

The proof shows more. In the first case $Z(q)$ is two real lines through $p$, one line through $p$, or the point $p$ alone, as the discriminant $\beta^2 - \alpha\gamma$ is positive, zero or negative. In the second case $Z(q)$ is two parallel lines, one line, or empty. So the real points of a degenerate conic lie on at most two real lines.

::: check chk:cnq-matrices
1. Write the matrix $\hat A$ of the conic $2xy - 4x + 6y - 1$.
2. Is the conic $x^2 + 4xy + 4y^2 - 1$ degenerate? Describe its points.
3. A translation sends $x$ to $x + t$. How does $\det \hat A$ change?
:::
