---
title: The chain rule in matrices
---

A1 showed that the matrix of a composition of linear maps is the product of their matrices (@thm:composition-matrix). With the chain rule this turns into a rule for Jacobian matrices.

::: theorem thm:jacobian-product (Jacobian of a composition)
Under the hypotheses of @thm:chain-rule-rn,
$$ J_{\mathbf{g} \circ \mathbf{f}}(\mathbf{a}) = J_{\mathbf{g}}(\mathbf{f}(\mathbf{a})) \, J_{\mathbf{f}}(\mathbf{a}) . $$
In entries, for $i = 1, \dots, p$ and $j = 1, \dots, n$,
$$ \frac{\partial (g_i \circ \mathbf{f})}{\partial x_j}(\mathbf{a}) = \sum_{k=1}^{m} \frac{\partial g_i}{\partial y_k}(\mathbf{f}(\mathbf{a})) \, \frac{\partial f_k}{\partial x_j}(\mathbf{a}) . $$ {#eq:chain-entries}
:::

::: proof
By @thm:jacobian-represents-derivative, $J_{\mathbf{f}}(\mathbf{a})$ is the matrix of $D\mathbf{f}(\mathbf{a})$, and the same holds for $\mathbf{g}$ at $\mathbf{f}(\mathbf{a})$ and for $\mathbf{g} \circ \mathbf{f}$ at $\mathbf{a}$. By @thm:chain-rule-rn, $D(\mathbf{g} \circ \mathbf{f})(\mathbf{a})$ is the composition $D\mathbf{g}(\mathbf{f}(\mathbf{a})) \circ D\mathbf{f}(\mathbf{a})$, and by @thm:composition-matrix its matrix is the product of the two matrices. The formula @eq:chain-entries is the rule for the entry in row $i$ and column $j$ of a product (@def:matrix-product).
:::

::: lean thm:jacobian-product
:::

The sizes fit: $J_{\mathbf{g}}$ is $p \times m$ and $J_{\mathbf{f}}$ is $m \times n$, so the product is $p \times n$, the size of the Jacobian matrix of a map from $\mathbb{R}^n$ to $\mathbb{R}^p$. The index $k$ of the sum runs over the variables in the middle, the $m$ coordinates of $\mathbb{R}^m$.

::: example ex:chain-matrix-example (A product of a $2 \times 3$ and a $3 \times 2$ matrix)
Let $\mathbf{f}(s, t) = (st, \ s + t, \ t^2)$ from $\mathbb{R}^2$ to $\mathbb{R}^3$, and $\mathbf{g}(x, y, z) = (xz, \ x + y^2)$ from $\mathbb{R}^3$ to $\mathbb{R}^2$. At $(s, t) = (1, 2)$ we have $\mathbf{f}(1, 2) = (2, 3, 4)$ and
$$ J_{\mathbf{g}}(2, 3, 4) J_{\mathbf{f}}(1, 2) = \begin{bmatrix} z & 0 & x \\ 1 & 2y & 0 \end{bmatrix} \begin{bmatrix} t & s \\ 1 & 1 \\ 0 & 2t \end{bmatrix} = \begin{bmatrix} 4 & 0 & 2 \\ 1 & 6 & 0 \end{bmatrix} \begin{bmatrix} 2 & 1 \\ 1 & 1 \\ 0 & 4 \end{bmatrix} = \begin{bmatrix} 8 & 12 \\ 8 & 7 \end{bmatrix} . $$
To check, $\mathbf{g}(\mathbf{f}(s, t)) = \big( st^3, \ st + (s + t)^2 \big)$. Its partial derivatives at $(1, 2)$ are $t^3 = 8$ and $3st^2 = 12$ in the first row, and $t + 2(s + t) = 8$ and $s + 2(s + t) = 7$ in the second.
:::

## Three special cases

*A function along a curve.* Let $\boldsymbol{\gamma} \colon I \to U$ be a differentiable curve on an open interval $I$ and $f \colon U \to \mathbb{R}$ differentiable. Then $J_{\boldsymbol{\gamma}}(t)$ is the column $\boldsymbol{\gamma}'(t)$, the velocity of @def:cur-velocity, and $J_f$ is the row $\nabla f^{\mathsf T}$. Their product is a number:
$$ (f \circ \boldsymbol{\gamma})'(t) = \nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) = \sum_{k=1}^{n} \frac{\partial f}{\partial x_k}(\boldsymbol{\gamma}(t)) \, \gamma_k'(t) . $$ {#eq:chain-along-curve}
@sec:chain-classical draws this formula and uses it on level sets.

*Determinants.* For $n = m = p$ the Jacobian matrices are square. The determinant of a product is the product of the determinants (@thm:det-product), so
$$ \det J_{\mathbf{g} \circ \mathbf{f}}(\mathbf{a}) = \det J_{\mathbf{g}}(\mathbf{f}(\mathbf{a})) \, \det J_{\mathbf{f}}(\mathbf{a}) . $$ {#eq:chain-det}
A1 read $|\det A|$ as the factor by which $A$ multiplies areas and volumes (@thm:det-volume). Near $\mathbf{a}$ the map $\mathbf{f}$ is close to the linear map $D\mathbf{f}(\mathbf{a})$, so it multiplies small areas by about $|\det J_{\mathbf{f}}(\mathbf{a})|$. Then @eq:chain-det says that the factors of two maps multiply. @sec:chain-coordinates uses @eq:chain-det to find the determinant of the spherical map, and Chapter 11 turns the factor into the change of variables in integrals.

*Inverse maps.* Let $\mathbf{f} \colon U \to V$ be a bijection between open sets of $\mathbb{R}^n$, differentiable at $\mathbf{a}$, and suppose that its inverse $\mathbf{f}^{-1}$ is differentiable at $\mathbf{b} = \mathbf{f}(\mathbf{a})$. The composition $\mathbf{f}^{-1} \circ \mathbf{f}$ is the identity of $U$, whose Jacobian matrix is the identity matrix $I$. So @thm:jacobian-product gives
$$ J_{\mathbf{f}^{-1}}(\mathbf{b}) \, J_{\mathbf{f}}(\mathbf{a}) = I . $$
Thus $J_{\mathbf{f}}(\mathbf{a})$ is invertible, and $J_{\mathbf{f}^{-1}}(\mathbf{b}) = J_{\mathbf{f}}(\mathbf{a})^{-1}$ (@def:inverse-matrix). In one variable this is the rule $(f^{-1})'(b) = 1/f'(a)$. The argument assumes that $\mathbf{f}^{-1}$ is differentiable. Chapter 8 proves that this holds near $\mathbf{a}$ when $\mathbf{f}$ is of class $C^1$ and $\det J_{\mathbf{f}}(\mathbf{a}) \ne 0$.

::: example ex:chain-affine (Affine maps)
Let $\mathbf{f}(\mathbf{x}) = A\mathbf{x} + \mathbf{c}$ with an $m \times n$ matrix $A$. Then $\mathbf{f}(\mathbf{a} + \mathbf{h}) = \mathbf{f}(\mathbf{a}) + A\mathbf{h}$ with remainder $\mathbf{0}$, so $J_{\mathbf{f}}(\mathbf{a}) = A$ at each point. For $g \colon \mathbb{R}^m \to \mathbb{R}$, the function $g(A\mathbf{x} + \mathbf{c})$ has the gradient $A^{\mathsf T} \nabla g(A\mathbf{x} + \mathbf{c})$, the transpose of the row $\nabla g^{\mathsf T} A$. For example, $\nabla \big( \sin(2x + 3y) \big) = \cos(2x + 3y) \, (2, 3)$.
:::

::: check chk:chain-matrices
1. Let $\mathbf{f} \colon \mathbb{R}^3 \to \mathbb{R}^2$ and $\mathbf{g} \colon \mathbb{R}^2 \to \mathbb{R}^4$. What are the sizes of $J_{\mathbf{f}}$, $J_{\mathbf{g}}$ and $J_{\mathbf{g} \circ \mathbf{f}}$?
2. Let $\mathbf{f}(x, y) = (x^2 - y^2, \ 2xy)$. Find $\det J_{\mathbf{f}}(x, y)$, and then $\det J_{\mathbf{f} \circ \mathbf{f}}(1, 1)$ with @eq:chain-det.
:::
