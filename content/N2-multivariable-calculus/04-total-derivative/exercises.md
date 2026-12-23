---
title: Exercises
---

::: exercise exr:tot-partial-practice {level=1}
Find all the partial derivatives of each function.

1. $f(x, y) = x^3 y^2 - 4xy + y^5$.
2. $f(x, y) = \arctan(y/x)$ for $x > 0$.
3. $f(x, y, z) = z \, e^{x^2 + y^2}$.
4. $f(\mathbf{x}) = \mathbf{c} \cdot \mathbf{x}$ on $\mathbb{R}^n$, for a fixed vector $\mathbf{c}$.
:::

::: exercise exr:tot-gradient-practice {level=1}
1. Find $\nabla f(1, 1)$ for $f(x, y) = x^2 y + \ln(x + y)$.
2. Find the directional derivative of $f(x, y, z) = xy + yz + zx$ at $(1, 2, 3)$ in the direction of the vector $(1, 1, 1)$, as a rate per unit of distance.
3. At which points of the plane is the gradient of $f(x, y) = x^3 - 3x + y^2$ equal to $\mathbf{0}$?
:::

::: exercise exr:tot-tangent-plane-practice {level=1}
Find the tangent plane of the graph of $f$ at the point above $(a, b)$.

1. $f(x, y) = x^2 - y^2$ at $(a, b) = (2, 1)$.
2. $f(x, y) = e^{x} \sin y$ at $(a, b) = (0, \pi/2)$.
3. $f(x, y) = xy$ at a general point $(a, b)$. Show that the tangent plane at $(0, 0)$ is the plane $z = 0$, and that it cuts the graph in two lines.
:::

::: exercise exr:tot-jacobian-practice {level=1}
Find the Jacobian matrix of each map, and its determinant when it is square.

1. $\mathbf{f}(x, y) = (x^2 - y^2, \; 2xy)$.
2. $\mathbf{f}(x, y, z) = (x + 2y + 3z, \; xyz)$.
3. $\mathbf{f}(t) = (\cos t, \; \sin t, \; t)$.
:::

::: exercise exr:tot-polar-spherical {level=2}
1. Find the Jacobian matrix of the polar map $\mathbf{P}(r, \theta) = (r\cos\theta, r\sin\theta)$ at $(2, \pi/3)$, and use it to estimate $\mathbf{P}(2.01, \pi/3 + 0.02)$.
2. The spherical map is $\mathbf{S}(\rho, \varphi, \theta) = (\rho\sin\varphi\cos\theta, \; \rho\sin\varphi\sin\theta, \; \rho\cos\varphi)$. Find its Jacobian matrix, and show that its determinant is $\rho^2 \sin\varphi$.
3. Show that the three columns of $J_{\mathbf{S}}$ are orthogonal to each other, and find their lengths.
:::

::: exercise exr:tot-differentiable-not-c1 {level=2}
Let $f(\mathbf{x}) = \lVert \mathbf{x} \rVert^2 \sin(1/\lVert \mathbf{x} \rVert)$ for $\mathbf{x} \ne \mathbf{0}$ in $\mathbb{R}^2$, and $f(\mathbf{0}) = 0$, as in @pit:tot-c1-not-necessary.

1. Show that $f$ is differentiable at $\mathbf{0}$ with $Df(\mathbf{0}) = 0$.
2. Compute $f_x(x, y)$ for $(x, y) \ne (0, 0)$, and show that $f_x(x, 0)$ has no limit as $x \to 0$.
3. Show that $f$ is differentiable at each point of $\mathbb{R}^2$ but is not of class $C^1$ on $\mathbb{R}^2$.
:::

::: exercise exr:tot-square-root {level=2}
Let $f(x, y) = \sqrt{|xy|}$.

1. Show that $f_x(0, 0) = f_y(0, 0) = 0$ and that $f$ is continuous at the origin.
2. Show that $f$ is not differentiable at the origin. Look at the points $(t, t)$.
:::

::: exercise exr:tot-norm-derivative {level=2}
Let $f(\mathbf{x}) = \lVert \mathbf{x} \rVert$ on $\mathbb{R}^n$.

1. Show that $f$ is differentiable at each $\mathbf{a} \ne \mathbf{0}$ with $\nabla f(\mathbf{a}) = \mathbf{a} / \lVert \mathbf{a} \rVert$. Use @thm:c1-implies-differentiable.
2. Show that $f$ has no partial derivatives at $\mathbf{0}$, so it is not differentiable there.
3. Describe in words the direction of steepest ascent of $f$ at $\mathbf{a} \ne \mathbf{0}$, and the level sets of $f$.
:::

::: exercise exr:tot-product-rule {level=2}
Let $f, g \colon U \to \mathbb{R}$ be differentiable at $\mathbf{a}$. Show from @def:total-derivative that $fg$ is differentiable at $\mathbf{a}$ with
$$ D(fg)(\mathbf{a})\mathbf{h} = f(\mathbf{a}) \, Dg(\mathbf{a})\mathbf{h} + g(\mathbf{a}) \, Df(\mathbf{a})\mathbf{h} , \qquad \nabla(fg)(\mathbf{a}) = f(\mathbf{a}) \nabla g(\mathbf{a}) + g(\mathbf{a}) \nabla f(\mathbf{a}) . $$
:::

::: exercise exr:tot-product-lean {level=2 lean=true}
In Mathlib, `HasFDerivAt f f' p` says that `f` has the total derivative `f'` at `p`, where `f'` is a continuous linear map. Take the plane as the product type `ℝ × ℝ`, with the projections `ContinuousLinearMap.fst ℝ ℝ ℝ` and `ContinuousLinearMap.snd ℝ ℝ ℝ`. Prove in Lean that $f(x, y) = xy$ has at $\mathbf{p} = (p_1, p_2)$ the derivative $p_1 \, \mathrm{snd} + p_2 \, \mathrm{fst}$. Then prove that this map sends $(h, k)$ to $p_1 k + p_2 h$, as in @ex:tot-derivative-examples.
:::

::: lean exr:tot-product-lean
:::

::: exercise exr:tot-weaker-c1 {level=3}
Let $f \colon U \to \mathbb{R}$ with $U \subseteq \mathbb{R}^2$ open, and let $\mathbf{a} \in U$. Suppose that $f_x$ exists at $\mathbf{a}$, and that $f_y$ exists in a ball around $\mathbf{a}$ and is continuous at $\mathbf{a}$. Show that $f$ is differentiable at $\mathbf{a}$. So one partial derivative needs no continuity at all.
:::

::: exercise exr:tot-gradient-level {level=3}
Let $f \colon U \to \mathbb{R}$ be differentiable at $\mathbf{a}$, and let $\boldsymbol{\gamma} \colon (-\delta, \delta) \to U$ be a curve with $\boldsymbol{\gamma}(0) = \mathbf{a}$ that is differentiable at 0.

1. Show from @eq:tot-remainder that $t \mapsto f(\boldsymbol{\gamma}(t))$ has the derivative $\nabla f(\mathbf{a}) \cdot \boldsymbol{\gamma}'(0)$ at $t = 0$. Treat the case $\boldsymbol{\gamma}(t) = \mathbf{a}$ with care.
2. Conclude that if $\boldsymbol{\gamma}$ runs in the level set $\{f = c\}$, then $\nabla f(\mathbf{a})$ is orthogonal to $\boldsymbol{\gamma}'(0)$.
3. Check this for $f(x, y) = x^2 + 2y^2$ and the curve $(\cos t, \sin(t)/\sqrt{2})$.
:::

::: exercise exr:tot-mean-value {level=3}
Let $U$ be open and convex, and let $f \colon U \to \mathbb{R}$ be differentiable on $U$ with $\lVert \nabla f(\mathbf{x}) \rVert \le M$ for all $\mathbf{x} \in U$.

1. For $\mathbf{x}, \mathbf{y} \in U$ put $\varphi(t) = f(\mathbf{x} + t(\mathbf{y} - \mathbf{x}))$ for $t \in [0, 1]$. Show that $\varphi'(t) = \nabla f(\mathbf{x} + t(\mathbf{y} - \mathbf{x})) \cdot (\mathbf{y} - \mathbf{x})$.
2. Prove that $|f(\mathbf{y}) - f(\mathbf{x})| \le M \lVert \mathbf{y} - \mathbf{x} \rVert$.
3. Show by an example that the conclusion can fail when $U$ is not convex. Try the angle $\theta$ of polar coordinates on the annulus $1 < \lVert \mathbf{x} \rVert < 2$ with the points of the negative $x$ axis removed.
:::

::: exercise exr:tot-zero-gradient {level=3}
Let $U$ be open and path-connected, and let $f \colon U \to \mathbb{R}$ be differentiable with $\nabla f = \mathbf{0}$ on $U$. Prove that $f$ is constant on $U$. Use @exr:tot-mean-value on small balls, and use the path between two points together with the compactness of $[0, 1]$.
:::

::: exercise exr:tot-frechet-example {level=4 source=frechet1912}
Let $f(x, y) = x^3 y / (x^4 + y^2)$ for $(x, y) \ne (0, 0)$ and $f(0, 0) = 0$.

1. Show that $f$ is continuous at the origin.
2. Show that $D_{\mathbf{u}} f(0, 0) = 0$ for each $\mathbf{u}$. So $\mathbf{u} \mapsto D_{\mathbf{u}} f(0, 0)$ exists and is linear.
3. Show that $f$ is not differentiable at the origin.

A map whose directional derivatives exist and depend linearly on the direction is Gateaux differentiable. The example shows that this is weaker than the total derivative, even for a continuous function. Fréchet's paper of 1912 compares the differential built from the partial derivatives with the definition of @sec:tot-derivative [@frechet1912].
:::
