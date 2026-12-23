---
title: Exercises
---

Here $C$ is the middle thirds Cantor set, $\nu$ is its natural measure when no other measure has this name, and $s = \log 2/\log 3$ if we speak of $C$.

::: exercise exr:mdns-three-radii {level=1}
Compute $q(0, r) = \nu(\overline{B}(0, r))/(2r)^s$ for $r = \frac19$, $\frac29$ and $\frac13$. Give exact values and four decimals.
:::

::: exercise exr:mdns-three-segments {level=1}
Three segments in the plane have one common end and meet nowhere else. Let $E$ be their union. Find $\Theta^1(\mathcal{H}^1 \llcorner E, x)$ at every point $x$ of $E$. Is $E$ regular?
:::

::: exercise exr:mdns-point-mass {level=1}
Compute $I_s(\mu)$ for a point mass $\mu$ and $s > 0$. Can a sum of a point mass and another finite measure have a finite energy?
:::

::: exercise exr:mdns-segment-projection {level=1}
Let $A$ be a segment of length $1$ in the direction $\alpha$. Find the length and the dimension of $p_\theta(A)$ for every $\theta \in [0, \pi)$.
:::

::: exercise exr:mdns-square-corner {level=2}
Let $Q = [0, 1]^2$. Find $\operatorname{Tan}(\mu, 0)$ for Lebesgue measure on $Q$ and for the length on the boundary of $Q$. Is a tangent measure uniform in one of the two cases?
:::

::: exercise exr:mdns-line-uniform {level=2}
Show that every $1$-uniform measure on $\mathbb{R}$ is a multiple of Lebesgue measure. Show that the counting measure of $\mathbb{Z}$ is uniformly distributed, but not $s$-uniform for any $s > 0$.
:::

::: exercise exr:mdns-uniform-support {level=2}
Let $\nu$ be $s$-uniform on $\mathbb{R}^n$ with $s > 0$, and let $S$ be its support. Show that $0 < \mathcal{H}^s(S \cap \overline{B}(x, r)) < \infty$ for all $x \in S$ and $r > 0$, and that $\dim_H S = s$.
:::

::: exercise exr:mdns-lower-upper {level=2}
Show that $\Theta_*^s(\mathcal{H}^s \llcorner C, x) \le 4^{-s}$ for $\nu$-almost every $x$. By which factor at least do the upper and the lower density differ there? Use points with many digits $0$ in a row after the place $m$, and $r$ a little less than $\frac23 \cdot 3^{-m}$.
:::

::: exercise exr:mdns-sum-uniform {level=2}
Let $\nu_1$ and $\nu_2$ be $s$-uniform on $\mathbb{R}^n$.

1. Show that $\nu_1 + \nu_2$ is $s$-uniform if the two supports are equal.
2. Let $n = 2$, $s = 1$, and let the $\nu_i$ be the length on two parallel lines at distance $1$. Is the sum uniformly distributed? Is it $1$-uniform?
3. Answer the same questions for two lines that cross.
:::

::: exercise exr:mdns-energy-levels {level=2}
Let $\mu$ be a finite Radon measure on $\mathbb{R}^n$ and $s > 0$. Show that
$$ I_s(\mu) = s \int \int_0^\infty \frac{\mu(\overline{B}(x, r))}{r^{s+1}} \, dr \, d\mu(x) . $$
Conclude that $\Theta^s(\mu, x) = 0$ for $\mu$-almost every $x$ if $I_s(\mu) < \infty$.
:::

::: exercise exr:mdns-product-energy {level=2}
Let $\mu$ and $\nu$ be finite Radon measures on $\mathbb{R}^n$ and $\mathbb{R}^k$, and $s, t > 0$. Show that $I_{s+t}(\mu \times \nu) \le I_s(\mu) \, I_t(\nu)$. Conclude that $\dim_H(A \times B) \ge \dim_H A + \dim_H B$ for compact sets.
:::

::: exercise exr:mdns-infinite-measure {level=2}
Let $A$ be a Borel set and $\mu \ne 0$ a finite Radon measure with $\mu(\mathbb{R}^n \setminus A) = 0$ and $I_s(\mu) < \infty$ for some $s > 0$. Show that $\mathcal{H}^s(A) = \infty$.
:::

::: exercise exr:mdns-four-corner {level=2 compute=true}
Let $\lambda$ be the natural measure of the four-corner set $F$, with the mass $4^{-k}$ on each square of level $k$, and let $Q(r) = \lambda(\overline{B}(0, r))/(2r)$.

1. Show that $Q(r/4) = Q(r)$ for $r < 3$.
2. Show that $Q(\frac34) = \frac16$ and $Q(\frac{\sqrt{17}}{4}) \ge \frac{3}{2\sqrt{17}}$. Conclude that $F$ has no density at $0$.
3. Find the smallest and the largest value of $Q$ to three decimals with a program that counts squares inside the ball and squares that the circle cuts.
:::

::: exercise exr:mdns-cantor-energy {level=2}
Show that $\nu(\overline{B}(x, r)) \le 4 r^s$ for all $x \in \mathbb{R}$ and $r > 0$. Conclude that $I_t(\nu) < \infty$ for $0 < t < s$, and that $I_s(\nu) = \infty$.
:::

::: exercise exr:mdns-plane-lines {level=3}
Let $\nu$ be $1$-uniform on $\mathbb{R}^2$ with the constant $c$ and the support $S$. Show that $S$ is a line and $\nu = \frac c2 \mathcal{H}^1 \llcorner S$. You can go as follows, with $0 \in S$.

1. Let $S$ lie in no line. Let $I(t) = \int e^{-t|z|^2} d\nu(z)$. Show that $\int e^{-t|z|^2} e^{2t z \cdot y} \, d\nu(z) = e^{t|y|^2} I(t)$ for $y \in S$. Expand for $t \to 0$ and find a vector $b$ and a symmetric matrix $M \ge 0$ with trace $1$ such that $2 b \cdot y + y \cdot My = |y|^2$ for all $y \in S$.
2. Conclude that $S$ lies in a parabola or in two parallel lines.
3. Show $\nu = \frac c2 \mathcal{H}^1 \llcorner S$, so that $\mathcal{H}^1(S \cap \overline{B}(y, r)) = 2r$ for all $y \in S$ and $r > 0$. Exclude both cases.
:::

::: exercise exr:mdns-frostman-line {level=3}
Let $A \subset \mathbb{R}$ be compact and $0 < s \le 1$ with $\mathcal{H}^s_\infty(A) > 0$. Let $\varphi(t) = \mathcal{H}^s_\infty(A \cap (-\infty, t])$. Show that $\varphi$ is the distribution function of a measure $\mu$ on $A$ with $\mu(\overline{B}(x, r)) \le \omega_s r^s$ for all $x$ and $r > 0$. Compare its mass with @thm:mdns-frostman.
:::

::: exercise exr:mdns-lean {level=3 lean=true}
In Lean with Mathlib, let `μ` be a measure on a metric space `X`, and let `μ U ≤ b * Metric.ediam U ^ d` for all sets `U` of diameter at most `ε`, where `ε > 0` and `b` is neither `0` nor `⊤`. Prove `μ E ≤ b * μH[d] E` for every set `E`, and `d ≤ dimH E` if `μ E ≠ 0`.
:::

::: exercise exr:mdns-lines-in-space {level=4 source=mattila1995}
Let $A \subset \mathbb{R}^3$ be compact, and for a unit vector $e \in S^2$ let $p_e(x) = x \cdot e$. Let $\sigma$ be the surface measure of $S^2$.

1. Show that $\int_{S^2} |z \cdot e|^{-t} d\sigma(e) = \frac{4\pi}{1 - t} |z|^{-t}$ for $z \ne 0$ and $0 < t < 1$.
2. Show that $\dim_H p_e(A) = \min(\dim_H A, 1)$ for $\sigma$-almost every $e$.
3. Show that $p_e(A)$ has positive length for $\sigma$-almost every $e$ if $\dim_H A > 1$.
4. Find a compact set $A$ of dimension $1$ for which the set of the exceptional $e$ in part 2 has the dimension $1$.
:::

## Talk about it

1. A friend says: "For a fractal the mass of a ball is $r^s$, up to a constant." For which sets is this true, and what does Marstrand's theorem add?
2. The four-corner set and a segment both have dimension $1$. List three measurements of this chapter that tell them apart.
3. Compare the proof of Frostman's lemma with traffic on a network of roads. What are the capacities, and what is a cover?

Project: take a point set from an image, such as the stars on a map or the cities of a country. Give each point the same mass, plot the mass of balls against the radius with logarithms, and look for a slope. Over which scales does the slope make sense?
