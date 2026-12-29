---
title: Exercises
---

::: exercise exr:frdl-abs-quadratic {level=1}
Let $a \in \mathbb{R}$. Write the dual of the problem $\min_{x \in \mathbb{R}} \big( \lvert x - a \rvert + \frac12 x^2 \big)$ by @thm:frdl-fenchel-rockafellar, with $f(x) = \frac12 x^2$ and $g(x) = \lvert x - a \rvert$. Solve both problems, and check the relations of @cor:frdl-optimality.
:::

::: exercise exr:frdl-lp-perturbation {level=1}
Let $F(x, u) = \langle c, x \rangle$ if $x \ge 0$ and $A x = b + u$, and $F(x, u) = +\infty$ otherwise, on $\mathbb{R}^n \times \mathbb{R}^m$. Show that the dual problem $\sup_y -F^*(0, y)$ is the dual linear program of @def:lpsx-dual.
:::

::: exercise exr:frdl-half-plane {level=1}
Let $H = \{ z \in \mathbb{R}^2 : \langle a, z \rangle \le \beta \}$ with $a \ne 0$, and use the Euclidean norm. Compute $\sigma_H$, and find $d(x, H)$ by @cor:frdl-distance. Check the result for $a = (1, 1)$, $\beta = 1$ and $x = (2, 3)$.
:::

::: exercise exr:frdl-saddle-xy {level=1}
Let $f(x, y) = x y$, with $x$ the minimizing and $y$ the maximizing player. Find all saddle points on $[-1, 1]^2$ and on $[0, 1]^2$.
:::

::: exercise exr:frdl-toland-abs {level=1}
Compute both sides of @eq:frdl-toland for $f(x) = x^2$ and $g(x) = \lvert x \rvert$, and find the points where the two infima are attained.
:::

::: exercise exr:frdl-lasso {level=2}
Let $A$ be an $m \times n$ matrix, $b \in \mathbb{R}^m$ and $\lambda > 0$. The lasso is the problem $\min_x \big( \frac12 \lVert A x - b \rVert^2 + \lambda \lVert x \rVert_1 \big)$. Show that its dual is to maximize $\langle b, y \rangle - \frac12 \lVert y \rVert^2$ over the $y$ with $\lVert A^{\mathsf T} y \rVert_\infty \le \lambda$, and that there is no gap. Write the optimality conditions, and show that $x = 0$ is a solution exactly when $\lVert A^{\mathsf T} b \rVert_\infty \le \lambda$.
:::

::: exercise exr:frdl-step-constant {level=2}
In the problem @eq:frdl-opening-primal with $2m$ values, let $b$ have $m$ entries $0$ followed by $m$ entries $h > 0$. Show that the solution is constant exactly when $\lambda \ge m h / 2$. What does this give for $b = (0, 0, 3, 3)$?
:::

::: exercise exr:frdl-infinite-gap {level=2}
Let $C = \{ (x_1, x_2, u) \in \mathbb{R}^3 : u > 0 , \ x_2 > 0 , \ u x_2 \ge 1 \}$, and let $F(x, u) = -x_1 + \iota_C(x, u)$. Show that $F \in \Gamma_0(\mathbb{R}^2 \times \mathbb{R})$, that $p = +\infty$ and that $d = -\infty$. Compute the value function $v$ and $v^{**}$.
:::

::: exercise exr:frdl-measure-multiplier {level=2}
Let $T$ be a compact metric space, $Z = C(T)$ and $K = \{ z \in Z : z \ge 0 \}$. (a) Show that $\operatorname{int} K$ is the set of the functions with a positive minimum. (b) Show that each $y \in K^*$ is integration against a finite positive Borel measure. (c) Let $T = [0, 1]$, and minimize $x \in \mathbb{R}$ subject to $t - x \le 0$ for all $t \in T$. Find a Slater point, $\inf_x L(x, \mu)$ and all multipliers of @thm:frdl-lagrange.
:::

::: exercise exr:frdl-tv-compute {level=2 compute=true}
Run `Denoise` of `examples/C17/tvdual` on $b = (1, 2, 1, 5, 6, 5, 1, 0)$ with the tolerance $10^{-9}$, for $\lambda = \frac12$, $1$ and $2$. Record the number of steps and the two values. For $\lambda = 1$, guess exact fractions for $u$ and $p$ from the output, and prove that they are optimal with @eq:frdl-opening-relations.
:::

::: exercise exr:frdl-least-norm {level=2}
Let $A$ be an $m \times n$ matrix of rank $m$, and $b \in \mathbb{R}^m$. Write the dual of $\min \{ \frac12 \lVert x \rVert^2 : A x = b \}$. Find a primal and a dual point with the same value, and conclude that $\bar x = A^{\mathsf T} (A A^{\mathsf T})^{-1} b$ is the solution. Compute it for $A = (1 \ \ 1)$ and $b = 2$.
:::

::: exercise exr:frdl-von-neumann {level=2}
Let $M$ be an $m \times n$ matrix, and let $\Delta_m$ and $\Delta_n$ be the sets of probability vectors. Derive from @thm:frdl-sion that $\min_{x \in \Delta_m} \max_{y \in \Delta_n} x^{\mathsf T} M y = \max_{y \in \Delta_n} \min_{x \in \Delta_m} x^{\mathsf T} M y$, and that there is a saddle point.
:::

::: exercise exr:frdl-two-constraints {level=2}
Minimize $x^2$ over $x \in \mathbb{R}$ subject to $1 - x \le 0$ and $x - 3 \le 0$. Perturb the constraints to $1 - x \le u_1$ and $x - 3 \le u_2$. Compute the value function $v(u_1, u_2)$ and its domain, find $\partial v(0)$, and compare with the multipliers of @thm:frdl-lagrange.
:::

::: exercise exr:frdl-two-subspaces {level=3}
Let $M$ and $N$ be closed subspaces of a Hilbert space $H$, with $f = \iota_M$ and $g = \iota_N$. Identify $H^*$ with $H$. (a) Show that $(f + g)^* = f^* \mathbin{\square} g^*$ exactly when $M^\perp + N^\perp$ is closed. (b) Show with @thm:frdl-attouch-brezis that this holds when $M + N$ is closed. (c) What does this say about the subspaces of the $\ell^2$ example in @sec:frdl-qualification?
:::

::: exercise exr:frdl-open-mapping {level=3}
Derive the open mapping theorem from @thm:frdl-robinson-ursescu: a bounded linear map $T$ of a Banach space $X$ onto a Banach space $Y$ maps open sets to open sets.
:::

::: exercise exr:frdl-kantorovich-distance {level=3}
Let $(S, d)$ be a compact metric space, and take $T = S$ and $c = d$ in @thm:frdl-kantorovich. Show that
$$ \min_{\pi \in \Pi(\mu, \nu)} \int d \, d\pi = \sup \Big\{ \int \varphi \, d\mu - \int \varphi \, d\nu : \lvert \varphi(s) - \varphi(t) \rvert \le d(s, t) \Big\} . $$
Check this on the three-point example of @sec:frdl-applications.
:::

::: exercise exr:frdl-sion-semicontinuity {level=3 source=sion1958}
On $X = Y = [0, 1]$ let $f(x, y) = 0$ if $x = 0$ and $y < \frac12$, or if $x = 1$ and $y \ge \frac12$. Let $f(x, y) = 1$ at all other points. Show that $f$ satisfies every hypothesis of @thm:frdl-sion except one semicontinuity, and that $\min_x \sup_y f \ne \sup_y \min_x f$. This example is in Sion's paper [@sion1958].
:::

::: exercise exr:frdl-fan {level=4 source=fan1953}
Let $X$ be a compact topological space and $Y$ any set. Let $f \colon X \times Y \to \mathbb{R}$, with $f(\cdot, y)$ lower semicontinuous for each $y$. Suppose that $f$ is convexlike in $x$: for $x_1, x_2 \in X$ and $0 \le t \le 1$ there is an $x_0$ with $f(x_0, y) \le t f(x_1, y) + (1 - t) f(x_2, y)$ for all $y$. Suppose that $f$ is concavelike in $y$ in the same sense, with $\ge$. Prove that $\min_x \sup_y f = \sup_y \min_x f$. This is Theorem 2 of Fan [@fan1953], with $X$ Hausdorff there.
:::

::: exercise exr:frdl-lean {level=2 lean=true}
In Lean with Mathlib, let `U` be a real inner product space and `F : X → U → EReal`. Prove weak duality for the perturbation function:
```lean
theorem weak_duality (F : X → U → EReal) :
    (⨆ y : U, -(⨆ x, ⨆ u, ((⟪u, y⟫_ℝ : ℝ) : EReal) - F x u)) ≤ ⨅ x, F x 0
```
:::

## Talk about it

- The dual of the opening problem has a picture as a path between two walls. Find a picture for the dual of the transport problem and for the dual of the bar.
- Robinson-Ursescu and Attouch-Brezis use completeness. Where exactly, and what goes wrong in a normed space that is not complete?
- Sion's theorem needs no Hausdorff property and no local convexity. Which hypotheses do the applications of this chapter use?
- Toland's formula holds for every $f$. Is it a duality theory, or only an identity? Discuss what it gives for algorithms.
