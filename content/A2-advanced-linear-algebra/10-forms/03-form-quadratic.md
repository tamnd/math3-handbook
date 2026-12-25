---
title: Quadratic forms over a field
---

## Quadratic forms and polarization

In A1 a quadratic form was a function $x^{\mathsf T}Ax$ on $\mathbb{R}^n$. Over a general field we define it without a matrix, by two of its properties.

::: definition def:form-quadratic-field (Quadratic form over a field)
A **quadratic form over a field** $F$, on a vector space $V$ over $F$, is a map $Q : V \to F$ such that $Q(av) = a^2Q(v)$ for every $a$ in $F$ and $v$ in $V$, and such that
$$ B_Q(u, v) = Q(u + v) - Q(u) - Q(v) $$
is a bilinear form. Two quadratic forms $Q$ and $Q'$ on $F^n$ are [equivalent quadratic forms]{.idx} when $Q'(x) = Q(Px)$ for an invertible matrix $P$.
:::

::: lean def:form-quadratic-field
:::

The form $B_Q$ is symmetric. In coordinates a quadratic form is a homogeneous polynomial of degree 2, $Q(x) = \sum_{i \le j} c_{ij}x_ix_j$ (@exr:form-quadratic-polynomial). Each symmetric bilinear form $B$ gives the quadratic form $Q(v) = B(v, v)$, and then $B_Q = 2B$. When we can divide by 2, this goes both ways.

::: theorem thm:form-polarization (Polarization)
Let $1 + 1 \neq 0$ in $F$. The maps $B \mapsto Q$ with $Q(v) = B(v, v)$ and $Q \mapsto B$ with
$$ B(u, v) = \tfrac12\left(Q(u + v) - Q(u) - Q(v)\right) $$ {#eq:form-polarization}
are inverse bijections between the symmetric bilinear forms and the quadratic forms on $V$.
:::

::: proof
If $Q(v) = B(v, v)$ with $B$ symmetric, then $Q(u + v) - Q(u) - Q(v) = B(u, v) + B(v, u) = 2B(u, v)$, so @eq:form-polarization gives $B$ back. Conversely, let $Q$ be a quadratic form and $B = \frac12B_Q$. Then $B$ is bilinear and symmetric, and $B(v, v) = \frac12(Q(2v) - 2Q(v)) = \frac12(4Q(v) - 2Q(v)) = Q(v)$.
:::

::: lean thm:form-polarization
:::

In matrices the polynomial $\sum_{i \le j} c_{ij}x_ix_j$ goes to the symmetric matrix with the diagonal entries $c_{ii}$ and the entries $c_{ij}/2$ off the diagonal. So $x_1^2 + 6x_1x_2 + 5x_2^2$ has the matrix $\begin{pmatrix} 1 & 3 \\ 3 & 5 \end{pmatrix}$. Two quadratic forms are equivalent exactly when their matrices are congruent, and @thm:form-orthogonal-basis says that every quadratic form is equivalent to a [diagonal form]{.idx} $d_1x_1^2 + \dots + d_nx_n^2$. The real case was the method of Lagrange: complete the square, one variable at a time.

In characteristic 2 polarization fails. Over $\mathbb{F}_2$ the form $Q(x) = x_1x_2$ is not $B(x, x)$ for any symmetric $B$, because $B(x, x) = a_{11}x_1^2 + a_{22}x_2^2$ when $1 + 1 = 0$. So in characteristic 2 a quadratic form carries more information than its bilinear form $B_Q$, and the theory there is different. From now on we assume $1 + 1 \neq 0$.

## The answer depends on the field

When are two diagonal forms equivalent? Multiplying $x_k$ by a nonzero $c$ multiplies $d_k$ by $c^2$. So only the class of $d_k$ modulo the nonzero squares matters, and the answer depends on which numbers are squares in $F$.

- Over $\mathbb{C}$ every number is a square, and the rank is the only invariant, as @sec:form-orthogonal-bases showed.
- Over $\mathbb{R}$ the squares are the numbers at least 0, and each $d_k$ can be made $1$, $-1$ or $0$. @sec:form-inertia counts the signs.
- Over $\mathbb{Q}$ there are many classes. For example $x^2 + y^2$ and $x^2 + 3y^2$ are not equivalent, because the determinants 1 and 3 differ by a factor that is not the square of a fraction. But $2x^2 + 2y^2$ is equivalent to $x^2 + y^2$, since $2x^2 + 2y^2 = (x + y)^2 + (x - y)^2$.
- Over $\mathbb{F}_p$ with $p$ odd, half of the nonzero numbers are squares. Every number is a sum of two squares (@exr:form-two-squares), and a nondegenerate form is equivalent to $x_1^2 + \dots + x_{n-1}^2 + dx_n^2$, where $d$ is 1 or a fixed number that is not a square [@serre1973]. So there are two classes for each rank.

@fig:form-finite-conic shows a quadratic form over a finite field.

::: figure fig:form-finite-conic {fig=a2-form-finite-conic width=0.95}
The points of $x^2 + y^2 = 1$ in the plane $\mathbb{F}_p^2$, for $p = 11$ (left) and $p = 13$ (right), as coloured dots in the $p \times p$ grid. Each "circle" has 12 points: $p + 1$ when $p$ leaves the remainder 3 on division by 4, and $p - 1$ when it leaves 1. In the second case $-1 = 5^2$ is a square, and the two isotropic lines $y = 5x$ and $y = -5x$ (grey) meet the curve nowhere. They are the two directions that the curve loses.
:::

::: check chk:form-quadratic
Write the symmetric matrix of $Q(x) = 3x_1^2 - 4x_1x_2 + x_2x_3$ over $\mathbb{Q}$, and use @eq:form-polarization to find $B(e_1, e_2)$.
:::
