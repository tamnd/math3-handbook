---
title: Exercises
---

::: exercise exr:frob-airy-recurrence {level=1}
1. Show that the coefficients of the series $y_1$ and $y_2$ of @eq:frob-airy-series are
$$ a_{3m} = \frac{1}{2 \cdot 3 \cdot 5 \cdot 6 \cdots (3m - 1)(3m)} , \qquad a_{3m+1} = \frac{1}{3 \cdot 4 \cdot 6 \cdot 7 \cdots (3m)(3m + 1)} , $$
and that all other coefficients are $0$.
2. Show by the ratio test that both series converge for all $t$.
3. Compute the partial sum of degree $6$ of $\mathrm{Ai} = c_1 y_1 - c_2 y_2$ at $t = 1$, and compare it with $\mathrm{Ai}(1) = 0.135292$.
:::

::: exercise exr:frob-rodrigues-small {level=1}
1. Compute $P_2$ and $P_3$ from Rodrigues' formula @eq:frob-rodrigues, and compare with the list in @sec:frob-legendre.
2. Show from @eq:frob-rodrigues that $P_n(-t) = (-1)^n P_n(t)$, and that the leading coefficient of $P_n$ is $\frac{(2n)!}{2^n (n!)^2}$.
:::

::: exercise exr:frob-indicial-three {level=1}
Find the singular points in $\mathbb{R}$, show that they are regular, and find the exponents at each of them.

1. The hypergeometric equation $t(1 - t) y'' + \big( c - (a + b + 1) t \big) y' - ab \, y = 0$ with real constants $a$, $b$, $c$.
2. Laguerre's equation $t y'' + (1 - t) y' + \lambda y = 0$.
:::

::: exercise exr:frob-radius {level=1}
Without solving the equation, find a lower bound for the radius of convergence of the series solutions at the given point, from @thm:frob-analytic.

1. $(4 - t^2) y'' + t y = 0$ at $0$, and at $1$.
2. $(1 + t^3) y'' + y = 0$ at $0$.
3. $e^t y'' + y = 0$ at $0$.
:::

::: exercise exr:frob-bessel-half {level=1}
1. Prove the formula for $J_{-1/2}$ in @prop:frob-bessel-half.
2. Use @eq:frob-bessel-three-term to show $J_{3/2}(x) = \sqrt{\frac{2}{\pi x}} \big( \frac{\sin x}{x} - \cos x \big)$.
3. Show that the positive zeros of $J_{3/2}$ are the positive solutions of $\tan x = x$.
:::

::: exercise exr:frob-bessel-recurrence {level=2}
1. Express $J_0''$ by $J_0$ and $J_1$, and $J_3$ by $J_0$ and $J_1$.
2. Show that $\int x^3 J_0(x) \, dx = x^3 J_1(x) - 2x^2 J_2(x) + C$.
:::

::: exercise exr:frob-hermite-recurrence {level=2}
Let $H_n(t) = (-1)^n e^{t^2} \frac{d^n}{dt^n} e^{-t^2}$ for $n \ge 0$.

1. Show that $H_{n+1} = 2t H_n - H_n'$, and conclude that $H_n$ is a polynomial of degree $n$ with the leading coefficient $2^n$.
2. Differentiate $\frac{d}{dt} e^{-t^2} = -2t e^{-t^2}$ $n$ times, and show that $H_{n+1} = 2t H_n - 2n H_{n-1}$ for $n \ge 1$. Conclude that $H_n' = 2n H_{n-1}$.
3. Show that $H_n$ solves Hermite's equation @eq:frob-hermite with $\mu = n$, so that this $H_n$ is the Hermite polynomial of @sec:frob-hermite-airy.
:::

::: exercise exr:frob-irregular {level=2}
Consider again the equation $t^2 y'' + (3t - 1) y' + y = 0$ of @ex:frob-singular-kinds, which has an irregular singular point at $0$.

1. Show that $y_1(t) = t^{-1} e^{-1/t}$ is a solution on $(0, \infty)$, and that $y_1(t)/t^r \to 0$ as $t \to 0^+$ for every real $r$.
2. Find a second solution $y_2$ with @prop:lvar-reduction and $t_0 = 1$, as an integral.
3. Show that $y_2(t)$ tends to a nonzero limit as $t \to 0^+$.
:::

::: exercise exr:frob-legendre-second {level=2}
For $\lambda = 2$, that is $n = 1$, Legendre's equation has the solution $P_1 = t$. Find the even series solution with $a_0 = 1$ from @eq:frob-legendre-recurrence, sum it in closed form, and compare with $Q_1$ of @ex:lvar-legendre-q.
:::

::: exercise exr:frob-analytic-direct {level=2}
Let $A$ be a constant $n \times n$ matrix.

1. Show that @eq:frob-system-recurrence gives $\mathbf{x}_k = A^k \mathbf{x}_0 / k!$.
2. In the proof of @thm:frob-analytic, show that $M = \lVert A \rVert$ works for every $r > 0$. Let $r \to \infty$ in the bound $\lVert \mathbf{x}(t) \rVert \le C(|t|)$, and conclude that $\lVert e^{tA} \mathbf{x}_0 \rVert \le e^{\lVert A \rVert |t|} \lVert \mathbf{x}_0 \rVert$.
:::

::: exercise exr:frob-j0-compute {level=2 compute=true}
1. Compute $J_0(x)$ for $x = 1, 5, 10, 20$ by summing @eq:frob-bessel-series in floating point, and by `BesselJ` or your own version of @alg:frob-bessel. How many digits does the series lose at $x = 20$?
2. Find the first three positive zeros of $J_0$ by bisection to $10$ digits, and compare them with the table in @sec:frob-bessel-zeros and with the approximation $(k - \frac14)\pi$.
:::

::: exercise exr:frob-lean {level=2 lean=true}
Prove in Lean that $P_2(t) = \frac12 (3t^2 - 1)$ solves Legendre's equation $(1 - t^2) y'' - 2t y' + 6 y = 0$ for all real $t$, with the derivatives written as `deriv`.
:::

::: lean exr:frob-lean
:::

::: exercise exr:frob-legendre-norm {level=3}
Let $u = (t^2 - 1)^n$ with $n \ge 1$.

1. Show that $u^{(k)}(\pm 1) = 0$ for $0 \le k < n$.
2. Integrate by parts $n$ times and show that $\int_{-1}^1 \big( u^{(n)} \big)^2 \, dt = (2n)! \int_{-1}^1 (1 - t^2)^n \, dt$.
3. Let $I_n = \int_{-1}^1 (1 - t^2)^n \, dt$. Show that $I_n = \frac{2n}{2n + 1} I_{n-1}$, and conclude that $I_n = \frac{2^{2n+1} (n!)^2}{(2n + 1)!}$ and that @eq:frob-legendre-norm holds.
:::

::: exercise exr:frob-generating {level=3}
Let $x > 0$.

1. Differentiate @eq:frob-generating with respect to $z$, and derive the first relation of @eq:frob-bessel-three-term for integer $\nu$.
2. Put $z = e^{i\theta}$ in @eq:frob-generating, and show Bessel's integral
$$ J_n(x) = \frac{1}{\pi} \int_0^{\pi} \cos(n\theta - x \sin\theta) \, d\theta , \qquad n \ge 0 . $$
Justify the exchange of sum and integral with the bound $|J_n(x)| \le \frac{(x/2)^n}{n!} e^{x^2/4}$.
3. Conclude that $|J_n(x)| \le 1$ for all $n$ and $x$.
:::

::: exercise exr:frob-bessel-y0 {level=3}
1. Put $y_2 = J_0(x) \ln x + \sum_{k \ge 1} b_k x^k$ into Bessel's equation of order $0$. Show that $b_k = 0$ for odd $k$, that $b_2 = \frac14$ and $b_4 = -\frac{3}{128}$, and that
$$ b_{2m} = \frac{(-1)^{m+1} H_m}{4^m (m!)^2} , \qquad H_m = 1 + \frac12 + \cdots + \frac1m . $$
2. Show that $Y_0 = \frac{2}{\pi} \big( y_2 + (\gamma - \ln 2) J_0 \big)$, with $Y_0$ as in @eq:frob-y0.
:::

::: exercise exr:frob-hermite-orthogonal {level=3}
1. Write Hermite's equation with $\mu = n$ as $\big( e^{-t^2} H_n' \big)' + 2n e^{-t^2} H_n = 0$, and show that $\int_{-\infty}^{\infty} H_m H_n e^{-t^2} \, dt = 0$ for $m \ne n$.
2. Use the formula of @exr:frob-hermite-recurrence and integration by parts to show that $\int_{-\infty}^{\infty} H_n^2 e^{-t^2} \, dt = 2^n n! \sqrt{\pi}$.
:::

::: exercise exr:frob-frobenius-paper {level=4 source=frobenius1873}
[@frobenius1873] treats $r$ as a variable. For a double root he differentiates $Y(t, r)$ with respect to $r$, as at the end of @sec:frob-method. For roots that differ by a positive integer $N$ he first multiplies by a factor that vanishes at the lower root and so clears the denominators $F(r + k)$.

1. For Bessel's equation of order $0$, show that the recurrence with $a_0 = 1$ gives $a_{2m}(r) = (-1)^m \prod_{j=1}^m (r + 2j)^{-2}$ and $a_k(r) = 0$ for odd $k$. Compute $a_{2m}'(0)$, and compare with the $b_{2m}$ of @exr:frob-bessel-y0.
2. For the equation $t^2 y'' - t y = 0$ of @ex:frob-log-needed, let $a_k(r)$ come from @eq:frob-frobenius-recurrence with $a_0 = 1$, and let $Z(t, r) = r \, Y(t, r)$. Show that $t^2 Z_{tt} - t Z = r^2 (r - 1) t^r$, that $Z(t, 0) = y_1(t)$, and that $\frac{\partial Z}{\partial r}(t, 0) = y_1(t) \ln t + 1 - t - \frac54 t^2 + \cdots$. Check that this solution has $c = 1$ as in the example.
:::

::: exercise exr:frob-watson-paper {level=4 source=watson1922}
Bessel met the functions $J_n$ in Kepler's problem of planetary motion [@watson1922, Section 17.2]. A planet on an ellipse with the eccentricity $0 < e < 1$ has the eccentric anomaly $E$ and the mean anomaly $M$, which grows in proportion to the time, and they are related by Kepler's equation $M = E - e \sin E$.

1. Show that $E$ is an increasing function of $M$, with $E(M + 2\pi) = E(M) + 2\pi$, $E(-M) = -E(M)$, $E(0) = 0$ and $E(\pi) = \pi$.
2. The function $E - M = e \sin E$ is odd and has the period $2\pi$ in $M$. Show with integration by parts and Bessel's integral of @exr:frob-generating that its Fourier sine coefficients are $\frac{2}{n} J_n(ne)$, so that
$$ E = M + \sum_{n \ge 1} \frac{2}{n} J_n(ne) \sin(nM) . $$
3. Check this numerically for $e = \frac12$ and $M = 1$, where $E = 1.49870$.
:::
