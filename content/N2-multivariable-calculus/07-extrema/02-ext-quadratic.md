---
title: Quadratic forms
---

Near a critical point $\mathbf{a}$, Taylor's formula of order two (@thm:taylor-second-order-rn) gives
$$ f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \tfrac12 \, \mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \, \mathbf{h} + o(\lVert \mathbf{h} \rVert^2) , $$ {#eq:ext-taylor-critical}
since the linear term $\nabla f(\mathbf{a}) \cdot \mathbf{h}$ is zero. So the sign of $f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a})$ for small $\mathbf{h}$ depends first on the sign of the quadratic form $\mathbf{h}^{\mathsf T} H \mathbf{h}$. This section recalls from A1 how to find the signs of a quadratic form, and adds one fact from analysis.

## The four kinds

A symmetric $n \times n$ matrix $A$ gives the quadratic form $Q(\mathbf{h}) = \mathbf{h}^{\mathsf T} A \mathbf{h}$ (@def:quadratic-form). A1 calls $A$ positive definite when $Q(\mathbf{h}) > 0$ for every $\mathbf{h} \ne \mathbf{0}$ (@def:positive-definite), and positive semidefinite when $Q(\mathbf{h}) \ge 0$ for every $\mathbf{h}$ (@def:positive-semidefinite). The matrix is negative definite or negative semidefinite when $-A$ is positive definite or semidefinite. It is indefinite when $Q$ takes both positive and negative values.

A1 gives several tests (@thm:positive-definite-tests). A symmetric matrix is positive definite exactly when all its eigenvalues are positive, and exactly when all its leading minors $\det A_1, \dots, \det A_n$ are positive. Here $A_k$ is the upper left $k \times k$ block of $A$. By the spectral theorem (@thm:spectral-real), $A$ has an orthonormal basis of eigenvectors $\mathbf{q}_1, \dots, \mathbf{q}_n$ with real eigenvalues $\lambda_1, \dots, \lambda_n$. If $\mathbf{h} = c_1 \mathbf{q}_1 + \dots + c_n \mathbf{q}_n$, then
$$ \mathbf{h}^{\mathsf T} A \mathbf{h} = \lambda_1 c_1^2 + \dots + \lambda_n c_n^2 . $$ {#eq:ext-form-eigen}
So the signs of the eigenvalues give the kind of $A$. It is positive definite when all $\lambda_i > 0$, negative definite when all $\lambda_i < 0$, and indefinite when some $\lambda_i > 0$ and some $\lambda_j < 0$. It is semidefinite but not definite when the $\lambda_i$ have one sign and some $\lambda_i = 0$. For a negative definite matrix the leading minors alternate in sign, starting with $\det A_1 < 0$ (@pit:sym-minors-negative).

## A uniform bound

In one variable, $f''(a) > 0$ is one positive number. In $\mathbb{R}^n$ the form is positive in each direction, and we need a bound that holds for all directions at once. Compactness gives it.

::: lemma lem:ext-definite-bound (A positive definite form is bounded below)
Let $A$ be a symmetric positive definite $n \times n$ matrix. Then there is an $m > 0$ with
$$ \mathbf{h}^{\mathsf T} A \mathbf{h} \ge m \lVert \mathbf{h} \rVert^2 \qquad \text{for all } \mathbf{h} \in \mathbb{R}^n . $$
The largest such $m$ is the least eigenvalue of $A$.
:::

::: proof
The unit sphere $S = \{\mathbf{u} : \lVert \mathbf{u} \rVert = 1\}$ is closed and bounded, so it is compact by @thm:heine-borel. The function $Q(\mathbf{u}) = \mathbf{u}^{\mathsf T} A \mathbf{u}$ is a polynomial in the coordinates, so it is continuous. By @thm:extreme-value-rn it takes a least value $m = Q(\mathbf{u}_0)$ on $S$. Since $\mathbf{u}_0 \ne \mathbf{0}$, $m > 0$. For $\mathbf{h} \ne \mathbf{0}$ write $\mathbf{h} = \lVert \mathbf{h} \rVert \mathbf{u}$ with $\mathbf{u} \in S$. Then $Q(\mathbf{h}) = \lVert \mathbf{h} \rVert^2 Q(\mathbf{u}) \ge m \lVert \mathbf{h} \rVert^2$, and for $\mathbf{h} = \mathbf{0}$ both sides are 0.

For the last claim, use @eq:ext-form-eigen. Since $\lVert \mathbf{h} \rVert^2 = c_1^2 + \dots + c_n^2$, the form is at least $\lambda_{\min} \lVert \mathbf{h} \rVert^2$, with equality at an eigenvector of $\lambda_{\min}$. So no larger $m$ works.
:::

## Two by two matrices

In two variables the kind of a symmetric matrix follows from its determinant and one entry. Write
$$ A = \begin{bmatrix} a & b \\ b & c \end{bmatrix}, \qquad Q(h, k) = ah^2 + 2bhk + ck^2, \qquad D = \det A = ac - b^2 . $$

::: proposition prop:ext-two-by-two-forms (The kind of a 2 by 2 symmetric matrix)
1. If $D > 0$ and $a > 0$, then $A$ is positive definite.
2. If $D > 0$ and $a < 0$, then $A$ is negative definite.
3. If $D < 0$, then $A$ is indefinite.
4. If $D = 0$, then $A$ is semidefinite and not definite.
:::

::: proof
For $a \ne 0$ we complete the square:
$$ a \, Q(h, k) = a^2 h^2 + 2abhk + ack^2 = (ah + bk)^2 + D k^2 . $$ {#eq:ext-complete-square}
Let $D > 0$. Then $ac > b^2 \ge 0$, so $a \ne 0$. For $(h, k) \ne (0, 0)$ the right side of @eq:ext-complete-square is positive: if $k \ne 0$, then $Dk^2 > 0$, and if $k = 0$, then $h \ne 0$ and $(ah)^2 > 0$. So $Q(h, k)$ has the sign of $a$. This gives parts 1 and 2.

Let $D < 0$. If $a \ne 0$, then $a Q(1, 0) = a^2 > 0$ and $a Q(-b, a) = 0 + D a^2 < 0$, so $Q$ takes both signs. If $a = 0$, then $D = -b^2 < 0$ gives $b \ne 0$, and $Q(h, 1) = 2bh + c$ takes both signs as $h$ runs through $\mathbb{R}$.

Let $D = 0$. If $a \ne 0$, then $aQ(h, k) = (ah + bk)^2 \ge 0$, so $Q$ has the sign of $a$ or is 0, and $Q(-b, a) = 0$. If $a = 0$, then $b = 0$, so $Q = ck^2$, which has one sign and is 0 at $(1, 0)$.
:::

::: lean prop:ext-two-by-two-forms
:::

The eigenvalues give the same result. By @thm:trace-det-eigenvalues, the two eigenvalues of $A$ have the product $D$ and the sum $a + c$, the trace. If $D > 0$, they have the same sign, which is the sign of the trace, and also of $a$. If $D < 0$, they have opposite signs.

::: example ex:ext-three-forms (Three forms and their level curves)
The form $x^2 + xy + y^2$ has the matrix with $a = c = 1$ and $b = \tfrac12$, so $D = \tfrac34 > 0$ and $a > 0$. It is positive definite, and its level curves are ellipses. The form $x^2 + 3xy + y^2$ has $b = \tfrac32$ and $D = 1 - \tfrac94 = -\tfrac54 < 0$. It is indefinite, and its level curves are hyperbolas. The form $(x + y)^2 = x^2 + 2xy + y^2$ has $D = 1 - 1 = 0$. It is positive semidefinite, it is zero on the line $x + y = 0$, and its level curves are pairs of parallel lines. @fig:ext-contour-classification shows the three pictures.
:::

::: figure fig:ext-contour-classification {fig=n2-contour-classification width=0.95}
Level curves of three quadratic forms. (a) The positive definite form $x^2 + xy + y^2$: ellipses around the origin. (b) The indefinite form $x^2 + 3xy + y^2$: hyperbolas, with the level 0 made of two lines through the origin. (c) The semidefinite form $(x + y)^2$: parallel lines, with the level 0 on the line $x + y = 0$.
:::

::: example ex:ext-three-by-three (A negative definite 3 by 3 matrix)
Let
$$ A = \begin{bmatrix} -2 & 1 & 0 \\ 1 & -2 & 1 \\ 0 & 1 & -2 \end{bmatrix} . $$
Its leading minors are $\det A_1 = -2$, $\det A_2 = 4 - 1 = 3$ and $\det A = -2(4 - 1) - 1(-2 - 0) = -4$. The signs are $-, +, -$, so $-A$ has the minors $2, 3, 4$ and is positive definite. So $A$ is negative definite. The form is
$$ \mathbf{h}^{\mathsf T} A \mathbf{h} = -2h_1^2 - 2h_2^2 - 2h_3^2 + 2h_1h_2 + 2h_2h_3 = -h_1^2 - (h_1 - h_2)^2 - (h_2 - h_3)^2 - h_3^2 , $$
and the last expression is negative unless $\mathbf{h} = \mathbf{0}$.
:::

::: check chk:ext-quadratic
Find the kind of each matrix.

1. $\begin{bmatrix} 2 & 3 \\ 3 & 5 \end{bmatrix}$
2. $\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$
3. $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$
:::
