---
title: Polar coordinates
---

Discs, rings, sectors and other regions with round edges are rectangles in polar coordinates. The change of variables theorem turns integrals over them into iterated integrals in $r$ and $\theta$, with the extra factor $r$.

## Integrals in polar coordinates

::: theorem thm:polar-integral (Integrals in polar coordinates) {lean="none: Mathlib has the integral in polar coordinates over the whole plane, but not over a region bounded by two polar graphs"}
Let $\alpha < \beta \le \alpha + 2\pi$, let $g, h \colon [\alpha, \beta] \to \mathbb{R}$ be continuous with $0 \le g \le h$, and let
$$ E = \{ (r\cos\theta, \, r\sin\theta) : \alpha \le \theta \le \beta, \ g(\theta) \le r \le h(\theta) \} . $$
Then for each function $f$ that is continuous on $E$,
$$ \iint_E f \, dA = \int_\alpha^\beta \Big( \int_{g(\theta)}^{h(\theta)} f(r\cos\theta, \, r\sin\theta) \, r \, dr \Big) d\theta . $$ {#eq:cov-polar}
:::

::: proof
Let $D = \{ (r, \theta) : \alpha \le \theta \le \beta, \ g(\theta) \le r \le h(\theta) \}$, a region of the second type of Chapter 10 with $\theta$ in the role of $y$. It is compact and Jordan measurable, and the polar map $\mathbf{P}$, defined by the same formula on all of $\mathbb{R}^2$, maps it onto $E$. A point of the interior of $D$ has $\alpha < \theta < \beta$ and $r > g(\theta) \ge 0$. At such points the Jacobian determinant $r$ is not 0, and $\mathbf{P}$ is one to one there. Suppose that $\mathbf{P}(r, \theta) = \mathbf{P}(r', \theta')$ with $r, r' > 0$. Then $r = r'$ is the distance to the origin. Also $\theta - \theta'$ is a multiple of $2\pi$ that is less than $2\pi$ in absolute value, so $\theta = \theta'$. By @cor:cov-boundary and Fubini's theorem on $D$ (@thm:fubini-region),
$$ \iint_E f \, dA = \iint_D f(r\cos\theta, \, r\sin\theta) \, r \, dr \, d\theta = \int_\alpha^\beta \int_{g(\theta)}^{h(\theta)} f(r\cos\theta, \, r\sin\theta) \, r \, dr \, d\theta . $$
:::

In short: $dA = r \, dr \, d\theta$. @fig:cov-polar-area-element at the start of this chapter shows where the factor comes from. The lines $r = \text{const}$ and $\theta = \text{const}$ cut the plane into small polar rectangles. One of them has the sides $\Delta r$ in the radial direction and $r \, \Delta\theta$ along the circle, so its area is about $r \, \Delta r \, \Delta\theta$. The exact area is $\frac12 \big( (r + \Delta r)^2 - r^2 \big) \Delta\theta = (r + \frac12 \Delta r) \, \Delta r \, \Delta\theta$.

::: example ex:cov-disc (Discs and rings)
For the disc $D_R$ of radius $R$ about the origin, take $g = 0$, $h = R$ and $[\alpha, \beta] = [0, 2\pi]$. Its area is
$$ \iint_{D_R} dA = \int_0^{2\pi} \int_0^R r \, dr \, d\theta = 2\pi \cdot \frac{R^2}{2} = \pi R^2 . $$
The function $e^{-x^2 - y^2} = e^{-r^2}$ depends only on $r$, and $r e^{-r^2}$ has the antiderivative $-\frac12 e^{-r^2}$, so
$$ \iint_{D_R} e^{-x^2 - y^2} \, dA = 2\pi \int_0^R r e^{-r^2} \, dr = \pi \big( 1 - e^{-R^2} \big) . $$ {#eq:cov-gauss-disc}
In Cartesian coordinates the inner integral $\int e^{-y^2} \, dy$ has no formula in elementary functions. In polar coordinates the factor $r$ makes the integral easy.
:::

::: example ex:cov-cardioid (A cardioid)
The cardioid $r \le 1 + \cos\theta$, $-\pi \le \theta \le \pi$, has the area
$$ \int_{-\pi}^{\pi} \int_0^{1 + \cos\theta} r \, dr \, d\theta = \frac12 \int_{-\pi}^{\pi} (1 + 2\cos\theta + \cos^2\theta) \, d\theta = \frac12 (2\pi + 0 + \pi) = \frac{3\pi}{2} . $$
:::

::: example ex:cov-paraboloid (Under a paraboloid)
The solid between the plane $z = 0$ and the paraboloid $z = 4 - x^2 - y^2$ lies over the disc $D_2$. Its volume is
$$ \iint_{D_2} (4 - x^2 - y^2) \, dA = \int_0^{2\pi} \int_0^2 (4 - r^2) \, r \, dr \, d\theta = 2\pi \Big( 8 - 4 \Big) = 8\pi . $$
:::

::: pitfall pit:cov-forgot-r
The most common error is to forget the factor $r$. Without it, the "area" of the disc $D_R$ would be $\int_0^{2\pi} \int_0^R dr \, d\theta = 2\pi R$, which is a length. The units give a quick test: an area must scale as $R^2$.
:::

## The Gaussian integral again

N1 proved that $\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi}$ by differentiation under the integral sign (@thm:gaussian-integral), and @ex:mult-gaussian showed that this gives $\pi$ for the integral of $e^{-x^2 - y^2}$ over the plane. Polar coordinates run this argument backward, and give a proof that needs no trick.

::: proposition prop:gaussian-integral-polar (The Gaussian integral by polar coordinates)
$$ \int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi} . $$
:::

::: proof
Let $I(a) = \int_{-a}^a e^{-x^2} \, dx$. By @ex:mult-product the integral of $e^{-x^2 - y^2} = e^{-x^2} e^{-y^2}$ over the square $Q_a = [-a, a]^2$ is $I(a)^2$. The disc $D_a$ lies in $Q_a$, and $Q_a$ lies in $D_{a\sqrt2}$. The integrand is positive, so @eq:cov-gauss-disc gives
$$ \pi \big( 1 - e^{-a^2} \big) \le I(a)^2 \le \pi \big( 1 - e^{-2a^2} \big) . $$
Both bounds tend to $\pi$ as $a \to \infty$. So $I(a)^2 \to \pi$, and since $I(a) > 0$, $I(a) \to \sqrt\pi$. The integral of $e^{-x^2}$ over $[0, \infty)$ exists as an improper integral because the integrand is positive and the integrals over $[0, a]$ are bounded by $\sqrt\pi / 2$. So the improper integral is the limit of $I(a)$, which is $\sqrt\pi$.
:::

::: lean prop:gaussian-integral-polar
:::

@fig:cov-gaussian-polar shows the bell surface $z = e^{-x^2 - y^2}$. It is a surface of revolution, so it is natural to cut the solid under it into thin rings around the $z$-axis. The ring at the radius $r$ has the area about $2\pi r \, \Delta r$ and the height $e^{-r^2}$, and the factor $r$ is exactly what makes $r e^{-r^2}$ easy to integrate.

::: figure fig:cov-gaussian-polar {fig=n2-gaussian-polar width=0.6}
The bell surface $z = e^{-x^2 - y^2}$ over the square $[-2, 2]^2$, with the circles $r = 0.5, 1, 1.5$ on it. The volume under the whole surface is $\pi$. The volume over the disc of radius $R$ is $\pi(1 - e^{-R^2})$, so the disc of radius 2 already holds 98 per cent of it.
:::

## Integrable singularities

Chapter 10 promised to decide when the function $(x^2 + y^2)^{-p/2} = r^{-p}$ has a finite integral near the origin. The function is continuous on each ring $\varepsilon \le r \le 1$, and by @eq:cov-polar
$$ \iint_{\varepsilon \le r \le 1} \frac{dA}{r^p} = 2\pi \int_\varepsilon^1 r^{1 - p} \, dr = \begin{cases} \dfrac{2\pi}{2 - p} \big( 1 - \varepsilon^{2 - p} \big), & p \ne 2, \\[2mm] 2\pi \ln(1/\varepsilon), & p = 2 . \end{cases} $$
As $\varepsilon \to 0$ the limit is $2\pi/(2 - p)$ when $p < 2$, and infinite when $p \ge 2$. So $r^{-1}$ is integrable near the origin of the plane, but $r^{-2}$ is not. In one variable the border is $p = 1$: the factor $r$ of the area element moves the border up by one. In three variables the factor is $\rho^2$, and @sec:cov-spherical shows that the border is $p = 3$.

::: check chk:cov-polar
1. Compute $\iint_{D_2} (x^2 + y^2) \, dA$.
2. Find the area of one petal of the rose $r = \cos 2\theta$, $-\pi/4 \le \theta \le \pi/4$.
3. Compute $\iint y \, dA$ over the upper half of the unit disc in polar coordinates, and compare with @ex:mult-half-disc.
:::
