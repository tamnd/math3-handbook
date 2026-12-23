---
title: Exercises
---

::: exercise exr:df-compute-d {level=1}
Compute the exterior derivative of each form.

1. $x^2 y \, dx + e^z \, dy$ on $\mathbb{R}^3$.
2. $\sin(xy) \, dz \wedge dx$ on $\mathbb{R}^3$.
3. $f(x, y) \, dx \wedge dy$ on $\mathbb{R}^2$, for a smooth function $f$.
4. $x_1 \, dx_2 + x_3 \, dx_4$ on $\mathbb{R}^4$.
:::

::: exercise exr:df-wedge {level=1}
On $\mathbb{R}^3$ let $\alpha = x \, dx + y \, dy$, $\beta = z \, dx - dz$ and $\gamma = dy$.

1. Compute $\alpha \wedge \beta$ and write it in the basis $dy \wedge dz$, $dz \wedge dx$, $dx \wedge dy$.
2. Compute $\alpha \wedge \beta \wedge \gamma$ and $\beta \wedge \beta$.
3. At the point $(1, 1, 1)$, compute $(\alpha \wedge \beta)(\mathbf{u}, \mathbf{v})$ for $\mathbf{u} = (1, 0, 0)$ and $\mathbf{v} = (0, 1, 1)$ in two ways: from part 1, and from part 3 of @prop:df-wedge-rules.
:::

::: exercise exr:df-line-integral-form {level=1}
Let $\boldsymbol{\gamma}(t) = (\cos t, \sin t, t)$ for $0 \le t \le \pi$.

1. Show that $\omega = 2xy \, dx + x^2 \, dy + dz$ is the differential of a function $f$, and compute $\int_{\boldsymbol{\gamma}} \omega$ with @eq:df-gradient-theorem.
2. Compute the same integral with @eq:df-line-integral.
3. Compute $\int_{\boldsymbol{\gamma}} (-y \, dx + x \, dy)$.
:::

::: exercise exr:df-closed-exact {level=1}
Decide if each form on $\mathbb{R}^3$ is closed. For each closed form, find a form $\eta$ with $d\eta = \omega$.

1. $\omega = y \, dx + x \, dy$.
2. $\omega = y \, dx - x \, dy$.
3. $\omega = yz \, dy \wedge dz$.
4. $\omega = x \, dy \wedge dz + y \, dz \wedge dx$.
:::

::: exercise exr:df-dd-vector {level=2}
1. Use @eq:df-grad-curl-div to show that @thm:d-squared-zero for 0-forms on $\mathbb{R}^3$ is the identity $\operatorname{curl} \nabla f = \mathbf{0}$, and for 1-forms it is $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$.
2. What does @thm:d-squared-zero say for 0-forms on $\mathbb{R}^2$, in the language of Chapter 13?
3. Why does @thm:d-squared-zero say nothing for 2-forms on $\mathbb{R}^3$?
:::

::: exercise exr:df-polar {level=2}
Let $\mathbf{P}(r, \theta) = (r \cos\theta, r \sin\theta)$ on $(0, \infty) \times \mathbb{R}$.

1. Compute $\mathbf{P}^{*}(x \, dx + y \, dy)$ and $\mathbf{P}^{*}(-y \, dx + x \, dy)$.
2. Show that $\mathbf{P}^{*} d\theta = d\theta$, where $d\theta$ on the left is the angle form @eq:df-angle-form and on the right is the differential of the coordinate $\theta$.
3. Let $c(t) = (\cos 2\pi t, \sin 2\pi t)$. Write $c = \mathbf{P} \circ b$ with a 1-cube $b$ in the $(r, \theta)$-plane, and compute $\int_c d\theta$ as $\int_b \mathbf{P}^{*} d\theta$.
:::

::: exercise exr:df-spherical {level=2}
Let $\mathbf{S}(\rho, \varphi, \theta) = (\rho \sin\varphi \cos\theta, \ \rho \sin\varphi \sin\theta, \ \rho \cos\varphi)$ be the spherical map of @def:spherical-map. In this exercise we use its formula for all real $\varphi$ and $\theta$.

1. Use @eq:df-pullback-det and @prop:chain-spherical-determinant to show that $\mathbf{S}^{*}(dx \wedge dy \wedge dz) = \rho^2 \sin\varphi \, d\rho \wedge d\varphi \wedge d\theta$.
2. Let $\boldsymbol{\sigma}(\varphi, \theta) = \mathbf{S}(1, \varphi, \theta)$ and $\omega = x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy$. Show that $\boldsymbol{\sigma}^{*} \omega = \sin\varphi \, d\varphi \wedge d\theta$.
3. Let $c(s, t) = \boldsymbol{\sigma}(\pi s, 2\pi t)$. Compute $\int_c \omega$.
:::

::: exercise exr:df-stokes-check {level=2}
1. Let $c$ be a singular 2-cube. Write $\partial c$ as a chain of four 1-cubes, and show that $\partial(\partial c) = 0$: each corner of the square appears twice, with opposite signs.
2. Let $c(s, t) = (s, t, st)$ and $\omega = z \, dx$ on $\mathbb{R}^3$. Compute $\int_c d\omega$ and $\int_{\partial c} \omega$, and check that they are equal.
:::

::: exercise exr:df-pullback-comp {level=2}
Let $\boldsymbol{\varphi}(u, v) = (u^2, v, uv)$ from $\mathbb{R}^2$ to $\mathbb{R}^3$, and let $\omega = y \, dz$.

1. Compute $\boldsymbol{\varphi}^{*} \omega$ and $d(\boldsymbol{\varphi}^{*} \omega)$.
2. Compute $d\omega$ and $\boldsymbol{\varphi}^{*}(d\omega)$, and check @thm:pullback-commutes-d.
3. Compute $\boldsymbol{\varphi}^{*}(dx \wedge dy \wedge dz)$ without a computation, and explain your answer.
:::

::: exercise exr:df-green-cube {level=3}
Let $c$ be a singular 2-cube in $\mathbb{R}^2$ that is a diffeomorphism from an open set that contains $[0, 1]^2$ onto its image, with $\det Dc > 0$. Let $D = c([0, 1]^2)$ and $\omega = P \, dx + Q \, dy$.

1. Show that the four faces of $c$, with the signs of @eq:df-cube-boundary, run around $\partial D$ once, counterclockwise.
2. Derive @eq:df-stokes-cube for $c$ and $\omega$ from Green's theorem for $D$.
3. Explain why the proof of @thm:stokes-cube does not need Green's theorem.
:::

::: exercise exr:df-poincare-one {level=3}
Let $U \subseteq \mathbb{R}^n$ be open and star-shaped with respect to $\mathbf{0}$, and let $\omega = a_1 \, dx_1 + \dots + a_n \, dx_n$ be a closed 1-form on $U$. Let $f = K\omega$ as in @eq:df-cone, so $f(\mathbf{x}) = \int_0^1 \sum_i a_i(t\mathbf{x}) \, x_i \, dt$.

1. Show that $\frac{\partial}{\partial x_j} \big( \sum_i a_i(t\mathbf{x}) \, x_i \big) = \frac{d}{dt} \big( t \, a_j(t\mathbf{x}) \big)$.
2. Conclude that $df = \omega$.
:::

::: exercise exr:df-annulus {level=3}
Let $c(s, t) = \big( (1 + s) \cos 2\pi t, \ (1 + s) \sin 2\pi t \big)$, a singular 2-cube whose image is the ring $1 \le \lVert \mathbf{x} \rVert \le 2$.

1. Compute the four faces of $c$ and $\partial c$. Show that the faces $(2, 0)$ and $(2, 1)$ are the same 1-cube.
2. Let $\omega$ be a closed 1-form on $\mathbb{R}^2 \setminus \{\mathbf{0}\}$. Show that its integral around the circle of radius 2 equals its integral around the circle of radius 1, both counterclockwise.
3. The angle form gives $2\pi$ around both circles. Explain why this does not contradict @thm:stokes-cube, although the ring has a hole.
:::

::: exercise exr:df-sphere-not-exact {level=3}
Let $\omega = (x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy) / \lVert \mathbf{x} \rVert^3$ on $\mathbb{R}^3 \setminus \{\mathbf{0}\}$, the flux form of the inverse square field.

1. Show that $\omega$ is closed.
2. Let $c(s, t) = \mathbf{S}(1, \pi s, 2\pi t)$, the unit sphere as a singular 2-cube. Show that $\int_{\partial c} \eta = 0$ for each 1-form $\eta$.
3. Compute $\int_c \omega$, and conclude that $\omega$ is not exact.
:::

::: exercise exr:df-lean {level=3 lean=true}
In Mathlib a $k$-form on a real normed space $E$ is a map `ω : E → E [⋀^Fin k]→L[ℝ] ℝ`, which gives at each point a continuous alternating map of $k$ vectors. The exterior derivative is `extDeriv`, and the lemma `extDeriv_extDeriv` says `extDeriv (extDeriv ω) = 0` under the hypotheses `ContDiff ℝ r ω` and `minSmoothness ℝ 2 ≤ r`.

1. State in Lean: for each 1-form `ω` on $E$ of class $C^\infty$, `extDeriv (extDeriv ω) = 0`. Prove it with `extDeriv_extDeriv`.
2. For $E = \mathbb{R}^3$, which identity of Chapter 15 is this statement?
:::

::: lean exr:df-lean
:::

::: exercise exr:df-poincare-k {level=4 source=spivak1965}
Prove @eq:df-homotopy-formula. Let $U$ be open and star-shaped with respect to $\mathbf{0}$, and let $\omega = a \, dx_I$ with $I = (i_1, \dots, i_k)$.

1. Use @eq:df-dx-list to write $K\omega$ in coordinates:
$$ K\omega(\mathbf{x}) = \sum_{l=1}^{k} (-1)^{l-1} \Big( \int_0^1 t^{k-1} a(t\mathbf{x}) \, dt \Big) \, x_{i_l} \, dx_{i_1} \wedge \dots \wedge \widehat{dx_{i_l}} \wedge \dots \wedge dx_{i_k} . $$
2. Compute $d(K\omega)$ and $K(d\omega)$, and show that their sum is $\omega$.
:::
