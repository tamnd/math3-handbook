---
title: Exercises
---

::: exercise exr:cov-polar-practice {level=1}
Compute in polar coordinates.

1. $\iint_E \frac{dA}{x^2 + y^2}$, where $E$ is the ring $1 \le x^2 + y^2 \le 4$.
2. $\iint_D \sqrt{x^2 + y^2} \, dA$ over the unit disc $D$.
3. $\int_0^1 \int_0^{\sqrt{1 - x^2}} (x^2 + y^2)^{3/2} \, dy \, dx$. Draw the region first.
:::

::: exercise exr:cov-space-practice {level=1}
Compute in cylindrical or spherical coordinates.

1. The volume of the solid between the paraboloid $z = x^2 + y^2$ and the plane $z = 4$.
2. $\iiint_B (x^2 + y^2 + z^2) \, dV$ over the ball $B$ of radius 2 about the origin.
3. $\iiint_H z \, dV$ over the upper half $H$ of the unit ball, and from it the centre of mass of $H$.
:::

::: exercise exr:cov-linear-practice {level=1}
Let $T$ be the parallelogram with the corners $(0, 0)$, $(2, 1)$, $(3, 3)$ and $(1, 2)$. Write $T$ as the image of the unit square under a matrix, and compute $\iint_T (x + y) \, dA$.
:::

::: exercise exr:cov-jacobian-practice {level=1}
Compute the Jacobian determinant of each map.

1. $(u, v) \mapsto (u + v, u - v)$ on $\mathbb{R}^2$.
2. $(r, \theta) \mapsto (a r \cos\theta, b r \sin\theta)$, where $a, b > 0$.
3. $(u, v) \mapsto (e^u \cos v, e^u \sin v)$ on $\mathbb{R}^2$. Its Jacobian determinant is never 0. Is the map one to one on $\mathbb{R}^2$? Is it one to one on the strip $\mathbb{R} \times (-\pi, \pi)$?
:::

::: exercise exr:cov-triangle {level=2}
Let $T$ be the triangle $x \ge 0$, $y \ge 0$, $x + y \le 1$. Compute $\iint_T e^{(x - y)/(x + y)} \, dA$ with the new variables $u = x - y$, $v = x + y$. The integrand is not defined at the origin, but it is bounded. Integrate first over the part of $T$ with $x + y \ge \delta$, and let $\delta \to 0$.
:::

::: exercise exr:cov-rotated-square {level=2}
Let $R$ be the square with the corners $(\pi, 0)$, $(2\pi, \pi)$, $(\pi, 2\pi)$ and $(0, \pi)$. Compute $\iint_R (x - y)^2 \sin^2(x + y) \, dA$ with the new variables $u = x - y$ and $v = x + y$.
:::

::: exercise exr:cov-ellipsoid {level=2}
Let $a, b, c > 0$.

1. Use the map $(r, \theta) \mapsto (ar\cos\theta, \, br\sin\theta)$ to compute the area of the ellipse $x^2/a^2 + y^2/b^2 \le 1$, and compare with @ex:cov-ellipse.
2. Find a map from the unit ball onto the ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 \le 1$ and compute its volume.
3. Let $A$ be a symmetric positive definite $2 \times 2$ matrix. Show that the ellipse $\mathbf{x} \cdot A\mathbf{x} \le 1$ has the area $\pi / \sqrt{\det A}$.
:::

::: exercise exr:cov-ball-mass {level=2}
A planet is a ball of radius $R$ whose density falls from the centre to the surface as $\delta(\rho) = \delta_0 (1 - \rho/R)$.

1. Find its mass $m$.
2. Find its moment of inertia $I$ about an axis through the centre, and write it as $I = k m R^2$. Compare $k$ with the value $\frac25$ for a constant density, and explain the difference.
3. Find the centre of mass of the solid half ball $x^2 + y^2 + z^2 \le R^2$, $z \ge 0$, with constant density.
:::

::: exercise exr:cov-half-disc {level=2}
Let $H$ be the half disc $x^2 + y^2 \le R^2$, $y \ge 0$.

1. Show in polar coordinates that the centre of mass of $H$ (with constant density) is $(0, \frac{4R}{3\pi})$.
2. Turn $H$ about the $x$-axis. It sweeps out the ball of radius $R$. Check that the volume of the ball is $2\pi \bar y A$, where $A$ is the area of $H$ and $\bar y$ the height of its centre of mass.
3. Let $D$ be a compact Jordan measurable set in the half plane $y \ge 0$, and let $S$ be the solid that $D$ sweeps out when it turns about the $x$-axis. Use cylindrical coordinates about the $x$-axis to prove that $v(S) = 2\pi \bar y \, v(D)$. This is the theorem of Pappus.
:::

::: exercise exr:cov-ball-recursion {level=3}
This exercise finds the volume $\omega_n$ of the unit ball in $\mathbb{R}^n$ in two more ways.

1. Cut the ball by the hyperplanes $x_n = t$. Show that $\omega_n = \omega_{n-1} W_n$ with $W_n = \int_{-1}^1 (1 - t^2)^{(n-1)/2} \, dt$.
2. With $t = \sin s$ and the integrals $\int_0^{\pi/2} \cos^k s \, ds$ of N1, compute $W_n$ and check @thm:volume-ball for $n \le 5$.
3. Prove that $\omega_n = \pi^{n/2} / \Gamma\big( \frac{n}{2} + 1 \big)$, by induction from @eq:cov-ball-recursion, with $\Gamma(x + 1) = x \, \Gamma(x)$ and $\Gamma(\frac12) = \sqrt\pi$.
4. Let $g \colon [0, \infty) \to [0, \infty)$ be continuous and decrease fast enough. Admit the formula $\int_{\mathbb{R}^n} g(\lVert \mathbf{x} \rVert) \, d\mathbf{x} = n\omega_n \int_0^\infty g(r) \, r^{n-1} \, dr$, which says that the shell at the radius $r$ has the area $n \omega_n r^{n-1}$ (@rem:cov-sphere-area). Apply it to $g(r) = e^{-r^2}$ and @eq:cov-gauss-standard to find $\omega_n$ a third time.
:::

::: exercise exr:cov-gaussian-matrix {level=3}
1. Compute $\iint_{\mathbb{R}^2} e^{-(2x^2 + 2xy + 5y^2)} \, dA$.
2. Let $A$ be symmetric positive definite and $\mathbf{b}$ a vector in $\mathbb{R}^n$. Complete the square to show that
$$ \int_{\mathbb{R}^n} e^{-\mathbf{x} \cdot A\mathbf{x} + \mathbf{b} \cdot \mathbf{x}} \, d\mathbf{x} = \frac{\pi^{n/2}}{\sqrt{\det A}} \, e^{\mathbf{b} \cdot A^{-1}\mathbf{b} / 4} . $$
3. Let $\mathbf{X}$ have the normal density of @sec:cov-gaussian with mean $\mathbf{0}$ and covariance matrix $\Sigma$. Show that the function $\mathbf{t} \mapsto \int e^{\mathbf{t} \cdot \mathbf{x}} \varphi(\mathbf{x}) \, d\mathbf{x}$, where $\varphi$ is the density, equals $e^{\mathbf{t} \cdot \Sigma \mathbf{t} / 2}$.
:::

::: exercise exr:cov-improper {level=3}
1. Show that $\iint_{\mathbb{R}^2} \frac{dA}{(1 + x^2 + y^2)^p}$ is finite exactly when $p > 1$, and find its value then.
2. For which $p$ is $\iiint_{\mathbb{R}^3} \frac{dV}{(1 + x^2 + y^2 + z^2)^p}$ finite?
3. Let $E$ be the unbounded region $x \ge 1$, $0 \le y \le x$. For which $p$ is $\iint_E (x^2 + y^2)^{-p} \, dA$ finite? Use polar coordinates and compare with the integral over a sector.
:::

::: exercise exr:cov-ball-monte-carlo {level=2 compute=true}
Estimate the volume $\omega_n$ of the unit ball in $\mathbb{R}^n$ by Monte Carlo: draw $N$ uniform points in the cube $[-1, 1]^n$, and multiply the share of points with $\lVert \mathbf{x} \rVert \le 1$ by $2^n$. Use the function `MonteCarlo` of `examples/N2/cubature` with the function that is 1 on the ball and 0 elsewhere.

1. For $n = 2, 4, 6, 8, 10, 12$ and $N = 10^6$, tabulate the estimate, its standard error, the exact value from @thm:volume-ball, and the relative error.
2. Explain why the relative standard error grows with $n$, with the share $p = \omega_n / 2^n$ of the cube that the ball fills. How many points would you need in dimension 20 for a relative error of 10 per cent?
:::

::: exercise exr:cov-disc-lean {level=2 lean=true}
In Mathlib, `polarCoord` is the polar map as a partial homeomorphism of `ℝ × ℝ`, and `integral_comp_polarCoord_symm` is @thm:polar-integral for the integral of Lebesgue over the whole plane, `∫ p in polarCoord.target, p.1 • f (polarCoord.symm p) = ∫ p, f p`. The target is `Set.Ioi 0 ×ˢ Set.Ioo (-π) π`. Prove in Lean that the integral over `ℝ × ℝ` of the function that is 1 on the set `{p | p.1 ^ 2 + p.2 ^ 2 < 1}` and 0 elsewhere is `π`. Note that the norm on `ℝ × ℝ` in Mathlib is the max norm, so the ball of radius 1 there is a square, and we must write the disc by its equation.
:::

::: lean exr:cov-disc-lean
:::

::: exercise exr:cov-full-proof {level=4 source=schwartz1954}
This exercise completes the proof of @thm:change-of-variables. The formula with the Jacobian determinant goes back to Jacobi in 1841 [@jacobi1841]. The proof with small cubes and the inverse map, which @sec:cov-theorem follows, is close to the one that Schwartz published in 1954 [@schwartz1954].

1. Let $D$ be compact and Jordan measurable and let $h$ be continuous on $D$, extended by 0 outside $D$. For a grid of cubes of side $s$, let $S_s$ be the sum of $(\sup_C h) \, v(C)$ over the cubes $C$ of the grid that meet $D$. Prove that $S_s \to \int_D h$ as $s \to 0$. Treat the cubes inside the interior of $D$ and the cubes that meet $\partial D$ separately.
2. Prove that $\partial \boldsymbol{\Phi}(D) = \boldsymbol{\Phi}(\partial D)$ for a diffeomorphism $\boldsymbol{\Phi} \colon U \to V$ and a compact set $D \subseteq U$.
3. Prove that a cube $C$ and its image under a matrix $T$ satisfy $v\big( \mathbf{p} + T(C) \big) = |\det T| \, v(C)$ for each vector $\mathbf{p}$. Explain why a shift does not change a volume.
4. Write out the proof of @thm:change-of-variables in full, with the results of parts 1 to 3, @lem:cov-near-parallelogram and @cor:cov-boundary.
5. Let $\boldsymbol{\Phi}(u, v) = (u^3, v)$ on $D = [-1, 1]^2$. This map is of class $C^1$ and one to one, but its Jacobian determinant is 0 on the line $u = 0$ inside $D$, so @thm:change-of-variables does not apply. Check that @eq:cov-formula still holds for $f = 1$, and explain how @cor:cov-boundary gives it for each continuous $f$ when we cut $D$ in two.
:::

## Talk about it

- In one variable the substitution rule has the factor $\varphi'(t)$ with its sign, but the change of variables theorem has $|\det J_{\boldsymbol{\Phi}}|$ with no sign. Explain to a friend why the sign disappears.
- The map $(u, v) \mapsto (e^u \cos v, e^u \sin v)$ has a Jacobian determinant that is never 0, but it is not one to one. Which hypothesis of the theorem does it break, and what goes wrong in the formula if you ignore it?
- The unit ball in $\mathbb{R}^{20}$ fills less than one part in ten million of the cube around it. Talk about what this means for a computer that searches a space of 20 parameters by random points.
- Teach the factor $r$ in $dA = r \, dr \, d\theta$ to someone who knows only Cartesian coordinates, with a drawing of a polar rectangle.
- A small project: write a program that computes the area of an ellipse, the volume of a ball and the integral of $e^{-x^2 - y^2}$ over a disc by Monte Carlo. Show the results next to the exact values of this chapter.
