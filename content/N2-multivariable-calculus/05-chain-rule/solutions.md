---
title: Solutions
---

## Check yourself

::: answer chk:chain-rule
1. From $g(\boldsymbol{\gamma}(t)) = t \cdot t^2 = t^3$ the derivative at 1 is 3. With the chain rule, $\nabla g(x, y) = (y, x)$, so $\nabla g(1, 1) = (1, 1)$, and $\boldsymbol{\gamma}'(1) = (1, 2)$. The dot product is $1 + 2 = 3$.
2. The formula for $\mathbf{g}(\mathbf{b} + \mathbf{k})$ at $\mathbf{k} = \mathbf{0}$ gives $\mathbf{s}(\mathbf{0}) = \mathbf{0}$, so both sides of the bound are 0.
:::

::: answer chk:chain-matrices
1. $J_{\mathbf{f}}$ is $2 \times 3$, $J_{\mathbf{g}}$ is $4 \times 2$, and $J_{\mathbf{g} \circ \mathbf{f}}$ is $4 \times 3$.
2. $J_{\mathbf{f}} = \begin{bmatrix} 2x & -2y \\ 2y & 2x \end{bmatrix}$, so $\det J_{\mathbf{f}}(x, y) = 4(x^2 + y^2)$. Since $\mathbf{f}(1, 1) = (0, 2)$, @eq:chain-det gives $\det J_{\mathbf{f} \circ \mathbf{f}}(1, 1) = \det J_{\mathbf{f}}(0, 2) \cdot \det J_{\mathbf{f}}(1, 1) = 16 \cdot 8 = 128$.
:::

::: answer chk:chain-classical
1. $\partial z / \partial s = y \cdot 2s + x \cdot 1 = 2s(s + t) + s^2$, which is 5 at $(1, 1)$. Directly, $z = s^3 + s^2 t$ and $\partial z / \partial s = 3s^2 + 2st = 5$.
2. With $F = x^3 + y^3 - 9$, we have $F_x = 3x^2 = 3$ and $F_y = 3y^2 = 12$ at $(1, 2)$, so the slope is $-3/12 = -1/4$.
:::

::: answer chk:chain-mvt
1. $D\mathbf{f}(x, y)(h, k) = (h \cos x, \ -\tfrac12 k \sin y)$, and the square of its norm is $h^2 \cos^2 x + \tfrac14 k^2 \sin^2 y \le h^2 + k^2$. So $\lVert D\mathbf{f}(x, y) \rVert \le 1$, and since $\mathbb{R}^2$ is convex, @cor:chain-convex-lipschitz gives $\lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{y}) \rVert \le \lVert \mathbf{x} - \mathbf{y} \rVert$.
2. The points $\mathbf{a}$ and $\mathbf{b}$ have the same distance $r \approx 1.5008$ from the origin. Go from $\mathbf{a}$ along the circle of radius $r$, anticlockwise, to $\mathbf{b}$. The arc has the angle $2\pi - 0.067$, so its length is about $1.5008 \times 6.217 \approx 9.33$.
:::

::: answer chk:chain-homogeneous
1. $f(tx, ty) = \sqrt{t^4(x^4 + y^4)} = t^2 f(x, y)$, so the degree is 2. At $(1, 1)$, $f = \sqrt 2$ and $f_x = 2x^3 / \sqrt{x^4 + y^4} = \sqrt 2 = f_y$, so $x f_x + y f_y = 2\sqrt 2 = 2f$.
2. With $k = 0$, @eq:chain-euler reads $\mathbf{x} \cdot \nabla f(\mathbf{x}) = 0$. The derivative of $f$ along the ray through $\mathbf{x}$ is 0, as it must be for a function that is constant on the ray.
:::

::: answer chk:chain-coordinates
1. For $(-1, \sqrt 3)$: $r = 2$ and $\theta = 2\pi/3$. For $(0, 1, 1)$: $\rho = \sqrt 2$, $\cos\varphi = 1/\sqrt 2$ so $\varphi = \pi/4$, and $\theta = \pi/2$.
2. $v = r\cos\theta$, so $v_r = \cos\theta$ and $v_\theta = -r\sin\theta$. Then $v_r^2 + v_\theta^2 / r^2 = \cos^2\theta + \sin^2\theta = 1 = \lVert (1, 0) \rVert^2 = \lVert \nabla u \rVert^2$.
:::

## Exercises

::: solution exr:chain-practice
1. $\nabla f = (e^y, \ x e^y)$, $\boldsymbol{\gamma}(1) = (1, 1)$ and $\boldsymbol{\gamma}'(1) = (2, 3)$. So $(f \circ \boldsymbol{\gamma})'(1) = 2e + 3e = 5e$. Directly, $f(\boldsymbol{\gamma}(t)) = t^2 e^{t^3}$, with derivative $(2t + 3t^4) e^{t^3}$, which is $5e$ at $t = 1$.
2. $\mathbf{F}(1, 2) = (3, -1)$ and $J_g(3, -1) = \begin{bmatrix} 2u & -2v \end{bmatrix} = \begin{bmatrix} 6 & 2 \end{bmatrix}$. With $J_{\mathbf{F}} = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ the product is $\begin{bmatrix} 8 & 4 \end{bmatrix}$. Directly, $g(\mathbf{F}(x, y)) = (x + y)^2 - (x - y)^2 = 4xy$, whose gradient at $(1, 2)$ is $(4y, 4x) = (8, 4)$.
:::

::: solution exr:chain-jacobian-practice
$\mathbf{f}(1, 1) = (1, 2)$. The matrices are
$$ J_{\mathbf{g}}(1, 2) J_{\mathbf{f}}(1, 1) = \begin{bmatrix} 1 & 1 \\ v & u \\ 0 & 2v \end{bmatrix} \begin{bmatrix} y & x \\ 2x & 1 \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 2 & 1 \\ 0 & 4 \end{bmatrix} \begin{bmatrix} 1 & 1 \\ 2 & 1 \end{bmatrix} = \begin{bmatrix} 3 & 2 \\ 4 & 3 \\ 8 & 4 \end{bmatrix} , $$
of sizes $3 \times 2$, $2 \times 2$ and $3 \times 2$. As a check, $\mathbf{g}(\mathbf{f}(x, y)) = \big( xy + x^2 + y, \ x^3 y + x y^2, \ (x^2 + y)^2 \big)$, whose partial derivatives at $(1, 1)$ are $(3, 2)$, $(4, 3)$ and $(8, 4)$.
:::

::: solution exr:chain-tree-practice
The tree has $z$ on top, $x$ and $y$ below it, and $s$ and $t$ below each of $x$ and $y$. At $(s, t) = (0, \pi/2)$ we have $x = 0$ and $y = \pi/2$, so $z_x = e^x \sin y = 1$ and $z_y = e^x \cos y = 0$. With $x_s = t$, $x_t = s$ and $y_s = y_t = 1$,
$$ \frac{\partial z}{\partial s} = 1 \cdot \frac{\pi}{2} + 0 \cdot 1 = \frac{\pi}{2}, \qquad \frac{\partial z}{\partial t} = 1 \cdot 0 + 0 \cdot 1 = 0 . $$
:::

::: solution exr:chain-homogeneous-practice
1. Degree 3. $x(2xy) + y(x^2 - 12y^2) = 3x^2 y - 12 y^3 = 3f$.
2. Degree 3. The gradient is $3(x^2 + y^2 + z^2)^{1/2} (x, y, z)$, and its dot product with $(x, y, z)$ is $3(x^2 + y^2 + z^2)^{3/2} = 3f$.
3. Degree 0. $f_x = 2y/(x + y)^2$ and $f_y = -2x/(x + y)^2$, so $x f_x + y f_y = 0$.
4. Not homogeneous: on the $y$-axis $f(0, t) = t$ grows like $t^1$, and on the $x$-axis $f(t, 0) = t^2$ grows like $t^2$.
:::

::: solution exr:chain-coordinates-practice
1. Cylindrical: $r = \sqrt 2$, $\theta = \pi/4$, $z = \sqrt 2$. Spherical: $\rho = \sqrt{1 + 1 + 2} = 2$, $\cos\varphi = \sqrt 2 / 2$ so $\varphi = \pi/4$, and $\theta = \pi/4$.
2. $\big( 2 \sin\tfrac{\pi}{3} \cos\tfrac{\pi}{2}, \ 2 \sin\tfrac{\pi}{3} \sin\tfrac{\pi}{2}, \ 2 \cos\tfrac{\pi}{3} \big) = (0, \sqrt 3, 1)$.
3. The last row is $(0, 0, 1)$, so the determinant is $1 \cdot \det \begin{bmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{bmatrix} = r$.
:::

::: solution exr:chain-transport
1. By the chain rule, $u_t = -c F'(x - ct)$ and $u_x = F'(x - ct)$, so $u_t + c u_x = 0$.
2. By the chain rule, $w_t = u_x(\xi + ct, t) \cdot c + u_t(\xi + ct, t) = 0$. For fixed $\xi$, the function $t \mapsto w(\xi, t)$ has zero derivative on $\mathbb{R}$, so it is constant by @prop:zero-derivative-constant, and $w(\xi, t) = w(\xi, 0) = u(\xi, 0)$. With $\xi = x - ct$ this reads $u(x, t) = u(x - ct, 0)$.
:::

::: solution exr:chain-polar-laplacian
1. In matrices, $\begin{bmatrix} v_r & v_\theta \end{bmatrix} = \begin{bmatrix} u_x & u_y \end{bmatrix} J_{\mathbf{P}}$, so $\begin{bmatrix} u_x & u_y \end{bmatrix} = \begin{bmatrix} v_r & v_\theta \end{bmatrix} J_{\mathbf{P}}^{-1}$ with
$$ J_{\mathbf{P}}^{-1} = \begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta / r & \cos\theta / r \end{bmatrix} . $$
The two columns give the two formulas.
2. Let $W = \cos\theta \, v_r - \frac{\sin\theta}{r} v_\theta$, the function $u_x$ in polar coordinates. Then $u_{xx} = \cos\theta \, W_r - \frac{\sin\theta}{r} W_\theta$, with
$$ W_r = \cos\theta \, v_{rr} + \frac{\sin\theta}{r^2} v_\theta - \frac{\sin\theta}{r} v_{\theta r}, \qquad W_\theta = -\sin\theta \, v_r + \cos\theta \, v_{r\theta} - \frac{\cos\theta}{r} v_\theta - \frac{\sin\theta}{r} v_{\theta\theta} . $$
So
$$ u_{xx} = \cos^2\theta \, v_{rr} + \frac{\sin^2\theta}{r} v_r + \frac{\sin^2\theta}{r^2} v_{\theta\theta} + \frac{2 \sin\theta\cos\theta}{r^2} v_\theta - \frac{\sin\theta\cos\theta}{r} (v_{r\theta} + v_{\theta r}) . $$
The same steps with $u_y$ give
$$ u_{yy} = \sin^2\theta \, v_{rr} + \frac{\cos^2\theta}{r} v_r + \frac{\cos^2\theta}{r^2} v_{\theta\theta} - \frac{2 \sin\theta\cos\theta}{r^2} v_\theta + \frac{\sin\theta\cos\theta}{r} (v_{r\theta} + v_{\theta r}) . $$
In the sum the mixed terms cancel, and $\cos^2\theta + \sin^2\theta = 1$ gives the formula.
3. For $u = x^2 + y^2$, $v = r^2$ and the right side is $2 + 2 + 0 = 4 = u_{xx} + u_{yy}$. For $u = \ln(x^2 + y^2)$, $v = 2\ln r$ and the right side is $-2/r^2 + 2/r^2 = 0$. Directly, $u_{xx} = 2(y^2 - x^2)/(x^2 + y^2)^2$ and $u_{yy} = 2(x^2 - y^2)/(x^2 + y^2)^2$, with sum 0.
:::

::: solution exr:chain-euler-second
Let $\varphi(t) = f(t\mathbf{x}) = t^k f(\mathbf{x})$. By @eq:chain-along-curve, $\varphi'(t) = \sum_i x_i \, \partial_i f(t\mathbf{x})$. Each $\partial_i f$ has continuous partial derivatives, so it is differentiable (@thm:c1-implies-differentiable), and the chain rule again gives $\varphi''(t) = \sum_i \sum_j x_i x_j \, \partial_j \partial_i f(t\mathbf{x})$. From the other side, $\varphi''(t) = k(k - 1) t^{k-2} f(\mathbf{x})$. Put $t = 1$.

For $f = x^3 - 3xy^2$: $f_{xx} = 6x$, $f_{xy} = f_{yx} = -6y$ and $f_{yy} = -6x$. At $(1, 1)$ the sum is $6 - 6 - 6 - 6 = -12$, and $k(k - 1) f = 6 \cdot (-2) = -12$.
:::

::: solution exr:chain-inverse-polar
1. The inverse matrix is in the solution of @exr:chain-polar-laplacian. Its rows are the gradients of $r$ and $\theta$: $\partial r / \partial x = \cos\theta$, $\partial r / \partial y = \sin\theta$, $\partial \theta / \partial x = -\sin\theta / r$ and $\partial \theta / \partial y = \cos\theta / r$.
2. $r_x = x/r = \cos\theta$ and $r_y = y/r = \sin\theta$. For $\theta = \arctan(y/x)$, $\theta_x = \dfrac{-y/x^2}{1 + y^2/x^2} = -\dfrac{y}{x^2 + y^2} = -\dfrac{\sin\theta}{r}$ and $\theta_y = \dfrac{x}{x^2 + y^2} = \dfrac{\cos\theta}{r}$.
3. $\partial x / \partial \theta = -r\sin\theta$, so $1/(\partial x / \partial \theta) = -1/(r\sin\theta)$, which differs from $\partial\theta / \partial x = -\sin\theta / r$ unless $\sin^2\theta = 1$. The derivative $\partial \theta / \partial x$ keeps $y$ fixed, while $\partial x / \partial \theta$ keeps $r$ fixed: they describe changes along different curves. The Jacobian matrices invert as a whole, not entry by entry.
:::

::: solution exr:chain-level-tangent
1. $\nabla f = (2x + y, \ x + 2y) = (3, 3)$ at $(1, 1)$. A tangent vector is orthogonal to it, for example $(1, -1)$.
2. The slope is $-f_x / f_y = -1$, and the tangent line is $y - 1 = -(x - 1)$, that is, $x + y = 2$.
3. The tangent is vertical where $f_y = 0$ and $f_x \ne 0$. From $x + 2y = 0$ we get $x = -2y$, and $f = 4y^2 - 2y^2 + y^2 = 3y^2 = 3$ gives $y = \pm 1$. The points are $(-2, 1)$ and $(2, -1)$, where $f_x = \mp 3 \ne 0$.
:::

::: solution exr:chain-little-o
1. $\lVert T\mathbf{r}(\mathbf{h}) \rVert / \lVert \mathbf{h} \rVert \le \lVert T \rVert \, \lVert \mathbf{r}(\mathbf{h}) \rVert / \lVert \mathbf{h} \rVert \to 0$, by @eq:rn-operator-inequality.
2. Let $\varepsilon > 0$, and choose $\eta > 0$ with $\lVert \mathbf{s}(\mathbf{k}) \rVert \le \varepsilon \lVert \mathbf{k} \rVert$ for $\lVert \mathbf{k} \rVert < \eta$; this holds at $\mathbf{k} = \mathbf{0}$ too. If the bound on $\mathbf{k}(\mathbf{h})$ holds for $\lVert \mathbf{h} \rVert < \delta_1$, then for $\lVert \mathbf{h} \rVert < \min(\delta_1, \eta / C)$ we have $\lVert \mathbf{k}(\mathbf{h}) \rVert < \eta$ and $\lVert \mathbf{s}(\mathbf{k}(\mathbf{h})) \rVert \le \varepsilon C \lVert \mathbf{h} \rVert$.
3. A sum of two such functions is $o(\lVert \mathbf{h} \rVert)$ by the triangle inequality. In the notation of the proof of @thm:chain-rule-rn, $\mathbf{g}(\mathbf{f}(\mathbf{a} + \mathbf{h})) = \mathbf{g}(\mathbf{b}) + BA\mathbf{h} + B\mathbf{r}(\mathbf{h}) + \mathbf{s}(\mathbf{k}(\mathbf{h}))$. The term $B\mathbf{r}(\mathbf{h})$ is $o(\lVert \mathbf{h} \rVert)$ by part 1. Since $\lVert \mathbf{k}(\mathbf{h}) \rVert \le (\lVert A \rVert + 1) \lVert \mathbf{h} \rVert$ near $\mathbf{0}$, the term $\mathbf{s}(\mathbf{k}(\mathbf{h}))$ is $o(\lVert \mathbf{h} \rVert)$ by part 2. Their sum is $o(\lVert \mathbf{h} \rVert)$, so $BA$ is the derivative.
:::

::: solution exr:chain-mvt-curves
1. Let $\mathbf{v} = \mathbf{f}(b) - \mathbf{f}(a)$; if $\mathbf{v} = \mathbf{0}$ each $c$ works. Otherwise $\varphi(t) = \mathbf{v} \cdot \mathbf{f}(t)$ is continuous on $[a, b]$ and differentiable on $(a, b)$ with $\varphi' = \mathbf{v} \cdot \mathbf{f}'$. By @thm:mean-value there is a $c$ with $\lVert \mathbf{v} \rVert^2 = \varphi(b) - \varphi(a) = \mathbf{v} \cdot \mathbf{f}'(c) (b - a) \le \lVert \mathbf{v} \rVert \, \lVert \mathbf{f}'(c) \rVert (b - a)$. Divide by $\lVert \mathbf{v} \rVert$.
2. $\lVert \mathbf{f}(\pi) - \mathbf{f}(0) \rVert = \lVert (-2, 0) \rVert = 2$, while $\lVert \mathbf{f}'(c) \rVert \pi = \pi > 2$ for each $c$.
3. $\lVert \mathbf{f}(1) - \mathbf{f}(0) \rVert = \sqrt 2$ and $\lVert \mathbf{f}'(c) \rVert = \sqrt{1 + 4c^2}$. The inequality $\sqrt 2 \le \sqrt{1 + 4c^2}$ holds for $c \ge 1/2$, so the numbers $c$ of part 1 are those in $[1/2, 1)$.
:::

::: solution exr:chain-partial-x-zero
1. The removed half line is the intersection of the closed sets $\{x = 0\}$ and $\{y \ge 0\}$, so it is closed and $U$ is open. Each point $(x, y)$ of $U$ with $y < 0$ is joined to $(0, -1)$ by a segment on which $y < 0$. Each point with $x \ne 0$ is joined to $(x, -1)$ by a vertical segment on which $x \ne 0$, and then to $(0, -1)$. So $U$ is path-connected.
2. Near a point with $x > 0$ and $y > 0$, $f = y^2$. Near a point with $x < 0$, or with $y < 0$, $f = 0$. Near a point $(x, 0)$ with $x > 0$, $f(x, y) = \max(y, 0)^2$, which is differentiable with derivative 0 at $y = 0$, since $\max(y, 0)^2 \le y^2$. In each case $f$ does not depend on $x$ near the point, so $\partial f / \partial x = 0$.
3. $f(1, 1) = 1$ and $f(-1, 1) = 0$.
4. If $U$ meets the line at height $y$ in an interval, the function $x \mapsto f(x, y)$ on this interval has zero derivative, so it is constant by @prop:zero-derivative-constant. A convex set meets each line in a convex subset of the line, that is, an interval.
:::

::: solution exr:chain-homogeneous-linear
1. $f(\mathbf{0}) = f(2 \cdot \mathbf{0}) = 2 f(\mathbf{0})$, so $f(\mathbf{0}) = 0$. Let $\mathbf{x} \ne \mathbf{0}$ and $t > 0$. Then $f(\mathbf{x}) = f(t\mathbf{x}) / t = \nabla f(\mathbf{0}) \cdot \mathbf{x} + r(t\mathbf{x}) / t$, where $r$ is the remainder at $\mathbf{0}$. As $t \to 0^+$, $|r(t\mathbf{x})| / t = \lVert \mathbf{x} \rVert \, |r(t\mathbf{x})| / \lVert t\mathbf{x} \rVert \to 0$, so $f(\mathbf{x}) = \nabla f(\mathbf{0}) \cdot \mathbf{x}$.
2. $f(tx, ty) = t^3 x^3 / (t^2(x^2 + y^2)) = t f(x, y)$. For a unit vector $\mathbf{u} = (u_1, u_2)$, $f(t\mathbf{u})/t = f(\mathbf{u}) = u_1^3$ for $t > 0$, and also for $t < 0$ since $f(-\mathbf{x}) = -f(\mathbf{x})$. So the directional derivative is $u_1^3$. If $f$ were differentiable at the origin, part 1 would give $f(x, y) = f(1, 0) x + f(0, 1) y = x$. But $f(1, 1) = 1/2$.
:::

::: solution exr:chain-hadamard
1. $J_{\mathbf{F}} = e^x \begin{bmatrix} \cos y & -\sin y \\ \sin y & \cos y \end{bmatrix}$, with determinant $e^{2x}(\cos^2 y + \sin^2 y) = e^{2x}$. But $\mathbf{F}(0, 0) = \mathbf{F}(0, 2\pi) = (1, 0)$.
2. $D\mathbf{G}(\mathbf{x}) = D\mathbf{F}(\mathbf{x}) - I$ has norm at most $\tfrac12$, and $\mathbb{R}^n$ is convex, so $\lVert \mathbf{G}(\mathbf{x}) - \mathbf{G}(\mathbf{y}) \rVert \le \tfrac12 \lVert \mathbf{x} - \mathbf{y} \rVert$. Then $\mathbf{F}(\mathbf{x}) - \mathbf{F}(\mathbf{y}) = (\mathbf{x} - \mathbf{y}) + (\mathbf{G}(\mathbf{x}) - \mathbf{G}(\mathbf{y}))$, and the reverse triangle inequality gives $\lVert \mathbf{F}(\mathbf{x}) - \mathbf{F}(\mathbf{y}) \rVert \ge \lVert \mathbf{x} - \mathbf{y} \rVert - \tfrac12 \lVert \mathbf{x} - \mathbf{y} \rVert$. If $\mathbf{F}(\mathbf{x}) = \mathbf{F}(\mathbf{y})$, this forces $\mathbf{x} = \mathbf{y}$.
3. $J_{\mathbf{F}}^{-1} = e^{-x} \begin{bmatrix} \cos y & \sin y \\ -\sin y & \cos y \end{bmatrix}$ is $e^{-x}$ times a rotation, so its norm is $e^{-x}$, which is not bounded as $x \to -\infty$.
4. Let $f \colon \mathbb{R} \to \mathbb{R}$ be $C^1$ with $f'(x) \ne 0$ and $|1/f'(x)| \le M$, that is, $|f'(x)| \ge 1/M$. Since $f'$ is continuous and never 0, it has one sign by the intermediate value theorem; say $f' \ge 1/M$. Then $f$ is strictly increasing, so injective, and by @thm:mean-value $f(x) \ge f(0) + x/M$ for $x > 0$ and $f(x) \le f(0) + x/M$ for $x < 0$. So $f$ takes arbitrarily large and arbitrarily small values, and by the intermediate value theorem it takes each value.
:::
