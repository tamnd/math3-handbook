---
title: Solutions
---

## Check yourself

::: answer chk:cur-parametrized
1. $\boldsymbol{\gamma}'(t) = e^t(\cos t - \sin t, \, \sin t + \cos t)$. The square of the speed is $e^{2t}\big((\cos t - \sin t)^2 + (\sin t + \cos t)^2\big) = 2e^{2t}$, so the speed is $\sqrt{2}\,e^t > 0$, and the curve is regular.
2. At $t = \pi/2$ the point is $(0, 1, \pi/2)$ and the velocity is $(-1, 0, 1)$. The tangent line is $\{(0, 1, \pi/2) + u(-1, 0, 1) : u \in \mathbb{R}\}$.
:::

::: answer chk:cur-arc-length
1. By the first check of @sec:cur-parametrized the speed is $\sqrt{2}\,e^t$, so the length is $\int_0^1 \sqrt{2}\,e^t \, dt = \sqrt{2}(e - 1) \approx 2.43$.
2. For the segment $\mathbf{p} + t(\mathbf{q} - \mathbf{p})$ each side of a polygon has length $(t_i - t_{i-1})\lVert \mathbf{q} - \mathbf{p} \rVert$, and the sum is $\lVert \mathbf{q} - \mathbf{p} \rVert = L$ for each $P$. For the quarter circle $(\cos t, \sin t)$, $0 \le t \le \pi/2$, the partition $\{0, \pi/2\}$ gives $\sqrt{2} < \pi/2$.
:::

::: answer chk:cur-arc-parameter
1. The speed is $\sqrt{9\sin^2 t + 9\cos^2 t + 16} = 5$, so $s = 5t$ and $\boldsymbol{\beta}(s) = (3\cos(s/5), \, 3\sin(s/5), \, 4s/5)$.
2. Here $\boldsymbol{\gamma} = \mathbf{c} \circ \varphi$ with $\varphi(t) = t^2$, a bijection of $[0, \infty)$ of class $C^1$. But $\varphi'(0) = 0$, so it is not a reparametrization in the sense of @def:reparametrization on $[0, \infty)$; it is one on $(0, \infty)$. The velocity $2t(-\sin t^2, \cos t^2)$ is $\mathbf{0}$ at $t = 0$, so $\boldsymbol{\gamma}$ is not regular.
:::

::: answer chk:cur-curvature
1. For $f = \ln$, $f'(1) = 1$ and $f''(1) = -1$, so $\kappa = 1/2^{3/2} = 1/(2\sqrt{2})$ and $\rho = 2\sqrt{2}$. The graph bends to the right, downward, so $\mathbf{N} = (1, -1)/\sqrt{2}$, and the osculating circle has centre $(1, 0) + 2\sqrt{2}\,(1, -1)/\sqrt{2} = (3, -2)$ and radius $2\sqrt{2}$.
2. $\boldsymbol{\gamma}' = (-\sin t, \cos t, 1)$, $\boldsymbol{\gamma}'' = (-\cos t, -\sin t, 0)$ and $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = (\sin t, -\cos t, 1)$, of norm $\sqrt{2}$. So $\kappa = \sqrt{2}/(\sqrt{2})^3 = 1/2$, as in @ex:cur-helix-frenet with $r = c = 1$.
:::

::: answer chk:cur-frenet
1. With $r = c = 1$ and $w = \sqrt{2}$ in @ex:cur-helix-frenet, at $t = 0$: $\mathbf{T} = (0, 1, 1)/\sqrt{2}$, $\mathbf{N} = (-1, 0, 0)$, $\mathbf{B} = (0, -1, 1)/\sqrt{2}$, and $\kappa = \tau = 1/2$.
2. By the Frenet equations $\mathbf{N}' = -\kappa\mathbf{T} + \tau\mathbf{B}$, so $\tau\mathbf{B} = \mathbf{0}$ and $\tau = 0$. By @prop:cur-torsion-zero-planar the curve lies in a plane.
:::

::: answer chk:cur-circle
1. The arc is a quarter of the circle of radius 3, so its length is $3 \cdot \pi/2 = 3\pi/2 \approx 4.71$.
2. $p_4 = 8\sin(\pi/4) = 4\sqrt{2} \approx 5.66$, less than $2\pi \approx 6.28$.
:::

## Exercises

::: solution exr:cur-lengths-practice
1. The speed is $\sqrt{4\sin^2 t + 4\cos^2 t + 1} = \sqrt{5}$, so the length is $4\pi\sqrt{5} \approx 28.1$.
2. The velocity is $(2t, 3t^2)$ and the speed is $\sqrt{4t^2 + 9t^4} = t\sqrt{4 + 9t^2}$ for $t \ge 0$. With the substitution $u = 4 + 9t^2$,
$$ \int_0^1 t\sqrt{4 + 9t^2} \, dt = \Big[ \tfrac{1}{27}(4 + 9t^2)^{3/2} \Big]_0^1 = \frac{13\sqrt{13} - 8}{27} \approx 1.44 . $$
3. The speed of $(x, \cosh x)$ is $\sqrt{1 + \sinh^2 x} = \cosh x$, so the length is $\sinh 1 \approx 1.18$.
:::

::: solution exr:cur-velocity-practice
1. The velocity is $(1, 2t, 3t^2)$ and the speed is $\sqrt{1 + 4t^2 + 9t^4}$. The first coordinate of the velocity is 1, so the curve is regular. At $t = 1$ the tangent line is $\{(1, 1, 1) + u(1, 2, 3) : u \in \mathbb{R}\}$.
2. The velocity is $(-3\cos^2 t \sin t, \, 3\sin^2 t\cos t) = 3\sin t\cos t \, (-\cos t, \sin t)$, so the speed is $3|\sin t\cos t| = \tfrac{3}{2}|\sin 2t|$. It is 0 for $t = 0, \pi/2, \pi, 3\pi/2, 2\pi$, at the four points $(\pm 1, 0)$ and $(0, \pm 1)$. There the curve is not regular, and its trace has cusps. The length is
$$ \int_0^{2\pi} \tfrac{3}{2}|\sin 2t| \, dt = 4\int_0^{\pi/2} \tfrac{3}{2}\sin 2t \, dt = 4 \cdot \tfrac{3}{2} = 6 . $$
:::

::: solution exr:cur-curvature-practice
1. For $f = \exp$, $f'(0) = f''(0) = 1$, so by @eq:cur-curvature-graph $\kappa = 1/2^{3/2} = \sqrt{2}/4 \approx 0.354$.
2. With $a = 3$ and $b = 2$ in @ex:cur-curvature-examples, the curvature is $a/b^2 = 3/4$ at $(3, 0)$ and $b/a^2 = 2/9$ at $(0, 2)$.
3. $\boldsymbol{\gamma}'(0) = (1, 0, 0)$ and $\boldsymbol{\gamma}''(0) = (0, 2, 0)$, with cross product $(0, 0, 2)$. By @eq:cur-curvature-space, $\kappa = 2/1^3 = 2$.
:::

::: solution exr:cur-reparam-practice
The velocity is $e^t(\cos t - \sin t, \, \sin t + \cos t, \, 1)$, and the square of the speed is $e^{2t}(2 + 1)$, so the speed is $\sqrt{3}\,e^t$. The arc length function is $s(t) = \int_0^t \sqrt{3}\,e^u \, du = \sqrt{3}(e^t - 1)$, with the inverse $t = \ln(1 + s/\sqrt{3})$ for $s > -\sqrt{3}$. Write $q = 1 + s/\sqrt{3}$. Then
$$ \boldsymbol{\beta}(s) = \big( q\cos\ln q, \ q\sin\ln q, \ q \big) . $$
:::

::: solution exr:cur-regular-graph
Since $x'$ is continuous and $x'(t_0) \ne 0$, there is an open interval $J \ni t_0$ on which $x'$ has the sign of $x'(t_0)$. By the mean value theorem $x$ is strictly monotone on $J$, so it is a bijection from $J$ onto $x(J)$, which is an open interval by the intermediate value theorem. By @thm:inverse-derivative the inverse $x^{-1}$ is differentiable with the derivative $1/x'(x^{-1}(u))$, which is continuous. So $g = y \circ x^{-1}$ is of class $C^1$ on $x(J)$ by the chain rule. For $t \in J$ we have $\boldsymbol{\gamma}(t) = (x(t), g(x(t)))$, so the trace on $J$ is the graph of $g$.

If $x'(t_0) = 0$, then $y'(t_0) \ne 0$, since the curve is regular. The same argument with the roles of $x$ and $y$ exchanged shows that near $t_0$ the trace is a graph $x = h(y)$ of a function of class $C^1$.
:::

::: solution exr:cur-unit-speed-unique
By the chain rule, $1 = \lVert \boldsymbol{\beta}_2'(u) \rVert = |\varphi'(u)| \, \lVert \boldsymbol{\beta}_1'(\varphi(u)) \rVert = |\varphi'(u)|$. So $\varphi'(u) = \pm 1$ for each $u$. The function $\varphi'$ is continuous on an interval and takes only the values $1$ and $-1$, so by the intermediate value theorem it is constant. If $\varphi' = 1$, then $\varphi(u) - u$ has derivative 0, and it is a constant $c$ by @prop:zero-derivative-constant. If $\varphi' = -1$, the same holds for $\varphi(u) + u$.
:::

::: solution exr:cur-constant-curvature
1. The map $J$ is linear with $J(J\mathbf{v}) = -\mathbf{v}$. By @eq:cur-signed-curvature, $\mathbf{N}' = J\mathbf{T}' = J(kJ\mathbf{T}) = -k\mathbf{T}$. The function $k = x'y'' - y'x''$ is continuous and $|k| = \kappa_0$, so $k$ takes only the values $\pm\kappa_0$. By the intermediate value theorem it is constant.
2. Since $k$ is a constant different from 0, $\mathbf{c}' = \mathbf{T} + \mathbf{N}'/k = \mathbf{T} - \mathbf{T} = \mathbf{0}$, and $\mathbf{c}$ is constant by @prop:zero-derivative-constant in each coordinate. Then $\lVert \boldsymbol{\beta}(s) - \mathbf{c} \rVert = \lVert \mathbf{N}(s) \rVert / |k| = 1/\kappa_0$ for each $s$. So the curve lies on the circle with centre $\mathbf{c}$ and radius $1/\kappa_0$.
:::

::: solution exr:cur-graph-curvature
For $f = \ln$, $f'(x) = 1/x$ and $f''(x) = -1/x^2$. By @eq:cur-curvature-graph,
$$ \kappa(x) = \frac{1/x^2}{(1 + 1/x^2)^{3/2}} = \frac{x}{(1 + x^2)^{3/2}} . $$
The derivative is $\kappa'(x) = (1 + x^2)^{-5/2}\big((1 + x^2) - 3x^2\big) = (1 - 2x^2)(1 + x^2)^{-5/2}$. It is positive for $x < 1/\sqrt{2}$ and negative for $x > 1/\sqrt{2}$. So the curvature is largest at the point $(1/\sqrt{2}, \, -\tfrac{1}{2}\ln 2)$, where $\kappa = 2/(3\sqrt{3}) \approx 0.385$. As $x \to 0$ and as $x \to \infty$ the curvature tends to 0: near 0 the graph is almost a vertical line, and far out it is almost horizontal.
:::

::: solution exr:cur-polar-length
1. The velocity is $(f'\cos\theta - f\sin\theta, \ f'\sin\theta + f\cos\theta)$. When we square and add, the mixed terms $\mp 2ff'\sin\theta\cos\theta$ cancel, and the rest is $f'^2(\cos^2\theta + \sin^2\theta) + f^2(\sin^2\theta + \cos^2\theta) = f^2 + f'^2$.
2. For $f = 1 + \cos\theta$, $f^2 + f'^2 = 1 + 2\cos\theta + \cos^2\theta + \sin^2\theta = 2 + 2\cos\theta = 4\cos^2(\theta/2)$. So the speed is $2|\cos(\theta/2)|$ and the length is
$$ \int_0^{2\pi} 2\left|\cos\tfrac{\theta}{2}\right| d\theta = 4\int_0^{\pi} |\cos u| \, du = 8 . $$
:::

::: solution exr:cur-circle-lean
The derivative of a pair is the pair of the derivatives, and Mathlib has the derivatives of the cosine and the sine:

```lean
example (t : ℝ) :
    HasDerivAt (fun t => (Real.cos t, Real.sin t)) (-Real.sin t, Real.cos t) t :=
  (Real.hasDerivAt_cos t).prod (Real.hasDerivAt_sin t)

example (t : ℝ) : (-Real.sin t) ^ 2 + Real.cos t ^ 2 = 1 := by
  rw [neg_sq]
  exact Real.sin_sq_add_cos_sq t
```

The first proof follows @def:cur-velocity: `HasDerivAt.prod` combines the derivatives of the two coordinates. The second is @prop:sin-sq-add-cos-sq after `neg_sq` removes the sign. Note that Mathlib gives `ℝ × ℝ` the maximum norm, so the norm of the velocity there is $\max(|\sin t|, |\cos t|)$ and not 1. The Euclidean plane of this book is `EuclideanSpace ℝ (Fin 2)`.
:::

::: hint exr:cur-lipschitz-rectifiable
1. At 0 use $|f(t)/t| \le t$. For $t > 0$, $f'(t) = 2t\sin(1/t) - \cos(1/t)$, and at $t = 1/(2k\pi)$ this is $-1$.
2. By the mean value theorem $|f(t) - f(u)| \le 3|t - u|$, so each side of an inscribed polygon has length at most $\sqrt{1 + 9}\,(t_i - t_{i-1})$.
3. For $t\sin(1/t)$ the derivative $\sin(1/t) - \cos(1/t)/t$ is not bounded, and there is no bound $|f(t) - f(u)| \le M|t - u|$.
:::

::: hint exr:cur-planar-torsion
Differentiate $(\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0)) \cdot \mathbf{n} = 0$ twice to get $\mathbf{T} \cdot \mathbf{n} = 0$ and $\mathbf{N} \cdot \mathbf{n} = 0$. Then $\mathbf{n}$ is orthogonal to $\mathbf{T}$ and $\mathbf{N}$, so $\mathbf{B} \cdot \mathbf{n} = \pm 1$. This is a continuous function on an interval, so it is constant, and $\mathbf{B}' = \mathbf{0}$.
:::

::: hint exr:cur-torsion-formula
Write $\boldsymbol{\gamma}' = v\mathbf{T}$ and differentiate with the Frenet equations, where $d/dt = v \, d/ds$: $\boldsymbol{\gamma}'' = v'\mathbf{T} + v^2\kappa\mathbf{N}$, and the $\mathbf{B}$ part of $\boldsymbol{\gamma}'''$ is $v^3\kappa\tau\mathbf{B}$. For the twisted cubic at 0, $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = (0, 0, 2)$ and $\boldsymbol{\gamma}''' = (0, 0, 6)$, so $\tau = 12/4 = 3$.
:::

::: hint exr:cur-osculating-contact
Taylor's theorem in each coordinate gives $\boldsymbol{\beta}(s) = \boldsymbol{\beta}(0) + s\mathbf{T}(0) + \tfrac{1}{2}s^2\kappa(0)\mathbf{N}(0) + O(s^3)$. So $\boldsymbol{\beta}(s) - \mathbf{c} = s\mathbf{T}(0) + (\tfrac{1}{2}s^2\kappa(0) - \rho)\mathbf{N}(0) + O(s^3)$; compute its squared norm. The distance from a point $\mathbf{x}$ to $C_\rho$ is $\big| \lVert \mathbf{x} - \mathbf{c} \rVert - \rho \big| = |g| / (\lVert \mathbf{x} - \mathbf{c} \rVert + \rho)$, and the denominator is close to $2\rho$.
:::

::: hint exr:cur-polygon-error
1. Use $\sin x = x - x^3/6 + O(x^5)$ with $x = \pi/n$.
2. Run @alg:arc-length for $\mathbf{c}(t) = (\cos t, \sin t)$ on $[0, 2\pi]$. With $m$ equal steps the polygon is the regular $m$-gon, and the error is $2\pi - p_m$.
3. From the table, $m^2$ times the error is about $15.3$, $15.9$, $15.9$ and $15.9$. The general rule is that a chord of a piece of arc length $\Delta s$ is shorter by about $\kappa^2(\Delta s)^3/24$, which gives an error of about $\tfrac{h^2}{24}\int_a^b \kappa^2 v^3 \, dt$ for a curve of class $C^3$.
:::

::: hint exr:cur-four-vertex
1. With @ex:cur-curvature-examples, $\kappa' = 0$ exactly where the derivative of $a^2\sin^2 t + b^2\cos^2 t$, that is $2(a^2 - b^2)\sin t\cos t$, is 0.
2. The function $k$ is periodic, so the first integral is 0. Integrate by parts for the second: $\int_0^L k'\boldsymbol{\beta} \, ds = -\int_0^L k\mathbf{T} \, ds = \int_0^L \mathbf{N}' \, ds = \mathbf{0}$, since $\mathbf{N}' = -k\mathbf{T}$ as in @exr:cur-constant-curvature.
3. The continuous function $k$ has a maximum and a minimum on the closed curve, so there are at least two vertices. If $k' = 0$ on a whole arc, there are infinitely many. Otherwise $k'$ changes sign an even number of times along the closed curve. Suppose that it changes sign at only two points. The line through them cuts the convex curve into two arcs, and on each arc $k'$ has one sign. Choose $\mathbf{a}$ and $c$ so that $\mathbf{a} \cdot \boldsymbol{\beta}(s) + c$ has the sign of $k'(s)$ for each $s$. Then the integral $\int_0^L k'(s)(\mathbf{a} \cdot \boldsymbol{\beta}(s) + c) \, ds$ is positive, but part 2 says that it is 0. So $k'$ changes sign at least four times. Mukhopadhyaya proved the theorem in 1909 [@mukhopadhyaya1909].
:::
