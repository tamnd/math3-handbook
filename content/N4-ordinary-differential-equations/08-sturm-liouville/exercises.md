---
title: Exercises
---

::: exercise exr:strm-forms {level=1}
Write each equation in the form $(p y')' - q y + \lambda w y = 0$, and give $p$, $q$ and $w$.

1. The equation of Chebyshev, $(1 - t^2) y'' - t y' + \lambda y = 0$ on $(-1, 1)$.
2. The equation of Hermite, $y'' - 2 t y' + \lambda y = 0$ on $\mathbb{R}$.
3. The equation of Laguerre, $t y'' + (1 - t) y' + \lambda y = 0$ on $(0, \infty)$.
4. Which of the three problems are regular on $[-\frac12, \frac12]$, on $[1, 2]$, and on the whole interval given?
:::

::: exercise exr:strm-mixed {level=1}
Consider $-y'' = \lambda y$ on $[0, 1]$ with $y(0) = 0$ and $y'(1) = 0$.

1. Find the angles $\alpha$ and $\beta$ of the conditions.
2. Find the eigenvalues and the eigenfunctions, and check that the $k$-th eigenfunction has $k - 1$ zeros in $(0, 1)$.
3. Find the Prüfer angle $\theta(1, \lambda)$ of the solution with $y(0) = 0$, $y'(0) = 1$ for $\lambda > 0$, and check that it equals $\beta + (k - 1)\pi$ at $\lambda_k$.
:::

::: exercise exr:strm-sine-zeros {level=1}
1. Show with @thm:strm-separation that between two consecutive zeros of $\sin 3t$ lies exactly one zero of $\cos 3t$.
2. Show with @thm:strm-comparison that between two consecutive zeros of $\sin 3t$ lies a zero of each solution of $y'' + 10 y = 0$.
3. Show that no nonzero solution of $y'' + 8 y = 0$ has two zeros in an interval of length $1$.
:::

::: exercise exr:strm-rayleigh-parabola {level=1}
For $-y'' = \lambda y$ on $[0, 1]$ with $y(0) = y(1) = 0$:

1. Compute $R[t (1 - t)]$, and compare with $\lambda_1 = \pi^2$.
2. Compute $R[\min(t, 1 - t)]$.
3. Compute $R[t (1 - t)(1 + c t)]$ for $c = 1$. Why is it larger than for $c = 0$?
:::

::: exercise exr:strm-lagrange {level=2}
Let $L y = -((1 + t) y')' + t y$ on $[0, 1]$.

1. Compute $L y$ and $L z$ for $y = t$ and $z = t^2$, and check @eq:strm-green by computing both sides.
2. Show that the boundary term of @eq:strm-green vanishes for all $y$, $z$ with $y(0) = z(0) = 0$ and $y'(1) + y(1) = z'(1) + z(1) = 0$.
3. Find functions $y$ and $z$ with $y(0) = 0$ and $z'(0) = 0$ for which the boundary term at $0$ is not $0$. Why does this not contradict @prop:strm-lagrange?
:::

::: exercise exr:strm-expansion-one {level=2}
The eigenfunctions of @exr:strm-mixed, normalized, are $\varphi_k = \sqrt2 \sin\big( (k - \frac12) \pi t \big)$.

1. Compute the coefficients of $f = 1$ and show that $1 = \sum_{k \ge 1} \frac{2}{(k - \frac12)\pi} \sin\big( (k - \frac12)\pi t \big)$ in the norm of the integral.
2. Use Parseval's identity of @thm:strm-expansion to show $\sum_{k \ge 1} \frac{1}{(2k - 1)^2} = \frac{\pi^2}{8}$.
3. The function $1$ does not meet the condition at $0$. What does this mean for the convergence of the series at $t = 0$?
:::

::: exercise exr:strm-airy-zeros {level=2}
Consider $y'' + (1 + t) y = 0$ on $[0, 10]$, as in @fig:strm-interlace.

1. Show that consecutive zeros of a solution $y \ne 0$ have a distance between $\frac{\pi}{\sqrt{11}}$ and $\pi$.
2. Deduce that every solution $y \ne 0$ has at least $3$ and at most $11$ zeros in $[0, 10]$.
3. Split $[0, 10]$ into $[0, 5]$ and $[5, 10]$ and improve both bounds.
4. On a short interval near $t$ the zeros have the distance about $\pi / \sqrt{1 + t}$. Estimate the number of zeros in $(0, 10]$ by $\frac{1}{\pi} \int_0^{10} \sqrt{1 + t} \, dt$, and compare with the $7$ zeros of $u$ in @fig:strm-interlace.
:::

::: exercise exr:strm-pruefer-explicit {level=2}
For $-y'' = \lambda y$ on $[0, 1]$ with $y(0) = 0$ let $\theta(t, \lambda)$ be the Prüfer angle with $\theta(0) = 0$.

1. For $\lambda = \mu^2 > 0$ show that $\tan\theta = \frac{\tan \mu t}{\mu}$, and that $\theta(1, \lambda) = k\pi$ exactly when $\mu = k\pi$.
2. For $\lambda = -\nu^2 < 0$ show that $\tan\theta = \frac{\tanh \nu t}{\nu}$, and that $\theta(1, \lambda) \to 0$ as $\nu \to \infty$.
3. Check directly that $\theta(1, \lambda)$ increases with $\lambda$.
:::

::: exercise exr:strm-periodic {level=2}
Consider $-y'' = \lambda y$ on $[0, 2\pi]$ with $y(0) = y(2\pi)$ and $y'(0) = y'(2\pi)$.

1. Show that the boundary term of @eq:strm-green vanishes for two functions that meet these conditions, so that the eigenvalues are real and eigenfunctions for different eigenvalues are orthogonal.
2. Show that $\cos t$ and $\sin t$ are independent eigenfunctions for the same eigenvalue. Which step of the proof of @prop:strm-simple fails?
3. How many zeros in $(0, 2\pi)$ do the eigenfunctions for $\lambda = n^2$ have? Compare with @thm:strm-oscillation.
:::

::: exercise exr:strm-lower-bound {level=2}
Let $0 \le \alpha \le \frac{\pi}{2}$ and $\frac{\pi}{2} \le \beta \le \pi$ in @eq:strm-conditions.

1. Multiply $L y = \lambda w y$ by $y$, integrate by parts, and show that every eigenvalue satisfies $\lambda \ge \min_{[a, b]} q / w$.
2. Deduce that all eigenvalues are positive when $q \ge 0$ and the problem is not the Neumann problem with $q = 0$.
3. Show by an example that the bound fails for $\beta < \frac{\pi}{2}$: find a negative eigenvalue of $-y'' = \lambda y$ on $[0, 1]$ with $y(0) = 0$ and $y'(1) = 2 y(1)$.
:::

::: exercise exr:strm-compute {level=2 compute=true}
Program @alg:strm-pruefer-shoot with your own Runge-Kutta solver, or use the Go package `sturm`.

1. Compute the first five eigenvalues of $-((1 + t) y')' + t y = \lambda y$ on $[0, 1]$ with $y(0) = 0$ and $y'(1) + y(1) = 0$, the problem of @fig:strm-weyl.
2. For each of them, solve for the eigenfunction and count its zeros in $(0, 1)$.
3. Compute $\ell \sqrt{\lambda_k} / \pi - k$ for $k = 1, \dots, 5$ with $\ell = 2(\sqrt2 - 1)$.
4. Repeat part 1 with $n = 250, 500, 1000$ Runge-Kutta steps, and estimate how the error of $\lambda_5$ falls with $n$.
:::

::: exercise exr:strm-lean {level=2 lean=true}
The function $y = \sin(n \pi t)$ is an eigenfunction of $-y'' = \lambda y$ on $[0, 1]$ with Dirichlet conditions. Prove in Lean, with `HasDerivAt`, that its derivative is $n\pi \cos(n \pi t)$, that the derivative of $n\pi \cos(n\pi t)$ is $-(n\pi)^2 \sin(n\pi t)$, and that $\sin(n\pi \cdot 0) = \sin(n \pi \cdot 1) = 0$ for a natural number $n$.
:::

::: lean exr:strm-lean
:::

::: exercise exr:strm-picone {level=3}
Let $p_1 \ge p_2 > 0$ be of class $C^1$ and $Q_1 \le Q_2$ be continuous on $J$. Let $u \ne 0$ solve $(p_1 u')' + Q_1 u = 0$ with consecutive zeros $t_1 < t_2$, and let $v$ solve $(p_2 v')' + Q_2 v = 0$.

1. Where $v \ne 0$, prove the identity of Picone
$$ \Big( \frac{u}{v} \big( p_1 u' v - p_2 u v' \big) \Big)' = (Q_2 - Q_1) u^2 + (p_1 - p_2) u'^2 + p_2 \frac{(u' v - u v')^2}{v^2} . $$
2. Suppose that $v$ has no zero in $[t_1, t_2]$. Integrate the identity and show that $v$ is a multiple of $u$, which is false.
3. Deduce the theorem: $v$ has a zero in $[t_1, t_2]$. Which case of @thm:strm-comparison does this extend?
:::

::: exercise exr:strm-liouville {level=3}
Let $p$ and $w$ be of class $C^2$ with $p, w > 0$ on $[a, b]$. Let $s(t) = \int_a^t \sqrt{w / p} \, d\tau$, $\ell = s(b)$, $m = (p w)^{1/4}$, and $y(t) = u(s(t)) / m(t)$.

1. Show that $-(p y')' + q y = \lambda w y$ becomes $-u_{ss} + \tilde q \, u = \lambda u$ on $[0, \ell]$ with $\tilde q = \frac{q}{w} + \frac{1}{m} \frac{d^2 m}{d s^2}$, and that the Dirichlet conditions stay Dirichlet conditions.
2. Let $|\tilde q| \le C$. Use @lem:strm-angle-comparison with the constant coefficients $\lambda - C$ and $\lambda + C$ to show that for Dirichlet conditions
$$ \Big( \frac{k\pi}{\ell} \Big)^2 - C \le \lambda_k \le \Big( \frac{k\pi}{\ell} \Big)^2 + C . $$
3. Deduce @eq:strm-weyl, and check the bounds for the string of @ex:strm-euler, where $\tilde q$ is constant.
:::

::: exercise exr:strm-green-sum {level=3}
For $-y'' = \lambda y$ on $[0, 1]$ with Dirichlet conditions, the Green's function is the tent $G_0$ of @eq:bvp-green-tent, $w = 1$, $\lambda_k = (k\pi)^2$ and $\varphi_k = \sqrt2 \sin k\pi t$.

1. Check that $K \varphi_k = \varphi_k / \lambda_k$ by computing the integral.
2. The proof of @thm:strm-expansion uses $\sum_k \varphi_k(t)^2 / \lambda_k^2 \le \int_0^1 G_0(t, s)^2 \, ds$. Compute both sides at $t = \frac12$, using $\sum_{k \text{ odd}} k^{-4} = \frac{\pi^4}{96}$, and show that they are equal.
3. Explain the equality by Parseval's identity for the function $G_0(\frac12, \cdot)$.
:::

::: exercise exr:strm-interlace-modes {level=3}
Let $y_k$ and $y_{k + 1}$ be eigenfunctions of a regular problem with Dirichlet conditions.

1. Show with @thm:strm-comparison that between two consecutive zeros of $y_k$ in $[a, b]$ lies a zero of $y_{k + 1}$.
2. Use the zero counts of @thm:strm-oscillation to show that exactly one zero of $y_{k + 1}$ lies in each of the $k$ intervals between consecutive zeros of $y_k$, the ends included.
3. Check this for the zeros $2^{j/k} - 1$ of the modes @eq:strm-euler with $k = 2$ and $k = 3$.
:::

::: exercise exr:strm-sturm-paper {level=4 source=sturm1836}
In No. XII of his memoir [@sturm1836] Sturm compares two equations $\frac{d}{dx}\big( K' \frac{dV'}{dx} \big) + G' V' = 0$ and $\frac{d}{dx}\big( K'' \frac{dV''}{dx} \big) + G'' V'' = 0$ on $[x, X]$, with $G'' \ge G'$, $0 < K'' \le K'$, and the ratio $K'' \frac{dV''}{dx} / V''$ at the left end not larger than $K' \frac{dV'}{dx} / V'$.

1. Read the statement of the theorem in No. XII, and translate its first part. What does it say about the number of sign changes of $V''$ and $V'$, and about the zeros of the same rank?
2. Write the ratio condition with the Prüfer angles $\theta'$ and $\theta''$ of $V'$ and $V''$ at the left end, and show that it means $\theta''(x) \ge \theta'(x)$ when both angles lie in $(0, \pi)$.
3. Prove the first part with @lem:strm-angle-comparison.
4. In the second part Sturm lets $G$ and $K$ depend on a parameter $m$. Explain how this leads to @prop:strm-pruefer-monotone.
:::

::: exercise exr:strm-liouville-paper {level=4 source=liouville1836}
Liouville begins his memoir [@liouville1836] with the heat in a bar whose specific heat $g$, conductivity $k$ and emissivity $l$ vary along it.

1. Read Section I. Write his equation for the temperature and his conditions at the ends $x$ and $X$, and his equation for the functions $V$, in the notation of @def:strm-problem. Which of his letters are $p$, $q$, $w$ and $\lambda$?
2. Find the angles $\alpha$ and $\beta$ of his conditions, for $0 \le h, H \le \infty$. Use @exr:strm-lower-bound and its proof to show that the values of his parameter are positive when $l \ge 0$ is not $0$ everywhere.
3. In a footnote he says that the roots of his equation (C) for the parameter are all unequal, as Sturm proved. Which results of this chapter correspond to this?
4. Write the solution of his heat problem as a series in the $V$, with the coefficients given by the weighted inner product.
:::
