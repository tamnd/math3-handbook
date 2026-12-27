---
title: Integrals for Bessel functions
---

A power series shows a function near one point. An integral over a path shows it for all $z$ at once, because the path can move. This section has three integrals for $J_\nu$, and one use of them: the Fourier transform of a function that depends only on the distance to the origin.

## Poisson's integral

::: theorem thm:bsfn-poisson-integral (Poisson's integral) {lean="none: Mathlib has no integral for Complex.besselJ"}
Let $\operatorname{Re} \nu > -\frac12$, and let $z$ be in the slit plane. Then
$$ J_\nu(z) = \frac{(z/2)^\nu}{\sqrt\pi \, \Gamma(\nu + \frac12)} \int_0^\pi \cos(z \cos \theta) \, \sin^{2\nu} \theta \, d\theta , $$ {#eq:bsfn-poisson}
where $\sin^{2\nu} \theta = e^{2\nu \ln \sin \theta}$ for $0 < \theta < \pi$.
:::

::: proof
The integral converges absolutely, because $|\sin^{2\nu} \theta| = \sin^{2 \operatorname{Re} \nu} \theta$ and $2 \operatorname{Re} \nu > -1$. We expand the cosine:
$$ \cos(z \cos \theta) = \sum_{m=0}^{\infty} \frac{(-1)^m z^{2m}}{(2m)!} \cos^{2m} \theta . $$
All partial sums, multiplied by $\sin^{2\nu} \theta$, are at most $e^{|z|} \sin^{2 \operatorname{Re} \nu} \theta$ in modulus. This is integrable, so we may integrate term by term (@thm:mct-dominated). The integrand is symmetric about $\theta = \frac\pi2$. With $t = \cos^2 \theta$ on $(0, \frac\pi2)$ and the [[beta-function|Beta integral]] (@prop:gz-beta-gamma),
$$ \int_0^\pi \cos^{2m} \theta \, \sin^{2\nu} \theta \, d\theta = \int_0^1 t^{m - 1/2} (1 - t)^{\nu - 1/2} \, dt = \frac{\Gamma(m + \frac12) \, \Gamma(\nu + \frac12)}{\Gamma(\nu + m + 1)} . $$ {#eq:bsfn-beta}
Here $\Gamma(m + \frac12) = \frac{(2m)!}{4^m m!} \sqrt\pi$. So the integral of @eq:bsfn-poisson is
$$ \sqrt\pi \; \Gamma(\nu + \tfrac12) \sum_{m=0}^{\infty} \frac{(-1)^m}{m! \, \Gamma(\nu + m + 1)} \Big( \frac z2 \Big)^{2m} , $$
and the factor before the integral makes this the series of $J_\nu(z)$.
:::

With $t = \cos \theta$, and because the odd part of $e^{izt}$ has the integral 0, the theorem says
$$ J_\nu(z) = \frac{(z/2)^\nu}{\sqrt\pi \, \Gamma(\nu + \frac12)} \int_{-1}^1 e^{izt} (1 - t^2)^{\nu - 1/2} \, dt . $$ {#eq:bsfn-poisson-line}
So $z^{-\nu} J_\nu(z)$ is the Fourier transform of a simple function on $[-1, 1]$. For real $\nu > -\frac12$ we have $|e^{izt}| \le e^{|\operatorname{Im} z|}$, and at $z = 0$ the integral is $\sqrt\pi \, \Gamma(\nu + \frac12)/\Gamma(\nu + 1)$. This gives a bound that we use often:
$$ |J_\nu(z)| \le \frac{|z/2|^\nu}{\Gamma(\nu + 1)} \, e^{|\operatorname{Im} z|} \qquad (\nu > -\tfrac12) . $$ {#eq:bsfn-bound}

## The generating function and Bessel's integral

N4 has the generating function for $x > 0$ (@eq:frob-generating). It holds for all complex $z$ and all complex $t \ne 0$:
$$ e^{z(t - 1/t)/2} = \sum_{n=-\infty}^{\infty} J_n(z) \, t^n . $$ {#eq:bsfn-generating}
For the proof we multiply the series of $e^{zt/2}$ and $e^{-z/(2t)}$. Both converge absolutely, so the double series does. The terms with $t^{n+m}$ from the first series and $t^{-m}$ from the second one give the coefficient
$$ \sum_{m \ge \max(0, -n)} \frac{(-1)^m}{m! \, (n + m)!} \Big( \frac z2 \Big)^{n + 2m} = J_n(z) $$
of $t^n$, because $1/\Gamma(n + m + 1) = 0$ for $n + m < 0$.

For $t = e^{i\theta}$ we have $\frac12(t - \frac1t) = i \sin \theta$, and @eq:bsfn-generating is a Fourier series:
$$ e^{iz \sin \theta} = \sum_{n=-\infty}^{\infty} J_n(z) \, e^{in\theta} , \qquad J_n(z) = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i(z \sin \theta - n\theta)} \, d\theta . $$ {#eq:bsfn-fourier}
The series converges absolutely and uniformly in $\theta$, by @eq:bsfn-bound and $J_{-n} = (-1)^n J_n$. So we may multiply by $e^{-in\theta}$ and integrate term by term, and this gives the second formula. It is *Bessel's integral*. For real $x$ it shows $|J_n(x)| \le 1$.

## Schläfli's integral

Is there a formula like Bessel's integral for a complex order? If $\nu$ is no integer, the function $e^{-i\nu\theta}$ does not have the period $2\pi$. The circle $t = e^{i\theta}$ no longer closes, and we must add a path that leads from its ends to infinity.

::: theorem thm:bsfn-schlafli-integral (Schläfli's integral) {lean="none: Mathlib has no integral for Complex.besselJ"}
Let $\operatorname{Re} z > 0$ and $\nu \in \mathbb{C}$. Then
$$ J_\nu(z) = \frac1\pi \int_0^\pi \cos(\nu\theta - z \sin \theta) \, d\theta - \frac{\sin \nu\pi}{\pi} \int_0^\infty e^{-z \sinh t - \nu t} \, dt . $$ {#eq:bsfn-schlafli}
:::

The plan: we put Hankel's integral for $1/\Gamma$ into the series of $J_\nu$ and sum under the integral. For $z > 0$ a scaling makes the circle of the [[hankel-contour|Hankel contour]] the unit circle, and the three parts of the contour give the terms of @eq:bsfn-schlafli.

::: proof
*Step 1: a contour integral.* Let $H = H_{r,0}$ be the Hankel contour of @sec:gmfn-hankel with the radius $r > 0$, which runs along both sides of the cut. For all $z$ in the slit plane
$$ J_\nu(z) = \Big( \frac z2 \Big)^\nu \frac{1}{2\pi i} \int_H e^{t - z^2/(4t)} \, t^{-\nu-1} \, dt . $$ {#eq:bsfn-schlafli-contour}
For the proof we put $\frac{1}{\Gamma(\nu + m + 1)} = \frac{1}{2\pi i} \int_H e^t t^{-\nu-m-1} dt$ (@thm:gmfn-hankel) into @eq:bsfn-series. On $H$ we have $|t| \ge r$, so
$$ \sum_{m=0}^{\infty} \Big| \frac{1}{m!} \Big( - \frac{z^2}{4t} \Big)^m \Big| \le e^{|z|^2/(4r)} . $$
Because $|e^t t^{-\nu-1}|$ is integrable over $H$, we may exchange the sum and the integral (@thm:mct-dominated). The sum is $e^{-z^2/(4t)}$.

*Step 2: positive $z$.* Let $z = x > 0$. We take $r = \frac x2$ and put $t = \frac x2 s$. Then $t - \frac{x^2}{4t} = \frac x2 \big( s - \frac1s \big)$, the powers of $\frac x2$ cancel, and
$$ J_\nu(x) = \frac{1}{2\pi i} \int_{H_{1,0}} e^{x(s - 1/s)/2} \, s^{-\nu-1} \, ds . $$
The contour has three parts, and @fig:bsfn-paths shows them on the left. On the unit circle $s = e^{i\theta}$ with $-\pi < \theta < \pi$ and $ds = i s \, d\theta$. This part gives
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{ix \sin \theta - i\nu\theta} \, d\theta = \frac1\pi \int_0^\pi \cos(\nu\theta - x \sin \theta) \, d\theta . $$
Above the cut $s = e^{t + i\pi}$ with $t$ from 0 to $\infty$. There $s - \frac1s = -2 \sinh t$ and $s^{-\nu-1} ds = e^{-\nu t - i\nu\pi} dt$. Below the cut $s = e^{t - i\pi}$ with $t$ from $\infty$ to 0. The two parts give
$$ \frac{e^{-i\nu\pi} - e^{i\nu\pi}}{2\pi i} \int_0^\infty e^{-x \sinh t - \nu t} \, dt = - \frac{\sin \nu\pi}{\pi} \int_0^\infty e^{-x \sinh t - \nu t} \, dt . $$

*Step 3: complex $z$.* The first integral of @eq:bsfn-schlafli is an entire function of $z$ (@prop:cif-integral-holomorphic). The second one is holomorphic for $\operatorname{Re} z > 0$ by @lem:gmfn-parameter: for $\operatorname{Re} z \ge \varepsilon$ the integrand is at most $e^{-\varepsilon \sinh t + |\nu| t}$ in modulus. Both sides of @eq:bsfn-schlafli are holomorphic for $\operatorname{Re} z > 0$ and equal for $z > 0$. By @thm:cif-identity they are equal.
:::

::: figure fig:bsfn-paths {fig=n23-bsfn-paths width=0.95}
The paths of Schläfli. Left: the plane of $s$. The path comes from infinity below the cut $(-\infty, 0]$, goes around the unit circle and returns above the cut. The two sides of the cut are drawn apart. Right: the same path in the plane of $\tau = \operatorname{Log} s$. It comes from $\infty - i\pi$, goes from $-i\pi$ to $i\pi$, and returns to $\infty + i\pi$.
:::

With $s = e^\tau$ the integral of step 2 has the form
$$ J_\nu(z) = \frac{1}{2\pi i} \int_{\infty - i\pi}^{\infty + i\pi} e^{z \sinh \tau - \nu\tau} \, d\tau \qquad (\operatorname{Re} z > 0) , $$ {#eq:bsfn-schlafli-tau}
over the path on the right of @fig:bsfn-paths. For an integer $\nu = n$ the factor $\sin \nu\pi$ is 0, and @eq:bsfn-schlafli is Bessel's integral. In @sec:sdpt-examples we used the case of an integer and moved the path to the saddle points.

## The Fourier transform of a radial function

Let $f \in L^1(\mathbb{R}^d)$ and $\hat f(\xi) = \int_{\mathbb{R}^d} f(x) \, e^{-2\pi i x \cdot \xi} \, dx$, as in N8. If $f(x) = F(|x|)$ depends only on $|x|$, then $\hat f$ depends only on $|\xi|$, because the integral does not change under a rotation. The theorem gives $\hat f$ as an integral over the half-line. The Bessel function contains the integral over the sphere.

We need the [[surface-measure]] $\sigma$ of the unit sphere $S^{d-1}$ (@def:cvar-surface-measure). Let $\sigma_d = \sigma(S^{d-1}) = 2\pi^{d/2}/\Gamma(\frac d2)$ (@prop:cvar-sphere-area). For $d = 1$ this is 2, the number of points of $S^0 = \{-1, 1\}$.

*Slices of a sphere.* For a bounded Borel function $g$ on $[-1, 1]$ and $d \ge 2$,
$$ \int_{S^{d-1}} g(u_1) \, d\sigma(u) = \sigma_{d-1} \int_0^\pi g(\cos \theta) \, \sin^{d-2} \theta \, d\theta . $$ {#eq:bsfn-slices}
We prove this with one integral that we compute in two ways: $I = \int_{\mathbb{R}^d} g(x_1/|x|) \, e^{-|x|^2} \, dx$. Let $c = \int_0^\infty r^{d-1} e^{-r^2} dr > 0$. In polar coordinates (@thm:cvar-polar) $I = c \int_{S^{d-1}} g(u_1) \, d\sigma(u)$. On the other hand, write $x = (x_1, y)$ with $y \in \mathbb{R}^{d-1}$. Fubini's theorem (@thm:fub-fubini) and polar coordinates for $y$ with $\rho = |y|$ give
$$ I = \sigma_{d-1} \int_{-\infty}^\infty \int_0^\infty g \bigg( \frac{x_1}{\sqrt{x_1^2 + \rho^2}} \bigg) \, e^{-x_1^2 - \rho^2} \, \rho^{d-2} \, d\rho \, dx_1 . $$
In the half-plane $\rho > 0$ we put $x_1 = r \cos \theta$ and $\rho = r \sin \theta$ with $0 < \theta < \pi$. Then $I = \sigma_{d-1} \, c \int_0^\pi g(\cos \theta) \sin^{d-2} \theta \, d\theta$. We divide by $c$.

::: theorem thm:bsfn-radial-fourier (Fourier transform of a radial function) {lean="none: Mathlib has the Fourier transform of a radial Gaussian but no Bessel functions in it"}
Let $d \ge 2$, and let $f \in L^1(\mathbb{R}^d)$ have the form $f(x) = F(|x|)$ with a Borel function $F$. Then for $\xi \ne 0$
$$ \hat f(\xi) = 2\pi \, |\xi|^{1 - d/2} \int_0^\infty F(r) \, J_{d/2-1}(2\pi r |\xi|) \, r^{d/2} \, dr , $$ {#eq:bsfn-radial-fourier}
and the integral converges absolutely.
:::

::: proof
The function $x \mapsto f(x) e^{-2\pi i x \cdot \xi}$ is integrable. By @thm:cvar-polar
$$ \hat f(\xi) = \int_0^\infty F(r) \, r^{d-1} \bigg( \int_{S^{d-1}} e^{-2\pi i r \, u \cdot \xi} \, d\sigma(u) \bigg) dr , \qquad \int_0^\infty |F(r)| \, r^{d-1} \, dr < \infty . $$
Fix $r > 0$ and put $s = 2\pi r |\xi|$. The measure $\sigma$ is invariant under rotations, so we may take $\xi = |\xi| (1, 0, \dots, 0)$ in the inner integral. By @eq:bsfn-slices it is
$$ \sigma_{d-1} \int_0^\pi e^{-is \cos \theta} \sin^{d-2} \theta \, d\theta = \sigma_{d-1} \int_0^\pi \cos(s \cos \theta) \, \sin^{d-2} \theta \, d\theta , $$
because $\sin(s \cos \theta) \sin^{d-2} \theta$ is odd about $\theta = \frac\pi2$. This is Poisson's integral with $\nu = \frac d2 - 1 \ge 0$, for which $\nu + \frac12 = \frac{d-1}{2}$. So by @thm:bsfn-poisson-integral the inner integral is
$$ \frac{2\pi^{(d-1)/2}}{\Gamma(\frac{d-1}{2})} \cdot \sqrt\pi \; \Gamma \Big( \frac{d-1}{2} \Big) \Big( \frac s2 \Big)^{-\nu} J_\nu(s) = 2\pi^{d/2} \, (\pi r |\xi|)^{1 - d/2} J_{d/2-1}(2\pi r |\xi|) . $$ {#eq:bsfn-sphere}
The constant is $2\pi^{d/2} \pi^{1 - d/2} = 2\pi$. We multiply by $F(r) \, r^{d-1}$ and get @eq:bsfn-radial-fourier. The inner integral is at most $\sigma_d$ in modulus, so the integral over $r$ converges absolutely.
:::

::: example ex:bsfn-disc (The Fourier transform of a disc)
Let $d = 2$ and let $f$ be 1 for $|x| \le R$ and 0 elsewhere. The theorem and $(s J_1(s))' = s J_0(s)$ give
$$ \hat f(\xi) = 2\pi \int_0^R J_0(2\pi r |\xi|) \, r \, dr = \frac{R}{|\xi|} \, J_1(2\pi R |\xi|) . $$
For $\xi \to 0$ the limit is $\pi R^2$, the area. This is the amplitude @eq:bsfn-star of the light in the image of a star. The picture of a star through a telescope is the square of a Fourier transform.
:::

For $d = 3$ the Bessel function is $J_{1/2}$, and the formula becomes elementary: $\hat f(\xi) = \frac{2}{|\xi|} \int_0^\infty F(r) \sin(2\pi r |\xi|) \, r \, dr$. For $F(r) = e^{-r}$ this gives $\frac{8\pi}{(1 + 4\pi^2 |\xi|^2)^2}$. Chapter 11 studies the transform with the kernel $J_\nu$ on the half-line, which has the name of Hankel.

::: check chk:bsfn-integrals
1. What does @eq:bsfn-poisson say for $\nu = \frac12$? Compute the integral.
2. Take $t = 1$, then $t = i$ in @eq:bsfn-generating. Which two formulas for $z = x$ do you get?
3. Let $f$ be 1 on the unit disc of $\mathbb{R}^2$ and 0 elsewhere. For which $\xi$ is $\hat f(\xi) = 0$?
:::
