---
title: Solutions
---

## Check yourself

::: answer chk:apm-liouville
1. $T_K = S_2 \circ S_1$ with the kick $S_1(\theta, r) = (\theta, r + K\sin\theta)$ and the free motion $S_2(\theta, r) = (\theta + r, r)$. The inverses are $(\theta, r - K\sin\theta)$ and $(\theta - r, r)$.
2. Yes, its determinant is $1$. No: the unit circle goes to the ellipse $x^2/4 + 4y^2 = 1$.
3. Then $\beta = 4\pi$, and $P$ is the identity.
:::

::: answer chk:apm-symplectic
1. Yes, $\det = 9 - 8 = 1$. The trace is $6 > 2$, so it is hyperbolic, with the eigenvalues $3 \pm 2\sqrt2$.
2. By the Cayley-Hamilton theorem $M^2 - tM + I = 0$, so $M^2 = -I$ and $M^4 = I$.
3. $J^{\mathsf T} = -J = J^{-1}$, so $J^{\mathsf T} J J = J$. For $m = 1$ the eigenvalues are $\pm i$.
:::

::: answer chk:apm-recurrence
1. $f^n(U)$ lies in the disc of radius $2^{-n} < \frac34$, so no point of $U$ returns to $U$. The map multiplies areas by $\frac14$.
2. No compact $D$ with $v(D) > 0$ has $f(D) \subseteq D$, since $f$ raises the largest $x$ on $D$ by $1$.
3. If $0$ attracts every point near it, then $A^n \mathbf{x} \to 0$ for every $\mathbf{x}$ by linearity, so $A^n \to 0$. But $\det A^n = 1$.
:::

::: answer chk:apm-twist
1. No, $\partial\theta'/\partial r = -1$. Its inverse $(\theta + r, r)$ is $T_0$, a twist map.
2. $h = \frac12 (\theta' - \theta)^2$, with $\partial_1 \partial_2 h = -1$. @eq:apm-euler-lagrange reads $\theta_{k+1} - 2\theta_k + \theta_{k-1} = 0$, so $\theta_k = \theta_0 + kr$.
3. Type $0/1$: $r = 0$ and $\sin\theta = 0$, the points $(0, 0)$ and $(\pi, 0)$. Type $1/1$: $(0, 2\pi)$ and $(\pi, 2\pi)$.
:::

::: answer chk:apm-kam
1. The circles $r = 2\pi/3 + 2\pi k$. Every point on them has period $3$.
2. For $\omega = p_0/q_0$ the choice $p = p_0$, $q = q_0$ gives $0$ on the left of @eq:apm-diophantine.
3. $M = DT_K(0, 0)$ has the trace $2 + K$, so $R = -K/4$.
:::

::: answer chk:apm-billiards
1. The orbits with $\alpha/\pi = p/q$ in lowest terms have period $q$. If $\alpha/\pi$ is irrational the bounce points are dense in the circle by @thm:orb-irrational-rotation, but the chords stay outside the circle of radius $\cos\alpha$, so no orbit is dense on the table.
2. Through the focus $(c, 0)$ with $c^2 = a^2 - b^2$, $d = c v_2$, so $\lambda = b^2 v_1^2 + a^2 v_2^2 - c^2 v_2^2 = b^2$.
3. It keeps the area $ds \, dp$, so the proof of @prop:apm-no-attractor applies on the cylinder.
:::

::: answer chk:apm-chaos
1. The map keeps area by @thm:apm-poincare-section, so the product of the multipliers is $1$, not $6$.
2. $DH = \begin{pmatrix} -2ax & 1 \\ b & 0 \end{pmatrix}$ has the determinant $-b = 1$.
3. None: every orbit lies on a level curve of $J$.
:::

## Exercises

::: solution exr:apm-symplectic-test
The determinants are $1$, $1$, $1$ and $3$, so the first three are symplectic. The first has trace $4$ and is hyperbolic, with the eigenvalues $2 \pm \sqrt3$. The second has trace $2$ and is parabolic. The third has trace $1$ and is elliptic, with $\beta = \pi/3$.
:::

::: solution exr:apm-pi-type
$DT_K(\pi, 0) = \begin{pmatrix} 1 - K & 1 \\ -K & 1 \end{pmatrix}$ has the trace $2 - K$. The point is elliptic for $0 < K < 4$, with $\cos\beta = 1 - K/2$, and parabolic at $K = 4$ with the double eigenvalue $-1$. For $K > 4$ it is hyperbolic with two negative eigenvalues. As $K$ passes $4$ the eigenvalues $e^{\pm i\beta}$ meet at $-1$ and split along the negative axis.
:::

::: solution exr:apm-circle-two
$B(s, \alpha) = (s + 2\alpha, \alpha)$ has period $2$ when $4\alpha \in 2\pi\mathbb{Z}$, so $\alpha = \pi/2$: every diameter is an orbit of period $2$. $DB = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$, so $DB^2 = \begin{pmatrix} 1 & 4 \\ 0 & 1 \end{pmatrix}$, with trace $2$: parabolic.
:::

::: solution exr:apm-inverse
From $\theta' = \theta + r'$ and $r' = r + K\sin\theta$ we get $\theta = \theta' - r'$ and $r = r' - K\sin(\theta' - r')$. So $T_K^{-1}(\theta, r) = (\theta - r, \ r - K\sin(\theta - r))$. With $c = \cos(\theta - r)$ the Jacobian matrix is $\begin{pmatrix} 1 & -1 \\ -Kc & 1 + Kc \end{pmatrix}$, of determinant $1 + Kc - Kc = 1$, and $\partial\theta'/\partial r = -1$.
:::

::: solution exr:apm-origin
$DT_K(0, 0) = \begin{pmatrix} 1 + K & 1 \\ K & 1 \end{pmatrix}$ has the trace $2 + K$. The eigenvalues are the roots of $\lambda^2 - (2 + K)\lambda + 1$, that is $\lambda = \big(2 + K \pm \sqrt{K^2 + 4K}\big)/2$. For $K > 0$ the trace exceeds $2$, and the point is hyperbolic with positive eigenvalues. For $-4 < K < 0$ the trace lies in $(-2, 2)$, and the point is elliptic.
:::

::: solution exr:apm-pendulum
1. The field $(v, -\sin\theta)$ has divergence $0$, so $\varphi_t$ keeps area by @thm:dep-liouville. It is the flow of $H = \frac12 v^2 - \cos\theta$.
2. At a fixed point $D\varphi_t = e^{tA}$ with $A$ the matrix of the linear part (@thm:dep-differentiable). At $(0, 0)$, $A = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ and $e^{tA} = \begin{pmatrix} \cos t & \sin t \\ -\sin t & \cos t \end{pmatrix}$, elliptic unless $t \in \pi\mathbb{Z}$, when it is $\pm I$ and parabolic. At $(\pi, 0)$, $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $e^{tA} = \begin{pmatrix} \cosh t & \sinh t \\ \sinh t & \cosh t \end{pmatrix}$, hyperbolic for $t \ne 0$ with the eigenvalues $e^{\pm t}$.
3. $\varphi_t$ is an area-preserving diffeomorphism of the plane, so @prop:apm-no-attractor applies.
:::

::: solution exr:apm-flip
Take $\theta_0 = \pi + u$, $\theta_1 = \pi - u$ and $\theta_{k+2} = \theta_k$. @eq:apm-lagrange at $k = 0$ reads $2\theta_1 - 2\theta_0 = K\sin\theta_0$, that is $-4u = -K\sin u$, and at $k = 1$ it gives the same. The momenta are $r_0 = 2u$ and $r_1 = -2u$, and indeed $T_K(\pi + u, 2u) = (\pi - u, -2u)$. The function $\sin u / u$ falls from $1$ to $0$ on $(0, \pi)$, so $\sin u / u = 4/K$ has a root there exactly when $K > 4$, and then one.
:::

::: solution exr:apm-joachimsthal
1. $\langle A(x + \tau v), x + \tau v \rangle = 1 + 2\tau\langle Ax, v \rangle + \tau^2 \langle Av, v \rangle$ equals $1$ for $\tau = 0$ and for the $\tau > 0$ given. Then $\langle Ax', v \rangle = \langle Ax, v \rangle + \tau\langle Av, v \rangle = -\langle Ax, v \rangle$.
2. With $n = Ax'$, $v' = v - 2\langle v, n \rangle n / \langle n, n \rangle$, so $\langle n, v' \rangle = -\langle n, v \rangle$. Hence $\langle Ax', v' \rangle = -\langle Ax', v \rangle = \langle Ax, v \rangle$.
:::

::: solution exr:apm-ellipse-two
1. A chord of period $2$ from $x$ runs along the normal $Ax$, to $y = x + \tau Ax$, and must be normal at $y$, so $Ay = Ax + \tau A^2 x$ is parallel to $Ax$. Thus $A^2 x = (x_1/a^4, x_2/b^4)$ is parallel to $Ax = (x_1/a^2, x_2/b^2)$. This means $x_1 x_2 (a^{-2} b^{-4} - a^{-4} b^{-2}) = 0$, so $x_1 x_2 = 0$ as $a \ne b$, and $x$ lies on an axis. Both axes are normal to the ellipse at their ends.
2. The ellipse lies in the disc of radius $a$, so the long axis, of length $2a$, is the diameter. The width in the direction $u$ is $2\sqrt{a^2 u_1^2 + b^2 u_2^2} \ge 2b$, so the short axis is the narrowest chord. In @fig:apm-billiard-phase the short axis is elliptic and the long axis hyperbolic.
:::

::: solution exr:apm-ellipse-compute
`Bounce` with `Ellipse{2, 1}` and the starts of @fig:apm-ellipse gives $J = -0.439989324241$, with a drift of $3.5 \times 10^{-14}$ over $1000$ bounces, and $J = -0.681119179680$, with a drift of $1.3 \times 10^{-14}$. Then $\lambda = 0.774362$ and $1.855693$, and the function `Tangency`, the test of the proof of @prop:apm-ellipse-caustic, gives at most $1.7 \times 10^{-13}$ and $4.9 \times 10^{-14}$. Two orbits $10^{-10}$ apart are $8.22 \times 10^{-9}$ apart after $40$ bounces in the ellipse, and $2.82$ apart in the stadium.
:::

::: solution exr:apm-lean
```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

open Matrix

/-- The Jacobian of the standard map has determinant one. -/
theorem standard_jacobian_det (K θ : ℝ) :
    !![1 + K * Real.cos θ, 1; K * Real.cos θ, 1].det = 1 := by
  rw [Matrix.det_fin_two_of]
  ring
```

`Matrix.det_fin_two_of` writes the determinant of `!![a, b; c, d]` as `a * d - b * c`, and `ring` proves $(1 + Kc) - Kc = 1$. The file was checked against Mathlib.
:::

::: solution exr:apm-eigenvalues-proof
Part 1: $\det(M^{\mathsf T} J M) = (\det M)^2 \det J$ and $\det J = 1$, so $\det M = \pm 1$. Multiplying $M^{\mathsf T} J M = J$ by $J^{-1}$ on the left and $M^{-1}$ on the right gives $M^{-1} = J^{-1} M^{\mathsf T} J$.

Part 2: by part 1, $M^{-1}$ has the characteristic polynomial of $M^{\mathsf T}$, which is that of $M$. So $\lambda$ and $1/\lambda$ are eigenvalues of $M$ with the same multiplicity, as $\lambda \ne 0$. Since $M$ is real, $\bar\lambda$ is one too, with the same multiplicity.
:::

::: solution exr:apm-recurrence-flow
1. The proof of @thm:apm-recurrence uses only that $f$ is injective and keeps the content of Jordan measurable sets, which holds in $\mathbb{R}^n$ by @thm:change-of-variables.
2. By @thm:dep-liouville the time-one map $\varphi_1$ keeps volume. Let $E$ be the set of points of $D$ whose orbits under $\varphi_1$ never return within $\varepsilon$. Each compact Jordan measurable subset $U$ of $E$ of diameter less than $\varepsilon$ has $v(U) = 0$ by part 1. So $E$ has inner content $0$, for each $\varepsilon$.
:::

::: solution exr:apm-generating-converse
Write $F = (X, Z)$, and $y = Y(x, x')$, $y' = Y'(x, x')$ near a point.

1. We need $\partial_1 h = -Y$ and $\partial_2 h = Y'$. On a disc such an $h$ exists exactly when the mixed partials agree, $\partial(-Y)/\partial x' = \partial Y'/\partial x$.
2. From $X(x, Y(x, x')) = x'$ we get $\partial Y/\partial x' = 1/X_y$ and $\partial Y/\partial x = -X_x/X_y$. Since $Y'(x, x') = Z(x, Y(x, x'))$, $\partial Y'/\partial x = Z_x - Z_y X_x / X_y = -\det DF / X_y$. So the condition of part 1 reads $-1/X_y = -\det DF / X_y$, that is $\det DF = 1$.
:::

::: solution exr:apm-period-three
1. The perimeter $L(s_0, s_1) + L(s_1, s_2) + L(s_2, s_0)$ is continuous on a compact set of triples, so it has a maximum. A degenerate triangle has the perimeter at most $2d$, with $d$ the diameter, while a triangle on a diameter has more, by the triangle inequality. So the maximum is at three distinct points, in counterclockwise order after renaming. At that point each partial derivative vanishes, which is @eq:apm-euler-lagrange for $h = -L$. So by @thm:apm-generating-function and @prop:apm-billiard-area the triangle is an orbit, and it winds once round.
2. In the circle the largest triangles are the equilateral ones, with $\alpha = \pi/3$, and every point of the circle is a vertex of one.
:::

::: solution exr:apm-greene-compute
`PeriodicOrbit` and `Residue` reproduce the table of @sec:apm-kam. The residue of the orbit of type $144/233$ is $0.001038$ at $K = 0.95$ and $388$ at $K = 1$. Bisection on $[0.95, 1]$ for the residue $0.25$ gives $K = 0.971637$, close to Greene's value.
:::

::: solution exr:apm-last-geometric
1. In the sketch of @sec:apm-kam area enters through the equal areas below $C$ and $F(C)$; without it $F(C)$ could lie wholly above $C$. Birkhoff uses area in the same way: such a map cannot push a closed curve round the annulus strictly to one side of itself.
2. $F(\theta, r) = (\theta + r - \frac12, \ r + \frac18 r(1 - r))$. A fixed point needs $r(1 - r) = 0$, but on $r = 0$ and $r = 1$ the map turns by $\mp\frac12$. It does not keep area.
:::

::: solution exr:apm-chirikov
1. $H = \frac12 r^2 + K\cos\theta$ gives $\theta' = r$ and $r' = K\sin\theta$. The saddle at $\theta = 0$ has $H = K$. On the separatrix $\frac12 r^2 = K(1 - \cos\theta)$, which is largest at $\theta = \pi$, where $r^2 = 4K$.
2. The regions reach $2\sqrt K$ and $2\pi - 2\sqrt K$, so they overlap when $4\sqrt K > 2\pi$, that is $K > \pi^2/4 = 2.47$. This is more than twice $0.9716$. Chirikov improves it by taking the resonances of higher order and the width of the chaotic layers into account [@chirikov1979].
:::
