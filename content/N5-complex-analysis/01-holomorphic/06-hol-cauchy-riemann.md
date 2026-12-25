---
title: The Cauchy-Riemann equations
---

A function $f \colon U \to \mathbb{C}$ on an open set $U \subseteq \mathbb{C}$ is also a map from a subset of $\mathbb{R}^2$ to $\mathbb{R}^2$. We write $f = u + iv$ with real functions $u = \operatorname{Re} f$ and $v = \operatorname{Im} f$ of $(x, y)$, where $z = x + iy$. N2 gives this map a [[total-derivative]] (@def:total-derivative), a linear map of $\mathbb{R}^2$ with the [[jacobian-matrix]]
$$ J = \begin{pmatrix} u_x & u_y \\ v_x & v_y \end{pmatrix} . $$
This section finds out which real derivatives are complex derivatives.

## The equations

By @sec:hol-polar, multiplication by $c = p + iq$ is the linear map of $\mathbb{R}^2$ with the matrix of @eq:hol-rotation-matrix, which has equal entries on the diagonal and opposite entries off it. A linear map $\mathbb{R}^2 \to \mathbb{R}^2$ is multiplication by a complex number exactly when its matrix has this form.

::: theorem thm:hol-cauchy-riemann (The Cauchy-Riemann equations)
Let $f = u + iv$ on the open set $U$, and $a \in U$. Then $f$ is complex differentiable at $a$ exactly when $f$ has a total derivative at $a$ and its partial derivatives at $a$ satisfy
$$ u_x = v_y, \qquad u_y = -v_x . $$ {#eq:hol-cauchy-riemann}
In this case $f'(a) = u_x + i v_x = v_y - i u_y$, and the Jacobian determinant at $a$ is $|f'(a)|^2$.
:::

::: proof
Identify $h = s + it$ with the vector $(s, t)$. Suppose that $f'(a) = c = p + iq$ exists. By @prop:hol-linear-approximation, $f(a + h) = f(a) + ch + o(|h|)$, and $h \mapsto ch$ is linear. So $f$ has the total derivative $h \mapsto ch$ at $a$, with the matrix @eq:hol-rotation-matrix. By @thm:jacobian-represents-derivative its entries are the partial derivatives: $u_x = p = v_y$ and $v_x = q = -u_y$.

Conversely, suppose that the total derivative exists and that @eq:hol-cauchy-riemann holds. Put $p = u_x(a)$ and $q = v_x(a)$. Then the Jacobian matrix is $\begin{pmatrix} p & -q \\ q & p \end{pmatrix}$, so the total derivative is $h \mapsto ch$ with $c = p + iq$. By the definition of the total derivative, $|f(a + h) - f(a) - ch| / |h| \to 0$, which is @eq:hol-linear-approximation. The determinant is $p^2 + q^2 = |c|^2$.
:::

::: lean thm:hol-cauchy-riemann
:::

The equations @eq:hol-cauchy-riemann are the **Cauchy-Riemann equations**. They say that the real derivative is a turn and a scaling. @fig:hol-small-square shows what this means for a small square near a point $z_0$: its image under $z^2$ is close to a square turned by an argument of $f'(z_0)$ and scaled by $|f'(z_0)|$.

::: figure fig:hol-small-square {fig=n5-hol-small-square width=0.8}
(a) The square with corners $z_0 = 1 + 0.5i$, $z_0 + h$, $z_0 + h + ih$ and $z_0 + ih$, where $h = 0.3$. (b) Its image under $f(z) = z^2$, and dashed the image under $z \mapsto f(z_0) + f'(z_0)(z - z_0)$. Here $f'(z_0) = 2 + i$, with modulus $\sqrt 5 = 2.236$ and principal argument $\arctan \tfrac12 = 0.464$. The two images differ by $(z - z_0)^2$, at most $2h^2 = 0.18$ at the corners.
:::

The equations at one point do not give a complex derivative: @thm:hol-cauchy-riemann also asks for a total derivative. The function $f(z) = \sqrt{|xy|}$ satisfies @eq:hol-cauchy-riemann at $0$, since all four partial derivatives vanish there, but it is not complex differentiable at $0$ (@exr:hol-where-differentiable). With continuous partial derivatives the total derivative comes for free, by N2.

::: theorem thm:hol-cr-sufficient (Continuous partial derivatives and the equations)
Let $f = u + iv$ on the open set $U$. Suppose that $u_x$, $u_y$, $v_x$ and $v_y$ exist and are continuous on $U$, and that @eq:hol-cauchy-riemann holds at each point of $U$. Then $f$ is complex differentiable at each point of $U$, and $f' = u_x + i v_x$ is continuous.
:::

::: proof
A map with continuous partial derivatives has a total derivative at each point (@thm:c1-implies-differentiable). Apply @thm:hol-cauchy-riemann at each point.
:::

::: lean thm:hol-cr-sufficient
:::

::: example ex:hol-exponential-cr (A function that Chapter 2 calls the exponential)
Let $f(x + iy) = e^x \cos y + i e^x \sin y$. Then $u_x = e^x \cos y = v_y$ and $u_y = -e^x \sin y = -v_x$, and the partial derivatives are continuous. By @thm:hol-cr-sufficient, $f$ is complex differentiable on $\mathbb{C}$ with $f' = u_x + i v_x = f$. The only real functions with $g' = g$ are the multiples of $e^x$, and this $f$ is a complex function with the same property and $f(0) = 1$.
:::

## The Wirtinger derivatives

The equations take a short form in the variables $z = x + iy$ and $\bar z = x - iy$. Since $x = (z + \bar z)/2$ and $y = (z - \bar z)/2i$, the chain rule suggests the following operators.

::: definition def:hol-wirtinger (Wirtinger derivatives)
For a function $f$ with partial derivatives $f_x$ and $f_y$, the **Wirtinger derivatives** are
$$ \frac{\partial f}{\partial z} = \frac12 \Big( \frac{\partial f}{\partial x} - i \frac{\partial f}{\partial y} \Big), \qquad \frac{\partial f}{\partial \bar z} = \frac12 \Big( \frac{\partial f}{\partial x} + i \frac{\partial f}{\partial y} \Big) . $$ {#eq:hol-wirtinger}
:::

::: lean def:hol-wirtinger
:::

For $f = u + iv$ the real part of $2\,\partial f / \partial \bar z$ is $u_x - v_y$ and its imaginary part is $u_y + v_x$. So the Cauchy-Riemann equations are the one complex equation
$$ \frac{\partial f}{\partial \bar z} = 0 , $$
and then $\partial f / \partial z = u_x + i v_x = f'$. The operators are linear and satisfy the product rule. They give $\partial z / \partial z = 1$, $\partial \bar z / \partial z = 0$, $\partial z / \partial \bar z = 0$ and $\partial \bar z / \partial \bar z = 1$. So for a polynomial in $z$ and $\bar z$ we may differentiate as if $z$ and $\bar z$ were independent variables. For example $|z|^2 = z \bar z$ has $\partial |z|^2 / \partial \bar z = z$, which vanishes only at $0$. For a function with continuous second partial derivatives, $\frac{\partial}{\partial z} \frac{\partial}{\partial \bar z} = \frac14 \big( \frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} \big)$, so the [[laplacian]] of N2 is $4 \partial^2 / \partial z \partial \bar z$.

::: check chk:hol-cauchy-riemann
1. Check the Cauchy-Riemann equations for $z^3$ by computing $u$ and $v$.
2. Find all real numbers $a, b$ for which $x^2 + a y^2 + i b xy$ satisfies the equations on $\mathbb{C}$.
3. Compute $\partial / \partial \bar z$ of $z^2 \bar z$, and find where this function is complex differentiable.
:::
