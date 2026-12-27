---
title: Stability
---

Two functions $f$ have almost the same line integrals. How far apart can they be? For radial functions the answer comes from @sec:abeq-loss: the line transform is an integral of order $\frac12$ in the variable $p^2$. For all functions the Fourier transform gives an exact answer.

For $f \in L^1(\mathbb{R}^2)$ we use $\hat f(\xi) = \int f(x) \, e^{-2\pi i x \cdot \xi} \, dx$ as in N8. A rotation keeps the measure of the plane, so by Fubini's theorem $Rf(\varphi, p)$ exists for every $\varphi$ and almost every $p$, and $\int |Rf(\varphi, p)| \, dp \le \lVert f \rVert_1$. Let $\hat g(\varphi, \sigma) = \int Rf(\varphi, p) \, e^{-2\pi i p \sigma} \, dp$ be the transform in $p$. The points of the line satisfy $x \cdot \theta = p$, so by Fubini
$$ \hat g(\varphi, \sigma) = \int_{-\infty}^\infty \int_{-\infty}^\infty f(p\theta + t\theta^\perp) \, e^{-2\pi i \sigma x \cdot \theta} \, dt \, dp = \hat f(\sigma \theta) . $$ {#eq:abeq-slice}
So the integrals over all lines orthogonal to $\theta$ give $\hat f$ on the line through 0 in the direction $\theta$.

::: theorem thm:abeq-stability (Half a derivative) {lean="none: Mathlib has no Radon transform"}
Let $f \in L^1(\mathbb{R}^2) \cap L^2(\mathbb{R}^2)$.

1. We have
$$ \lVert f \rVert_2^2 = \int_0^\pi \int_{-\infty}^\infty |\sigma| \, |\hat g(\varphi, \sigma)|^2 \, d\sigma \, d\varphi . $$ {#eq:abeq-stability}
2. Let $0 \le N_1 \le N_2 < \infty$, and let $\hat f(\xi) = 0$ unless $N_1 \le |\xi| \le N_2$. Put $\lVert Rf \rVert^2 = \int_0^\pi \int_{-\infty}^\infty |Rf(\varphi, p)|^2 \, dp \, d\varphi$. Then
$$ \sqrt{N_1} \, \lVert Rf \rVert \le \lVert f \rVert_2 \le \sqrt{N_2} \, \lVert Rf \rVert . $$ {#eq:abeq-band}
:::

::: proof
*Part 1.* By Plancherel's theorem $\lVert f \rVert_2^2 = \int |\hat f(\xi)|^2 \, d\xi$ (@thm:plch-plancherel). In polar coordinates (@thm:cvar-polar) this is $\int_0^{2\pi} \int_0^\infty |\hat f(\sigma\theta)|^2 \, \sigma \, d\sigma \, d\varphi$. For $\varphi$ between $\pi$ and $2\pi$ we write the point $\sigma\theta$ with the angle $\varphi - \pi$ and with $-\sigma$ in place of $\sigma$. So the integral is $\int_0^\pi \int_{-\infty}^\infty |\hat f(\sigma\theta)|^2 \, |\sigma| \, d\sigma \, d\varphi$. Now use @eq:abeq-slice.

*Part 2.* Fix $\varphi$. The function $\hat g(\varphi, \cdot)$ is continuous and is 0 outside $[-N_2, N_2]$. So it is in $L^1$ and in $L^2$. By the inversion formula (@thm:ftr-inversion) $Rf(\varphi, p) = \int \hat g(\varphi, \sigma) \, e^{2\pi i p \sigma} \, d\sigma$ for almost every $p$. By Plancherel's theorem $\int |Rf(\varphi, p)|^2 \, dp = \int |\hat g(\varphi, \sigma)|^2 \, d\sigma$. In @eq:abeq-stability the factor $|\sigma|$ lies between $N_1$ and $N_2$ where $\hat g \ne 0$. This gives @eq:abeq-band.
:::

A derivative of $Rf$ in $p$ multiplies $\hat g(\varphi, \sigma)$ by $2\pi i \sigma$. In @eq:abeq-stability only the factor $|\sigma|^{1/2}$ stands in front of $\hat g$. So the inversion of $R$ loses half a derivative, as the inversion of $J^{1/2}$ does. An error in the data that consists of frequencies near $N$ grows by the factor $\sqrt N$.

::: example ex:abeq-wave (A wave that few lines see)
Let $f(x) = e^{-\pi |x|^2} \cos 2\pi N x_1$ with $N > 0$. This is a wave with $N$ periods per unit of length, and its largest value is 1. Its transform is $\hat f(\xi) = \frac12 e^{-\pi |\xi - N e|^2} + \frac12 e^{-\pi |\xi + N e|^2}$ with $e = (1, 0)$. By @eq:abeq-slice and $|\sigma\theta - Ne|^2 = (\sigma - N \cos \varphi)^2 + N^2 \sin^2 \varphi$ we get
$$ Rf(\varphi, p) = e^{-\pi p^2} \, e^{-\pi N^2 \sin^2 \varphi} \, \cos(2\pi N p \cos \varphi) . $$ {#eq:abeq-wave}
Only the lines that are almost parallel to the crests of the wave see it, with $\varphi$ near 0 or $\pi$. On all others the crests cancel the troughs.

| $N$ | 1 | 4 | 16 | 64 |
| --- | --- | --- | --- | --- |
| $\lVert f \rVert_2$ | 0.5005 | 0.5000 | 0.5000 | 0.5000 |
| $\lVert Rf \rVert$ | 0.5148 | 0.2503 | 0.1250 | 0.0625 |
| quotient | 0.9722 | 1.9975 | 3.9997 | 8.0000 |

The quotient $\frac{\lVert f \rVert_2}{\lVert Rf \rVert}$ is close to $\sqrt N$. So the bound @eq:abeq-band has the right order.
:::

## Which functions are line integrals?

Data from a scanner have errors, so they are not exactly the line integrals of a function. How can we see this? One test is @eq:abeq-even. Here are more.

::: proposition prop:abeq-moments (Moments of the line integrals) {lean="none: Mathlib has no Radon transform"}
Let $m \ge 0$ be an integer, and let $f$ be a Borel function with $\int (1 + |x|)^m |f(x)| \, dx < \infty$. Then for every $\varphi$
$$ \int_{-\infty}^\infty p^m \, Rf(\varphi, p) \, dp = \sum_{j=0}^m \binom mj \cos^{m-j} \varphi \, \sin^j \varphi \int_{\mathbb{R}^2} x_1^{m-j} x_2^j \, f(x) \, dx . $$ {#eq:abeq-moments}
:::

::: proof
On the line we have $p = x \cdot \theta$, and $|x \cdot \theta|^m |f(x)| \le (1 + |x|)^m |f(x)|$ is integrable. So by Fubini's theorem the left side is $\int (x \cdot \theta)^m f(x) \, dx$. Now $(x_1 \cos \varphi + x_2 \sin \varphi)^m$ is the sum of the terms $\binom mj (x_1 \cos \varphi)^{m-j} (x_2 \sin \varphi)^j$. Each of them times $f$ is integrable.
:::

The right side is a homogeneous polynomial of degree $m$ in $\cos \varphi$ and $\sin \varphi$. For $m = 0$ it is the total mass, and this does not depend on the angle. For $m = 1$ it is the projection of the center of mass, multiplied by the mass.

::: definition def:abeq-moment-conditions (Moment conditions) {lean="none: Mathlib has no Radon transform"}
Let $g$ be a function on $\mathbb{R} \times \mathbb{R}$ for which $\int |p|^m |g(\varphi, p)| \, dp < \infty$ for all $\varphi$ and all integers $m \ge 0$. It satisfies the **moment conditions for the Radon transform** if for each $m$ there is a homogeneous polynomial $P_m$ of degree $m$ in two variables with
$$ \int_{-\infty}^\infty p^m \, g(\varphi, p) \, dp = P_m(\cos \varphi, \sin \varphi) \qquad \text{for all } \varphi . $$ {#eq:abeq-moment-conditions}
:::

::: example ex:abeq-moments-disc (The first two tests)
For the disc of @ex:abeq-off-center the mass is $0.09 \pi = 0.2827$, and the center of mass is $(0.5, 0)$. So for every angle $\int Rf(\varphi, p) \, dp = 0.2827$ and $\int p \, Rf(\varphi, p) \, dp = 0.1414 \cos \varphi$. If the object moves during the measurement, the first test still holds, but in general the second one fails.
:::

For smooth functions the two tests describe the range completely. The theorem was found by Helgason and by Donald Ludwig [@helgason1965; @ludwig1966]. Let $g$ be infinitely often differentiable with the period $2\pi$ in $\varphi$. Let each of its derivatives decrease faster than every power of $\frac{1}{|p|}$, uniformly in $\varphi$. Then $g = Rf$ with a Schwartz function $f$ if and only if $g(\varphi + \pi, -p) = g(\varphi, p)$ and $g$ satisfies the moment conditions. We have proved that the conditions are necessary. That they are sufficient is proved in [@natterer2001, Chapter 2], and we do not use it.

What do the moment conditions do in that proof? If $g$ is even, then $\hat g(\varphi, \sigma)$ is a function of the point $\sigma\theta$ for $\sigma \ne 0$, and this function must be $\hat f$. At the point 0 all angles meet. The moment conditions say that the function is smooth there.

::: check chk:abeq-stability
1. The function $f(x - a)$ has the line integrals $Rf(\varphi, p - a \cdot \theta)$. Which factor does $\hat g(\varphi, \sigma)$ get? Does @eq:abeq-stability change?
2. Is $g(\varphi, p) = (1 + \cos 2\varphi) \, e^{-\pi p^2}$ the function $Rf$ for a Schwartz function $f$?
3. In @ex:abeq-wave the lines with $\varphi$ between $5^\circ$ and $175^\circ$ are known. How large are the integrals over them for $N = 16$ at most?
:::
