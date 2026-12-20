---
title: Least squares
---

A1 solved the system $A\mathbf{x} = \mathbf{b}$ with more equations than unknowns in the sense of least squares (@def:least-squares-solution). A least squares solution makes the error $\lVert A\mathbf{x} - \mathbf{b} \rVert$ as small as possible. A1 found it with orthogonal projections, and it led to the normal equations $A^{\mathsf T}A\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b}$ (@thm:normal-equations). Here we find the same equations with calculus, as the critical points of a function of $n$ variables.

## The error as a function

Let $A$ be an $m \times n$ matrix and $\mathbf{b} \in \mathbb{R}^m$. The squared error is
$$ E(\mathbf{x}) = \lVert A\mathbf{x} - \mathbf{b} \rVert^2 = \sum_{i=1}^{m} \big( (A\mathbf{x})_i - b_i \big)^2 , \qquad \mathbf{x} \in \mathbb{R}^n . $$
It is a polynomial of degree two in the coordinates of $\mathbf{x}$. For each $\mathbf{x}$ and $\mathbf{h}$, the vector $A(\mathbf{x} + \mathbf{h}) - \mathbf{b}$ is the sum of $A\mathbf{x} - \mathbf{b}$ and $A\mathbf{h}$, so
$$ E(\mathbf{x} + \mathbf{h}) = E(\mathbf{x}) + 2 \, \mathbf{h}^{\mathsf T} A^{\mathsf T} (A\mathbf{x} - \mathbf{b}) + \lVert A\mathbf{h} \rVert^2 . $$ {#eq:ext-lsq-expansion}
The middle term is linear in $\mathbf{h}$, and the last one is at most $\lVert A \rVert_F^2 \lVert \mathbf{h} \rVert^2$ by @eq:rn-frobenius-bound. So the middle term is the derivative, and the last term is the term of order two:
$$ \nabla E(\mathbf{x}) = 2 A^{\mathsf T} (A\mathbf{x} - \mathbf{b}), \qquad H_E(\mathbf{x}) = 2 A^{\mathsf T} A . $$ {#eq:ext-lsq-gradient}
The critical points of $E$ are the solutions of $A^{\mathsf T}A\mathbf{x} = A^{\mathsf T}\mathbf{b}$, the normal equations.

::: proposition prop:least-squares-minimum (Least squares as a minimum)
Let $A$ be an $m \times n$ matrix, let $\mathbf{b} \in \mathbb{R}^m$, and let $E(\mathbf{x}) = \lVert A\mathbf{x} - \mathbf{b} \rVert^2$.

1. A point $\hat{\mathbf{x}}$ is a global minimum point of $E$ if and only if $A^{\mathsf T}A\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b}$.
2. If the columns of $A$ are independent, then $A^{\mathsf T}A$ is positive definite, and $\hat{\mathbf{x}} = (A^{\mathsf T}A)^{-1} A^{\mathsf T}\mathbf{b}$ is the only minimum point of $E$.
:::

::: proof
1. Let $A^{\mathsf T}A\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b}$. Then the middle term of @eq:ext-lsq-expansion at $\hat{\mathbf{x}}$ is zero, and
$$ E(\hat{\mathbf{x}} + \mathbf{h}) = E(\hat{\mathbf{x}}) + \lVert A\mathbf{h} \rVert^2 \ge E(\hat{\mathbf{x}}) \qquad \text{for all } \mathbf{h} . $$
So $\hat{\mathbf{x}}$ is a global minimum point. Conversely, a global minimum point of $E$ on $\mathbb{R}^n$ is a critical point by @thm:fermat-rn, so $\nabla E(\hat{\mathbf{x}}) = \mathbf{0}$, which is the normal equations by @eq:ext-lsq-gradient.
2. If the columns of $A$ are independent, then $A\mathbf{h} \ne \mathbf{0}$ for $\mathbf{h} \ne \mathbf{0}$. So $\mathbf{h}^{\mathsf T}A^{\mathsf T}A\mathbf{h} = \lVert A\mathbf{h} \rVert^2 > 0$, and $A^{\mathsf T}A$ is positive definite. It is then invertible (@thm:ata-invertible), and the normal equations have exactly one solution. By the display in part 1, $E(\hat{\mathbf{x}} + \mathbf{h}) > E(\hat{\mathbf{x}})$ for $\mathbf{h} \ne \mathbf{0}$, so no other point gives the least value.
:::

::: lean prop:least-squares-minimum
:::

The proof does not use the second derivative test. For a polynomial of degree two, Taylor's formula is exact, and @eq:ext-lsq-expansion shows the whole function at once. The Hessian matrix $2A^{\mathsf T}A$ is positive semidefinite for every $A$. In @sec:ext-convex this means that $E$ is convex, and it explains why each critical point is a global minimum.

## Fitting a plane

::: example ex:ext-lsq-plane (The best plane through nine points)
Nine measurements $z_i$ are taken at the points $(x_i, y_i)$ of the grid $\{0, 1, 2\}^2$:

| $(x, y)$ | $(0,0)$ | $(1,0)$ | $(2,0)$ | $(0,1)$ | $(1,1)$ | $(2,1)$ | $(0,2)$ | $(1,2)$ | $(2,2)$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $z$ | 1 | 2 | 4 | 2 | 3 | 5 | 4 | 5 | 7 |

We look for the plane $z = c_0 + c_1 x + c_2 y$ that makes the sum of the squared vertical errors
$$ E(c_0, c_1, c_2) = \sum_{i=1}^{9} (c_0 + c_1 x_i + c_2 y_i - z_i)^2 $$
least. The matrix $A$ has the rows $(1, x_i, y_i)$. Over the grid, each of $x$ and $y$ takes the values $0, 1, 2$ three times, so $\sum x_i = \sum y_i = 9$, $\sum x_i^2 = \sum y_i^2 = 15$ and $\sum x_i y_i = 3 \cdot 3 = 9$. The data give $\sum z_i = 33$ and $\sum x_i z_i = \sum y_i z_i = 42$. The normal equations are
$$ \begin{bmatrix} 9 & 9 & 9 \\ 9 & 15 & 9 \\ 9 & 9 & 15 \end{bmatrix} \begin{bmatrix} c_0 \\ c_1 \\ c_2 \end{bmatrix} = \begin{bmatrix} 33 \\ 42 \\ 42 \end{bmatrix} . $$
Subtract the first row from the second and from the third: $6c_1 = 9$ and $6c_2 = 9$, so $c_1 = c_2 = \tfrac32$. Then $9c_0 = 33 - 27$ gives $c_0 = \tfrac23$. The best plane is
$$ z = \tfrac23 + \tfrac32 x + \tfrac32 y . $$
The errors $z_i - (\tfrac23 + \tfrac32 x_i + \tfrac32 y_i)$ are $\tfrac13$ at the four corners, $-\tfrac16$ at the four midpoints of the sides, and $-\tfrac23$ at the centre. They add up to 0, and the least value is $E = 4 \cdot \tfrac19 + 4 \cdot \tfrac{1}{36} + \tfrac49 = 1$. The leading minors of $A^{\mathsf T}A$ are $9$, $54$ and $324$, so it is positive definite, and the plane is the only best one. @fig:ext-least-squares-plane shows the points and the plane.
:::

::: figure fig:ext-least-squares-plane {fig=n2-least-squares-plane width=0.7}
Nine data points and the best plane $z = \tfrac23 + \tfrac32 x + \tfrac32 y$. The vertical segments are the errors. The four corners lie $\tfrac13$ above the plane, and the five other points lie below it, shown as hollow dots. The sum of the squared errors is 1, the least possible for a plane.
:::

A1 fits a line to points $(t_i, y_i)$ in the same way (@prop:regression-line), and @exr:ext-least-squares-line asks you to find it by calculus.

::: check chk:ext-least-squares
Let $y_1, \dots, y_m$ be numbers. Which number $c$ makes $E(c) = \sum_{i=1}^{m} (c - y_i)^2$ least? What are the matrix $A$ and the vector $\mathbf{b}$ of this problem?
:::
