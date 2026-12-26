---
title: Quadratic forms and principal axes
---

An expression such as $5x^2 + 4xy + 2y^2$ has only terms of degree 2. It is the product $\mathbf{x}^{\mathsf T}A\mathbf{x}$ for a symmetric matrix:
$$ \begin{bmatrix} x & y \end{bmatrix} \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = 5x^2 + 2xy + 2yx + 2y^2 = 5x^2 + 4xy + 2y^2 . $$
The coefficient 4 of $xy$ is split into two halves, one in position $(1, 2)$ and one in position $(2, 1)$.

::: definition def:quadratic-form (Quadratic form)
A **quadratic form** on $\mathbb{R}^n$ is a function
$$ q(\mathbf{x}) = \mathbf{x}^{\mathsf T}A\mathbf{x} = \sum_{i=1}^n \sum_{j=1}^n a_{ij}x_ix_j $$
with a symmetric $n \times n$ matrix $A$, the matrix of the form.
:::

::: lean def:quadratic-form
:::

Every polynomial in $x_1, \dots, x_n$ with only terms of degree 2 is a quadratic form in exactly one way. The coefficient of $x_i^2$ goes to $a_{ii}$, and the coefficient of $x_ix_j$ for $i \neq j$ is split equally between $a_{ij}$ and $a_{ji}$. A matrix that is not symmetric also gives a quadratic form, but $\mathbf{x}^{\mathsf T}B\mathbf{x} = \mathbf{x}^{\mathsf T}\tfrac12(B + B^{\mathsf T})\mathbf{x}$, so only the symmetric part of $B$ counts. That is why the definition asks for a symmetric matrix.

In physics, $\tfrac12\mathbf{x}^{\mathsf T}A\mathbf{x}$ is often an energy, for example the energy stored in springs when the masses move by $\mathbf{x}$. In this book we call $\mathbf{x}^{\mathsf T}A\mathbf{x}$ the [energy]{.idx} of $\mathbf{x}$ even outside physics. @fig:quadratic-surfaces draws the graph of three quadratic forms in the plane, and @fig:level-sets draws the curves where they take a fixed value.

::: figure fig:quadratic-surfaces {fig=a1-quadratic-surfaces width=0.95}
The graphs $z = \mathbf{x}^{\mathsf T}A\mathbf{x}$ over the square $-1 \le x, y \le 1$. (a) $2x^2 + 2xy + 2y^2$, with eigenvalues 3 and 1: a bowl. (b) $x^2 - y^2$, with eigenvalues 1 and $-1$: a saddle. (c) $(x + y)^2$, with eigenvalues 2 and 0: a trough, flat along the line $y = -x$.
:::

::: figure fig:level-sets {fig=a1-level-sets width=0.95}
Level curves $\mathbf{x}^{\mathsf T}A\mathbf{x} = c$ of the three forms of @fig:quadratic-surfaces. (a) Ellipses for $c = 1, 2, 4, 8$. (b) Hyperbolas for $c = 1, 4$ (solid) and $c = -1, -4$ (dashed), around the two lines where the form is 0. (c) Pairs of parallel lines for $c = 1, 4$, around the line where the form is 0.
:::

## Principal axes

The cross term $4xy$ hides the shape of the curve $5x^2 + 4xy + 2y^2 = 6$. The spectral theorem removes it by a rotation of the coordinates.

::: corollary cor:principal-axes (Principal axes)
Let $A = Q\Lambda Q^{\mathsf T}$ be a spectral decomposition of the symmetric matrix $A$, and give each $\mathbf{x}$ the new coordinates $\mathbf{y} = Q^{\mathsf T}\mathbf{x}$, that is, $y_k = \mathbf{q}_k \cdot \mathbf{x}$. Then
$$ \mathbf{x}^{\mathsf T}A\mathbf{x} = \lambda_1y_1^2 + \lambda_2y_2^2 + \dots + \lambda_ny_n^2 . $$ {#eq:principal-axes}
The lines of $\mathbf{q}_1, \dots, \mathbf{q}_n$ are the **principal axes** of the form.
:::

::: proof
Since $QQ^{\mathsf T} = I$, $\mathbf{x} = Q\mathbf{y}$. Then $\mathbf{x}^{\mathsf T}A\mathbf{x} = \mathbf{y}^{\mathsf T}Q^{\mathsf T}Q\Lambda Q^{\mathsf T}Q\mathbf{y} = \mathbf{y}^{\mathsf T}\Lambda\mathbf{y} = \sum_k \lambda_ky_k^2$.
:::

::: lean cor:principal-axes
:::

The numbers $y_1, \dots, y_n$ are the coordinates of $\mathbf{x}$ in the orthonormal basis $\mathbf{q}_1, \dots, \mathbf{q}_n$. The change from $\mathbf{x}$ to $\mathbf{y}$ keeps lengths and angles, so a curve keeps its shape and its size in the new coordinates.

::: example ex:sym-ellipse (An ellipse)
The matrix of $5x^2 + 4xy + 2y^2$ is $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$. Its characteristic polynomial is $\lambda^2 - 7\lambda + 6 = (\lambda - 6)(\lambda - 1)$. For $\lambda = 6$, $A - 6I = \begin{bmatrix} -1 & 2 \\ 2 & -4 \end{bmatrix}$ gives $\mathbf{q}_1 = (2, 1)/\sqrt5$. For $\lambda = 1$, $\mathbf{q}_2 = (-1, 2)/\sqrt5$. With $u = (2x + y)/\sqrt5$ and $v = (-x + 2y)/\sqrt5$,
$$ 5x^2 + 4xy + 2y^2 = 6u^2 + v^2 . $$
So the curve $5x^2 + 4xy + 2y^2 = 6$ is the ellipse $u^2 + v^2/6 = 1$: its semi-axes are 1 along $\mathbf{q}_1$ and $\sqrt6$ along $\mathbf{q}_2$. @fig:principal-axes shows it in both coordinate systems. To check one point: $u = 1$, $v = 0$ is the point $\mathbf{x} = \mathbf{q}_1 = (2, 1)/\sqrt5$, and $5 \cdot \tfrac45 + 4 \cdot \tfrac25 + 2 \cdot \tfrac15 = \tfrac{30}{5} = 6$.
:::

::: figure fig:principal-axes {fig=a1-principal-axes width=0.95}
The curve $5x^2 + 4xy + 2y^2 = 6$. (a) In the $x, y$ plane it is a tilted ellipse, and its axes are the lines of the eigenvectors $\mathbf{q}_1$ and $\mathbf{q}_2$, the $u$ and $v$ axes. (b) In the coordinates $u$, $v$ the equation is $6u^2 + v^2 = 6$, and the axes of the ellipse are the coordinate axes.
:::

The large eigenvalue gives the short axis. In general the curve $\lambda_1u^2 + \lambda_2v^2 = 1$ with positive $\lambda_1$, $\lambda_2$ has the semi-axes $1/\sqrt{\lambda_1}$ and $1/\sqrt{\lambda_2}$. Compare @fig:symmetric-opening, where the ellipse was the image $S\mathbf{x}$ of the unit circle and the large eigenvalue gave the long axis. The two ellipses are related: $\mathbf{y} = S\mathbf{x}$ with $\|\mathbf{x}\| = 1$ means $\mathbf{y}^{\mathsf T}S^{-2}\mathbf{y} = 1$, a level curve of the form of $S^{-2}$, whose eigenvalues are $1/\lambda_k^2$.

## The conics

In the plane, the signs of the two eigenvalues decide the curve $\mathbf{x}^{\mathsf T}A\mathbf{x} = 1$:

- both positive: an ellipse, a circle if $\lambda_1 = \lambda_2$;
- one positive and one negative: a hyperbola;
- one positive and one zero: two parallel lines;
- none positive: no points at all.

The product of the eigenvalues is $\det A$ (by the product rule, $\det A = \det Q \det\Lambda \det Q^{\mathsf T} = \det\Lambda$, since $\det Q \det Q^{\mathsf T} = \det(QQ^{\mathsf T}) = 1$), and their sum is the trace $a_{11} + a_{22}$, the coefficient in the characteristic polynomial $\lambda^2 - (a_{11} + a_{22})\lambda + \det A$. So for $A = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$ the signs can be read without finding the eigenvalues: $ac - b^2 > 0$ and $a > 0$ give an ellipse, and $ac - b^2 < 0$ gives a hyperbola.

::: example ex:sym-hyperbola (A hyperbola)
The curve $x^2 + 4xy + y^2 = 1$ has the matrix $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ with $\det = -3 < 0$. Its eigenvalues are 3 and $-1$, with eigenvectors $(1, 1)/\sqrt2$ and $(-1, 1)/\sqrt2$. In these coordinates the curve is $3u^2 - v^2 = 1$, a hyperbola that crosses the $u$ axis at $u = \pm 1/\sqrt3$ and never meets the $v$ axis. Its asymptotes are the lines $v = \pm\sqrt3\, u$.
:::

@fig:conic-classification fixes $b = 1$ and shows all the forms $ax^2 + 2xy + cy^2$ at once, one for each point $(a, c)$ of a plane. The hyperbola $ac = 1$ divides that plane into the regions of the list above.

::: figure fig:conic-classification {fig=a1-conic-classification width=0.75}
The curve $ax^2 + 2xy + cy^2 = 1$ for each point $(a, c)$. Above the right branch of $ac = 1$ the form has two positive eigenvalues, and the curve is an ellipse. Between the branches the eigenvalues have opposite signs, and the curve is a hyperbola. Below the left branch both are negative, and no point satisfies the equation. On the branches one eigenvalue is 0. The point $(2, 2)$ is the bowl of @fig:quadratic-surfaces, and $(1, 1)$ is its trough.
:::

In space the same reasoning sorts the surfaces $\mathbf{x}^{\mathsf T}A\mathbf{x} = 1$. Three positive eigenvalues give an [ellipsoid]{.idx}, with semi-axes $1/\sqrt{\lambda_k}$ along the eigenvectors. Two positive and one negative give a hyperboloid of one sheet, and one positive and two negative give a hyperboloid of two sheets. In mechanics, the inertia of a rigid body is a symmetric $3 \times 3$ matrix, and its principal axes are the axes about which the body spins without wobbling.

::: check chk:sym-principal
1. Write $3x^2 - 2xy + 3y^2$ as $\mathbf{x}^{\mathsf T}A\mathbf{x}$, find its principal axes, and name the curve $3x^2 - 2xy + 3y^2 = 1$.
2. Without computing the eigenvalues, name the curves $x^2 + 6xy + 2y^2 = 1$ and $2x^2 + 2xy + 2y^2 = 1$.
3. Write the quadratic form $x_1^2 + 2x_2^2 - x_3^2 + 4x_1x_3 - 2x_2x_3$ as $\mathbf{x}^{\mathsf T}A\mathbf{x}$.
:::
