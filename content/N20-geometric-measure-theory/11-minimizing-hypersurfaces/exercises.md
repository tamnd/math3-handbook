---
title: Exercises
---

Always $n \ge 2$, and "minimizer" means perimeter minimizer.

::: exercise exr:mnsr-right-angle {level=1}
A cut at equal distances through a corner of $90°$ removes a triangle of area $a$. Which length does it save?
:::

::: exercise exr:mnsr-half-space {level=1}
Show with the constant field $X = \nu$ that the half-space $H = \{ y \cdot \nu < 0 \}$ is a minimizer in $\mathbb{R}^n$.
:::

::: exercise exr:mnsr-complement {level=1}
Show that the complement of a minimizer in $U$ is a minimizer in $U$. Is the intersection of two minimizers one?
:::

::: exercise exr:mnsr-saddle {level=1}
Find the area of the graph of $x_1^2 - x_2^2$ over the disc $\{ |x| < \rho \}$, and its expansion for $\rho \to 0$ up to the first term after $\pi\rho^2$.
:::

::: exercise exr:mnsr-two-planes {level=2}
Let $E = \{ 0 < x_n < d \} \subset \mathbb{R}^n$. Remove the cylinder $\{ |z| < R \} \times [0, d]$. For which ratio $R / d$ does the perimeter fall?
:::

::: exercise exr:mnsr-upper-bound {level=2}
Let $E$ be a minimizer in $U$ and $\overline{B}(x, r) \subset U$. Show that $P(E; B(x, r)) \le \frac12 n \omega_n r^{n-1}$. Compare the bound with a half-space for $n = 2$.
:::

::: exercise exr:mnsr-infinite-volume {level=2}
Let $E$ be a minimizer in $\mathbb{R}^n$ and $|E| > 0$. Show that $|E| = \infty$.
:::

::: exercise exr:mnsr-revolution {level=2}
Let $\rho > 0$ be a function of class $C^2$ on an interval. The surface of revolution $\{ x_1^2 + x_2^2 = \rho(x_3)^2 \}$ has the area $2\pi \int \rho \sqrt{1 + \rho'^2} \, ds$.

1. Suppose that the area has derivative $0$ for all changes of $\rho$ with compact support. Show that $\rho \rho'' = 1 + \rho'^2$, and that the solutions are $\rho(s) = a \cosh \frac{s - b}{a}$ with $a > 0$.
2. Let $E$ be the set inside the surface $\rho(s) = \cosh s$, $s \in \mathbb{R}$. Is $E$ a minimizer in $\mathbb{R}^3$?
:::

::: exercise exr:mnsr-arc {level=2}
Let $0 < \theta \le 2\pi$.

1. For which $\lambda$ does $-g'' = \lambda g$ on $(0, \theta)$ with $g(0) = g(\theta) = 0$ have a solution $g > 0$?
2. Let $u(r, \varphi) = r^\alpha g(\varphi)$ be harmonic and positive in the sector with the angle $\theta$, with the value $0$ on its two rays. Find $\alpha$. For which $\theta$ is $u$ homogeneous of degree $1$?
:::

::: exercise exr:mnsr-plane {level=2}
Let $E$ be a minimizer in $\mathbb{R}^2$ with $\partial E \ne \emptyset$. Show without blow-downs that $E$ is a half-plane. Use part 1 of @cor:mnsr-low and @ex:mnsr-strip.
:::

::: exercise exr:mnsr-difference {level=2}
Let $u, v \in C^2(D)$ solve the minimal surface equation and let $w = v - u$. Find a symmetric positive definite matrix $A(z)$ with $\operatorname{div}(A \nabla w) = 0$.
:::

::: exercise exr:mnsr-limit {level=2}
Let $R_j \to \infty$, and let $E_j$ be a minimizer in $B(0, R_j)$ with $0 \in \partial E_j$.

1. Show that a subsequence converges to a minimizer $E$ in $\mathbb{R}^n$, and that $E$ and its complement have infinite volume.
2. Find sets $E_j$ with smooth boundaries, $0 \in \partial E_j$ and $P(E_j) \to 0$ for which $|E| = 0$.
:::

::: exercise exr:mnsr-ball-almost {level=2}
Let $B = B(0, \rho)$. Show that $B$ is no minimizer in $\mathbb{R}^n$, but an almost minimizer with $\Lambda = \frac n\rho$ and $r_0 = \infty$. Show that no smaller $\Lambda$ works for $r_0 = \infty$. Use the field $X(y) = \frac y\rho$ for $|y| \le \rho$ and $X(y) = \frac{y}{|y|}$ for $|y| > \rho$.
:::

::: exercise exr:mnsr-scherk-newton {level=2 compute=true}
Run @alg:mnsr-newton for the surface of Scherk on $[-L, L]^2$ with $L = 1.3$ and $L = 1.5$ and $8$, $16$ and $32$ steps on each side. Compare the errors with those for $L = 1$, and explain the difference.
:::

::: exercise exr:mnsr-monotone {level=3}
Let $E$ be a minimizer in $\mathbb{R}^n$ with $0 \in \partial E$, and let $\partial E \setminus \{ 0 \}$ be smooth. Let $p(r) = P(E; B(0, r))$. Compare $E$ in $B(0, r)$ with the cone over $E \cap \partial B(0, r)$. Show that $p(r) \le \frac{r}{n-1} p'(r)$ for almost every $r$, and that $r^{1-n} p(r)$ does not decrease.
:::

::: exercise exr:mnsr-density-gap {level=3}
Show that there is an $\varepsilon > 0$ that depends only on $n$ with $\Theta(E, x) \ge 1 + \varepsilon$ for each minimizer $E$ in an open subset of $\mathbb{R}^n$ and each $x \in \operatorname{sing}(E)$.
:::

::: exercise exr:mnsr-lean {level=3 lean=true}
Let $a, b > 0$ and $c > -1$. Prove in Lean that $\sqrt{a^2 + b^2 - 2abc} < a + b$. What does this say about a cut through a corner?
:::

::: exercise exr:mnsr-plane-of-singular-points {level=4}
Let $N \ge 3$ be as in @thm:mnsr-dimension-reduction, and let $C$ be a singular minimizing cone in $\mathbb{R}^N$. Let $E = C \times \mathbb{R}^2 \subset \mathbb{R}^{N+2}$.

1. Find $\operatorname{sing}(E)$ and $\mathcal{H}^2\big( \operatorname{sing}(E) \cap \overline{B}(0, 1) \big)$. Is the bound of the theorem attained?
2. Find all blow-up cones of $E$ at the points $(0, q)$ with $q \in \mathbb{R}^2$, and at the points $(y, q)$ with $y \in \partial C$ and $y \ne 0$.
3. Now let $K$ be any minimizing cone in $\mathbb{R}^{N+2}$ with $\mathcal{H}^2(\operatorname{sing}(K)) > 0$. Show that two more blow-ups lead from $K$ to a cone $C' \times \mathbb{R}^2$ with a singular minimizing cone $C'$ in $\mathbb{R}^N$.
4. Where does your proof of part 3 fail if you know only that $\operatorname{sing}(K) \ne \emptyset$?
:::

## Talk about it

1. A stationary surface is in balance, and a minimizer has least area. Which steps of this chapter need the second property?
2. The number $\varepsilon(n)$ comes from a proof by contradiction. Can you use @thm:mnsr-epsilon to check that a given surface is smooth?
3. Why does one fact about cones in $\mathbb{R}^3$ say something about singular sets in $\mathbb{R}^{100}$?

Project: draw a polygon with corners on squared paper as data in a disc. Let the minimum cut of Chapter 6 find sets of least cost with four and with eight neighbors, and compare their corners with @sec:mnsr-computing.
