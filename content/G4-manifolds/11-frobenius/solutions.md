---
title: Solutions
---

## Check yourself

::: answer chk:frb-plane-fields
1. By @eq:frb-kernel-frame, $\partial/\partial x$ and $\partial/\partial y + x \, \partial/\partial z$.
2. $(dz - y \, dx)(\partial/\partial z) = 1$. A vertical vector $c \, \partial/\partial z$ gives $c$, so only the zero vector lies in the plane.
3. By @prop:vbd-ts3-trivial, $q$, $X_1(q)$, $X_2(q)$, $X_3(q)$ are orthonormal.
:::

::: answer chk:frb-involutive
1. No. $[\partial/\partial x, \partial/\partial y + x \, \partial/\partial z] = \partial/\partial z$, and a combination $a \, \partial/\partial x + b(\partial/\partial y + x \, \partial/\partial z)$ equals $\partial/\partial z$ for no $a$, $b$.
2. $d\theta = -dx \wedge dy$, so $\theta \wedge d\theta = -dz \wedge dx \wedge dy = -dx \wedge dy \wedge dz$, a contact form.
3. $d\theta = df \wedge dz$, so $\theta \wedge d\theta = f \, dz \wedge df \wedge dz = 0$. Without computing: $\ker\theta = \ker dz$, the horizontal planes, which are integrable.
:::

::: answer chk:frb-frobenius
1. $w = z - x^2$ has $dw = dz - 2x \, dx$. In the chart $(x, y, w)$ the planes are $\ker dw$, spanned by $\partial/\partial x$ and $\partial/\partial y$.
2. Since $x > 0$, $X$ and $Y$ span the same planes as $\partial/\partial x$ and $\partial/\partial y$, which are $\ker dz$ and involutive. But $[X, Y] = \partial/\partial y \ne 0$, while coordinate fields commute. The frame $\partial/\partial x$, $\partial/\partial y$ commutes.
3. Both fields are linear, $X_1 = I\mathbf{x}$ and $X_2 = J\mathbf{x}$ with $J$ the rotation by a right angle, so $[X_1, X_2] = (JI - IJ)\mathbf{x} = 0$. The map $\psi(t_1, t_2) = e^{t_1}(\cos t_2, \sin t_2)$ of the proof gives the chart with $x^1 = \log r$ and with $x^2$ the polar angle.
:::

::: answer chk:frb-foliations
1. The planes $z = c$ for $c \ne 0$, and the plane $z = 0$ without the origin, which is connected.
2. With $\alpha = 1/2$, @prop:vff-kronecker gives the period $4\pi$. The leaf goes twice around in the direction of $u$ and once in the direction of $v$.
3. On $r = 1$, $\theta = -2(x \, dx + y \, dy)$. It gives $-2(-xy + yx) = 0$ on the first field and $0$ on $\partial/\partial z$.
:::

::: answer chk:frb-pde
1. No. With $f = u$ and $g = x$, the two sides of @eq:frb-compatibility are $x$ and $1$.
2. $u(p) = \int_0^1 \omega_{tp}(p) \, dt = \int_0^1 (2t x^2 + 2t y^2) \, dt = x^2 + y^2$.
3. Along the $x$-axis $u' = u$ gives $u(x, 0) = 2e^x$. Along $y$ the equation $u' = 0$ keeps it, so $u = 2e^x$, which satisfies both equations.
:::

::: answer chk:frb-holonomy
1. The four flows give $(x + t, y, z + yt)$, $(x + t, y + t, z + yt)$, $(x, y + t, z - t^2)$ and $(x, y, z - t^2)$. The gap is exactly $(0, 0, -t^2) = t^2 [X, Y]$.
2. The height changes by $\oint y \, dx = \int_0^{2\pi} \sin s \, (-\sin s) \, ds = -\pi$, so the curve ends at $(1, 0, -\pi)$.
3. With $E = [V, S] = (\sin\varphi, -\cos\varphi, 0)$: $[S, E] = \partial E / \partial\varphi = (\cos\varphi, \sin\varphi, 0) = V$. In $[V, E] = DE \, V - DV \, E$ both terms are $0$: $E$ and $V$ depend only on $\varphi$, and neither has a component along $\partial/\partial\varphi$. So $[V, [V, S]] = 0$.
:::

## Exercises

::: solution exr:frb-contact-forms
For the first, $d\theta = -dx \wedge dy + dy \wedge dx = -2 \, dx \wedge dy$ and $\theta \wedge d\theta = -2 \, dx \wedge dy \wedge dz$. For the second, $d\theta = -dx \wedge dy$ and $\theta \wedge d\theta = -dx \wedge dy \wedge dz$. Both are contact forms. In polar coordinates $x \, dy - y \, dx = r^2 \, d\varphi$, and a rotation about the $z$-axis adds a constant to $\varphi$ and keeps $r$ and $z$. So it keeps the second form.
:::

::: solution exr:frb-sphere-rank
$\mathcal{D} = \ker(x_1 dx_1 + \dots + x_n dx_n)$ has rank $n - 1$. Where $x_n \ne 0$, @eq:frb-kernel-frame gives the frame $\partial/\partial x_i - (x_i / x_n) \, \partial/\partial x_n$, $i < n$.
:::

::: solution exr:frb-which-involutive
$\ker dz$ is involutive with the surfaces $z = c$. Since $dz + x \, dx = d(z + x^2/2)$, the second is involutive with the surfaces $z + x^2/2 = c$. For $\theta = dz + x \, dy$, $d\theta = dx \wedge dy$ and $\theta \wedge d\theta = dx \wedge dy \wedge dz \ne 0$, so it is not involutive.
:::

::: solution exr:frb-graph-frame
1. $X$ and $Y$ are the tangent vectors of the graph along $x$ and $y$, and they are independent. The only nonconstant components are along $\partial/\partial z$, so $[X, Y] = (X h_y - Y h_x) \, \partial/\partial z = (h_{yx} - h_{xy}) \, \partial/\partial z = 0$.
2. The spheres are integral manifolds, so the planes are involutive by @thm:frb-integrable-involutive. So the bracket of any two fields in them lies in them, here $[L_x, L_y] = -L_z$ by @eq:vff-rotation-brackets, although it is not $0$.
:::

::: solution exr:frb-radial-planes
1. The planes are $\ker\theta$ with $\theta = x \, dx + y \, dy + z \, dz = d(r^2/2)$. Then $d\theta = 0$, so $\theta \wedge d\theta = 0$.
2. The planes are $\ker\theta$ with $\theta = -y \, dx + x \, dy + dz$. Then $d\theta = 2 \, dx \wedge dy$ and $\theta \wedge d\theta = 2 \, dx \wedge dy \wedge dz \ne 0$. They are not involutive; they form a contact structure.
:::

::: solution exr:frb-steering
Put $\sigma = 1/\cos^2\psi$. Since $S$ is constant, $[V, S] = -\partial V / \partial\psi = -(\sigma / \ell) \, \partial/\partial\varphi$. Call it $E$. It depends only on $\psi$, and $V$ has no component along $\partial/\partial\psi$, so $DE \, V = 0$ and
$$ [V, E] = -DV \, E = \frac{\sigma}{\ell} \frac{\partial V}{\partial \varphi} = \frac{\sigma}{\ell} \Big( -\sin\varphi \, \frac{\partial}{\partial x} + \cos\varphi \, \frac{\partial}{\partial y} \Big) . $$
$S$ gives the direction of $\psi$, and $E$ that of $\varphi$. The parts of $V$ and $[V, E]$ along $x$, $y$ have the determinant $\sigma / \ell \ne 0$. So the four fields span. By @thm:frb-chow the car reaches every configuration; it can park.
:::

::: solution exr:frb-compat-exp
With $f = g = u$ both sides of @eq:frb-compatibility are $u$. Along $x$, $u(x, 0) = c e^x$, and along $y$, $u = c e^{x + y}$. For $g = 2u$ both sides are $2u$, so it is compatible, with $u = c e^{x + 2y}$.
:::

::: solution exr:frb-rank-two
1. Take a frame $X_1, X_2$ and straighten $X_1$. Then $Y = X_2 - (X_2 y^1) X_1$ has no component along $\partial/\partial y^1$, and $(a, b) \ne 0$ since $Y$ and $X_1$ are independent.
2. $[\partial/\partial y^1, Y] = a_1 \, \partial/\partial y^2 + b_1 \, \partial/\partial y^3$, with the subscript $1$ for $\partial/\partial y^1$. It lies in $\mathcal{D}$ and has no component along $\partial/\partial y^1$, so it is $\lambda Y$. Then $(a, b)_1 = \lambda (a, b)$, so $(a, b)(y^1, u) = e^{\Lambda}(a, b)(0, u)$ with $\Lambda = \int_0^{y^1} \lambda$. The line does not change.
3. By @thm:vff-flow-box there are coordinates $(z^2, z^3)$ of the plane in which $a(0, u) \, \partial/\partial y^2 + b(0, u) \, \partial/\partial y^3 = \partial/\partial z^2$. In the chart $(y^1, z^2, z^3)$ the planes are spanned by $\partial/\partial y^1$ and $Y$, a multiple of $\partial/\partial z^2$. The chart is flat.
:::

::: solution exr:frb-two-forms
For $X$, $Y$ in $\mathcal{D}$, @eq:dfm-invariant-formula gives $d\theta^a(X, Y) = -\theta^a([X, Y])$. So $\mathcal{D}$ is involutive if and only if each $d\theta^a$ vanishes on $\mathcal{D}_p$ at each $p$. Take a basis of $T_pM$ whose dual basis has $e^{n-1} = \theta^1_p$ and $e^n = \theta^2_p$. Write $d\theta^a_p = \sum_{i < j < n-1} c^a_{ij} \, e^i \wedge e^j + \rho^a$, where each term of $\rho^a$ contains $e^{n-1}$ or $e^n$. Then $d\theta^a$ vanishes on $\mathcal{D}_p$ if and only if all $c^a_{ij} = 0$. Also $d\theta^a \wedge \theta^1 \wedge \theta^2 = \sum c^a_{ij} \, e^i \wedge e^j \wedge e^{n-1} \wedge e^n$, since each term of $\rho^a$ dies in the product. The $4$-covectors $e^i \wedge e^j \wedge e^{n-1} \wedge e^n$ with $i < j < n - 1$ are independent, so this sum is $0$ exactly when all $c^a_{ij} = 0$. So both conditions of the exercise say the same thing. When it holds, $d\theta^a = \rho^a = \beta^a_1 \wedge \theta^1 + \beta^a_2 \wedge \theta^2$, which is @eq:frb-differential-ideal.
:::

::: solution exr:frb-leaf-space
1. Let $\alpha = a/b$ in lowest terms. The function $h(u, v) = bv - au$ is defined modulo $2\pi$, and it is constant on the leaves. Each of its level sets is one closed curve, since $a$ and $b$ have no common factor, so it is one leaf. The induced map $T^2/\mathcal{D} \to S^1$ is a continuous bijection. It is open, since $h$ is a submersion and so an open map. So it is a homeomorphism.
2. Let $U \subseteq T^2/\mathcal{D}$ be open and nonempty. Its preimage is open, nonempty and a union of leaves, and its complement $C$ is closed and a union of leaves. If $C$ were nonempty, it would contain a leaf, which is dense, so $C = T^2$ and $U$ would be empty. So $C = \emptyset$, and $U$ is the whole space.
3. Such a function is continuous and constant on a dense leaf, so it is constant.
:::

::: solution exr:frb-frobenius1877
1. $d\theta = dg \wedge dh$, so $\theta \wedge d\theta = g \, dh \wedge dg \wedge dh = 0$.
2. By @prop:frb-form-criterion and @thm:frb-frobenius there is a flat chart with $\ker\theta = \ker dx^n$. Two $1$-forms with the same kernel differ by a factor with no zero, so $\theta = g \, dx^n$.
3. $\theta \wedge d\theta = dx \wedge dy \wedge dz \ne 0$, so part 1 excludes $g \, dh$. With $h_1 = z$, $h_2 = y$, $h_3 = x$ the form is $dh_1 - h_2 \, dh_3$. Frobenius proved in general that the number of functions needed is a pointwise invariant of $\theta$ and $d\theta$, its class.
:::

::: solution exr:frb-deahna1840
1. $d\theta = (c_y - b_z) \, dy \wedge dz + (a_z - c_x) \, dz \wedge dx + (b_x - a_y) \, dx \wedge dy$, and $\theta \wedge d\theta = \big( a(c_y - b_z) + b(a_z - c_x) + c(b_x - a_y) \big) \, dx \wedge dy \wedge dz$. The coefficient is $F \cdot \operatorname{curl} F$.
2. $\operatorname{curl} F = (3x - 2x, \, y - 3y, \, 2z - z) = (x, -2y, z)$, and $F \cdot \operatorname{curl} F = xyz - 4xyz + 3xyz = 0$. With $\mu = 1/(xyz)$, $\mu\theta = dx/x + 2 \, dy/y + 3 \, dz/z = d \log\lvert x y^2 z^3 \rvert$. The integral surfaces are pieces of the surfaces $x y^2 z^3 = c$.
3. By @exr:frb-frobenius1877, $\theta = g \, dh$ near each point, and $\mu = 1/g$ makes $\mu\theta = dh$ exact.
:::

::: solution exr:frb-reeb1952
1. The leaf with the constant $c$ is the image of the open disc under $(x, y) \mapsto \big( x, y, 1/(1 - r^2) + c \bmod 1 \big)$. This map is an injective immersion, since it is a graph followed by the covering $\mathbb{R} \to S^1$, which is one to one on the graph. As $r \to 1$ along any ray, the height takes every value modulo $1$ infinitely often, so each point of the boundary torus is a limit of points of the leaf.
2. The leaf through $(x_0, 0, 0)$ has $c = -1/(1 - x_0^2)$. It next meets the arc where $1/(1 - x_1^2) = 1/(1 - x_0^2) + 1$, that is, at $x_1 = 1/\sqrt{2 - x_0^2}$. Since $(1 - x_0^2)^2 > 0$, $x_1 > x_0$, and the returns increase to $1$: the leaf spirals toward the torus.
3. The fundamental group of the torus is $\mathbb{Z}^2$, which is infinite, so the theorem does not apply. Indeed the nearby leaves are planes, which are not compact.
:::

::: solution exr:frb-chow1939
1. Along the segment $t \mapsto (ta, tb)$ the height grows by $\int_0^1 tb \cdot a \, dt = ab/2$. At $(a, b)$ add a circle of radius $\rho$ through $(a, b)$. Clockwise it changes the height by $+\pi\rho^2$, and counterclockwise by $-\pi\rho^2$. Choose the direction and $\pi\rho^2 = \lvert c - ab/2 \rvert$.
2. Let $\gamma$ be tangent to $\mathcal{D}$ with $\gamma(0) = p$, and let $T$ be the set of $t$ with $\gamma(t)$ in the leaf $L$ through $p$. In a flat chart at $\gamma(t)$, $\gamma$ stays in one slice for times near $t$, since its last $n - k$ coordinates have derivative $0$. That slice is a connected integral manifold. If it meets $L$, it lies in $L$. So $T$ is open and closed, and $T$ is the whole interval.
3. Let $\phi(x) = e^{-1/x}$ for $x > 0$ and $\phi(x) = 0$ for $x \le 0$, and take the span of $\partial/\partial x$ and $\partial/\partial y + \phi \, \partial/\partial z$. The bracket is $\phi' \, \partial/\partial z$. For $x > 0$ the frame and the bracket span. For $x < 0$ the planes are horizontal, and all brackets lie in them.
:::

::: solution exr:frb-compute-surface
1. With $200$ steps on each leg the two orders agree with $e^{ab}$ to about $10^{-11}$ on the grid of step $0.25$. When the number of steps doubles, the error falls by a factor of about $16$, as for a method of order $4$, until rounding takes over.
2. `SolveXY` gives $0$ and `SolveYX` gives $ab$, exact up to rounding, since the slopes are polynomials of low degree in the time. The difference is $-ab$, and the defect at $0$ is $1$.
3. Along $x$ first, $u(a, 0) = u_0 e^a$ and then $u(a, b) = u_0 e^a + ab$. Along $y$ first, $u(0, b) = u_0$ and then $u(a, b) = u_0 e^a$. The difference is $ab$. The defect is $x - 1$, which is $-1$ at $0$, so the difference is $-ab$ times the defect.
:::

::: solution exr:frb-lean
```lean
open VectorField

example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {U V W : E → E} {x : E}
    (hU : ContDiffAt ℝ 2 U x) (hV : ContDiffAt ℝ 2 V x) (hW : ContDiffAt ℝ 2 W x) :
    lieBracket ℝ U (lieBracket ℝ V W) x =
      lieBracket ℝ (lieBracket ℝ U V) W x + lieBracket ℝ V (lieBracket ℝ U W) x := by
  exact leibniz_identity_lieBracket (by rw [minSmoothness_of_isRCLikeNormedField]) hU hV hW
```
The lemma asks for the smoothness $n$ of the fields to be at least `minSmoothness ℝ 2`. Over a field like $\mathbb{R}$ this is $2$, by `minSmoothness_of_isRCLikeNormedField`, and the goal $2 \le 2$ closes. The lemma uses the convention $[V, W] = DW \, V - DV \, W$ of @eq:vff-bracket-coordinates. The file was checked against Mathlib.
:::
