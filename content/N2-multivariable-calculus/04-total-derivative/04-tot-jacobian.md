---
title: The Jacobian matrix
---

The total derivative $D\mathbf{f}(\mathbf{a})$ is a linear map from $\mathbb{R}^n$ to $\mathbb{R}^m$. By @thm:matrix-of-map it has an $m \times n$ matrix, whose columns are the images $D\mathbf{f}(\mathbf{a})\mathbf{e}_j$ of the standard basis vectors. By @prop:tot-directional-linear these columns are the partial derivatives $\partial_j \mathbf{f}(\mathbf{a})$. So the partial derivatives give the matrix of the derivative.

::: definition def:jacobian-matrix (Jacobian matrix)
Let $\mathbf{f} = (f_1, \dots, f_m) \colon U \to \mathbb{R}^m$ have all its partial derivatives at $\mathbf{a} \in U$. The **Jacobian matrix** of $\mathbf{f}$ at $\mathbf{a}$ is the $m \times n$ matrix
$$ J_{\mathbf{f}}(\mathbf{a}) = \begin{pmatrix} \partial_1 f_1(\mathbf{a}) & \cdots & \partial_n f_1(\mathbf{a}) \\ \vdots & & \vdots \\ \partial_1 f_m(\mathbf{a}) & \cdots & \partial_n f_m(\mathbf{a}) \end{pmatrix} . $$ {#eq:tot-jacobian}
:::

::: lean def:jacobian-matrix
:::

The entry in row $i$ and column $j$ is $\partial_j f_i(\mathbf{a})$. Row $i$ holds the partial derivatives of the coordinate $f_i$, and column $j$ is the vector $\partial_j \mathbf{f}(\mathbf{a})$. For $m = n$ the determinant of $J_{\mathbf{f}}(\mathbf{a})$ is the Jacobian determinant, which measures how $\mathbf{f}$ changes areas and volumes near $\mathbf{a}$. Chapter 11 uses it to change variables in integrals.

::: theorem thm:jacobian-represents-derivative (The Jacobian matrix represents the derivative)
Let $\mathbf{f} \colon U \to \mathbb{R}^m$ be differentiable at $\mathbf{a}$. Then all the partial derivatives of $\mathbf{f}$ exist at $\mathbf{a}$, and
$$ D\mathbf{f}(\mathbf{a})\mathbf{h} = J_{\mathbf{f}}(\mathbf{a})\mathbf{h} \qquad \text{for each } \mathbf{h} \in \mathbb{R}^n . $$ {#eq:tot-jacobian-derivative}
:::

::: proof
By @prop:tot-directional-linear the partial derivative $\partial_j \mathbf{f}(\mathbf{a})$ exists and equals $D\mathbf{f}(\mathbf{a})\mathbf{e}_j$. Its coordinates are the numbers $\partial_j f_i(\mathbf{a})$, so it is column $j$ of $J_{\mathbf{f}}(\mathbf{a})$. By @thm:matrix-of-map, the matrix with the columns $D\mathbf{f}(\mathbf{a})\mathbf{e}_j$ is the matrix of $D\mathbf{f}(\mathbf{a})$.
:::

::: lean thm:jacobian-represents-derivative
:::

So for a differentiable map, we compute the derivative with partial derivatives, which are derivatives in one variable. In coordinates, @eq:tot-jacobian-derivative says
$$ \mathbf{f}(\mathbf{a} + \mathbf{h}) \approx \mathbf{f}(\mathbf{a}) + J_{\mathbf{f}}(\mathbf{a})\mathbf{h} , \qquad f_i(\mathbf{a} + \mathbf{h}) \approx f_i(\mathbf{a}) + \sum_{j=1}^n \partial_j f_i(\mathbf{a}) \, h_j , $$
with an error that is small compared with $\lVert \mathbf{h} \rVert$.

::: pitfall pit:tot-jacobian-exists (A Jacobian matrix does not make a map differentiable)
@thm:jacobian-represents-derivative goes in one direction only. The function $f$ of @ex:tot-bad-function has the Jacobian matrix $(0 \;\; 0)$ at the origin, and it is not differentiable there. Before you use $J_{\mathbf{f}}(\mathbf{a})$ as the derivative, check that $\mathbf{f}$ is differentiable at $\mathbf{a}$. @sec:tot-c1 gives the usual way to check it.
:::

::: example ex:tot-jacobian-examples (Jacobian matrices)
1. For $\mathbf{f}(x, y, z) = (xyz, \; x^2 + z)$ we get the $2 \times 3$ matrix
$$ J_{\mathbf{f}}(x, y, z) = \begin{pmatrix} yz & xz & xy \\ 2x & 0 & 1 \end{pmatrix} . $$
2. For a function $f \colon U \to \mathbb{R}$ the Jacobian matrix is a row, $J_f(\mathbf{a}) = \big(\partial_1 f(\mathbf{a}) \;\; \cdots \;\; \partial_n f(\mathbf{a})\big)$. For $f(x, y) = xy$ it is $(y \;\; x)$, which agrees with @ex:tot-derivative-examples.
3. For a curve $\boldsymbol{\gamma} \colon I \to \mathbb{R}^m$ we have $n = 1$, and the Jacobian matrix is the column $\boldsymbol{\gamma}'(t)$ of Chapter 3. For $n = m = 1$ it is the $1 \times 1$ matrix $(f'(a))$ of N1.
4. For the map $\mathbf{f}(\mathbf{x}) = A\mathbf{x} + \mathbf{b}$ the Jacobian matrix is $A$ at each point.
:::

::: example ex:tot-polar-jacobian (Polar coordinates)
The map $\mathbf{P}(r, \theta) = (r\cos\theta, \; r\sin\theta)$ takes polar coordinates to the point of the plane. Its Jacobian matrix is
$$ J_{\mathbf{P}}(r, \theta) = \begin{pmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{pmatrix} , \qquad \det J_{\mathbf{P}}(r, \theta) = r . $$
The first column is the unit vector that points away from the origin, and the second column is $r$ times the unit vector that turns counterclockwise. @thm:c1-implies-differentiable shows that $\mathbf{P}$ is differentiable, so $D\mathbf{P}(r, \theta)$ is this matrix.

@fig:tot-jacobian-grid shows what this means. A small square $[r, r + \delta] \times [\theta, \theta + \delta]$ in the $(r, \theta)$ plane goes to a piece of an annulus. The piece is close to the parallelogram that $J_{\mathbf{P}}(r, \theta)$ makes from the square, and its area is close to $r\delta^2$.
:::

::: figure fig:tot-jacobian-grid {fig=n2-jacobian-grid width=0.9}
(a) A grid of squares of side $\delta = 0.15$ in the $(r, \theta)$ plane, with the square at $(r, \theta) = (1, 0.6)$ marked. (b) The images of the grid lines under $\mathbf{P}$, which are circles and rays. The marked square goes to the shaded piece of an annulus. The dashed parallelogram is $\mathbf{P}(1, 0.6) + J_{\mathbf{P}}(1, 0.6)\,[0, \delta]^2$. The area of the piece is $0.0242$, and the area of the parallelogram is $r\delta^2 = 0.0225$.
:::

::: check chk:tot-jacobian
Find the Jacobian matrix of $\mathbf{f}(x, y) = (x + y, \; xy, \; e^x)$ at the point $(0, 1)$.
:::
