---
title: Exercises
---

::: exercise exr:geo-sphere-equations {level=1}
Let $\mathbf{x}(u, v) = (\cos v\cos u, \cos v\sin u, \sin v)$ be the chart of the unit sphere of @ex:geo-transport-latitude.

1. Write @eq:geo-equations in this chart.
2. Show that the equator $(t, 0)$ and the meridian $(u_0, t)$ solve them.
3. Show that the first equation says $(u'\cos^2 v)' = 0$. Which relation of @sec:geo-clairaut is this?
:::

::: exercise exr:geo-torus-kg {level=1}
Let $\mathbf{x}(u, v) = ((A + R\cos v)\cos u, (A + R\cos v)\sin u, R\sin v)$ be the chart of the torus with $A > R > 0$, with its chart normal.

1. Use @eq:geo-kg-lines to find $\kappa_g$ of the parallel $v = v_0$.
2. Which parallels are geodesics?
3. The parallel $v = v_0$ is a circle of radius $A + R\cos v_0$. Use @eq:geo-split to find $\lvert k_n \rvert$ on it, and compare with the principal curvatures of the torus.
:::

::: exercise exr:geo-cylinder-transport {level=1}
Let $\mathbf{x}(u, z) = (\cos u, \sin u, z)$ be the chart of the cylinder.

1. Show that all eight Christoffel symbols of this chart are zero.
2. Show that a tangent field $a\,\mathbf{x}_u + b\,\mathbf{x}_z$ along any curve in the chart is parallel exactly when $a$ and $b$ are constant. Deduce that transport once around the circle $z = 0$ brings each vector back to itself.
3. Show that along the helix $(\cos t, \sin t, t)$ the tangent field is parallel, and the field $\mathbf{x}_z$ is parallel too.
:::

::: exercise exr:geo-helix {level=2}
On the cylinder $x^2 + y^2 = 1$ let $\mathbf{p} = (1, 0, 0)$ and $\mathbf{q} = (1, 0, h)$ with $h > 0$.

1. Use @prop:geo-cylinder to show that the geodesics $\boldsymbol{\gamma} \colon [0, 1] \to S$ with $\boldsymbol{\gamma}(0) = \mathbf{p}$ and $\boldsymbol{\gamma}(1) = \mathbf{q}$ are the curves $\boldsymbol{\gamma}_k(t) = (\cos 2\pi kt, \sin 2\pi kt, ht)$ with $k \in \mathbb{Z}$. Find their lengths.
2. Each curve $(\cos u(t), \sin u(t), z(t))$ has a continuous angle function $u$ by @thm:gpc-lifting. Use it to show that each piecewise smooth curve from $\mathbf{p}$ to $\mathbf{q}$ has the length at least $h$. Which of the geodesics $\boldsymbol{\gamma}_k$ are shortest curves?
3. Let $\mathbf{q}' = (-1, 0, h)$. Find the geodesics on $[0, 1]$ from $\mathbf{p}$ to $\mathbf{q}'$ and the shortest among them. How many shortest curves join $\mathbf{p}$ and $\mathbf{q}'$?
:::

::: exercise exr:geo-holonomy {level=2}
On the unit sphere let $\mathbf{n} = (0, 0, 1)$, $\mathbf{a} = (1, 0, 0)$ and $\mathbf{b} = (0, 1, 0)$. The geodesic triangle $T$ with these corners has three arcs of great circles, each of length $\pi/2$, and three right angles.

1. Along a geodesic the tangent field is parallel. Use @thm:geo-transport-isometry to show that parallel transport along a geodesic keeps the angle between the vector and the tangent.
2. Transport the vector $(1, 0, 0)$ at $\mathbf{n}$ along the arc from $\mathbf{n}$ to $\mathbf{a}$, then along the arc from $\mathbf{a}$ to $\mathbf{b}$, then along the arc from $\mathbf{b}$ to $\mathbf{n}$. Show that the result is $(0, 1, 0)$.
3. By which angle has the vector turned? Compare it with the area of $T$.
:::

::: exercise exr:geo-cone-clairaut {level=2}
Let $0 < \alpha < \pi/2$, and let $\mathbf{x}(u, v) = (v\sin\alpha\cos u, v\sin\alpha\sin u, v\cos\alpha)$, $v > 0$, be the cone of @exr:ffm-cone, with the half angle $\alpha$.

1. Write @eq:geo-clairaut-integral for this cone. Show that a geodesic with unit speed that is not a ruling has $c \ne 0$, and that it stays at the distance at least $\lvert c \rvert/\sin\alpha$ from the vertex.
2. Let $\psi = u\sin\alpha$. Show that the metric becomes $dv^2 + v^2\,d\psi^2$, the metric of the plane in polar coordinates. Deduce that each geodesic that is not a ruling satisfies $v\cos(\psi - \psi_0) = d$ for constants $\psi_0$ and $d > 0$, with $\lvert \psi - \psi_0 \rvert < \pi/2$.
3. Show that the geodesic of part 2 meets itself if and only if $\sin\alpha < 1/2$. How many times does it meet itself?
:::

::: exercise exr:geo-parallels {level=2}
Let $\mathbf{x}(u, v) = (\varphi(v)\cos u, \varphi(v)\sin u, \psi(v))$ with $\varphi > 0$ and $\varphi'^2 + \psi'^2 = 1$, and let $\boldsymbol{\alpha}(t) = \mathbf{x}(t, v_0)$ for $0 \le t \le 2\pi$.

1. Show that $\kappa_g = -\varphi'(v_0)/\varphi(v_0)$ on $\boldsymbol{\alpha}$, with the chart normal. When is $\boldsymbol{\alpha}$ a geodesic?
2. Let $\mathbf{w} = A\,\mathbf{e}_1 + B\,\mathbf{e}_2$ be a parallel field along $\boldsymbol{\alpha}$, with $\mathbf{e}_1 = \mathbf{x}_u/\varphi(v_0)$ and $\mathbf{e}_2 = \mathbf{x}_v$. Show that $A' = -\varphi'(v_0)B$ and $B' = \varphi'(v_0)A$, as in @ex:geo-transport-latitude.
3. Deduce that transport once around $\boldsymbol{\alpha}$ turns each vector by the angle $2\pi\varphi'(v_0)$. Show that this angle is $-\int \kappa_g\,ds$ over $\boldsymbol{\alpha}$.
:::

::: exercise exr:geo-energy-length {level=2}
Let $\boldsymbol{\alpha} \colon [a, b] \to S$ be piecewise smooth.

1. Prove $L(\boldsymbol{\alpha})^2 \le 2(b - a)\,\mathcal{E}(\boldsymbol{\alpha})$, with equality if and only if $\boldsymbol{\alpha}$ has constant speed.
2. Let $\boldsymbol{\alpha}$ have the least energy among the piecewise smooth curves $[a, b] \to S$ from $\mathbf{p}$ to $\mathbf{q}$ whose pieces are regular. Show that it has constant speed and that it is the shortest of these curves. You can use that each such curve has a reparametrization on $[a, b]$ with constant speed and regular pieces.
3. Conversely, let $\boldsymbol{\alpha}$ be a shortest curve from $\mathbf{p}$ to $\mathbf{q}$ with constant speed on $[a, b]$. Show that it has the least energy among the curves of part 2.
:::

::: exercise exr:geo-half-plane {level=2}
Let $E = G = 1/v^2$ and $F = 0$ on the half-plane $v > 0$, the abstract surface of @ex:egr-half-plane. Its geodesics are the solutions of @eq:geo-geodesic for this metric.

1. Use the symbols of @exr:egr-half-plane-symbols to write @eq:geo-equations. Show that $(u_0, e^t)$ is a geodesic with unit speed.
2. Show that $u'/v^2$ is constant along each geodesic.
3. Show that $(a + R\tanh t, R/\cosh t)$ is a geodesic with unit speed for $a \in \mathbb{R}$ and $R > 0$, and that its track is a half circle with its centre on the $u$-axis. Deduce with @thm:geo-existence that each geodesic runs on a vertical half line or on such a half circle.
:::

::: exercise exr:geo-coordinate-lines {level=3}
Let $\mathbf{x}$ be a chart of a surface $S$.

1. Show that the $u$-line $t \mapsto \mathbf{x}(t, v_0)$ has $\kappa_g = 0$ at all points if and only if $\Gamma^2_{11}(t, v_0) = 0$ for all $t$.
2. Let $E = 1$. Show that $\Gamma^2_{11} = F_u/(G - F^2)$. Deduce that all $u$-lines are geodesics if and only if $F$ does not depend on $u$.
3. Let $F = 0$. Show that part 1 agrees with @eq:geo-kg-lines, and find the condition on $E$ for all $u$-lines to have $\kappa_g = 0$.
:::

::: exercise exr:geo-area-proof {level=3}
Let $A(r)$ be the area of the geodesic disc $\exp_{\mathbf{p}}(B_r(\mathbf{0}))$, where $r$ is so small that the disc lies in a normal neighbourhood of $\mathbf{p}$.

1. Show that $A(r) = \int_0^{2\pi}\!\int_0^r g(\rho, \theta)\,d\rho\,d\theta$, with $g$ as in @thm:geo-jacobi-polar. Explain why the ray that the polar chart leaves out does not change the area.
2. Use @eq:geo-g-taylor to show $A(r) = \pi r^2 - \frac{\pi}{12}K(\mathbf{p})\,r^4 + O(r^5)$. Compare $A'(r)$ with @eq:geo-circumference.
3. On the unit sphere, $A(r) = 2\pi(1 - \cos r)$. Check the formula of part 2 with it.
:::

::: exercise exr:geo-clairaut-region {level=3}
Let $\boldsymbol{\gamma}$ be a geodesic with unit speed on a surface of revolution as in @sec:geo-clairaut, with the Clairaut constant $c$.

1. Show that $\varphi \ge \lvert c \rvert$ along $\boldsymbol{\gamma}$, and that $\boldsymbol{\gamma}$ is tangent to the parallel at each point where $\varphi = \lvert c \rvert$.
2. Let $S$ be the catenoid $\mathbf{x}(u, v) = (\cosh v\cos u, \cosh v\sin u, v)$. Show that $G v'^2 = 1 - c^2/\cosh^2 v$. For $\lvert c \rvert < 1$, show that $v$ is monotone and that $v(t) \to \pm\infty$ as $t \to \pm\infty$, or the other way round.
3. For $\lvert c \rvert > 1$, show that the geodesic does not cross the neck $v = 0$, and that $v'$ changes its sign exactly once. What happens for $\lvert c \rvert = 1$?
:::

::: exercise exr:geo-sphere-shortest {level=3}
Let $\mathbf{p}$ and $\mathbf{q}$ be points of the unit sphere with $\langle \mathbf{p}, \mathbf{q} \rangle = \cos r$, $0 < r < \pi$, and let $\boldsymbol{\alpha} \colon [a, b] \to S$ be a piecewise smooth curve from $\mathbf{p}$ to $\mathbf{q}$. Let $\psi(t) = \arccos\langle \boldsymbol{\alpha}(t), \mathbf{p} \rangle$.

1. Where $0 < \psi < \pi$, write $\boldsymbol{\alpha} = \cos\psi\,\mathbf{p} + \sin\psi\,\mathbf{e}$ with a unit vector $\mathbf{e}(t)$ orthogonal to $\mathbf{p}$. Show that $\lVert \boldsymbol{\alpha}' \rVert^2 = \psi'^2 + \sin^2\psi\,\lVert \mathbf{e}' \rVert^2$.
2. Deduce that $L(\boldsymbol{\alpha}) \ge r$. Take care of the times where $\psi = 0$ or $\psi = \pi$.
3. Show that $L(\boldsymbol{\alpha}) = r$ only if $\boldsymbol{\alpha}$ runs once along the short arc of the great circle through $\mathbf{p}$ and $\mathbf{q}$. What changes for $r = \pi$?
:::

::: exercise exr:geo-clairaut1733 {level=4 source=clairaut1733}
In a memoir read to the Paris Academy in December 1733 [@clairaut1733], Clairaut studied the curve that Cassini had traced on the Earth perpendicular to the meridian of Paris. He showed that the surveyors' method traces a curve whose successive sides, with the extension of the previous side, always lie in a plane perpendicular to the surface. He concluded that the curve is the shortest line between its points. In it the relation of @thm:geo-clairaut appears, with the angle to the meridian.

1. Use @prop:geo-principal-normal and @eq:geo-split to show that a curve with unit speed and $\kappa \ne 0$ whose osculating planes contain the normal of the surface is a geodesic.
2. Let $\psi$ be the angle between a geodesic with unit speed on a surface of revolution and the meridian. Show that @eq:geo-clairaut-integral is $r\sin\psi = c$ while $0 \le \theta \le \pi/2$.
3. Let $S$ be the spheroid $(a\cos v\cos u, a\cos v\sin u, b\sin v)$ with $a > b > 0$. The perpendicular to the meridian at the latitude $v_0 \in (0, \pi/2)$ is the geodesic that starts there in the direction of $\mathbf{x}_u$. Show that it stays between the latitudes $-v_0$ and $v_0$, and that it crosses the equator at the angle $v_0$ with the equator.
:::

::: exercise exr:geo-gauss1827 {level=4 source=gauss1827}
In Article 15 of his Disquisitiones [@gauss1827], Gauss proves: if infinitely many shortest lines of equal length are drawn on a curved surface from the same point, the line that joins their ends is normal to each of them. He adds a proof without computation. Let $AB$ and $AB'$ be shortest lines of the same length with a very small angle at $A$, and let the angle at $B$ between $BB'$ and $BA$ be $\pi/2 - \omega$ with $\omega > 0$. Take $C$ on $BA$ with $BC = BB'/\sin\omega$, and treat the small triangle $BB'C$ as plane.

1. Show that Gauss's theorem is part of @thm:geo-gauss-lemma.
2. Show that $CB' = BC\cos\omega$ in a plane triangle $BB'C$ with these data. Deduce that the path from $A$ to $C$ and on to $B'$ has the length $AB' - BC(1 - \cos\omega)$, which is a contradiction. Which step is not exact, and why is the argument still convincing for small triangles?
3. In Article 19 Gauss writes the metric as $dp^2 + m^2\,dq^2$, where $p$ is the length along the shortest lines from a point and $q$ is their angle there. He finds the measure of curvature $k = -\frac{1}{m}\frac{\partial^2 m}{\partial p^2}$, with $m = 0$ and $\partial m/\partial p = 1$ at $p = 0$. Compare this with @thm:geo-jacobi-polar, and show that $\int_0^P k\,m\,dp = 1 - \frac{\partial m}{\partial p}(P, q)$. Gauss uses this integral in Article 20 for the curvature of a geodesic triangle, and Chapter 9 takes it further.
:::

::: exercise exr:geo-bertrand1848 {level=4 source=bertrand1848}
In 1848 Bertrand gave a short proof that $K$ is intrinsic [@bertrand1848]. He fixes one end of a very short thread at a point $O$ of the surface and lets it turn, kept tight on the surface. The other end traces a curve whose length does not change when the surface is bent, and he computes this length. Diguet [@diguet1848] and Puiseux [@puiseux1848] gave other proofs in the same volume. Let $k_1$, $k_2$ be the principal curvatures at $O$, let $\omega$ be the angle with the first principal direction, and let $s$ be the length of the thread. Neglect terms of order $s^4$.

1. The radial geodesic in the direction $\omega$ has the curvature $\lvert k_n(\omega) \rvert$ at $O$, with $k_n(\omega) = k_1\cos^2\omega + k_2\sin^2\omega$ by Euler's formula @thm:gmap-euler. Explain why. Show that the projection of the curve onto the tangent plane at $O$ has the polar radius $\rho(\omega) = s - k_n(\omega)^2 s^3/6$.
2. The curve lies at the height $h(\omega) = k_n(\omega)s^2/2$ above the tangent plane. Show that its length is $\int_0^{2\pi} \big( \rho + h_\omega^2/(2s) \big)\,d\omega = 2\pi s - \frac{\pi}{3}k_1k_2\,s^3$.
3. On the unit sphere the curve is a circle of length $2\pi\sin s$. Show that the estimate $\frac{3}{\pi}(2\pi s - C(s))/s^3$ of @eq:geo-circumference has the error $s^2/20 + O(s^4)$ there.
:::

::: exercise exr:geo-shooting-compute {level=2 compute=true}
Use `TorusSymbols`, `Shoot` and `Geodesic` of the package `examples/G3/geodesic`, with the torus $A = 2$, $R = 0.8$ and the points $\mathbf{p} = (0, 0.3)$ and $\mathbf{q} = (1.5, 2.0)$ in the chart, as in @sec:geo-numeric.

1. The points $(1.5, 2.0 - 2\pi)$ and $(1.5 - 2\pi, 2.0)$ of the chart give the same point of the torus as $\mathbf{q}$. Shoot to each from $\mathbf{p}$ with the guess $\mathbf{w}$ equal to the target minus $\mathbf{p}$, and $400$ steps. Report the steps of Newton's method, $\mathbf{w}$ and the length of the geodesic.
2. For the target $\mathbf{q}$ and the guess $(1.5, 1.7)$, compute $\mathbf{w}$ with $n = 25, 50, 100, 200, 400$ steps, and compare with the value for $n = 800$. Show that the error falls by a factor near $16$ when $n$ doubles. Why?
3. Along the geodesic of the test, compute the Clairaut constant of @eq:geo-clairaut-integral at the start, and check that it stays constant at the points that `Geodesic` returns.
:::

::: exercise exr:geo-lean {level=2 lean=true}
The proof that a parallel field has constant length uses $\langle \mathbf{w}, \mathbf{w} \rangle' = 2\langle \mathbf{w}', \mathbf{w} \rangle$, and the proof of @thm:geo-transport-isometry uses the same rule for two fields. Complete the two proofs in Lean, for curves in $\mathbb{R}^3$ whose derivatives are known. The lemmas `HasDerivAt.inner`, `is_const_of_deriv_eq_zero`, `real_inner_self_eq_norm_sq` and `sq_eq_sq₀` help.

```lean
example (v a : ℝ → EuclideanSpace ℝ (Fin 3)) (hv : ∀ t, HasDerivAt v (a t) t)
    (h : ∀ t, inner ℝ (v t) (a t) = 0) (s t : ℝ) : ‖v s‖ = ‖v t‖ := by
  sorry

example (v w a b : ℝ → EuclideanSpace ℝ (Fin 3)) (hv : ∀ t, HasDerivAt v (a t) t)
    (hw : ∀ t, HasDerivAt w (b t) t) (h : ∀ t, inner ℝ (a t) (w t) + inner ℝ (v t) (b t) = 0)
    (s t : ℝ) : inner ℝ (v s) (w s) = inner ℝ (v t) (w t) := by
  sorry
```
:::
