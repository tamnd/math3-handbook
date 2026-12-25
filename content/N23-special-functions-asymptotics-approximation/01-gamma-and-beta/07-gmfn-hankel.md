---
title: A contour for the reciprocal of the gamma function
---

## Hankel's integral

Euler's integral gives $\Gamma(z)$ only for $\operatorname{Re} z > 0$, because the integrand has a singularity at 0. Hankel moved the path of integration away from 0. His integral converges for every complex $z$, and it gives the entire function $1/\Gamma$.

In this section $t^{-z} = e^{-z \operatorname{Log} t}$ is the principal power on the slit plane $\mathbb{C} \setminus (-\infty, 0]$. For $t = \rho e^{i\theta}$ with $\rho > 0$ and $|\theta| < \pi$,
$$ |t^{-z}| = \rho^{-\operatorname{Re} z} \, e^{\theta \operatorname{Im} z} \le \rho^{-\operatorname{Re} z} \, e^{\pi |\operatorname{Im} z|} . $$ {#eq:gmfn-power-bound}

Let $r > 0$ and $0 < \delta < \frac\pi2$. The contour $H_{r,\delta}$ has three parts. It comes from infinity on the ray $\operatorname{Arg} t = -(\pi - \delta)$ to the circle $|t| = r$. Then it goes on this circle in the positive direction to the ray $\operatorname{Arg} t = \pi - \delta$. On this ray it goes back to infinity. For $\delta = 0$ both rays lie on the cut $(-\infty, 0]$. There we use the limits of $t^{-z}$ from the two sides: for $\rho > 0$ the value at $t = -\rho$ is $\rho^{-z} e^{i\pi z}$ on the first ray (below the cut) and $\rho^{-z} e^{-i\pi z}$ on the last ray (above the cut). Each of these contours, and each contour of the kind in part 2 of the theorem, is a **Hankel contour**. @fig:gmfn-contour shows two of them.

::: figure fig:gmfn-contour {fig=n23-gmfn-contour width=0.72}
A Hankel contour $H_{r,\delta}$ with $r = 1$ and $\delta = 0.35$ (solid), and the parabola $t = \mu (iu + 1)^2$ with $\mu = 1.6$ (dashed). Both come from infinity below the cut $(-\infty, 0]$ (thick) and return to infinity above it.
:::

::: theorem thm:gmfn-hankel (Hankel's integral) {lean="none: Mathlib has no contour integral for the reciprocal of the gamma function"}
Let $z \in \mathbb{C}$.

1. For all $r > 0$ and $0 \le \delta < \frac\pi2$,
$$ \frac{1}{\Gamma(z)} = \frac{1}{2\pi i} \int_{H_{r,\delta}} e^t \, t^{-z} \, dt , $$ {#eq:gmfn-hankel}
and the integral converges absolutely. At $z = 0, -1, -2, \dots$ the left side is 0.
2. Let $c \colon \mathbb{R} \to \mathbb{C} \setminus (-\infty, 0]$ be a piecewise smooth curve with $|c(u)| \to \infty$ as $|u| \to \infty$. Suppose that there are numbers $\beta \in (\frac\pi2, \pi)$ and $U > 0$ with $\operatorname{Arg} c(u) \ge \beta$ for $u \ge U$ and $\operatorname{Arg} c(u) \le -\beta$ for $u \le -U$. Then @eq:gmfn-hankel holds also with $c$ in place of $H_{r,\delta}$, where the integral over $c$ is the limit of the integrals over $c|_{[-T, T']}$ as $T, T' \to \infty$.
:::

The plan has three steps. First we show that all these contours give the same number. Then this number is an entire function of $z$. At last we compute it for $\operatorname{Re} z < 1$: there the contour can shrink to the two sides of the cut, and Euler's integral appears.

::: proof
*Convergence.* On the rays of $H_{r,\delta}$ we have $|e^t| = e^{-\rho \cos \delta}$ for $|t| = \rho$. With @eq:gmfn-power-bound the integrand is at most $e^{-\rho \cos \delta} \rho^{-\operatorname{Re} z} e^{\pi |\operatorname{Im} z|}$, and this is integrable over $(r, \infty)$.

*The same value for $\delta > 0$.* Each $H_{r,\delta}$ with $\delta > 0$ satisfies the hypothesis of part 2, with $\beta = \pi - \delta$. So let $c$ be a curve as in part 2, let $H = H_{r,\delta}$ with $\delta > 0$, and put $\beta' = \min(\beta, \pi - \delta) > \frac\pi2$. For large $T$ and $T'$ let $R = |c(T')|$ and $R_- = |c(-T)|$. We go along $c$ from $c(-T)$ to $c(T')$, on the circle $|t| = R$ to the ray $\operatorname{Arg} t = \pi - \delta$, then along $H$ backward to the circle $|t| = R_-$, and on this circle to $c(-T)$. This is a closed curve in the slit plane, and the slit plane is simply connected. So the integral of $e^t t^{-z}$ over it is 0 (@thm:cint-simply-connected). On the two arcs $\beta' \le |\operatorname{Arg} t| < \pi$, so $|e^t| \le e^{-R |\cos \beta'|}$ on the first one. The integral over it is at most
$$ \pi R \cdot e^{-R |\cos \beta'|} \, R^{-\operatorname{Re} z} \, e^{\pi |\operatorname{Im} z|} , $$ {#eq:gmfn-arc-bound}
and this tends to 0 as $R \to \infty$. The same holds for $R_-$. So the integrals over $c|_{[-T, T']}$ converge, and the limit is the integral over $H$. In particular, all $H_{r,\delta}$ with $\delta > 0$ give the same number. We call it $2\pi i \, I(z)$.

*The case $\delta = 0$.* We fix $r$ and let $\delta \to 0$. On the rays, for $\delta \le \frac\pi3$, the integrand is at most $e^{-\rho/2} \rho^{-\operatorname{Re} z} e^{\pi |\operatorname{Im} z|}$, and at each $\rho$ it converges to its value on the side of the cut. So the integrals over the rays converge by @thm:mct-dominated. The integrals over the arcs converge too, because the integrand is bounded on the circle. Hence the integral over $H_{r,0}$ is $2\pi i \, I(z)$.

*The function $I$ is entire.* We take $r = 1$ and $\delta = 0$. The integral over the circle is holomorphic in $z$ by @prop:cif-integral-holomorphic. On each ray, for $z$ in a compact set $K$ with $|z| \le M$ on $K$, the integrand is at most $e^{-\rho} \rho^{M} e^{\pi M}$ for $\rho \ge 1$. So the integrals over the rays are holomorphic by @lem:gmfn-parameter.

*The value for $\operatorname{Re} z < 1$.* We use $H_{r,0}$ again and write $t = -\rho$ on the rays. On the first ray $\rho$ goes from $\infty$ to $r$, on the last ray from $r$ to $\infty$, and $dt = -d\rho$. The two rays together give
$$ \int_r^\infty e^{-\rho} \rho^{-z} \big( e^{i\pi z} - e^{-i\pi z} \big) \, d\rho = 2i \sin \pi z \int_r^\infty e^{-\rho} \rho^{-z} \, d\rho . $$
The integral over the circle is at most $2\pi r \cdot e^r r^{-\operatorname{Re} z} e^{\pi |\operatorname{Im} z|}$. For $\operatorname{Re} z < 1$ this tends to 0 as $r \to 0$. The integral over $(r, \infty)$ tends to $\Gamma(1 - z)$. So
$$ I(z) = \frac{\sin \pi z}{\pi} \, \Gamma(1 - z) , \qquad \operatorname{Re} z < 1 . $$
If $z$ is not an integer, this is $1/\Gamma(z)$ by the reflection formula (@thm:gz-reflection). Both $I$ and $1/\Gamma$ are entire, and they agree on an open set. By @thm:cif-identity they agree on $\mathbb{C}$.
:::

::: example ex:gmfn-hankel-integer (Integers)
Let $z = n$ be an integer. Then $t^{-n}$ has the same value on both sides of the cut, and the integrals over the two rays of $H_{r,0}$ cancel. What is left is the integral of $e^t t^{-n}$ over a circle around 0. By the residue theorem it is $2\pi i$ times the coefficient of $t^{n-1}$ in $e^t$. This is $\frac{1}{(n - 1)!}$ for $n \ge 1$ and $0$ for $n \le 0$, as it must be.
:::

::: example ex:gmfn-parabola (An integral over the real line)
Let $\mu > 0$ and $c(u) = \mu (1 + iu)^2 = \mu (1 - u^2) + 2i\mu u$. This parabola does not meet the cut: if $c(u)$ is real, then $u = 0$ and $c(0) = \mu > 0$. Since $1 + iu$ has an argument in $(-\frac\pi2, \frac\pi2)$, $\operatorname{Arg} c(u) = 2 \arctan u$, which tends to $\pm \pi$. So part 2 of the theorem applies. We have $c(u)^{-z} = \mu^{-z} (1 + iu)^{-2z}$ and $c'(u) = 2i\mu (1 + iu)$, and hence for every $z \in \mathbb{C}$ and $\mu > 0$
$$ \frac{1}{\Gamma(z)} = \frac{\mu^{1-z}}{\pi} \int_{-\infty}^{\infty} e^{\mu (1 + iu)^2} (1 + iu)^{1 - 2z} \, du . $$ {#eq:gmfn-parabola}
The modulus of the exponential factor is $e^{\mu (1 - u^2)}$. So the integrand decays like a Gaussian function, and a computer needs only a short interval. For $z = \frac12$ the power is 1, and the formula becomes $\frac{1}{\sqrt\pi} = \frac{\sqrt\mu}{\pi} \int e^{\mu (1 + iu)^2} \, du$.
:::

## Cauchy's beta integral

The Hankel contour is also useful when it is opened to a vertical line. This needs $\operatorname{Re} a > 1$, since the exponential function does not decay on a vertical line.

::: proposition prop:gmfn-cauchy-beta (Cauchy's beta integral) {lean="none: Mathlib has the beta integral over the unit interval only"}
Let $a, b \in \mathbb{C}$ with $\operatorname{Re}(a + b) > 1$. Then, with principal powers,
$$ \int_{-\infty}^{\infty} (1 + it)^{-a} (1 - it)^{-b} \, dt = \pi \, 2^{2-a-b} \, \frac{\Gamma(a + b - 1)}{\Gamma(a) \, \Gamma(b)} , $$ {#eq:gmfn-cauchy-beta}
and the integral converges absolutely. If $a$ or $b$ is in $\{0, -1, -2, \dots\}$, the right side is 0.
:::

::: proof
*Convergence.* The arguments of $1 \pm it$ are in $(-\frac\pi2, \frac\pi2)$. So the integrand is at most $C (1 + t^2)^{-\operatorname{Re}(a + b)/2}$ with $C = e^{\frac\pi2 (|\operatorname{Im} a| + |\operatorname{Im} b|)}$.

*A vertical line.* Let $\operatorname{Re} a > 1$ and $s > 0$. We show that
$$ \int_{-\infty}^{\infty} e^{s(1 + it)} (1 + it)^{-a} \, dt = \frac{2\pi \, s^{a-1}}{\Gamma(a)} . $$ {#eq:gmfn-vertical}
With $\tau = s(1 + it)$ the left side is $\frac{s^{a-1}}{i} \int e^\tau \tau^{-a} \, d\tau$ over the line $\operatorname{Re} \tau = s$, upward. We compare the part of this line in $|\tau| \le R$ with the part of $H_{s,\delta}$ in $|\tau| \le R$, where $0 < \delta < \frac\pi2$. The two are joined by two arcs of the circle $|\tau| = R$. On these arcs $\operatorname{Re} \tau \le s$, so by @eq:gmfn-power-bound each integral over an arc is at most $\pi R \cdot e^s R^{-\operatorname{Re} a} e^{\pi |\operatorname{Im} a|}$. This tends to 0 as $R \to \infty$, because $\operatorname{Re} a > 1$. By Cauchy's theorem and @thm:gmfn-hankel the integral over the line is $2\pi i / \Gamma(a)$.

*The case $\operatorname{Re} a > 1$ and $\operatorname{Re} b > 0$.* For $\operatorname{Re} w > 0$ we have $\int_0^\infty e^{-ws} s^{b-1} \, ds = \Gamma(b) \, w^{-b}$. For $w > 0$ this is a substitution in Euler's integral. Both sides are holomorphic in $w$ by @lem:gmfn-parameter, so it holds for all $w$ with $\operatorname{Re} w > 0$. We use it for $w = 1 - it$ and put it into the integral $J$ on the left of @eq:gmfn-cauchy-beta:
$$ \Gamma(b) \, J = \int_{-\infty}^{\infty} (1 + it)^{-a} \int_0^\infty e^{-s(1 - it)} s^{b-1} \, ds \, dt = \int_0^\infty s^{b-1} e^{-2s} \int_{-\infty}^{\infty} e^{s(1 + it)} (1 + it)^{-a} \, dt \, ds . $$
Fubini's theorem (@thm:fub-fubini) allows the exchange, because $\int |(1 + it)^{-a}| \, dt$ and $\int e^{-s} s^{\operatorname{Re} b - 1} \, ds$ are finite. By @eq:gmfn-vertical the last expression is
$$ \frac{2\pi}{\Gamma(a)} \int_0^\infty s^{a + b - 2} e^{-2s} \, ds = \frac{2\pi}{\Gamma(a)} \, 2^{1-a-b} \, \Gamma(a + b - 1) . $$

*The general case.* By the bound at the start and @lem:gmfn-parameter, both sides of @eq:gmfn-cauchy-beta are holomorphic in $a$ for fixed $b$, and in $b$ for fixed $a$, on the half-plane $\operatorname{Re}(a + b) > 1$. First fix $b$ with $\operatorname{Re} b > 0$. The two sides agree for $\operatorname{Re} a > 1$, so by @thm:cif-identity they agree for $\operatorname{Re} a > 1 - \operatorname{Re} b$. Now fix any $a \in \mathbb{C}$. The two sides agree for all $b$ with $\operatorname{Re} b > \max(0, 1 - \operatorname{Re} a)$, so they agree for $\operatorname{Re} b > 1 - \operatorname{Re} a$.
:::

::: example ex:gmfn-cauchy-numbers (Two tests)
For $a = b = 1$ the integral is $\int \frac{dt}{1 + t^2} = \pi$, and the right side is $\pi \cdot 1 \cdot \Gamma(1) = \pi$. For $a = 2.5$ and $b = 1.2$ a computation with 30 digits gives $1.2237151692$ for both sides. The integral is real although the integrand is complex, because $t \mapsto -t$ changes the integrand into its conjugate when $a$ and $b$ are real.
:::

## The size on vertical lines

On the real axis $\Gamma(x)$ grows faster than every exponential function. On vertical lines it decays. For $\operatorname{Re} z = \frac12$ the conjugate of $z$ is $1 - z$, and @exr:gz-gamma-critical gives
$$ \big| \Gamma(\tfrac12 + iy) \big|^2 = \frac{\pi}{\cosh \pi y} , \qquad y \in \mathbb{R} . $$ {#eq:gmfn-half-line}
For $\operatorname{Re} z = 1$ we have $\Gamma(1 + iy) \Gamma(1 - iy) = iy \, \Gamma(iy) \Gamma(1 - iy) = \frac{i \pi y}{\sin (i \pi y)}$, and so
$$ |\Gamma(1 + iy)|^2 = \frac{\pi y}{\sinh \pi y} , \qquad y \ne 0 . $$ {#eq:gmfn-one-line}
As $|y| \to \infty$, both moduli are of the order of a power of $|y|$ times $e^{-\pi |y|/2}$. @sec:eums-stirling gives the size on all vertical lines.

::: example ex:gmfn-size-by-cauchy (The same formula from Cauchy's integral)
Let $a = 1 + iy$ and $b = 1 - iy$ with real $y \ne 0$. Since $\operatorname{Log}(1 + it) - \operatorname{Log}(1 - it) = 2i \arctan t$, the integrand of @eq:gmfn-cauchy-beta is $\frac{1}{1 + t^2} e^{2y \arctan t}$. With $\theta = \arctan t$ the integral is $\int_{-\pi/2}^{\pi/2} e^{2y\theta} \, d\theta = \frac{\sinh \pi y}{y}$. The right side is $\pi / |\Gamma(1 + iy)|^2$. This is @eq:gmfn-one-line again.
:::

::: check chk:gmfn-hankel
1. Why does @eq:gmfn-hankel not hold for a contour that goes to infinity above the cut and also comes from infinity above the cut?
2. Use $1/\Gamma(z + 1) = 1/(z \Gamma(z))$ and an integration by parts to check that @eq:gmfn-hankel has the right recurrence.
3. Compute $\int_{-\infty}^{\infty} \frac{dt}{(1 + it)^2 (1 - it)}$.
:::
