---
title: More variables
---

In $n$ variables a linear equation of order $2$ is
$$ Lu = \sum_{i,j=1}^{n} a_{ij}(x) u_{x_i x_j} + \sum_{i=1}^{n} b_i(x) u_{x_i} + c(x) u = f(x) , \qquad x \in U \subseteq \mathbb{R}^n . $$ {#eq:pcl-linear-n}
For $u \in C^2$ the order of the derivatives does not matter, so we can replace $a_{ij}$ by $\frac12 (a_{ij} + a_{ji})$. From now on $a_{ij} = a_{ji}$. The time, if there is one, is one of the variables.

## The principal symbol

::: definition def:pcl-symbol (Principal symbol)
Let $L = \sum_{|\alpha| \le m} a_\alpha(x) D^\alpha$ be a linear operator of order $m$ on $U$. Its **principal symbol** is the function
$$ \sigma(x, \xi) = \sum_{|\alpha| = m} a_\alpha(x) \xi^\alpha , \qquad x \in U , \ \xi \in \mathbb{R}^n , \quad \xi^\alpha = \xi_1^{\alpha_1} \cdots \xi_n^{\alpha_n} . $$
:::

The symbol keeps the terms of the highest order and replaces $\partial_{x_j}$ by the number $\xi_j$. Some books replace it by $i \xi_j$, which multiplies $\sigma$ by $i^m$. For @eq:pcl-linear-n the symbol is the quadratic form $\sigma(x, \xi) = \sum a_{ij}(x) \xi_i \xi_j$ with the matrix $M(x) = (a_{ij}(x))$. Since $M(x)$ is real and symmetric, its eigenvalues are real.

::: definition def:pcl-types-n (Types in $n$ variables)
At a point $x$ let $n_+$, $n_-$ and $n_0$ be the numbers of positive, negative and zero eigenvalues of $M(x)$, counted with multiplicity. The equation @eq:pcl-linear-n is

1. elliptic at $x$ if $n_+ = n$ or $n_- = n$;
2. hyperbolic at $x$ if $n_0 = 0$ and one of $n_+$ and $n_-$ is $1$ and the other is $n - 1$;
3. parabolic at $x$ if $n_0 = 1$ and the other $n - 1$ eigenvalues have the same sign.
:::

For $n = 2$ the product of the two eigenvalues is $\det M = ac - b^2$, so the definition agrees with @def:pcl-types. For $n \ge 3$ there are equations of none of the three types, for example with the signs $(+, +, -, -)$. An operator of any order $m$ is called elliptic at $x$ if $\sigma(x, \xi) \ne 0$ for all real $\xi \ne 0$. For $m = 2$ and $n \ge 2$ this is again part 1, since a quadratic form without real zeros except $0$ has one sign.

::: remark rem:pcl-parabolic (The term of order 1 in the parabolic case)
The heat equation $k \Delta u - u_t = 0$ has the eigenvalues $k, \dots, k, 0$. The equation $u_{xx} = 0$ in the variables $(x, t)$ also has the signs $(+, 0)$, and it is an ordinary equation for each $t$. So many books ask in addition that the derivative of order $1$ in the direction of the zero eigenvalue occurs in the equation.
:::

::: proposition prop:pcl-sylvester (The numbers of signs, and normal forms)
1. A change of variables $y = y(x)$ of class $C^2$ with an invertible Jacobian matrix does not change $n_+$, $n_-$ and $n_0$ at a point.
2. If the $a_{ij}$ are constant, there is an invertible linear change of variables that brings @eq:pcl-linear-n to the form
$$ v_{y_1 y_1} + \dots + v_{y_p y_p} - v_{y_{p+1} y_{p+1}} - \dots - v_{y_{p+q} y_{p+q}} + \text{terms of order at most } 1 = f , $$
with $p = n_+$ and $q = n_-$.
:::

::: proof
Part 1. As in Section 1.3 the chain rule gives the new matrix $J M J^{\mathsf T}$, where $J = (\partial y_k / \partial x_i)$. This is the matrix of the same quadratic form in another basis. By Sylvester's law of inertia (@thm:form-sylvester) the numbers of positive, negative and zero squares do not depend on the basis. In an orthonormal basis of eigenvectors they are $n_+$, $n_-$ and $n_0$.

Part 2. By @thm:spectral-real, $M = O \Lambda O^{\mathsf T}$ with an orthogonal matrix $O$ and $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Order the eigenvalues so that the positive ones come first and the zeros last. Let $s_k = |\lambda_k|^{-1/2}$ if $\lambda_k \ne 0$ and $s_k = 1$ if $\lambda_k = 0$. With $S = \operatorname{diag}(s_k)$ and $y = S O^{\mathsf T} x$ the new matrix is $S O^{\mathsf T} M O S = S \Lambda S$, which has the entries $1$, $-1$ and $0$ on the diagonal. The change is linear, so it makes no new terms from second derivatives of $y$.
:::

When the coefficients depend on $x$, the change of part 2 works at one point only. For $n \ge 3$ there is in general no change of variables that gives the normal form near a point.

::: example ex:pcl-three (A symbol in three variables)
Consider $u_{xy} + u_{yz} + u_{zx} = 0$ in $\mathbb{R}^3$. No pure second derivative occurs. Multiply by $2$; then
$$ M = \begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix} . $$
The matrix $M + I$ has all entries $1$, so it has the eigenvalue $3$ with the vector $(1, 1, 1)$ and the eigenvalue $0$ with multiplicity $2$. So $M$ has the eigenvalues $2, -1, -1$, and the equation is hyperbolic. The variable that plays the part of time is the coordinate along $(1, 1, 1)$. In the coordinates $(\tau, y_2, y_3)$ of an orthonormal basis that starts with $\frac{1}{\sqrt 3}(1, 1, 1)$ the equation is $2 v_{\tau\tau} - v_{y_2 y_2} - v_{y_3 y_3} = 0$. It is a wave equation with the speed $1/\sqrt 2$.
:::

## Characteristic surfaces

Let $S = \{ x \in U : \varphi(x) = 0 \}$ with $\varphi \in C^2(U)$ and $\nabla \varphi \ne 0$ on $S$. The normal of $S$ at a point $x$ is $\nu = \nabla \varphi(x) / |\nabla \varphi(x)|$.

::: definition def:pcl-characteristic-surface (Characteristic surface)
Let $L$ be a linear operator of order $m$ with the principal symbol $\sigma$. The surface $S$ is characteristic for $L$ at a point $x \in S$ if $\sigma(x, \nabla \varphi(x)) = 0$. It is a **characteristic surface** if this holds at every point of $S$, and noncharacteristic if it holds at no point.
:::

Since $\sigma(x, s\xi) = s^m \sigma(x, \xi)$, only the direction of the normal matters, and not the function $\varphi$.

::: example ex:pcl-characteristic-models (The model equations)
An elliptic operator has no characteristic surface, by definition. For the heat operator $\partial_t - k\Delta$ the symbol is $-k |\xi|^2$ with $\xi$ the part of the normal in the space directions. It is $0$ only for $\xi = 0$, so the characteristic surfaces are the pieces of the planes $t = \text{const}$. For the wave operator $\partial_t^2 - c^2 \Delta$ the condition is $\varphi_t^2 = c^2 |\nabla \varphi|^2$. The planes $\omega \cdot x - ct = \text{const}$ with $|\omega| = 1$ satisfy it, and so do the cones $|x - x_0| = \pm c(t - t_0)$ without the tip.
:::

The next proposition gives the meaning. Suppose that we know $u$ and its normal derivative $\partial_\nu u = \nabla u \cdot \nu$ on $S$. These are the Cauchy data of $u$ on $S$. Can we compute the second derivatives of $u$ at the points of $S$ from the data and the equation?

::: proposition prop:pcl-cauchy-data (Cauchy data and second derivatives)
Let the coefficients of @eq:pcl-linear-n and $f$ be continuous near a point $P$ of $S$.

1. If $S$ is not characteristic at $P$, and $u$ and $w$ are solutions of class $C^2$ near $P$ with the same Cauchy data on $S$, then all their second derivatives at $P$ are equal.
2. If $S$ is characteristic at $P$, there is a function $z$ of class $C^2$ with zero Cauchy data on $S$ and $(Lz)(P) = 0$, whose second derivatives at $P$ are not all $0$. So the data and the equation at $P$ do not give the second derivatives there.
:::

::: proof
We give the proof for the plane $S = \{ x_n = 0 \}$. @exr:pcl-cauchy-data treats a curved surface.

Part 1. Let $z = u - w$. Then $z = 0$ and $z_{x_n} = 0$ on $S$. Derivatives along $S$ of these two functions are $0$, so $z_{x_i} = 0$ on $S$ for all $i$. Also $z_{x_i x_j} = 0$ on $S$ for all pairs $(i, j)$ except $(n, n)$. The equation $Lz = 0$ at $P$ becomes $a_{nn}(P) z_{x_n x_n}(P) = 0$. Here $a_{nn}(P) = \sigma(P, e_n) \ne 0$, where $e_n$ is the normal of $S$. So $z_{x_n x_n}(P) = 0$.

Part 2. Let $z = x_n^2$. Then $z = z_{x_n} = 0$ on $S$, and $(Lz)(P) = 2 a_{nn}(P) = 2\sigma(P, e_n) = 0$, but $z_{x_n x_n} = 2$.
:::

In part 2 the equation is a condition on the data. For the heat equation on $t = 0$ the data $u(x, 0) = g(x)$ and $u_t(x, 0) = h(x)$ must satisfy $h = k \Delta g$. So two data are too many on a characteristic surface. For the wave equation on $t = 0$ both data are free.

::: check chk:pcl-symbol
1. Find the type of $u_{xx} + u_{yy} + 2 u_{zz} + 4 u_{xy} = 0$ in $\mathbb{R}^3$.
2. Is the line $y = 0$ characteristic for the Tricomi equation $y u_{xx} + u_{yy} = 0$?
3. What is the principal symbol of the plate operator $\partial_t^2 + \Delta^2$? Which planes are characteristic?
:::
