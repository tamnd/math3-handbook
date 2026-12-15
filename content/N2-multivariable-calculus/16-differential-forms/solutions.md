---
title: Solutions
---

## Check yourself

::: answer chk:df-why
1. The set is $M = [a, b]$, and its boundary is the point $b$ with the sign $+$ and the point $a$ with the sign $-$. The form is the function $\omega = G$, and $d\omega = G'(x) \, dx$. Then $\int_M d\omega = \int_a^b G' = G(b) - G(a) = \int_{\partial M} \omega$.
2. A 2-form on $\mathbb{R}^5$ has $\binom{5}{2} = 10$ components. The equation $\binom{n}{2} = n(n - 1)/2 = n$ has the solution $n = 3$ for $n \ge 1$. This is why only $\mathbb{R}^3$ has a curl that is a vector field.
:::

::: answer chk:df-one-forms
1. $\omega(1, 1)(2, 3) = 1 \cdot 3 - 1 \cdot 2 = 1$.
2. $df = e^{yz} \, dx + xz e^{yz} \, dy + xy e^{yz} \, dz$.
3. With $x = \cos t$, $y = \sin t$ and $z = t$ the integrand is $-t \sin t + \cos^2 t + \sin t$. The three integrals over $[0, 2\pi]$ are $2\pi$, $\pi$ and $0$, so the answer is $3\pi$.
:::

::: answer chk:df-k-forms
1. $(dx \wedge dz)(\mathbf{u}, \mathbf{v}) = u_1 v_3 - u_3 v_1 = 1 \cdot (-1) - 3 \cdot 0 = -1$.
2. $(dx + 2 \, dy) \wedge (3 \, dx - dy) = -dx \wedge dy + 6 \, dy \wedge dx = -7 \, dx \wedge dy$.
3. $\binom{5}{3} = 10$.
:::

::: answer chk:df-d
1. $d(xy \, dz + z \, dx) = (y \, dx + x \, dy) \wedge dz + dz \wedge dx = x \, dy \wedge dz + (1 - y) \, dz \wedge dx$.
2. By the last line of @eq:df-grad-curl-div with $\mathbf{F} = (x, y, z)$, the answer is $3 \, dx \wedge dy \wedge dz$.
3. The form is $d(xyz)$, so it is exact, and so it is closed.
:::

::: answer chk:df-pullback
1. $\boldsymbol{\varphi}^{*}(x \, dy) = u^2 \, d(uv) = u^2 v \, du + u^3 \, dv$.
2. $(du + dv) \wedge (du - dv) = -du \wedge dv + dv \wedge du = -2 \, du \wedge dv$. The determinant of $D\boldsymbol{\varphi}$ is $-2 < 0$, so $\boldsymbol{\varphi}$ reverses the orientation.
:::

::: answer chk:df-stokes-cube
1. Here $d\omega = dx \wedge dy$ and $\int_{I^2} d\omega = 1$. On the faces $(2, 0)$ and $(2, 1)$ the coordinate $y$ is constant, so $dy$ pulls back to 0. On the face $(1, 0)$ we have $x = 0$. On the face $(1, 1)$, $t \mapsto (1, t)$, the pullback is $dt$, the integral is 1, and the sign is $(-1)^{1+1} = +1$. Both sides are 1.
2. A 3-cube has $3 \cdot 2 = 6$ faces. The signs $(-1)^{i + \alpha}$ are $-1$ for $(1, 0)$, $-1$ for $(2, 1)$ and $+1$ for $(3, 1)$.
:::

::: answer chk:df-poincare
1. For $k = 2$, $(K\omega)(\mathbf{x})(\mathbf{v}) = \int_0^1 t \, (dx \wedge dy)(\mathbf{x}, \mathbf{v}) \, dt = \frac{1}{2}(x v_2 - y v_1)$. So $K\omega = \frac{1}{2}(x \, dy - y \, dx)$, and $d(K\omega) = \frac{1}{2}(dx \wedge dy - dy \wedge dx) = dx \wedge dy$.
2. Yes. The set $U$ is star-shaped with respect to $(1, 0)$, so the Poincaré lemma applies. A function is the polar angle $f$ with values in $(-\pi, \pi)$, given by $f(x, y) = 2 \arctan\big( y / (x + \sqrt{x^2 + y^2}) \big)$. The jump of @fig:df-closed-not-exact sits on the half line that $U$ leaves out.
:::

## Exercises

::: solution exr:df-compute-d
1. $d(x^2 y) \wedge dx + d(e^z) \wedge dy = x^2 \, dy \wedge dx + e^z \, dz \wedge dy = -x^2 \, dx \wedge dy - e^z \, dy \wedge dz$.
2. $d(\sin(xy)) \wedge dz \wedge dx = x \cos(xy) \, dy \wedge dz \wedge dx = x \cos(xy) \, dx \wedge dy \wedge dz$. The term with $dx$ is 0, because $dx$ appears twice.
3. The result is a 3-form on $\mathbb{R}^2$, so it is 0. In detail, $f_x \, dx \wedge dx \wedge dy + f_y \, dy \wedge dx \wedge dy = 0$.
4. $dx_1 \wedge dx_2 + dx_3 \wedge dx_4$.
:::

::: solution exr:df-wedge
1. $\alpha \wedge \beta = xz \, dx \wedge dx - x \, dx \wedge dz + yz \, dy \wedge dx - y \, dy \wedge dz = -y \, dy \wedge dz + x \, dz \wedge dx - yz \, dx \wedge dy$.
2. Only the term without $dy$ survives: $\alpha \wedge \beta \wedge \gamma = x \, dz \wedge dx \wedge dy = x \, dx \wedge dy \wedge dz$. Also $\beta \wedge \beta = 0$, as for each 1-form.
3. At $(1, 1, 1)$, $\alpha \wedge \beta = -dy \wedge dz + dz \wedge dx - dx \wedge dy$. On $\mathbf{u}$, $\mathbf{v}$ the three basic forms give $0$, $-1$ and $1$, so the value is $0 - 1 - 1 = -2$. In the second way, $\alpha = dx + dy$ and $\beta = dx - dz$ at this point, with $\alpha(\mathbf{u}) = 1$, $\alpha(\mathbf{v}) = 1$, $\beta(\mathbf{u}) = 1$ and $\beta(\mathbf{v}) = -1$. The determinant is $1 \cdot (-1) - 1 \cdot 1 = -2$.
:::

::: solution exr:df-line-integral-form
1. $\omega = df$ for $f = x^2 y + z$. The curve runs from $(1, 0, 0)$ to $(-1, 0, \pi)$, so $\int_{\boldsymbol{\gamma}} \omega = \pi - 0 = \pi$.
2. The integrand is $-2 \sin^2 t \cos t + \cos^3 t + 1$. The first term has the antiderivative $-\frac{2}{3} \sin^3 t$, which is 0 at both ends. The second term is odd about $t = \pi/2$, so its integral over $[0, \pi]$ is 0. The answer is $\pi$.
3. The integrand is $\sin^2 t + \cos^2 t = 1$, so the integral is $\pi$.
:::

::: solution exr:df-closed-exact
1. Closed, with $\eta = xy$.
2. Not closed: $d\omega = dy \wedge dx - dx \wedge dy = -2 \, dx \wedge dy$.
3. Closed: $d\omega = \partial_x(yz) \, dx \wedge dy \wedge dz = 0$. Try $\eta = g \, dz$. Then $d\eta = g_x \, dx \wedge dz + g_y \, dy \wedge dz$, so we need $g_x = 0$ and $g_y = yz$. The function $g = y^2 z / 2$ works, and $\eta = \frac{1}{2} y^2 z \, dz$.
4. Not closed: $d\omega = (1 + 1) \, dx \wedge dy \wedge dz$.
:::

::: solution exr:df-dd-vector
1. By the first line of @eq:df-grad-curl-div, $df$ is the work form of $\nabla f$. By the second line, $d(df)$ is the flux form of $\operatorname{curl} \nabla f$. A flux form is 0 exactly when its field is $\mathbf{0}$, so $d(df) = 0$ says $\operatorname{curl} \nabla f = \mathbf{0}$. In the same way, for the work form $\omega$ of $\mathbf{F}$, $d\omega$ is the flux form of $\operatorname{curl} \mathbf{F}$, and $d(d\omega) = \operatorname{div} \operatorname{curl} \mathbf{F} \, dx \wedge dy \wedge dz$.
2. $d(df) = d(f_x \, dx + f_y \, dy) = (f_{yx} - f_{xy}) \, dx \wedge dy = 0$: the scalar curl of a gradient field is 0.
3. For a 2-form $\omega$ on $\mathbb{R}^3$, $d(d\omega)$ is a 4-form on $\mathbb{R}^3$, and each 4-form on $\mathbb{R}^3$ is 0.
:::

::: solution exr:df-polar
1. With @ex:df-polar-pullback, $\mathbf{P}^{*}(x \, dx + y \, dy) = r \cos\theta (\cos\theta \, dr - r \sin\theta \, d\theta) + r \sin\theta (\sin\theta \, dr + r \cos\theta \, d\theta) = r \, dr$. In the same way $\mathbf{P}^{*}(-y \, dx + x \, dy) = r^2 \, d\theta$.
2. The coefficient $1/(x^2 + y^2)$ pulls back to $1/r^2$. So $\mathbf{P}^{*} d\theta = r^2 \, d\theta / r^2 = d\theta$.
3. Let $b(t) = (1, 2\pi t)$. Then $c = \mathbf{P} \circ b$ and $c^{*} = b^{*} \mathbf{P}^{*}$, so $\int_c d\theta = \int_b \mathbf{P}^{*} d\theta = \int_b d\theta = \int_0^1 2\pi \, dt = 2\pi$.
:::

::: solution exr:df-spherical
1. By @eq:df-pullback-det with $g = 1$, $\mathbf{S}^{*}(dx \wedge dy \wedge dz) = \det D\mathbf{S} \; d\rho \wedge d\varphi \wedge d\theta$, and the determinant is $\rho^2 \sin\varphi$.
2. By @eq:df-pullback-value and @eq:df-two-form-flux with $\mathbf{F}(\mathbf{x}) = \mathbf{x}$, the coefficient of $\boldsymbol{\sigma}^{*} \omega$ is $\boldsymbol{\sigma} \cdot (\boldsymbol{\sigma}_\varphi \times \boldsymbol{\sigma}_\theta)$. Here $\boldsymbol{\sigma}_\varphi = (\cos\varphi \cos\theta, \cos\varphi \sin\theta, -\sin\varphi)$, $\boldsymbol{\sigma}_\theta = (-\sin\varphi \sin\theta, \sin\varphi \cos\theta, 0)$ and $\boldsymbol{\sigma}_\varphi \times \boldsymbol{\sigma}_\theta = \sin\varphi \, \boldsymbol{\sigma}$. Since $\lVert \boldsymbol{\sigma} \rVert = 1$, the coefficient is $\sin\varphi$.
3. Let $L(s, t) = (\pi s, 2\pi t)$, so that $c = \boldsymbol{\sigma} \circ L$. Then $c^{*} \omega = L^{*}(\sin\varphi \, d\varphi \wedge d\theta) = 2\pi^2 \sin(\pi s) \, ds \wedge dt$, and $\int_c \omega = 2\pi^2 \int_0^1 \sin(\pi s) \, ds = 2\pi^2 \cdot \frac{2}{\pi} = 4\pi$.
:::

::: solution exr:df-stokes-check
1. $\partial c = -c_{(1,0)} + c_{(1,1)} + c_{(2,0)} - c_{(2,1)}$. The boundary of a 1-cube $b$ is $b(1) - b(0)$. So
$$ \partial(\partial c) = -\big( c(0,1) - c(0,0) \big) + \big( c(1,1) - c(1,0) \big) + \big( c(1,0) - c(0,0) \big) - \big( c(1,1) - c(0,1) \big) = 0 . $$
2. $d\omega = dz \wedge dx$, and $c^{*}(dz \wedge dx) = (t \, ds + s \, dt) \wedge ds = -s \, ds \wedge dt$. So $\int_c d\omega = -\int_0^1 \int_0^1 s \, ds \, dt = -\frac{1}{2}$. On the faces $(1, 0)$ and $(1, 1)$ the coordinate $x$ is constant, and on the face $(2, 0)$ we have $z = 0$, so these faces give 0. The face $(2, 1)$ is $s \mapsto (s, 1, s)$, the pullback of $z \, dx$ is $s \, ds$, and its sign is $-1$. So $\int_{\partial c} \omega = -\frac{1}{2}$ as well.
:::

::: solution exr:df-pullback-comp
1. $\boldsymbol{\varphi}^{*} \omega = v \, d(uv) = v^2 \, du + uv \, dv$, and $d(\boldsymbol{\varphi}^{*} \omega) = 2v \, dv \wedge du + v \, du \wedge dv = -v \, du \wedge dv$.
2. $d\omega = dy \wedge dz$, and $\boldsymbol{\varphi}^{*}(dy \wedge dz) = dv \wedge (v \, du + u \, dv) = -v \, du \wedge dv$. The two results agree.
3. The pullback is a 3-form on $\mathbb{R}^2$, so it is 0. The image of $\boldsymbol{\varphi}$ is a surface, and a surface has no volume.
:::

## Hints

::: hint exr:df-green-cube
1. The map $c$ takes the boundary of the square onto $\partial D$. With the signs, the faces run around the square counterclockwise (@fig:df-cube-boundary), and $\det Dc > 0$ keeps this direction.
2. The left side is $\int_{[0, 1]^2} c^{*}(d\omega) = \int_D d\omega$ by @eq:df-cov-forms, and the right side is the line integral around $\partial D$.
3. The proof works on the square with Fubini's theorem and the fundamental theorem of calculus, and the pullback carries the result to $c$.
:::

::: hint exr:df-poincare-one
1. Use the chain rule, and then the closed condition $\partial a_i / \partial x_j = \partial a_j / \partial x_i$.
2. Differentiate under the integral sign with @lem:li-differentiate-under, and use part 1 and the fundamental theorem of calculus.
:::

::: hint exr:df-annulus
1. The faces $(1, 0)$ and $(1, 1)$ are the circles of radius 1 and 2, counterclockwise, with the signs $-1$ and $+1$. The faces $(2, 0)$ and $(2, 1)$ are both $s \mapsto (1 + s, 0)$, with opposite signs.
2. Apply @thm:stokes-cube with $d\omega = 0$.
3. The theorem says that the two integrals are equal, not that they are 0.
:::

::: hint exr:df-sphere-not-exact
1. The field has divergence 0 (@ex:sg-radial). Use the last line of @eq:df-grad-curl-div.
2. The faces $s = 0$ and $s = 1$ map to the poles, so each 1-form pulls back to 0 on them. The faces $t = 0$ and $t = 1$ are the same half meridian with opposite signs.
3. On the unit sphere $\lVert \mathbf{x} \rVert = 1$, so @exr:df-spherical gives $\int_c \omega = 4\pi$. If $\omega = d\eta$, then @thm:stokes-cube and part 2 give 0.
:::

::: hint exr:df-lean
1. A statement is `example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] (ω : E → E [⋀^Fin 1]→L[ℝ] ℝ) (h : ContDiff ℝ ∞ ω) : extDeriv (extDeriv ω) = 0`. The proof is `extDeriv_extDeriv h _`, where the second argument proves `minSmoothness ℝ 2 ≤ ∞`. The lemma `minSmoothness_of_isRCLikeNormedField` rewrites `minSmoothness ℝ 2` to `2`, and `norm_cast` or `simp` closes the rest.
2. A 1-form on $\mathbb{R}^3$ is the work form of a field $\mathbf{F}$, and the statement is $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$.
:::

::: hint exr:df-poincare-k
1. The value $dx_I(\mathbf{x}, \mathbf{v}_1, \dots, \mathbf{v}_{k-1})$ is a determinant with the first column $(x_{i_1}, \dots, x_{i_k})$. Expand it along that column.
2. Let $A(\mathbf{x}) = \int_0^1 t^{k-1} a(t\mathbf{x}) \, dt$ and $B_j(\mathbf{x}) = \int_0^1 t^k \, \partial_j a(t\mathbf{x}) \, dt$, so that $\partial_j A = B_j$. The terms of $d(K\omega)$ with $dx_{i_l} \wedge dx_{I \setminus i_l}$ give $k A \, dx_I$. The terms with $\partial_j A$ cancel against the terms of $K(d\omega)$ with $x_{i_l}$. What remains is $\big( kA + \sum_j x_j B_j \big) dx_I$, and $\frac{d}{dt}\big( t^k a(t\mathbf{x}) \big)$ is the integrand of this coefficient.
:::
