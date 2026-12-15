---
title: Exercises
---

::: exercise exr:chain-practice {level=1}
1. Let $f(x, y) = x e^y$ and $\boldsymbol{\gamma}(t) = (t^2, t^3)$. Find $(f \circ \boldsymbol{\gamma})'(1)$ with @eq:chain-along-curve, and check it from the formula for $f(\boldsymbol{\gamma}(t))$.
2. Let $\mathbf{F}(x, y) = (x + y, \ x - y)$ and $g(u, v) = u^2 - v^2$. Find $\nabla(g \circ \mathbf{F})(1, 2)$ with @thm:jacobian-product, and check it from the formula for $g(\mathbf{F}(x, y))$.
:::

::: exercise exr:chain-jacobian-practice {level=1}
Let $\mathbf{f}(x, y) = (xy, \ x^2 + y)$ and $\mathbf{g}(u, v) = (u + v, \ uv, \ v^2)$. Find $J_{\mathbf{g} \circ \mathbf{f}}(1, 1)$ as a product of two matrices. Say the size of each matrix.
:::

::: exercise exr:chain-tree-practice {level=1}
Let $z = e^x \sin y$ with $x = st$ and $y = s + t$. Draw the tree of the variables, and find $\partial z / \partial s$ and $\partial z / \partial t$ at $(s, t) = (0, \pi/2)$.
:::

::: exercise exr:chain-homogeneous-practice {level=1}
Decide which functions are homogeneous, and of which degree. For the homogeneous ones, check @eq:chain-euler.

1. $x^2 y - 4y^3$ on $\mathbb{R}^2$.
2. $(x^2 + y^2 + z^2)^{3/2}$ on $\mathbb{R}^3$.
3. $(x - y)/(x + y)$ on the half plane $x + y > 0$.
4. $x^2 + y$ on $\mathbb{R}^2$.
:::

::: exercise exr:chain-coordinates-practice {level=1}
1. Find the cylindrical and the spherical coordinates of the point $(1, 1, \sqrt 2)$.
2. Find the point with the spherical coordinates $\rho = 2$, $\varphi = \pi/3$, $\theta = \pi/2$.
3. Compute $\det J_{\mathbf{C}}$ in @eq:chain-cylindrical by expansion along the last row.
:::

::: exercise exr:chain-transport {level=2}
Let $c$ be a number. The transport equation is $\dfrac{\partial u}{\partial t} + c \, \dfrac{\partial u}{\partial x} = 0$ for a function $u(x, t)$ on $\mathbb{R}^2$.

1. Let $F \colon \mathbb{R} \to \mathbb{R}$ be differentiable. Show that $u(x, t) = F(x - ct)$ solves the equation.
2. Let $u$ be a differentiable solution, and let $w(\xi, t) = u(\xi + ct, t)$. Show that $\partial w / \partial t = 0$, and deduce that $u(x, t) = u(x - ct, 0)$. So each solution is a wave of fixed shape that moves with speed $c$.
:::

::: exercise exr:chain-polar-laplacian {level=2}
Let $u(x, y)$ have continuous second partial derivatives on $\mathbb{R}^2 \setminus \{\mathbf{0}\}$ (the partial derivatives of its partial derivatives, which Chapter 6 studies), and let $v(r, \theta) = u(r\cos\theta, r\sin\theta)$.

1. Solve @eq:chain-polar-partials for $u_x$ and $u_y$: show that $u_x = \cos\theta \, v_r - \frac{\sin\theta}{r} v_\theta$ and $u_y = \sin\theta \, v_r + \frac{\cos\theta}{r} v_\theta$.
2. Apply the first formula to $u_x$ in place of $u$, and the second to $u_y$, and deduce that
$$ \frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} = \frac{\partial^2 v}{\partial r^2} + \frac{1}{r} \frac{\partial v}{\partial r} + \frac{1}{r^2} \frac{\partial^2 v}{\partial \theta^2} . $$
3. Check the formula for $u = x^2 + y^2$ and for $u = \ln(x^2 + y^2)$.
:::

::: exercise exr:chain-euler-second {level=2}
Let $f$ be homogeneous of degree $k$ on an open cone, with continuous second partial derivatives. Apply @eq:chain-euler to the function $\mathbf{x} \mapsto \mathbf{x} \cdot \nabla f(\mathbf{x})$, or differentiate $f(t\mathbf{x}) = t^k f(\mathbf{x})$ twice by $t$, and show that
$$ \sum_{i=1}^{n} \sum_{j=1}^{n} x_i x_j \frac{\partial^2 f}{\partial x_i \partial x_j}(\mathbf{x}) = k(k - 1) f(\mathbf{x}) . $$
Check it for $f(x, y) = x^3 - 3xy^2$ at $(1, 1)$.
:::

::: exercise exr:chain-inverse-polar {level=2}
On the right half plane $x > 0$, polar coordinates are $r = \sqrt{x^2 + y^2}$ and $\theta = \arctan(y/x)$.

1. Invert the matrix @eq:chain-polar-jacobian, and read off $\partial r / \partial x$, $\partial r / \partial y$, $\partial \theta / \partial x$ and $\partial \theta / \partial y$ as functions of $r$ and $\theta$.
2. Check the four results by differentiating the formulas for $r$ and $\theta$.
3. Note that $\partial r / \partial x = \cos\theta$ while $\partial x / \partial r = \cos\theta$ too, but $\partial \theta / \partial x \ne 1 / (\partial x / \partial \theta)$. Explain why partial derivatives do not invert one by one.
:::

::: exercise exr:chain-level-tangent {level=2}
Let $f(x, y) = x^2 + xy + y^2$.

1. Find $\nabla f(1, 1)$ and a tangent vector of the level curve $f = 3$ at $(1, 1)$, with @prop:chain-gradient-level-set.
2. Find the slope $dy/dx$ of the level curve at $(1, 1)$ with @eq:chain-implicit, and write the equation of its tangent line.
3. At which points of the level curve $f = 3$ is the tangent vertical?
:::

::: exercise exr:chain-little-o {level=3}
Write $\mathbf{r}(\mathbf{h}) = o(\lVert \mathbf{h} \rVert)$ if $\lVert \mathbf{r}(\mathbf{h}) \rVert / \lVert \mathbf{h} \rVert \to 0$ as $\mathbf{h} \to \mathbf{0}$, as in N1 (@def:little-o-at-point).

1. Let $T$ be linear. Prove that $T\mathbf{r}(\mathbf{h}) = o(\lVert \mathbf{h} \rVert)$ if $\mathbf{r}(\mathbf{h}) = o(\lVert \mathbf{h} \rVert)$.
2. Let $\mathbf{s}(\mathbf{k}) = o(\lVert \mathbf{k} \rVert)$ with $\mathbf{s}(\mathbf{0}) = \mathbf{0}$, and let $\mathbf{k}(\mathbf{h})$ satisfy $\lVert \mathbf{k}(\mathbf{h}) \rVert \le C \lVert \mathbf{h} \rVert$ near $\mathbf{0}$. Prove that $\mathbf{s}(\mathbf{k}(\mathbf{h})) = o(\lVert \mathbf{h} \rVert)$.
3. Prove that a sum of two functions $o(\lVert \mathbf{h} \rVert)$ is $o(\lVert \mathbf{h} \rVert)$, and write the proof of @thm:chain-rule-rn in a few lines with parts 1 and 2.
:::

::: exercise exr:chain-mvt-curves {level=3}
Let $\mathbf{f} \colon [a, b] \to \mathbb{R}^m$ be continuous, and differentiable on $(a, b)$.

1. Prove that there is a $c \in (a, b)$ with $\lVert \mathbf{f}(b) - \mathbf{f}(a) \rVert \le \lVert \mathbf{f}'(c) \rVert \, (b - a)$.
2. For $\mathbf{f}(t) = (\cos t, \sin t)$ on $[0, \pi]$, show that the inequality of part 1 is strict for each $c$.
3. For $\mathbf{f}(t) = (t, t^2)$ on $[0, 1]$, find all $c$ for which part 1 holds.
:::

::: exercise exr:chain-partial-x-zero {level=3}
Let $U = \mathbb{R}^2 \setminus \{(0, y) : y \ge 0\}$, the plane with a half line removed. Let $f(x, y) = y^2$ if $x > 0$ and $y > 0$, and $f(x, y) = 0$ at the other points of $U$.

1. Prove that $U$ is open and path-connected.
2. Prove that $f$ is differentiable on $U$, with $\partial f / \partial x = 0$ at each point of $U$.
3. Show that $f(1, 1) \ne f(-1, 1)$. So $f$ is not a function of $y$ only, although $\partial f / \partial x = 0$ on a path-connected open set.
4. Prove that if $U$ is convex, or if $U$ meets each horizontal line in an interval, then $\partial f / \partial x = 0$ on $U$ does imply that $f(x, y)$ depends only on $y$.
:::

::: exercise exr:chain-homogeneous-linear {level=3}
1. Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be homogeneous of degree 1. Show that $f(\mathbf{0}) = 0$. Prove that if $f$ is differentiable at $\mathbf{0}$, then $f(\mathbf{x}) = \nabla f(\mathbf{0}) \cdot \mathbf{x}$ for all $\mathbf{x}$, so $f$ is linear.
2. Let $f(x, y) = x^3 / (x^2 + y^2)$ for $(x, y) \ne (0, 0)$ and $f(0, 0) = 0$. Show that $f$ is homogeneous of degree 1 and has a directional derivative at the origin in each direction, and deduce from part 1 that $f$ is not differentiable at the origin.
:::

::: exercise exr:chain-hadamard {level=4 source=hadamard1906}
A map with an invertible Jacobian matrix at each point need not be injective. Hadamard found a condition that makes it a bijection.

1. Let $\mathbf{F}(x, y) = (e^x \cos y, \ e^x \sin y)$. Show that $\det J_{\mathbf{F}}(x, y) = e^{2x} > 0$ for all $(x, y)$, and that $\mathbf{F}$ is not injective.
2. Let $\mathbf{F} \colon \mathbb{R}^n \to \mathbb{R}^n$ be differentiable with $\lVert D\mathbf{F}(\mathbf{x}) - I \rVert \le \tfrac12$ for all $\mathbf{x}$. Apply @cor:chain-convex-lipschitz to $\mathbf{G}(\mathbf{x}) = \mathbf{F}(\mathbf{x}) - \mathbf{x}$, and prove that $\lVert \mathbf{F}(\mathbf{x}) - \mathbf{F}(\mathbf{y}) \rVert \ge \tfrac12 \lVert \mathbf{x} - \mathbf{y} \rVert$. Deduce that $\mathbf{F}$ is injective.
3. Hadamard's theorem says: if $\mathbf{F} \colon \mathbb{R}^n \to \mathbb{R}^n$ is of class $C^1$, $J_{\mathbf{F}}(\mathbf{x})$ is invertible for each $\mathbf{x}$, and $\lVert J_{\mathbf{F}}(\mathbf{x})^{-1} \rVert \le M$ for all $\mathbf{x}$, then $\mathbf{F}$ is a bijection of $\mathbb{R}^n$. Show that the map of part 1 does not satisfy this bound.
4. Prove Hadamard's theorem for $n = 1$.
:::

## Talk about it

- The chain rule composes the linear maps in the same order as the maps themselves. Why does the matrix product $J_{\mathbf{g}} J_{\mathbf{f}}$ have $J_{\mathbf{f}}$ on the right?
- The classical notation $\partial z / \partial x$ names a quantity, not a function. When does this help, and when does it hide which variables stay fixed?
- The mean value theorem holds as an equality for real functions and only as an inequality for maps into $\mathbb{R}^2$. What in the proof of N1 uses the order of the real numbers?
- Euler's identity links a property along rays (homogeneity) with a property at each point (a differential equation). Can you think of other properties that a function has on all of a set because its derivative satisfies a condition at each point?
