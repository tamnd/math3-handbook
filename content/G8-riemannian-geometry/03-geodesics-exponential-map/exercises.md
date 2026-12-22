---
title: Exercises
---

::: exercise exr:rgeo-cone {level=1}
A cone in $\mathbb{R}^3$ with its tip removed is a flat sector of angle $\beta < 2\pi$ whose two edges are glued.

1. Describe the geodesics that do not run into the tip. Show that the part of the sector that such a geodesic crosses has the angle $\pi$ in total.
2. How often does it meet itself for $\beta = 200^\circ$, $90^\circ$ and $50^\circ$?
:::

::: exercise exr:rgeo-half-circle {level=1}
Find the geodesic of the half-plane from $(0, 1)$ to $(1, 1)$ and its length.
:::

::: exercise exr:rgeo-parallels {level=1}
Which circles $r = \text{const}$ are geodesics for the metric $dr^2 + f(r)^2 d\theta^2$? List them for the torus with $f = 2 + \cos r$ and for the catenoid with $f = \sqrt{1 + r^2}$.
:::

::: exercise exr:rgeo-product {level=1}
Show that the geodesics of a product $M \times N$ are the pairs of a geodesic of $M$ and a geodesic of $N$. What are the geodesics of $S^2 \times \mathbb{R}$? Which of them are closed?
:::

::: exercise exr:rgeo-cylinder {level=2}
1. Show that the cylinder $x^2 + y^2 = \rho^2$ in $\mathbb{R}^3$ has the injectivity radius $\pi\rho$.
2. Let $M = \mathbb{R} \times S^1$ with the metric $dr^2 + e^{-2r} d\theta^2$. Show that all geodesics run for all times, and that $\operatorname{inj}(r, \theta) \le \pi e^{-r}$. So $\operatorname{inj}(M) = 0$.

Hint for 2: the reflection $\theta \mapsto -\theta$ fixes $(r, 0)$ and $(r, \pi)$.
:::

::: exercise exr:rgeo-reparametrize {level=2}
Let $c \colon I \to M$ be a curve with $c' \ne 0$ everywhere.

1. Show that $c = \gamma \circ \tau$ for a geodesic $\gamma$ and a function $\tau$ with $\tau' > 0$ exactly if $D_t c' = \lambda c'$ for a function $\lambda$ on $I$.
2. Find $\lambda$ for the half circle $c(t) = (\cos t, \sin t)$, $0 < t < \pi$, in the half-plane.
:::

::: exercise exr:rgeo-parallel-gradient {level=2}
Let $f$ be a smooth function on a connected $M$ whose gradient is parallel.

1. Show that $f(\gamma(t)) = f(\gamma(0)) + t \, df(\gamma'(0))$ for each geodesic $\gamma$.
2. Let $f$ be not constant. Show that each level set of $f$ is a totally geodesic submanifold.
3. Show that $f$ is constant if $M$ is compact.
:::

::: exercise exr:rgeo-nearest {level=2}
Let $S \subset M$ be an embedded submanifold and $p \notin S$. Suppose that $q \in S$ is a point nearest to $p$, and that $d(p, q) < \operatorname{inj}(p)$.

1. Show that the shortest geodesic from $p$ to $q$ is orthogonal to $S$ at $q$.
2. Find all points of the parabola $y = x^2$ that are nearest to $(0, 1)$, and all lines from $(0, 1)$ that meet the parabola at a right angle.
:::

::: exercise exr:rgeo-one-parameter {level=2}
Prove @prop:rgeo-lie-group a second time, with no formula for $\nabla$.

1. Let $X$ be a Killing field whose length $|X|$ is constant. Show that the integral curves of $X$ are geodesics.
2. Show that a left-invariant field on $G$ with a bi-invariant metric is such a field.
:::

::: exercise exr:rgeo-affine {level=3}
Let $\varphi \colon M \to N$ be a diffeomorphism of connected manifolds that maps the Levi-Civita connection of $M$ to the one of $N$: $d\varphi(\nabla_X Y) = \nabla_{d\varphi X} (d\varphi Y)$. Suppose that $d\varphi_p$ keeps the inner product at one point $p$. Prove that $\varphi$ is an isometry. Give an example in which the last condition fails and $\varphi$ is not an isometry.
:::

::: exercise exr:rgeo-isometry-groups {level=3}
Use @thm:rgeo-isometry-rigidity to find all isometries.

1. Each isometry of $\mathbb{R}^n$ is $x \mapsto Ax + b$ with $A \in \mathrm{O}(n)$.
2. Each isometry of $S^n$ is the restriction of an element of $\mathrm{O}(n + 1)$.
3. Each isometry of $\mathbb{H}^n$ is the restriction of a linear map of $\mathbb{R}^{n,1}$ that keeps the Lorentz form and the sheet $\mathbb{H}^n$.
:::

::: exercise exr:rgeo-point-symmetry {level=3}
Let $p$ be a point of $S^n$ or of $\mathbb{CP}^n$.

1. Find an isometry $s_p$ with $s_p(p) = p$ and derivative $-1$ at $p$. Why is there only one?
2. Find the fixed points of $s_p$ and the dimensions of their components.
3. Suppose that a connected $M$ has such an isometry at each of its points. Show that $\mathcal{E} = TM$: each geodesic runs for all times.
:::

::: exercise exr:rgeo-euler {level=3}
Let $E_1, E_2, E_3$ be the left-invariant fields on $\mathrm{SO}(3)$ with $[E_1, E_2] = E_3$, $[E_2, E_3] = E_1$ and $[E_3, E_1] = E_2$. For numbers $I_1, I_2, I_3 > 0$ take the metric for which they are orthogonal with $|E_i|^2 = I_i$. Let $\gamma' = \sum_i \omega_i(t) E_i$ along a curve $\gamma$.

1. Show that $\langle \nabla_X X, Y \rangle = \langle [Y, X], X \rangle$ for left-invariant $X$ and $Y$.
2. Show that $\gamma$ is a geodesic exactly if
$$ I_1 \omega_1' = (I_2 - I_3) \, \omega_2 \omega_3 , \qquad I_2 \omega_2' = (I_3 - I_1) \, \omega_3 \omega_1 , \qquad I_3 \omega_3' = (I_1 - I_2) \, \omega_1 \omega_2 . $$
These are Euler's equations for a rigid body that turns with no outer torque. The numbers $I_i$ are its moments of inertia.
3. Show that $\sum I_i \omega_i^2$ and $\sum I_i^2 \omega_i^2$ are constant. For which $X$ is $\exp(tX)$ a geodesic, if the three numbers $I_i$ are different?
:::

::: exercise exr:rgeo-distance {level=3}
The distance $d$ determines the metric.

1. Let $c$ be a curve with $c(0) = p$ and $c'(0) = v$. Show in normal coordinates that $d(p, c(t))/|t| \to |v|$ for $t \to 0$.
2. Show that $f(q) = \frac12 d(p, q)^2$ is smooth near $p$ and that $\operatorname{Hess} f$ at $p$ is the inner product of $T_pM$.
:::

::: exercise exr:rgeo-ellipsoid-jacobi {level=4 source=jacobi1866}
Jacobi's theorem [@jacobi1866]: the geodesics of an ellipsoid can be found by integrals. Let $a > b > c > 0$. On the ellipsoid $\frac{x^2}{a} + \frac{y^2}{b} + \frac{z^2}{c} = 1$ use the coordinates $u \in (b, a)$ and $v \in (c, b)$ with
$$ x^2 = \frac{a (a - u)(a - v)}{(a - b)(a - c)} , \qquad y^2 = \frac{b (u - b)(b - v)}{(a - b)(b - c)} , \qquad z^2 = \frac{c (u - c)(v - c)}{(a - c)(b - c)} . $$

1. Show that the metric is $(u - v)\big( A(u) \, du^2 + B(v) \, dv^2 \big)$ with
$$ A(u) = \frac{u}{4 (a - u)(u - b)(u - c)} , \qquad B(v) = \frac{v}{4 (a - v)(b - v)(v - c)} . $$
2. Let $\gamma$ be a geodesic of unit speed of such a metric with $u > v$. Show that $\kappa = u - (u - v)^2 A \, u'^2$ is constant, and that $\kappa = v + (u - v)^2 B \, v'^2$.
3. Show that $\sqrt{A/(u - \kappa)} \, du = \pm \sqrt{B/(\kappa - v)} \, dv$ along $\gamma$, where $u' \ne 0$ and $v' \ne 0$. So the variables separate.
:::

::: exercise exr:rgeo-all-closed {level=4 source=besse1978}
A sphere that is not round and has only closed geodesics [@besse1978]. Let $h \colon [-1, 1] \to (-1, 1)$ be smooth and odd with $h(1) = 0$. On $S^2$, with $0 < r < \pi$, take
$$ g = (1 + h(\cos r))^2 dr^2 + \sin^2 r \, d\theta^2 . $$

1. Show that $g$ extends to a smooth metric on $S^2$.
2. Show that $c = \sin^2 r \, \theta'$ is constant along a geodesic. Let $0 < |c| < 1$ at speed $1$. Between which values does $r$ go up and down?
3. Compute the change of $\theta$ and the length between a minimum and the next maximum of $r$. Conclude that all geodesics are closed with the length $2\pi$.
4. Compute the Gauss curvature at the equator and at a pole for $h(x) = \frac12 (x - x^3)$.
:::

::: exercise exr:rgeo-twenty-pairs {level=2 compute=true}
Take the ellipsoid with the half axes $1$, $1.5$ and $2$, with the third axis through the poles. For $i = 1, \dots, 20$ let $\{t\}$ be the fractional part of $t$, and take the points with the coordinates
$$ p = \Big( \frac{\pi}{3} \big( 1 + \{i \sqrt2 + \tfrac12\} \big) , \, 2\pi \{i \sqrt3 + \tfrac12\} \Big) , \qquad q = \Big( \frac{\pi}{3} \big( 1 + \{i \sqrt5 + \tfrac12\} \big) , \, \theta(p) + \pi \{i \sqrt7 + \tfrac12\} \Big) . $$
The package has `Ellipsoid`, `Shoot` and `Shortest`.

1. Find the shortest geodesic from $p$ to $q$ that shooting gives with ten first directions. Use $q$ also with $\theta - 2\pi$. Why?
2. What does the program prove about $d(p, q)$, and what does it not prove?
:::

::: exercise exr:rgeo-lean {level=2 lean=true}
In $\mathbb{R}^n$ let $v$ be the velocity of a curve and $a$ its acceleration. Prove in Lean: if $a(t)$ is orthogonal to $v(t)$ for all $t$, then $|v|$ is constant.

```lean
example {n : ℕ} (v a : ℝ → EuclideanSpace ℝ (Fin n)) (hv : ∀ t, HasDerivAt v (a t) t)
    (h : ∀ t, inner ℝ (v t) (a t) = 0) (t : ℝ) : ‖v t‖ = ‖v 0‖ := by
  sorry
```
:::
