---
title: Solutions
---

## Check yourself

::: answer chk:tot-partial
$f_x = e^x \cos y$ and $f_y = -e^x \sin y$. For the directional derivative put $\varphi(t) = f(t\cos\theta, t\sin\theta) = e^{t\cos\theta} \cos(t\sin\theta)$. Then $\varphi'(t) = \cos\theta \, e^{t\cos\theta} \cos(t\sin\theta) - \sin\theta \, e^{t\cos\theta} \sin(t\sin\theta)$, so $D_{\mathbf{u}} f(0, 0) = \varphi'(0) = \cos\theta$.
:::

::: answer chk:tot-not-enough
For $\mathbf{u} = (1, -1)$ we get $u_1^2/u_2 = -1$, and for $\mathbf{u} = (2, 1)$ we get $4/1 = 4$. On the line $y = 0$ the function $g$ is 0 at each point, so its restriction to this line is constant and continuous. The function $g$ on $\mathbb{R}^2$ is still not continuous at the origin.
:::

::: answer chk:tot-derivative
$f(1 + h, 2 + k) - f(1, 2) = 2h + 4k + h^2 + k^2$. With $T(h, k) = 2h + 4k$ the error is $h^2 + k^2 = \lVert (h, k) \rVert^2$, and divided by $\lVert (h, k) \rVert$ it tends to 0. So $Df(1, 2)(h, k) = 2h + 4k$. The function $g$ is not continuous at the origin, so by @prop:differentiable-continuous-rn it is not differentiable there.
:::

::: answer chk:tot-jacobian
The rows are the partial derivatives of $x + y$, $xy$ and $e^x$: $(1 \;\; 1)$, $(y \;\; x)$ and $(e^x \;\; 0)$. At $(0, 1)$ the matrix is
$$ \begin{pmatrix} 1 & 1 \\ 1 & 0 \\ 1 & 0 \end{pmatrix} . $$
:::

::: answer chk:tot-c1
$f_x = 2xy\cos(x^2 y) + e^{x - y}$ and $f_y = x^2 \cos(x^2 y) - e^{x - y}$. Both are continuous on $\mathbb{R}^2$, so $f$ is of class $C^1$ and differentiable at each point by @thm:c1-implies-differentiable. At the origin $f_x = 1$ and $f_y = -1$, so $Df(0, 0)(h, k) = h - k$.
:::

::: answer chk:tot-gradient
$\nabla f = (2x, 4y)$, which is $(2, 2)$ at $(1, 0.5)$. The direction of steepest ascent is $(1, 1)/\sqrt{2}$, and the largest rate is $\lVert (2, 2) \rVert = 2\sqrt{2}$. Since $f(1, 0.5) = 1.5$, the tangent plane is $z = 1.5 + 2(x - 1) + 2(y - 0.5)$, or $z = 2x + 2y - 1.5$.
:::

## Exercises

::: solution exr:tot-partial-practice
1. $f_x = 3x^2 y^2 - 4y$ and $f_y = 2x^3 y - 4x + 5y^4$.
2. By the chain rule of N1, $f_x = \dfrac{1}{1 + y^2/x^2} \cdot \Big(-\dfrac{y}{x^2}\Big) = -\dfrac{y}{x^2 + y^2}$ and $f_y = \dfrac{1}{1 + y^2/x^2} \cdot \dfrac{1}{x} = \dfrac{x}{x^2 + y^2}$.
3. $\partial_1 f = 2xz \, e^{x^2 + y^2}$, $\partial_2 f = 2yz \, e^{x^2 + y^2}$ and $\partial_3 f = e^{x^2 + y^2}$.
4. $f(\mathbf{x}) = c_1 x_1 + \dots + c_n x_n$, so $\partial_i f = c_i$ at each point.
:::

::: solution exr:tot-gradient-practice
1. $f_x = 2xy + 1/(x + y)$ and $f_y = x^2 + 1/(x + y)$, so $\nabla f(1, 1) = (5/2, \, 3/2)$.
2. $\nabla f = (y + z, \, x + z, \, x + y) = (5, 4, 3)$ at $(1, 2, 3)$. The function is a polynomial, so it is differentiable, and @prop:directional-from-gradient applies with the unit vector $\mathbf{u} = (1, 1, 1)/\sqrt{3}$. The rate is $(5 + 4 + 3)/\sqrt{3} = 4\sqrt{3}$.
3. $\nabla f = (3x^2 - 3, \, 2y)$, which is $\mathbf{0}$ exactly at $(1, 0)$ and $(-1, 0)$.
:::

::: solution exr:tot-tangent-plane-practice
1. $f(2, 1) = 3$, $f_x = 2x = 4$ and $f_y = -2y = -2$. The plane is $z = 3 + 4(x - 2) - 2(y - 1)$.
2. $f(0, \pi/2) = 1$, $f_x = e^x \sin y = 1$ and $f_y = e^x \cos y = 0$. The plane is $z = 1 + x$.
3. $f_x = y$ and $f_y = x$, so the plane is $z = ab + b(x - a) + a(y - b) = bx + ay - ab$. At $(0, 0)$ it is $z = 0$. The graph meets this plane where $xy = 0$, which is the union of the $x$ axis and the $y$ axis.
:::

::: solution exr:tot-jacobian-practice
1. $J_{\mathbf{f}} = \begin{pmatrix} 2x & -2y \\ 2y & 2x \end{pmatrix}$, with determinant $4x^2 + 4y^2$.
2. $J_{\mathbf{f}} = \begin{pmatrix} 1 & 2 & 3 \\ yz & xz & xy \end{pmatrix}$.
3. $J_{\mathbf{f}}(t)$ is the column $(-\sin t, \, \cos t, \, 1)$, the velocity of the helix.
:::

::: solution exr:tot-polar-spherical
1. By @ex:tot-polar-jacobian,
$$ J_{\mathbf{P}}(2, \pi/3) = \begin{pmatrix} 1/2 & -\sqrt{3} \\ \sqrt{3}/2 & 1 \end{pmatrix} , \qquad \mathbf{P}(2, \pi/3) = (1, \sqrt{3}) . $$
With $\mathbf{h} = (0.01, 0.02)$ we get $J_{\mathbf{P}}\mathbf{h} \approx (-0.02964, \, 0.02866)$, so $\mathbf{P}(2.01, \pi/3 + 0.02) \approx (0.97036, \, 1.76071)$. The true value is $(0.96999, \, 1.76046)$.
2. The columns of $J_{\mathbf{S}}$ are the partial derivatives with respect to $\rho$, $\varphi$ and $\theta$:
$$ \partial_\rho \mathbf{S} = (\sin\varphi\cos\theta, \, \sin\varphi\sin\theta, \, \cos\varphi) , \qquad \partial_\varphi \mathbf{S} = (\rho\cos\varphi\cos\theta, \, \rho\cos\varphi\sin\theta, \, -\rho\sin\varphi) , $$
$$ \partial_\theta \mathbf{S} = (-\rho\sin\varphi\sin\theta, \, \rho\sin\varphi\cos\theta, \, 0) . $$
We expand the determinant along the third row $(\cos\varphi, \, -\rho\sin\varphi, \, 0)$. The minor of the first entry is $\rho^2 \cos\varphi \sin\varphi (\cos^2\theta + \sin^2\theta) = \rho^2 \cos\varphi\sin\varphi$, and the minor of the second entry is $\rho \sin^2\varphi$. So the determinant is $\cos\varphi \cdot \rho^2 \cos\varphi\sin\varphi + \rho\sin\varphi \cdot \rho\sin^2\varphi = \rho^2 \sin\varphi$.
3. $\partial_\rho \mathbf{S} \cdot \partial_\varphi \mathbf{S} = \rho\sin\varphi\cos\varphi - \rho\cos\varphi\sin\varphi = 0$, and the other two dot products vanish in the same way, since the terms in $\sin\theta\cos\theta$ cancel. The lengths are 1, $\rho$ and $\rho|\sin\varphi|$. Their product $\rho^2 \sin\varphi$ is the absolute value of the determinant for $0 \le \varphi \le \pi$, as it must be for orthogonal columns.
:::

::: solution exr:tot-differentiable-not-c1
1. $|f(\mathbf{h})| \le \lVert \mathbf{h} \rVert^2$, so $|f(\mathbf{h}) - f(\mathbf{0}) - 0| / \lVert \mathbf{h} \rVert \le \lVert \mathbf{h} \rVert \to 0$. So @eq:tot-derivative holds with $T = 0$.
2. Write $r = \sqrt{x^2 + y^2}$, so that $\partial r / \partial x = x/r$. Then
$$ f_x(x, y) = 2x \sin(1/r) + r^2 \cos(1/r) \cdot \Big(-\frac{1}{r^2}\Big) \cdot \frac{x}{r} = 2x\sin(1/r) - \frac{x}{r}\cos(1/r) . $$
For $x > 0$ and $y = 0$ this is $2x\sin(1/x) - \cos(1/x)$. At $x = 1/(2k\pi)$ it is $-1$, and at $x = 1/((2k + 1)\pi)$ it is $1$. Both sequences tend to 0, so $f_x(x, 0)$ has no limit as $x \to 0^+$.
3. On the open set $\mathbb{R}^2 \setminus \{\mathbf{0}\}$ both partial derivatives are continuous, by the formula of part 2 and the same formula for $f_y$. So $f$ is differentiable there by @thm:c1-implies-differentiable, and at $\mathbf{0}$ by part 1. By part 2 the function $f_x$ is not continuous at $\mathbf{0}$, so $f$ is not of class $C^1$ on $\mathbb{R}^2$.
:::

::: solution exr:tot-square-root
1. On both axes $f = 0$, so the difference quotients at the origin are 0, and $f_x(0, 0) = f_y(0, 0) = 0$. Since $|xy| \le (x^2 + y^2)/2$, we have $f(x, y) \le \lVert (x, y) \rVert / \sqrt{2}$, which tends to 0.
2. If $f$ were differentiable at the origin, then $Df(0, 0) = 0$ by @thm:jacobian-represents-derivative, and $f(\mathbf{h}) / \lVert \mathbf{h} \rVert$ would tend to 0. At $\mathbf{h} = (t, t)$ with $t \ne 0$ we get $f(\mathbf{h}) = |t|$ and $\lVert \mathbf{h} \rVert = \sqrt{2}\,|t|$. The quotient is $1/\sqrt{2}$ for each $t$, so it does not tend to 0.
:::

::: solution exr:tot-norm-derivative
1. On the open set $\mathbb{R}^n \setminus \{\mathbf{0}\}$ we have $f = (x_1^2 + \dots + x_n^2)^{1/2}$, and by the chain rule of N1 $\partial_i f(\mathbf{x}) = x_i / \lVert \mathbf{x} \rVert$. These functions are continuous there, so $f$ is differentiable at each $\mathbf{a} \ne \mathbf{0}$ with $\nabla f(\mathbf{a}) = \mathbf{a} / \lVert \mathbf{a} \rVert$.
2. $\big(f(t\mathbf{e}_i) - f(\mathbf{0})\big)/t = |t|/t$, which is $1$ for $t > 0$ and $-1$ for $t < 0$. It has no limit, so $\partial_i f(\mathbf{0})$ does not exist, and by @thm:jacobian-represents-derivative $f$ is not differentiable at $\mathbf{0}$.
3. The gradient is the unit vector that points from the origin to $\mathbf{a}$. So $f$ grows fastest straight away from the origin, at the rate 1. The level sets $\{f = c\}$ for $c > 0$ are the spheres of radius $c$ around the origin, and the gradient is orthogonal to them.
:::

::: solution exr:tot-product-rule
By @eq:tot-remainder, $f(\mathbf{a} + \mathbf{h}) = A + B + C$ and $g(\mathbf{a} + \mathbf{h}) = A' + B' + C'$, with $A = f(\mathbf{a})$, $B = Df(\mathbf{a})\mathbf{h}$, $C = \lVert \mathbf{h} \rVert \varepsilon_1(\mathbf{h})$, and $A'$, $B'$, $C'$ the same terms for $g$. The product is $AA' + (AB' + BA') + R$ with
$$ R = BB' + AC' + CA' + BC' + CB' + CC' . $$
The map $\mathbf{h} \mapsto AB' + BA'$ is linear. We show that $R / \lVert \mathbf{h} \rVert \to 0$. With the operator norms, $|B| \le \lVert Df(\mathbf{a}) \rVert \, \lVert \mathbf{h} \rVert$ and $|B'| \le \lVert Dg(\mathbf{a}) \rVert \, \lVert \mathbf{h} \rVert$. So $|BB'| / \lVert \mathbf{h} \rVert \le \lVert Df(\mathbf{a}) \rVert \, \lVert Dg(\mathbf{a}) \rVert \, \lVert \mathbf{h} \rVert \to 0$. Next, $AC' / \lVert \mathbf{h} \rVert = f(\mathbf{a}) \varepsilon_2(\mathbf{h}) \to 0$, and $CA'$ is similar. Each of $BC'$, $CB'$ and $CC'$ is $\lVert \mathbf{h} \rVert$ times a bounded factor times $\varepsilon_1$ or $\varepsilon_2$, and the same argument applies. This gives the formula for $D(fg)(\mathbf{a})$. Its matrix is $f(\mathbf{a}) J_g(\mathbf{a}) + g(\mathbf{a}) J_f(\mathbf{a})$, which gives the formula for the gradient.
:::

::: solution exr:tot-product-lean
Mathlib has the derivatives of the projections, `hasFDerivAt_fst` and `hasFDerivAt_snd`, and the product rule `HasFDerivAt.mul`. For $c = \mathrm{fst}$ and $d = \mathrm{snd}$ the product rule gives the derivative $c(\mathbf{p}) \, d' + d(\mathbf{p}) \, c' = p_1 \, \mathrm{snd} + p_2 \, \mathrm{fst}$:

```lean
example (p : ℝ × ℝ) :
    HasFDerivAt (fun q : ℝ × ℝ => q.1 * q.2)
      (p.1 • ContinuousLinearMap.snd ℝ ℝ ℝ + p.2 • ContinuousLinearMap.fst ℝ ℝ ℝ) p :=
  hasFDerivAt_fst.mul hasFDerivAt_snd

example (p h : ℝ × ℝ) :
    (p.1 • ContinuousLinearMap.snd ℝ ℝ ℝ + p.2 • ContinuousLinearMap.fst ℝ ℝ ℝ) h
      = p.1 * h.2 + p.2 * h.1 := by
  simp
```

The second statement unfolds the sum and the multiples of continuous linear maps, which `simp` does with the lemmas for `add_apply`, `smul_apply`, `fst` and `snd`. The result $p_1 k + p_2 h$ is the derivative of @ex:tot-derivative-examples. The matrix of this map is the row $(p_2 \;\; p_1)$, and for maps between the spaces `Fin n → ℝ` Mathlib computes such matrices with `LinearMap.toMatrix'`.
:::

::: hint exr:tot-weaker-c1
Write $f(a + h, b + k) - f(a, b) = \big[f(a + h, b + k) - f(a + h, b)\big] + \big[f(a + h, b) - f(a, b)\big]$. In the first bracket only $y$ moves, so the mean value theorem gives $k \, f_y(a + h, b + \theta k)$ with $0 < \theta < 1$, and the continuity of $f_y$ at $(a, b)$ controls $f_y(a + h, b + \theta k) - f_y(a, b)$. The second bracket is $h f_x(a, b) + h \, \varepsilon(h)$ by @prop:linear-approximation. Add the two errors and divide by $\lVert (h, k) \rVert$.
:::

::: hint exr:tot-gradient-level
1. Put $\mathbf{k}(t) = \boldsymbol{\gamma}(t) - \mathbf{a}$. By @eq:tot-remainder, $f(\boldsymbol{\gamma}(t)) - f(\mathbf{a}) = \nabla f(\mathbf{a}) \cdot \mathbf{k}(t) + \lVert \mathbf{k}(t) \rVert \, \varepsilon(\mathbf{k}(t))$, also when $\mathbf{k}(t) = \mathbf{0}$, since $\varepsilon(\mathbf{0}) = 0$. Divide by $t$. The quotient $\mathbf{k}(t)/t$ tends to $\boldsymbol{\gamma}'(0)$, so $\lVert \mathbf{k}(t) \rVert / |t|$ stays bounded, and $\varepsilon(\mathbf{k}(t)) \to 0$ because $\mathbf{k}(t) \to \mathbf{0}$.
2. The function $t \mapsto f(\boldsymbol{\gamma}(t))$ is constant.
3. $f(\cos t, \sin(t)/\sqrt{2}) = \cos^2 t + \sin^2 t = 1$. At $t = 0$ the point is $(1, 0)$, $\nabla f = (2, 0)$ and $\boldsymbol{\gamma}'(0) = (0, 1/\sqrt{2})$.
:::

::: hint exr:tot-mean-value
1. The difference quotient of $\varphi$ at $t$ is the difference quotient of $f$ at $\mathbf{x} + t(\mathbf{y} - \mathbf{x})$ along the vector $\mathbf{y} - \mathbf{x}$. Use @prop:directional-from-gradient.
2. Apply the mean value theorem to $\varphi$ on $[0, 1]$ and then the Cauchy-Schwarz inequality.
3. The angle $\theta \in (-\pi, \pi)$ has the gradient $(-y, x)/(x^2 + y^2)$, of norm $1/\lVert \mathbf{x} \rVert \le 1$ on the annulus. Compare the points $(-1.5, \pm\varepsilon)$ for small $\varepsilon > 0$.
:::

::: hint exr:tot-zero-gradient
On each ball inside $U$ the function $f$ is constant, by @exr:tot-mean-value with $M = 0$. For a path $\boldsymbol{\gamma} \colon [0, 1] \to U$ from $\mathbf{x}$ to $\mathbf{y}$, let $s$ be the supremum of the $t$ such that $f(\boldsymbol{\gamma}(u)) = f(\mathbf{x})$ for all $u \in [0, t]$. Use a ball around $\boldsymbol{\gamma}(s)$ and the continuity of $\boldsymbol{\gamma}$ to show that $s = 1$ and that the supremum is attained.
:::

::: hint exr:tot-frechet-example
1. $|x^3 y| = |x| \cdot |x^2 y| \le |x| \, (x^4 + y^2)/2$.
2. For $u_2 \ne 0$ the difference quotient is $t u_1^3 u_2 / (t^2 u_1^4 + u_2^2)$.
3. By @prop:tot-directional-linear the only candidate is $Df(\mathbf{0}) = 0$. Test the quotient $f(\mathbf{h}) / \lVert \mathbf{h} \rVert$ on the parabola $\mathbf{h} = (x, x^2)$, where $f = x/2$.
:::
