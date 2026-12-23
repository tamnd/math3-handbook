---
title: Exercises
---

::: exercise exr:cur-lengths-practice {level=1}
Find the length of each curve.

1. The helix $(2\cos t, 2\sin t, t)$ for $0 \le t \le 4\pi$.
2. The curve $(t^2, t^3)$ for $0 \le t \le 1$.
3. The graph of $y = \cosh x$ for $0 \le x \le 1$.
:::

::: exercise exr:cur-velocity-practice {level=1}
1. Find the velocity and the speed of the [twisted cubic]{.idx} $(t, t^2, t^3)$, show that it is regular, and find its tangent line at $t = 1$.
2. The [astroid]{.idx} is the curve $(\cos^3 t, \sin^3 t)$ for $0 \le t \le 2\pi$. Find its speed, the times at which it is not regular, and its length.
:::

::: exercise exr:cur-curvature-practice {level=1}
Find the curvature of:

1. the graph of $y = e^x$ at $x = 0$;
2. the ellipse $x^2/9 + y^2/4 = 1$ at the points $(3, 0)$ and $(0, 2)$;
3. the twisted cubic $(t, t^2, t^3)$ at $t = 0$.
:::

::: exercise exr:cur-reparam-practice {level=1}
Find the arc length function of the curve $(e^t\cos t, \, e^t\sin t, \, e^t)$ from $t = 0$, and its reparametrization by arc length.
:::

::: exercise exr:cur-regular-graph {level=2}
Let $\boldsymbol{\gamma} = (x, y)$ be a regular plane curve of class $C^1$ on an open interval $I$, and let $t_0 \in I$ with $x'(t_0) \ne 0$. Show that there is an open interval $J \ni t_0$ on which $x$ is strictly monotone. Show that the trace of $\boldsymbol{\gamma}$ on $J$ is the graph of a function $g$ of class $C^1$ on the interval $x(J)$. What happens when $x'(t_0) = 0$?
:::

::: exercise exr:cur-unit-speed-unique {level=2}
Let $\boldsymbol{\beta}_1$ be a curve of unit speed and let $\boldsymbol{\beta}_2 = \boldsymbol{\beta}_1 \circ \varphi$ be a reparametrization of it that has unit speed too. Show that $\varphi(u) = u + c$ for each $u$ or $\varphi(u) = -u + c$ for each $u$, with a constant $c$.
:::

::: exercise exr:cur-constant-curvature {level=2}
Let $\boldsymbol{\beta}$ be a unit speed plane curve of class $C^2$ on an interval, with the constant curvature $\kappa_0 > 0$. Let $k$ be its signed curvature @eq:cur-signed-curvature and let $\mathbf{N} = J\mathbf{T}$.

1. Show that $\mathbf{N}' = -k\mathbf{T}$, and that $k$ is constant.
2. Show that $\mathbf{c} = \boldsymbol{\beta} + \mathbf{N}/k$ is constant, and conclude that $\boldsymbol{\beta}$ lies on a circle of radius $1/\kappa_0$.
:::

::: exercise exr:cur-graph-curvature {level=2}
Find the curvature of the graph of $y = \ln x$ as a function of $x > 0$. Find the point where it is largest, and its limits as $x \to 0$ and as $x \to \infty$.
:::

::: exercise exr:cur-polar-length {level=2}
A curve in [polar form]{.idx} is $\boldsymbol{\gamma}(\theta) = (f(\theta)\cos\theta, \, f(\theta)\sin\theta)$ for a function $f \ge 0$ of class $C^1$.

1. Show that its speed is $\sqrt{f(\theta)^2 + f'(\theta)^2}$.
2. Find the length of the [cardioid]{.idx} $f(\theta) = 1 + \cos\theta$, $0 \le \theta \le 2\pi$.
:::

::: exercise exr:cur-circle-lean {level=2 lean=true}
In Mathlib, `HasDerivAt f f' t` says that the function `f` of a real variable has the derivative `f'` at `t`, and the plane can be the product type `ℝ × ℝ`. Prove in Lean that the curve $t \mapsto (\cos t, \sin t)$ in `ℝ × ℝ` has the derivative $(-\sin t, \cos t)$ at each $t$. Then prove that $(-\sin t)^2 + (\cos t)^2 = 1$, so that the Euclidean speed is 1.
:::

::: lean exr:cur-circle-lean
:::

::: exercise exr:cur-lipschitz-rectifiable {level=3}
Let $f(t) = t^2\sin(1/t)$ for $t > 0$ and $f(0) = 0$, and let $\boldsymbol{\gamma}(t) = (t, f(t))$ on $[0, 1]$.

1. Show that $f$ is differentiable on $[0, 1]$ with $|f'| \le 3$, but that $f'$ is not continuous at 0.
2. Show that $\boldsymbol{\gamma}$ is rectifiable with $L(\boldsymbol{\gamma}) \le \sqrt{10}$.
3. Explain why the same argument fails for the curve of @ex:cur-non-rectifiable.
:::

::: exercise exr:cur-planar-torsion {level=3}
Let $\boldsymbol{\beta}$ be a unit speed curve in $\mathbb{R}^3$ of class $C^3$ with $\kappa > 0$ that lies in a plane with a unit normal vector $\mathbf{n}$. Show that $\mathbf{B} = \pm\mathbf{n}$ with one sign along the whole curve, and conclude that $\tau = 0$.
:::

::: exercise exr:cur-torsion-formula {level=3}
Let $\boldsymbol{\gamma}$ be a regular curve in $\mathbb{R}^3$ of class $C^3$ with $\kappa > 0$, and let $v$ be its speed. Show that
$$ \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = v^3 \kappa \, \mathbf{B} \quad \text{and} \quad (\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'') \cdot \boldsymbol{\gamma}''' = v^6 \kappa^2 \tau , $$
and derive the formula @eq:cur-torsion-formula. Use it to find the torsion of the twisted cubic $(t, t^2, t^3)$ at $t = 0$.
:::

::: exercise exr:cur-osculating-contact {level=3}
Let $\boldsymbol{\beta}$ be a unit speed plane curve of class $C^3$ with $\kappa(0) > 0$. For $\rho > 0$ let $C_\rho$ be the circle of radius $\rho$ with centre $\mathbf{c} = \boldsymbol{\beta}(0) + \rho\mathbf{N}(0)$. It is tangent to the curve at $\boldsymbol{\beta}(0)$. Let $g(s) = \lVert \boldsymbol{\beta}(s) - \mathbf{c} \rVert^2 - \rho^2$.

1. Show that $g(s) = (1 - \rho\kappa(0)) s^2 + O(s^3)$ as $s \to 0$.
2. Conclude that the distance from $\boldsymbol{\beta}(s)$ to $C_\rho$ is of order $s^3$ or smaller for the osculating circle $\rho = 1/\kappa(0)$, and of the exact order $s^2$ for each other $\rho$.
:::

::: exercise exr:cur-polygon-error {level=3 compute=true}
Let $p_n = 2n\sin(\pi/n)$ be the perimeter of the regular $n$-gon in the unit circle.

1. Show that $2\pi - p_n = \pi^3/(3n^2) + O(n^{-4})$.
2. Run @alg:arc-length for the unit circle with $m = 8, 16, 32, 64$, and check that $m^2$ times the error of the polygon length tends to $\pi^3/3 \approx 10.34$.
3. Do the same with the table for the ellipse in @sec:cur-arc-length. Is $m^2$ times the error about constant there too?
:::

::: exercise exr:cur-four-vertex {level=4 source=mukhopadhyaya1909}
A [vertex]{.idx} of a plane curve of class $C^3$ is a point where the derivative of the signed curvature is 0.

1. Show that an ellipse that is not a circle has exactly four vertices, the ends of its axes.
2. Let $\boldsymbol{\beta}$ be a closed unit speed plane curve of length $L$ with $k > 0$, whose trace bounds a convex region. Show that $\int_0^L k'(s) \, ds = 0$ and $\int_0^L k'(s) \, \boldsymbol{\beta}(s) \, ds = \mathbf{0}$.
3. Prove the [four vertex theorem]{.idx}: such a curve has at least four vertices.
:::
