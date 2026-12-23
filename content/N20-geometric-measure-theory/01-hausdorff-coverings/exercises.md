---
title: Exercises
---

$\mathcal{H}^s$ has the constant of @def:hcov-hausdorff, and $C$ is the middle thirds Cantor set with $s = \log 2 / \log 3$ where the letter $s$ has no other value.

::: exercise exr:hcov-omega {level=1}
Compute $\omega_n$ for $n = 1, \dots, 5$ from @eq:hcov-omega, with $\Gamma(\frac12) = \sqrt\pi$ and $\Gamma(x + 1) = x \Gamma(x)$. Show that $\omega_{n+2} = \frac{2\pi}{n+2} \, \omega_n$.
:::

::: exercise exr:hcov-polygon {level=1}
Let $P \subset \mathbb{R}^2$ be a closed polygon with its interior, with the area $a > 0$ and with sides of total length $\ell$. Find $\mathcal{H}^s(\partial P)$ and $\mathcal{H}^s(P)$ for $s = 1$ and $s = 2$.
:::

::: exercise exr:hcov-reuleaux-ratio {level=1}
1. How many percent of the area of the disc does the triangle of Reuleaux with the same diameter have?
2. Compare the lengths of the two boundary curves.
:::

::: exercise exr:hcov-half-disc {level=1}
Let $H = \{ (x, y) : x^2 + y^2 \le 1, \ y \ge 0 \}$. Find the Steiner symmetrizations of $H$ in the directions $(1, 0)$ and $(0, 1)$, with their areas and diameters.
:::

::: exercise exr:hcov-besicovitch-line {level=2}
Let $A \subset \mathbb{R}$ be finite, and let each point of $A$ be the center of a closed interval.

1. Choose as few of these intervals as possible that still cover $A$. Show that no point lies in three of them.
2. Conclude that two families of disjoint intervals are enough.
3. Find an example with two points where one family is not enough.
:::

::: exercise exr:hcov-unbounded {level=2}
Let $A = \{ 1, 2, 3, \dots \}$, and let $\mathcal{F}$ be the family of the intervals $[0, 2k]$ with $k \in A$.

1. Show that no finite number of families of disjoint intervals of $\mathcal{F}$ covers $A$.
2. What happens in @thm:hcov-besicovitch if $A$ is bounded and the radii are not?
:::

::: exercise exr:hcov-jung {level=2}
Let $A \subset \mathbb{R}^n$ be a set of diameter $1$, for example a convex one. We show that $A$ lies in a closed ball of radius $\sqrt{n / (2n + 2)}$. Let $K$ be the closure of $A$.

1. Show that there is a closed ball of least radius $\varrho$ that contains $K$. Shift its center to $0$.
2. Show that $0$ is a convex combination $\sum_{i=1}^m \lambda_i x_i$ of points $x_i \in K$ with $|x_i| = \varrho$ and $m \le n + 1$.
3. Compute $\sum_i \lambda_i |x_i - x_k|^2$ and conclude.
4. Show that the radius is the best possible one.
:::

::: exercise exr:hcov-isodiametric-equality {level=2}
Let $K \subset \mathbb{R}^n$ be compact and convex with $\operatorname{diam} K = 2$ and $|K| = \omega_n$. We show that $K$ is a ball.

1. Suppose that $K^s$ is the closed unit ball around $0$ for a direction $e$. For $x \in e^\perp$, $|x| \le 1$, let $c(x)$ be the midpoint of the chord $K_x$. Show $c(x) = c(-x)$.
2. Show $2 |c(x) - c(z)| \, (H(x) + H(z)) \le |x - z|^2 + (H(x) - H(z))^2$ with $H(x) = \sqrt{1 - |x|^2}$, and conclude that $c$ is constant.
3. Go through the $n$ symmetrizations in the proof of @thm:hcov-isodiametric backwards.
:::

::: exercise exr:hcov-line-density {level=2}
Let $L \subset \mathbb{R}^2$ be a line and $\mu = \mathcal{H}^1 \llcorner L$.

1. Find $\Theta^s(\mu, x)$ for every $x \in \mathbb{R}^2$ and every $s \ge 0$.
2. Let $x$ have the distance $a > 0$ from $L$. For which $r$ is $\mu(\overline{B}(x, r)) > \frac12 \cdot 2r$?
:::

::: exercise exr:hcov-different-densities {level=2}
Let $\mu = \mathcal{H}^s \llcorner C$. Show that $\Theta^s_*(\mu, x) < \Theta^{*s}(\mu, x)$ for every $x \in C$. Consider first the end points of the intervals of the construction, then the other points.
:::

::: exercise exr:hcov-spherical-segment {level=2}
1. Show directly from the definitions that $\mathcal{S}^1(E) = \mathcal{H}^1(E)$ for a segment $E \subset \mathbb{R}^n$.
2. Let $V \subset \mathbb{R}^n$ be a linear subspace of dimension $m \ge 1$. Show that $\mathcal{S}^m(A) = \mathcal{H}^m(A)$ for every $A \subset V$.
:::

::: exercise exr:hcov-lost-mass {level=2}
1. On $\Omega = (0, 1)$ let $\mu_j$ have the density $j \, 1_{(0, 1/j)}$. Find the weak-star limit in $\Omega$. What is the limit in $\mathbb{R}$?
2. Let $\mu_j \to \mu$ be weak-star convergent Radon measures with values in $[0, \infty)$ on an open set $\Omega$. Suppose that for each $\varepsilon > 0$ there is a compact $K \subset \Omega$ with $\mu_j(\Omega \setminus K) \le \varepsilon$ for all $j$. Show $\mu_j(\Omega) \to \mu(\Omega)$.
:::

::: exercise exr:hcov-greedy-random {level=2 compute=true}
1. Run @alg:hcov-greedy on $m$ random discs with centers in the unit square and radii between $0$ and $0.1$, for $m = 100$, $1000$ and $10000$. How many families do you need?
2. Put the smallest discs first in step 1, and take the discs with radius $3^{-j}$ around $(3^{-j}, 0)$ for $j = 1, \dots, m$. Compare the two orders.
:::

::: exercise exr:hcov-counting {level=2}
Let $\lambda$ be Lebesgue measure and $\kappa$ the counting measure on the Borel sets of $\mathbb{R}$.

1. Show that $\kappa(B) = 0$ implies $\lambda(B) = 0$.
2. Show that there is no Borel function $f \ge 0$ with $\lambda(B) = \int_B f \, d\kappa$ for all $B$.
3. Which hypothesis of @thm:radn-radon-nikodym and of @thm:hcov-differentiation does $\kappa$ violate?
:::

::: exercise exr:hcov-cantor-densities {level=3}
Let $\mu = \mathcal{H}^s \llcorner C$, so that $\mu(C) = \omega_s 2^{-s}$ by @ex:hcov-cantor-value.

1. Show that $\Theta^{*s}(\mu, x) \ge 2^{-s} = 0.6458$ for every $x \in C$, with equality at $x = 0$.
2. Show that $\Theta^{*s}(\mu, x) \le (\frac34)^s = 0.8340$ for every $x \in C$.
3. Show that equality holds in part 2 for $\mu$-almost every $x$.
4. Which bounds between $\mu(C)$ and $\mathcal{H}^s(C)$ does @thm:hcov-density-comparison give? The two numbers are equal here. Are both constants $1$?
:::

::: exercise exr:hcov-cubes {level=3}
Let $Q(x, r) = x + [-r, r]^n$, and let $\mu$ and $\nu$ be Radon measures on an open set $\Omega \subset \mathbb{R}^n$.

1. Show that @thm:hcov-besicovitch holds for the cubes $Q(x, r)$, with the same number $9^n$.
2. Show that $\lim_{r \to 0} \nu(Q(x, r)) / \mu(Q(x, r)) = D_\mu \nu(x)$ for $\mu$-almost every $x$.
:::

::: exercise exr:hcov-lean {level=3 lean=true}
In Mathlib the measure `μH[d]` has no constant, and the type `Fin 2 → ℝ` has the distance $\max_i |x_i - y_i|$.

1. Prove in Lean that `μH[2]` on this type is the volume. Why does no factor appear?
2. Prove in Lean that $\omega_2 2^{-2} = \frac\pi4$ for the formula @eq:hcov-omega.
:::

::: exercise exr:hcov-many-balls {level=4 source=furediloeb1994}
Suppose that part 1 of @thm:hcov-besicovitch holds in $\mathbb{R}^n$ with a number $N(n)$. We show $N(n) \ge (2/\sqrt3)^n$. Let $P$ be a set of points on the unit sphere with distances larger than $1$ from each other, with as many points as possible.

1. Show that $N(n) \ge \kappa$, where $\kappa$ is the number of points in $P$. Look at the closed unit balls with centers in $P$.
2. Show that every point of the sphere is seen from $0$ under an angle of at most $60$ degrees with some $p \in P$.
3. Show that the part of the unit ball in the cone of $60$ degrees around $p$ lies in a ball of radius $\frac{\sqrt3}2$, and conclude.
:::

## Talk about it

1. You measure the area of a country with small tiles. Which shape do you choose if only the number of tiles counts, and which if only the diameters count?
2. Besicovitch's theorem fails for balls that are not centered in $A$. Where in this chapter did we need balls whose centers we do not know?
3. A sequence of measures loses its oscillation in the limit. What could you store in addition to the limit, to remember it?

Project: write a program that fills a shape of your choice with disjoint discs, round after round as in @fig:hcov-fill. Which part of the area is left after each round? Compare it with $1 - \frac\pi4$, and try hexagons in the place of squares.
