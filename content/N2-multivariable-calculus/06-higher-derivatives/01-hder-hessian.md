---
title: Second partial derivatives and the Hessian matrix
---

Let $U \subseteq \mathbb{R}^n$ be open and $f \colon U \to \mathbb{R}$. If the partial derivative $\partial_i f = \partial f / \partial x_i$ (@def:partial-derivative) exists on $U$, it is again a function on $U$, and it may have partial derivatives of its own. We write
$$ \partial_j \partial_i f = \frac{\partial^2 f}{\partial x_j \, \partial x_i} = \frac{\partial}{\partial x_j} \Big( \frac{\partial f}{\partial x_i} \Big) $$ {#eq:hder-second-partial}
for the partial derivative by $x_j$ of the partial derivative by $x_i$. The order matters in the notation: the operator nearest to $f$ acts first. In two variables we also write $f_x = \partial f / \partial x$ and $f_{xy} = (f_x)_y = \partial^2 f / \partial y \, \partial x$. The partial derivatives $\partial_j \partial_i f$ with $i \ne j$ are the **mixed partial derivatives** of $f$.

::: example ex:hder-first-hessian (Second partial derivatives by hand)
Let $f(x, y) = x^3 y + y^2$. Then $f_x = 3x^2 y$ and $f_y = x^3 + 2y$, and
$$ f_{xx} = 6xy, \qquad f_{xy} = 3x^2, \qquad f_{yx} = 3x^2, \qquad f_{yy} = 2 . $$
The two mixed partial derivatives agree. At $(1, 2)$ the four numbers are $12$, $3$, $3$ and $2$.
:::

The $n^2$ second partial derivatives at a point fill a square matrix.

::: definition def:hessian (The Hessian matrix)
Let $U \subseteq \mathbb{R}^n$ be open, let $f \colon U \to \mathbb{R}$, and let $\mathbf{a} \in U$. Suppose that the partial derivatives $\partial_i f$ exist near $\mathbf{a}$ and that all the second partial derivatives $\partial_j \partial_i f(\mathbf{a})$ exist. The **Hessian matrix** of $f$ at $\mathbf{a}$ is the $n \times n$ matrix
$$ H_f(\mathbf{a}) = \begin{bmatrix} \partial_1 \partial_1 f(\mathbf{a}) & \cdots & \partial_n \partial_1 f(\mathbf{a}) \\ \vdots & & \vdots \\ \partial_1 \partial_n f(\mathbf{a}) & \cdots & \partial_n \partial_n f(\mathbf{a}) \end{bmatrix} , $$
whose entry in row $i$ and column $j$ is $\partial_j \partial_i f(\mathbf{a})$.
:::

::: lean def:hessian
:::

Row $i$ of $H_f(\mathbf{a})$ holds the partial derivatives of the function $\partial_i f$, so it is the gradient of $\partial_i f$ at $\mathbf{a}$ written as a row. So the Hessian matrix is the Jacobian matrix of the gradient (@def:jacobian-matrix):
$$ H_f(\mathbf{a}) = J_{\nabla f}(\mathbf{a}) . $$ {#eq:hder-hessian-jacobian}
When $\nabla f$ is differentiable at $\mathbf{a}$, its derivative is the linear map with the matrix $H_f(\mathbf{a})$ (@thm:jacobian-represents-derivative). The gradient tells you how $f$ changes, and the Hessian matrix tells you how the gradient changes.

::: example ex:hder-hessian-three (A Hessian matrix in three variables)
Let $f(x, y, z) = xyz + x^2$. Then $\nabla f = (yz + 2x, \ xz, \ xy)$, and the Hessian matrix is
$$ H_f(x, y, z) = \begin{bmatrix} 2 & z & y \\ z & 0 & x \\ y & x & 0 \end{bmatrix} . $$
At $(1, 1, 1)$ the matrix has all entries 1 except the diagonal $2, 0, 0$. It is symmetric, as in @ex:hder-first-hessian.
:::

::: example ex:hder-quadratic-hessian (The Hessian of a quadratic function)
Let $A$ be a symmetric $n \times n$ matrix, $\mathbf{b} \in \mathbb{R}^n$, and $f(\mathbf{x}) = \tfrac12 \mathbf{x}^{\mathsf T} A \mathbf{x} + \mathbf{b} \cdot \mathbf{x}$. In coordinates $f(\mathbf{x}) = \tfrac12 \sum_{k, l} a_{kl} x_k x_l + \sum_k b_k x_k$. The term $a_{kl} x_k x_l$ contributes $a_{il} x_l$ to $\partial_i f$ when $k = i$, and $a_{ki} x_k$ when $l = i$. With $a_{ki} = a_{ik}$ this gives
$$ \partial_i f(\mathbf{x}) = \sum_{l} a_{il} x_l + b_i , \qquad \nabla f(\mathbf{x}) = A\mathbf{x} + \mathbf{b} , \qquad H_f(\mathbf{x}) = A . $$
So the Hessian matrix of a quadratic function is constant, and it is the matrix of the quadratic form (@def:quadratic-form). The quadratic function $\tfrac12 \mathbf{x}^{\mathsf T} A \mathbf{x}$ is a bowl, a cap or a saddle according to the signs of the eigenvalues of $A$, as @fig:hder-hessian-shapes shows. @sec:hder-taylor shows that each function of class $C^2$ looks like a quadratic function near a point, with its Hessian matrix in the place of $A$.
:::

In all three examples the Hessian matrix is symmetric: $\partial_j \partial_i f = \partial_i \partial_j f$. This is no accident, and the next section proves it under a condition of continuity. Without that condition it fails.

::: check chk:hder-hessian
1. Find the Hessian matrix of $f(x, y) = e^{x} \sin y$ at $(0, \pi/2)$.
2. Let $f(x, y) = x^2 y^3$. Compute $f_{xy}$ and $f_{yx}$ and check that they agree.
:::
