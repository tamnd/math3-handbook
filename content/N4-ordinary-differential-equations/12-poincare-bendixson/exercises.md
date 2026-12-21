---
title: Exercises
---

::: exercise exr:pbt-polar-cycle {level=1}
Find the periodic orbits of the system $r' = r (r - 1)(r - 2)(3 - r)$, $\theta' = 1$, and say for each whether it attracts, repels, or neither. What is $\omega(\boldsymbol{\xi})$ for a point $\boldsymbol{\xi}$ with $|\boldsymbol{\xi}| = \frac52$, and what is $\alpha(\boldsymbol{\xi})$?
:::

::: exercise exr:pbt-linear-omega {level=1}
Find $\omega(\boldsymbol{\xi})$ and $\alpha(\boldsymbol{\xi})$, where they are defined, for every $\boldsymbol{\xi}$ and each linear system.

1. $x' = -x$, $y' = -2y$.
2. $x' = y$, $y' = -x$.
3. $x' = x$, $y' = -y$.
4. $x' = -x - y$, $y' = x - y$.
:::

::: exercise exr:pbt-is-transversal {level=1}
1. For which $c > 0$ is the open segment $\{ (s, 1) : -c < s < c \}$ a transversal for $x' = y$, $y' = -x - y$?
2. Is $\{ (s, 0) : 0 < s < 1 \}$ a transversal for the pendulum $x' = y$, $y' = -\sin x$? Is $\{ (s, 0) : \frac12 < s < 1 \}$?
3. For @eq:pbt-van-der-pol, show that each segment of the positive $x$ axis whose closure avoids $\mathbf{0}$ is a transversal, and find the direction in which the orbits cross it.
:::

::: exercise exr:pbt-annulus {level=2}
Consider $x' = x - y - x(x^2 + 2y^2)$, $y' = x + y - y(x^2 + 2y^2)$.

1. Show that $r' = r \big( 1 - r^2 (1 + \sin^2 \theta) \big)$ and $\theta' = 1$.
2. Find an annulus $a \le r \le b$ that is a trapping region without equilibria, and conclude that the system has a periodic orbit.
3. Show that every periodic orbit lies in the annulus $1/\sqrt2 \le r \le 1$.
:::

::: exercise exr:pbt-polar-map {level=2}
Consider $r' = r (1 - r)$, $\theta' = 1$, which is the system $x' = x (1 - r) - y$, $y' = y (1 - r) + x$ with $r = \sqrt{x^2 + y^2}$.

1. Solve the radial equation, and write the Poincaré map $P$ on the positive $x$ axis, with the parameter $r_0$, in closed form.
2. Show that $P$ is increasing, that its only fixed point is $1$, and that $P'(1) = e^{-2\pi}$.
3. Compute the divergence of the field and check $P'(1)$ with @thm:pbt-cycle-stability.
:::

::: exercise exr:pbt-multiplier {level=2}
Let $h$ be of class $C^1$ on $(0, \infty)$ and consider $r' = r h(r)$, $\theta' = 1$, with $h(\rho) = 0$ for some $\rho > 0$.

1. Linearize the radial equation at $\rho$ and show that the Poincaré map of the circle $r = \rho$ has $P'(\rho) = e^{2\pi \rho h'(\rho)}$.
2. Show that the divergence of the field is $2h(r) + r h'(r)$, and check part 1 with @eq:pbt-multiplier.
3. Find the multipliers of the two cycles of $r' = r(1 - r^2)(r^2 - 4)$, $\theta' = 1$.
:::

::: exercise exr:pbt-connected {level=2}
Let $S$ be the strip $|x| < 1$, $\varepsilon > 0$, $H(x, y) = (1 - x^2)/(1 + y^2)$, and consider $\mathbf{x}' = J \nabla H - \varepsilon H \nabla H$ with $J$ as in @eq:pbt-saddle-cycle.

1. Show that the lines $x = 1$ and $x = -1$ are invariant, that each of them is one orbit, and that $S$ is invariant.
2. Show that $\frac{d}{dt} H = -\varepsilon H \lVert \nabla H \rVert^2$ and that $\mathbf{0}$ is the only equilibrium in $S$.
3. Let $\boldsymbol{\xi} \in S$, $\boldsymbol{\xi} \ne \mathbf{0}$. Show that $\omega(\boldsymbol{\xi})$ contains no point of $S$.
4. A computation shows that the solution from $(0, 1)$ with $\varepsilon = 0.1$ runs around loops that come close to both lines and reach ever larger $|y|$. Explain why $\omega(\boldsymbol{\xi})$ is then the union of the two lines, and why this does not contradict @thm:pbt-limit-set.
:::

::: exercise exr:pbt-torus {level=2}
Let $a$ be irrational, and let $\{ t \}$ denote the fractional part of $t$.

1. Show that the numbers $\{ k a \}$, $k = 0, 1, 2, \dots$, are distinct.
2. Given $N \ge 1$, show by the pigeonhole principle that two of $\{ 0 \cdot a \}, \dots, \{ N a \}$ lie within $1/N$ of each other, and deduce that some $\{ m a \}$ with $m \ge 1$ lies in $(0, 1/N)$ or in $(1 - 1/N, 1)$.
3. Conclude that $\{ k a \}$, $k \ge 0$, is dense in $[0, 1]$, and that every orbit of the flow of @sec:pbt-next on the torus has the whole torus as its $\omega$-limit set.
:::

::: exercise exr:pbt-glycolysis-corners {level=2}
In @ex:pbt-glycolysis the field is tangent to the boundary of the pentagon $K$ at some points.

1. Find these points: the corners $(0, 0)$, $(0, b/a)$ and $(b, b/a)$, and the top of the vertical side on the nullcline.
2. At each of them, show that the solution stays in $K$ for small $t \ge 0$, so that @lem:pbt-boundary applies. At $(0, b/a)$ compute $x'$, $y'$, $y''$ and $y'''$.
3. Show that for $a = 0.08$ and $b = 0.6$ the vertical side lies at $x \approx 7.97$, where the line $x + y = b + b/a$ meets the nullcline $y = x/(a + x^2)$.
:::

::: exercise exr:pbt-compute {level=2 compute=true}
Compute the van der Pol cycle for $\mu = 0.1, 0.5, 1, 2, 5, 10$ with the Go package `poincare` or your own solver.

1. Find the point $(s^*, 0)$ where the cycle crosses the positive $x$ axis, and the period $T(\mu)$. Compare $T$ with $2\pi$ for small $\mu$ and with $(3 - 2\ln 2)\mu$ for large $\mu$.
2. Compare the largest value of $|x|$ on the cycle with $2$.
3. Compute $\log P'(s^*)$ by a difference quotient and by @eq:pbt-multiplier, integrating $\mu (1 - x^2)$ along one period.
:::

::: exercise exr:pbt-lean {level=2 lean=true}
Prove in Lean that the constant function $r(t) = 1$ solves $r' = r(1 - r^2)$, with `norm_num` for the value of the field and `hasDerivAt_const`. Then prove that a fixed point $\mathbf{p}$ of a flow $\varphi \colon \mathbb{R} \to \alpha \to \alpha$ on a topological space lies in its own $\omega$-limit set `omegaLimit atTop ϕ {p}` of Mathlib.
:::

::: lean exr:pbt-lean
:::

::: exercise exr:pbt-semistable {level=3}
Consider $r' = r (1 - r)^2$, $\theta' = 1$.

1. Show that the unit circle $\Gamma$ is a periodic orbit, that the solutions inside it tend to it, and that those outside it leave every bounded set.
2. Show that $P'(1) = 1$ for its Poincaré map, both from @exr:pbt-multiplier and from the divergence.
3. Is $\Gamma$ a limit cycle in the sense of @def:pbt-limit-cycle? Is it attracting?
:::

::: exercise exr:pbt-omega-intersection {level=3}
Let the solution of $\boldsymbol{\xi}$ exist for all $t \ge 0$.

1. Prove @eq:pbt-omega-intersection.
2. Deduce that $\omega(\boldsymbol{\xi})$ is closed, without any bound on the solution.
3. Show that $\omega(\varphi_s(\boldsymbol{\xi})) = \omega(\boldsymbol{\xi})$ for $s \ge 0$.
4. Let the solution of $\boldsymbol{\xi}$ lie in a compact set $K \subseteq W$ for all $t \le 0$. State and prove the analogue of @thm:pbt-limit-set for $\alpha(\boldsymbol{\xi})$, using the field $-\mathbf{f}$.
:::

::: exercise exr:pbt-encloses {level=3}
Let $\mathbf{f}$ be of class $C^2$ on $\mathbb{R}^2$, and let $K = \{ a \le r \le b \}$ be a trapping region without equilibria.

1. Show that $K$ contains a periodic orbit $\Gamma$.
2. Show that the inside of $\Gamma$ contains an equilibrium and that $\Gamma$ surrounds the disc $r < a$.
3. Show that if $\operatorname{div} \mathbf{f} < 0$ on $K$, then $K$ contains exactly one periodic orbit.
:::

::: exercise exr:pbt-saddle-square {level=3}
Consider @eq:pbt-saddle-cycle on the square $Q = [0, \pi]^2$ with $\varepsilon > 0$.

1. Show that $Q$ is a trapping region.
2. Show that the center $\mathbf{c} = (\pi/2, \pi/2)$ is a repelling focus and that the four corners are saddles.
3. Show that $Q$ contains no periodic orbit.
4. Which hypothesis of @thm:pbt-trapping fails?
:::

::: exercise exr:pbt-lienard-apply {level=3}
1. Show that $x'' + \mu (x^4 - 1) x' + x = 0$ with $\mu > 0$ satisfies the hypotheses of @prop:pbt-lienard, and find $a$.
2. Rayleigh's equation $x'' - (1 - x'^2) x' + x = 0$ is not of Liénard's form. Using @exr:phpl-lienard, show that it has exactly one periodic orbit, and that this orbit attracts all other orbits except $\mathbf{0}$.
3. For $g(x) = (x^2 - 1)(x^2 - 4)$ and $h(x) = x$, compute $G$ and show that the hypotheses fail. Count the sign changes of $G$ on $(0, \infty)$.
:::

::: exercise exr:pbt-bendixson-paper {level=4 source=bendixson1901}
Bendixson's memoir of 1901 [@bendixson1901] studies the integral curves of $\frac{dy}{dx} = \frac{Y(x, y)}{X(x, y)}$.

1. Read the part on the limits of a half orbit, and state his result in the notation of @thm:pbt-poincare-bendixson. What does he assume on $X$ and $Y$, and what does he assume on the singular points?
2. Compare his argument for the monotone crossings with the proof of @thm:pbt-monotone. What does he use in place of the Jordan curve theorem?
3. Find his criterion for the absence of closed curves, and compare it with @thm:phpl-dulac.
:::

::: exercise exr:pbt-vanderpol-paper {level=4 source=vanderpol1926}
Van der Pol's paper of 1926 on relaxation oscillations [@vanderpol1926] studies the equation that bears his name.

1. Read the paper and write his equation in the form @eq:pbt-van-der-pol. What is the physical meaning of $\mu$ in his circuit?
2. He draws the integral curves by the method of isoclines. Draw the isoclines of $\frac{dy}{dx} = \frac{-x + \mu (1 - x^2) y}{y}$ for $\mu = 1$ and sketch the cycle by hand.
3. He estimates the period for large $\mu$. Compare his estimate with $(3 - 2\ln 2)\mu$ and with the computed periods $11.61$ for $\mu = 5$ and $19.08$ for $\mu = 10$.
:::
