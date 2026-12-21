---
title: Exercises
---

::: exercise exr:bvp-simple {level=1}
1. Solve $y'' = 1$ on $[0, 1]$ with $y(0) = y(1) = 0$, and check the answer against @ex:bvp-green-tent.
2. Solve $y'' = 1$ on $[0, 1]$ with $y(0) = 0$ and $y'(1) = 0$.
3. Show that $y'' = 1$ with $y'(0) = y'(1) = 0$ has no solution, and explain this by @thm:bvp-alternative.
:::

::: exercise exr:bvp-which {level=1}
Decide for each problem whether it has no solution, exactly one or infinitely many, and find the solutions.

1. $y'' + y = 0$ on $[0, \pi]$ with $y(0) = 0$ and $y'(\pi) = 1$.
2. $y'' + y = 0$ on $[0, \pi]$ with $y'(0) = 0$ and $y'(\pi) = 1$.
3. $y'' + y = 0$ on $[0, \frac{\pi}{2}]$ with $y(0) = 1$ and $y(\frac{\pi}{2}) = 0$.
4. $y'' + 4y = 0$ on $[0, \pi]$ with $y(0) = y(\pi) = 0$.
:::

::: exercise exr:bvp-neumann {level=1}
Consider $-y'' = \lambda y$ on $[0, \pi]$ with $y'(0) = y'(\pi) = 0$.

1. For $\lambda = -\mu^2 < 0$, write the solutions with $\cosh$ and $\sinh$, and show directly that only $y = 0$ meets the conditions.
2. Find the eigenvalues and eigenfunctions, and compare with @prop:bvp-dirichlet-eigen.
:::

::: exercise exr:bvp-cable {level=1}
1. Show that $y = \frac1k \cosh\big( k (t - t_0) \big) + c$ solves the equation $y'' = k \sqrt{1 + y'^2}$ of the hanging cable for all $t_0$ and $c$.
2. Find the catenary with $k = 1$ through the points $(-1, 2)$ and $(1, 2)$, and its lowest point.
3. The posts are now at different heights, $y(-1) = 0$ and $y(1) = 1$, with $k = 1$. Write the two equations for $t_0$ and $c$, and solve them numerically.
:::

::: exercise exr:bvp-green-mixed {level=2}
Consider $-y'' = g$ on $[0, 1]$ with $y(0) = 0$ and $y'(1) = 0$.

1. Show that the homogeneous problem has only the solution $0$.
2. Find $u$ and $v$ as in @thm:bvp-green, and show that the Green's function of $-y''$ with these conditions is $G(t, s) = \min(t, s)$.
3. Use it to solve the problem with $g = 1$, and check the answer against @exr:bvp-simple.
:::

::: exercise exr:bvp-green-helmholtz {level=2}
Consider $-y'' + y = g$ on $[0, 1]$ with $y(0) = y(1) = 0$.

1. Show that its Green's function is
$$ G(t, s) = \frac{\sinh\big( \min(t, s) \big) \, \sinh\big( 1 - \max(t, s) \big)}{\sinh 1} . $$
2. Check that $G \ge 0$, as @prop:bvp-green-sign predicts, and that $G$ is symmetric.
3. Solve the problem with $g = 1$, and show that the solution is $1 - \frac{\cosh(t - \frac12)}{\cosh \frac12}$.
:::

::: exercise exr:bvp-shooting-linear {level=2}
Consider $y'' = -y + t$ on $[0, 1]$ with $y(0) = 0$ and $y(1) = 2$.

1. Find $y(t; m)$ in closed form and the function $F(m)$ of @eq:bvp-miss.
2. Show that the slope of the solution is $m = 1 + \frac{1}{\sin 1} = 2.18840$.
3. Do one secant step from $m_0 = 0$ and $m_1 = 1$, and explain by @prop:bvp-shooting why it gives the exact slope.
:::

::: exercise exr:bvp-tridiagonal-small {level=2}
Consider $-y'' = t$ on $[0, 1]$ with $y(0) = y(1) = 0$, and the grid with $h = \frac14$.

1. Write the three equations @eq:bvp-scheme, and solve them by @alg:bvp-tridiagonal by hand. Give the pivots $m_1$, $m_2$, $m_3$.
2. Find the exact solution, and show that the computed values are exact at the grid points. Explain this by the proof of @thm:bvp-finite-difference.
:::

::: exercise exr:bvp-solvability {level=2}
Consider $y'' + y = g$ on $[0, \pi]$ with $y(0) = y(\pi) = 0$.

1. For $g = \sin 2t$, check the condition of @prop:bvp-solvability, and show that the solutions are $-\frac13 \sin 2t + c \sin t$.
2. For $g = \sin t$, show that there is no solution.
3. For $g = t - \frac{\pi}{2}$, decide whether there is a solution, and find one if there is.
:::

::: exercise exr:bvp-compute {level=2 compute=true}
1. Program @alg:bvp-shooting with your own Runge-Kutta solver, or use the Go package `bvp`. Compute $F(m)$ for $y'' = \frac32 y^2$, $y(0) = 4$, $y(1) = 1$ for $m$ from $-50$ to $0$ in steps of $1$, locate the sign changes, and find both slopes to $8$ digits. Check the first against the exact solution $4/(1 + t)^2$.
2. Solve $-y'' + y = 1$ on $[0, 1]$ with $y(0) = y(1) = 0$ by @alg:bvp-tridiagonal with $n = 10, 20, 40, 80$. Compare with the exact solution of @exr:bvp-green-helmholtz, and check that the error falls by about $4$ when $n$ doubles and stays below the bound of @thm:bvp-finite-difference.
3. Solve the same problem by shooting, and compare the two methods at $t = \frac12$.
:::

::: exercise exr:bvp-lean {level=2 lean=true}
At $t = \frac12$ the tent $G_0(\frac12, s)$ of @eq:bvp-green-tent is $\frac{s}{2}$ for $s \le \frac12$ and $\frac{1 - s}{2}$ for $s \ge \frac12$, and the solution of $-y'' = 1$ with zero end values has $y(\frac12) = \frac18$. Prove in Lean that
$$ \int_0^{1/2} \frac{s}{2} \, ds + \int_{1/2}^1 \frac{1 - s}{2} \, ds = \frac18 , $$
with the integrals written as `intervalIntegral`.
:::

::: lean exr:bvp-lean
:::

::: exercise exr:bvp-periodic {level=3}
Consider $y'' + y = g$ on $[0, 2\pi]$ with the periodic conditions $y(0) = y(2\pi)$, $y'(0) = y'(2\pi)$.

1. Show that the homogeneous problem has a space of solutions of dimension $2$.
2. Show that the problem has a solution if and only if $\int_0^{2\pi} g(t) \cos t \, dt = 0$ and $\int_0^{2\pi} g(t) \sin t \, dt = 0$. Use the solution $y_p(t) = \int_0^t \sin(t - s) g(s) \, ds$ with $y_p(0) = y_p'(0) = 0$.
3. Find all solutions for $g = \cos 2t$.
:::

::: exercise exr:bvp-maximum-q {level=3}
1. Show that $y = \sin t$ satisfies $y'' + q y \ge 0$ on $[0, \pi]$ with $q = 1$ and has an interior maximum, so @thm:bvp-maximum does not extend to $q > 0$.
2. Let $\omega = \frac32$. Show that $y = \frac{1}{\omega^2} \Big( \frac{\cos\big( \omega (t - \frac{\pi}{2}) \big)}{\cos \frac{\omega \pi}{2}} - 1 \Big)$ solves $-y'' - \omega^2 y = 1$ on $[0, \pi]$ with $y(0) = y(\pi) = 0$, and that $y(\frac{\pi}{2}) < 0$.
3. Which step of the proof of @prop:bvp-green-sign fails for $q = -\omega^2$?
:::

::: exercise exr:bvp-monotone {level=3}
Let $f$ be continuous on $[a, b] \times \mathbb{R}$ and nondecreasing in $y$ for each $t$.

1. Prove that $y'' = f(t, y)$ with $y(a) = \alpha$, $y(b) = \beta$ has at most one solution, on every interval $[a, b]$.
2. Apply this to $y'' = y^3$ and to $y'' = 2 \arctan y$.
3. The equation $y'' = \frac32 y^2$ of @fig:bvp-opening has two solutions with the same end values. Show where the argument of the first part fails for them.
:::

::: exercise exr:bvp-green-trace {level=3}
Let $G_0$ be the kernel @eq:bvp-green-tent.

1. Compute $\int_0^1 G_0(t, t) \, dt$.
2. Use @eq:bvp-green-eigen to show that the sine coefficients of $s \mapsto G_0(t, s)$ are $\frac{2 \sin n\pi t}{n^2 \pi^2}$.
3. Assume, as Chapter 8 proves, that $G_0(t, s) = \sum_{n \ge 1} \frac{2 \sin (n\pi t) \sin (n\pi s)}{n^2 \pi^2}$ with uniform convergence on the square. Set $s = t$, integrate, and conclude that $\sum_{n \ge 1} \frac{1}{n^2} = \frac{\pi^2}{6}$.
:::

::: exercise exr:bvp-fourier-tent {level=3}
1. Compute the coefficients $b_n$ of @ex:bvp-sine-series by two integrations by parts.
2. Assume, as Chapter 8 proves, that the sine series of $t(1 - t)$ converges to $t(1 - t)$. Put $t = \frac12$ and show that
$$ 1 - \frac{1}{3^3} + \frac{1}{5^3} - \frac{1}{7^3} + \cdots = \frac{\pi^3}{32} . $$
3. Compute the sum of the first $10$ terms of this series, and compare with $\frac{\pi^3}{32}$.
:::

::: exercise exr:bvp-green-paper {level=4 source=green1828}
Green's essay of 1828 [@green1828] solves the problem of the potential $V$ inside a closed surface when the values $\bar V$ of $V$ on the surface are given. In Article 5 he introduces a function $U$ that vanishes on the surface and behaves like $1/r$ near a point $p$ inside, where $r$ is the distance to $p$. He obtains $V$ at $p$ as an integral of $\bar V$ against the normal derivative of $U$ over the surface.

1. Read Article 5, and explain what $U$ is in terms of a conductor connected to the earth and a unit charge at $p$.
2. In one dimension, let $-y'' = g$ on $[0, 1]$ with $y(0) = \alpha$, $y(1) = \beta$. Apply the integral of Lagrange's identity @eq:bvp-lagrange with $z = G_0(\cdot, s)$ on $[0, s]$ and on $[s, 1]$, and show that
$$ y(s) = \int_0^1 G_0(t, s) \, g(t) \, dt + \alpha \, \partial_t G_0(0, s) - \beta \, \partial_t G_0(1, s) = \int_0^1 G_0(t, s) \, g(t) \, dt + \alpha (1 - s) + \beta s . $$
3. Match the parts of this formula with the parts of Green's formula: which object plays the role of $U$, and which plays the role of its normal derivative on the surface?
:::

::: exercise exr:bvp-bratu-paper {level=4 source=bratu1914}
Bratu treats the problem @eq:bvp-bratu in Sections 27 to 31 of [@bratu1914], after a method of Picard.

1. Show that @eq:bvp-bratu-solution solves $u'' + \lambda e^u = 0$ with $u(0) = u(1) = 0$ when $\theta = \sqrt{2\lambda} \cosh \frac{\theta}{4}$.
2. Show that the line and the curve in the second equation touch when $x \tanh x = 1$ with $x = \frac{\theta}{4}$. Solve this equation numerically, and show that $\lambda_c = 3.5138$.
3. Bratu states that there are two solutions when $\lambda$ is below $(1.8745 \ldots)^2 / b^2$ on an interval of length $b$, one at this value and none above. Compare with the second part for $b = 1$, and explain the factor $1/b^2$ by a change of variable $t = b \tau$.
4. Solve the problem for $\lambda = 1$ by finite differences and Newton's method, from the two starts $y = 0$ and $y = 4 \sin \pi t$, and compare $u(\frac12)$ with the table of @sec:bvp-nonlinear.
:::
