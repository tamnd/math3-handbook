---
title: Solutions
---

## Check yourself

::: answer chk:chf-why
1. $\mathbb{E}[e^{itX}] = \frac12 (1 + e^{it})$. At $t = \pi$ it is $\frac12 (1 - 1) = 0$, and at $t = 2\pi$ it is $\frac12 (1 + 1) = 1$.
2. $\mathbb{E}[Z] = \frac{1}{2\pi} \int_0^{2\pi} (\cos u + i \sin u) \, du = 0$, and $\mathbb{E}\lvert Z \rvert = 1$, since $\lvert e^{iU} \rvert = 1$. So the inequality of @lem:chf-modulus can be strict.
3. $\lvert e^{itX} \rvert = 1$, so the real and imaginary parts are bounded random variables, which are integrable. The real variable $e^{tX}$ is not bounded, and its mean can be infinite, as for the Cauchy law.
:::

::: answer chk:chf-definition
1. By part 4 of @prop:chf-basic, $X + 1$ has $e^{it} e^{2(e^{it} - 1)}$ and $3X$ has $e^{2(e^{3it} - 1)}$.
2. Yes for both. $\cos t = \frac12 e^{it} + \frac12 e^{-it}$ is the characteristic function of a fair sign $\pm 1$. And $\cos^2 t = \frac14 e^{-2it} + \frac12 + \frac14 e^{2it}$ is that of the law with the masses $\frac14$, $\frac12$, $\frac14$ at $-2$, $0$, $2$, the law of the sum of two independent fair signs.
3. By part 4 of @prop:chf-basic, $\varphi_{2X - 1}(t) = e^{-it} e^{-2t^2}$. At $t = \pi$ it is $-e^{-2\pi^2}$.
:::

::: answer chk:chf-inversion
1. The fair sign, with the masses $\frac12$ at $-1$ and at $1$: its characteristic function is $\cos t$, and by @thm:chf-uniqueness no other law has it.
2. No. $\lvert \varphi(t) \rvert = e^{\lambda(\cos t - 1)}$ has the period $2\pi$ and the value $1$ at each multiple of $2\pi$, so its integral over $\mathbb{R}$ is infinite. At $a = 0$, @prop:chf-atoms gives $\lim \frac{1}{2T} \int_{-T}^{T} \varphi = e^{-\lambda}$, the mass at $0$: each term $e^{itk}$ with $k \ne 0$ has a mean over $[-T, T]$ that tends to $0$.
3. No. @prop:chf-density gives a sufficient condition for a density, not a necessary one.
:::

::: answer chk:chf-moments
1. The Poisson law has a finite mgf, so all its moments are finite. With $\varphi(t) = e^{\lambda(e^{it} - 1)}$, $\varphi'(t) = i\lambda e^{it} \varphi(t)$, so $\varphi'(0) = i\lambda$ and $\mathbb{E} X = \lambda$. Then $\varphi''(t) = i\lambda \big( i e^{it} \varphi(t) + e^{it} \varphi'(t) \big)$, so $\varphi''(0) = i\lambda(i + i\lambda) = -\lambda(1 + \lambda)$, and $\mathbb{E} X^2 = \lambda + \lambda^2$.
2. At $x = 0.1$: $x^2/2 = 0.005$ and $2x = 0.2$, so the first bound is smaller. At $x = 8$: $x^2/2 = 32$ and $2x = 16$, so the second is smaller.
3. No. With a finite variance, @thm:chf-moments gives $\varphi(t) = 1 + imt - \frac12 \mathbb{E}[X^2] t^2 + o(t^2)$. Comparing with $1 - t^4$ gives $m = 0$ and $\mathbb{E} X^2 = 0$. Then $X = 0$ almost surely and $\varphi = 1$, which is not $1 - t^4$.
:::

::: answer chk:chf-levy
1. $\varphi_n(t) = \sin(nt)/(nt)$ for $t \ne 0$, which tends to $0$, and $\varphi_n(0) = 1$. The limit is not continuous at $0$. If $X_n$ converged in law to some $X$, part 1 of @thm:chf-levy-continuity would make this limit $\varphi_X$, which is continuous. So $X_n$ does not converge in law.
2. $\varphi_n(t) = e^{it/n} \to 1$ for each $t$. The limit is continuous: it is the characteristic function of the point mass at $0$, and $X_n \Rightarrow 0$.
3. The sets $\{ \lvert x \rvert > a \}$ decrease to the empty set as $a \to \infty$, so their measures tend to $0$ by the continuity of measures from above.
:::

::: answer chk:chf-mgf
1. $k! \le k^k$, so $e^{k^2/2}/k! \ge e^{k^2/2 - k \log k}$, and $k^2/2 - k \log k \to \infty$.
2. The proof needs $p = s/\lvert t \rvert > 1$. A bound on $\mathbb{E}[e^{tZ_n}]$ itself, with $p = 1$, does not give uniform integrability.
3. $h = 1$. For real $t$ with $\lvert t \rvert < 1$, $\frac{1}{1 - it} = \sum_k (it)^k$, and the terms do not tend to $0$ when $\lvert t \rvert \ge 1$. So the radius is $1 = h$.
:::

::: answer chk:chf-clt
1. In the definition $Y_k = (X_k - m)/\sigma$. If $\sigma = 0$, then $X_k = m$ almost surely and $S_n - nm = 0$, so the quotient is not defined.
2. $\varphi(t) = \cos t$, so $\varphi_n(t) = \cos(t/\sqrt{n})^n$. For $n > t^2$, write $\cos(t/\sqrt{n}) = 1 + c_n/n$ with $c_n = n(\cos(t/\sqrt{n}) - 1) = -t^2/2 + O(1/n)$. By @lem:clt-exp-limit, $\varphi_n(t) \to e^{-t^2/2}$.
3. The prediction is $e^{-1/2} \big(1 - e^{-1/2000}\big) \approx e^{-1/2}/2000 = 0.00030$. The table gives $0.60653 - 0.60623 = 0.00030$.
:::

::: answer chk:chf-vectors
1. No. $\varphi_{(X, X)}(s, t) = \mathbb{E} e^{i(s + t)X} = e^{-(s + t)^2/2}$, while $\varphi_X(s) \varphi_X(t) = e^{-(s^2 + t^2)/2}$. They differ when $st \ne 0$. This agrees with part 2 of @prop:chf-vector-uniqueness, since $X$ and $X$ are not independent.
2. With $t = (1, 1)$, the projection is $(1 + (-1)^n) Z$, which is $2Z$ for even $n$ and $0$ for odd $n$. The laws $N(0, 4)$ and the point mass at $0$ differ, so the projections do not converge in law, and by @thm:chf-cramer-wold neither do the vectors.
3. It is the mixture of @prop:chf-polya with $\nu = \frac12 \delta_1 + \frac12 \delta_3$, so it is a characteristic function. At $t = 2$ it is $\frac12 \cdot 0 + \frac12 \cdot \frac13 = \frac16$. The function $\cos t$ is the characteristic function of a fair sign, so it is positive definite by the proof of @prop:chf-bochner.
:::

## Exercises

::: solution exr:chf-die
1. $\varphi_X(t) = \frac16 \sum_{k=1}^{6} e^{ikt} = \frac{e^{it} (e^{6it} - 1)}{6 (e^{it} - 1)}$, a geometric sum.
2. $\varphi_X(\pi) = \frac16 \sum_{k=1}^{6} (-1)^k = 0$. $\varphi_X(2\pi) = 1$, since $X$ takes integer values and $e^{2\pi i k} = 1$ for each integer $k$.
3. $X$ is bounded, so $\mathbb{E} \lvert X \rvert < \infty$. $\varphi_X'(0) = \frac16 \sum_{k=1}^{6} ik = \frac{21}{6} i$, so $\mathbb{E} X = 3.5$.
:::

::: solution exr:chf-poisson-sum
1. By @prop:chf-sum, $\varphi_{X+Y}(t) = e^{\lambda(e^{it} - 1)} e^{\kappa(e^{it} - 1)} = e^{(\lambda + \kappa)(e^{it} - 1)}$. This is the characteristic function of the Poisson law with the mean $\lambda + \kappa$, so by @thm:chf-uniqueness, $X + Y$ has this law.
2. By part 2 of @prop:chf-basic, $\varphi_{-Y}(t) = e^{\kappa(e^{-it} - 1)}$, so $\varphi_{X - Y}(t) = e^{\lambda(e^{it} - 1) + \kappa(e^{-it} - 1)}$. If $\kappa > 0$, then $X - Y$ is not Poisson, since $\mathbb{P}(X - Y = -1) \ge \mathbb{P}(X = 0) \mathbb{P}(Y = 1) > 0$.
:::

::: solution exr:chf-conjugate
1. $X$ and $-X'$ are independent, so by @prop:chf-sum and part 2 of @prop:chf-basic, $\varphi_{X - X'}(t) = \varphi(t) \overline{\varphi(t)} = \lvert \varphi(t) \rvert^2$.
2. $\lvert 1 - p + p e^{it} \rvert^2 = (1 - p)^2 + p^2 + 2p(1 - p) \cos t = 1 - 2p(1 - p)(1 - \cos t)$. Directly, $X - X'$ takes the values $1$ and $-1$ with the probability $p(1 - p)$ each, and $0$ with the probability $p^2 + (1 - p)^2$. Its characteristic function $p^2 + (1 - p)^2 + 2p(1 - p) \cos t$ is the same.
:::

::: solution exr:chf-normal-series
1. By the series of the exponential, $e^{-t^2/2} = \sum_{k=0}^{\infty} \frac{(-1)^k t^{2k}}{2^k k!}$ for all real $t$.
2. The normal law has a finite mgf, so all its moments are finite, and by @thm:chf-moments, $\varphi^{(n)}(0) = i^n \mathbb{E} Z^n$. By @cor:ps-smooth, $\varphi^{(n)}(0)$ is $n!$ times the coefficient of $t^n$. So $\varphi^{(2k+1)}(0) = 0$ and $\varphi^{(2k)}(0) = (2k)! (-1)^k / (2^k k!)$. Since $i^{2k} = (-1)^k$, $\mathbb{E} Z^{2k} = (2k)!/(2^k k!)$, and $\mathbb{E} Z^{2k+1} = 0$. For $k = 1, 2, 3$: $2/2 = 1$, $24/8 = 3$ and $720/48 = 15$.
:::

::: solution exr:chf-symmetric
1. If $X$ and $-X$ have the same law, then $\varphi_X(t) = \varphi_{-X}(t) = \overline{\varphi_X(t)}$, so $\varphi_X(t)$ is real. Conversely, if $\varphi_X$ is real, then $\varphi_{-X} = \overline{\varphi_X} = \varphi_X$, and @thm:chf-uniqueness gives the same law. Then $\varphi_X(t)$ equals its real part $\mathbb{E}[\cos tX]$.
2. By part 1 the law must give the same mass $q$ to $-1$ and $1$, with $0 \le q \le \frac12$, and the mass $1 - 2q$ to $0$. Its characteristic function is $1 - 2q + 2q \cos t$.
:::

::: solution exr:chf-gamma
1. By @prop:chf-table each term has $\lambda/(\lambda - it)$, and @prop:chf-sum gives the $r$th power.
2. $X$ has a finite second moment, being a sum of $r$ variables with finite second moments. The usual rules of differentiation hold for complex functions of a real variable, applied to the real and imaginary parts. So $\varphi_X'(t) = ir\lambda^r (\lambda - it)^{-r-1}$ and $\varphi_X''(t) = i^2 r(r + 1) \lambda^r (\lambda - it)^{-r-2}$. At $t = 0$: $\varphi_X'(0) = ir/\lambda$ and $\varphi_X''(0) = -r(r + 1)/\lambda^2$. By @thm:chf-moments, $\mathbb{E} X = r/\lambda$ and $\mathbb{E} X^2 = r(r + 1)/\lambda^2$.
:::

::: solution exr:chf-cauchy-stable
1. By part 4 of @prop:chf-basic, $a_k X_k$ has the characteristic function $e^{-a_k \lvert t \rvert}$. By @prop:chf-sum the sum has $e^{-(a_1 + \cdots + a_n)\lvert t \rvert}$, which is the characteristic function of $(a_1 + \cdots + a_n) X_1$. Use @thm:chf-uniqueness.
2. Take $a_k = 1/n$, with the sum $1$. So the mean of $n$ values has the same law as one value, for every $n$. The running means of @ex:slaw-cauchy-means spread as much after $10\,000$ values as after one, and they do not settle.
:::

::: solution exr:chf-lattice
If $X \in a + \frac{2\pi}{t_0} \mathbb{Z}$ almost surely, then $t_0 X \in t_0 a + 2\pi \mathbb{Z}$, so $e^{it_0 X} = e^{it_0 a}$ almost surely and $\lvert \varphi_X(t_0) \rvert = 1$.

Conversely, let $\varphi_X(t_0) = e^{i\theta}$. Then $\mathbb{E}[e^{i(t_0 X - \theta)}] = e^{-i\theta} \varphi_X(t_0) = 1$, and the real part gives $\mathbb{E}[1 - \cos(t_0 X - \theta)] = 0$. The variable $1 - \cos(t_0 X - \theta)$ is at least $0$, so it is $0$ almost surely. Then $t_0 X - \theta \in 2\pi \mathbb{Z}$ almost surely, and $X \in a + \frac{2\pi}{t_0} \mathbb{Z}$ with $a = \theta / t_0$.
:::

::: solution exr:chf-not-cf
$g'(t) = -4t^3 e^{-t^4}$ and $g''(t) = (16 t^6 - 12 t^2) e^{-t^4}$, so $g''(0) = 0$. If $g = \varphi_X$, then by @exr:chf-second-derivative, $\mathbb{E} X^2 = -g''(0) = 0$. So $X = 0$ almost surely and $\varphi_X = 1$. But $g(1) = e^{-1} \ne 1$.
:::

::: solution exr:chf-atoms-sum
1. Let $X'$ be an independent copy of $X$. By @exr:chf-conjugate, $X - X'$ has the characteristic function $\lvert \varphi \rvert^2$. By @prop:chf-atoms at $a = 0$, the limit is $\mathbb{P}(X - X' = 0) = \mathbb{P}(X = X')$. By Tonelli's theorem (@thm:fub-tonelli) on the product law of $(X, X')$,
$$ \mathbb{P}(X = X') = \int \mu(\{x\}) \, d\mu(x) = \sum_a \mu(\{a\})^2 , $$
since $\mu(\{x\}) = 0$ off the countable set of atoms.
2. The sum of squares is $0$ if and only if there are no atoms. For the Bernoulli law, the mean of $1 - 2p(1 - p)(1 - \cos t)$ over $[-T, T]$ tends to $1 - 2p(1 - p) = p^2 + (1 - p)^2$, the sum of the squares of the two masses. For the standard normal law, $\lvert \varphi \rvert^2 = e^{-t^2}$ has the finite integral $\sqrt{\pi}$, so the limit is $0$.
:::

::: solution exr:chf-levy-uniform
1. $\lvert \varphi_n(t) - \varphi_n(s) \rvert \le \mathbb{E} \lvert e^{i(t - s)X_n} - 1 \rvert$, where $X_n$ has the law $\mu_n$. On $\{ \lvert X_n \rvert \le a \}$, $\lvert e^{iy} - 1 \rvert \le \lvert y \rvert$ (@prop:chf-taylor-bound with $n = 0$) gives at most $a \lvert t - s \rvert$. Elsewhere the difference is at most $2$.
2. Let $\varepsilon > 0$. The sequence $\mu_n$ is relatively compact, so it is tight by part 2 of @thm:wconv-prokhorov. Choose $a$ with $\mu_n(\{ \lvert x \rvert > a \}) \le \varepsilon$ for all $n$ and $\mu(\{ \lvert x \rvert > a \}) \le \varepsilon$. Choose a finite grid $s_1, \ldots, s_N$ of $[-K, K]$ with the spacing $\varepsilon / a$. For $t \in [-K, K]$ and its nearest grid point $s$, part 1 for $\varphi_n$ and for $\varphi$ gives
$$ \lvert \varphi_n(t) - \varphi(t) \rvert \le 3\varepsilon + \lvert \varphi_n(s) - \varphi(s) \rvert + 3\varepsilon \le 6\varepsilon + \max_j \lvert \varphi_n(s_j) - \varphi(s_j) \rvert . $$
The maximum over the finite grid tends to $0$ by part 1 of @thm:chf-levy-continuity. So $\sup_{[-K, K]} \lvert \varphi_n - \varphi \rvert \le 7\varepsilon$ for large $n$.
:::

::: solution exr:chf-mgf-moments
1. Fix $t_0$ and $y$ with $\lvert y \rvert < h$. By @prop:chf-taylor-bound with $x = yX$, $\big\lvert e^{iyX} - \sum_{k \le n} (iyX)^k / k! \big\rvert \le \lvert yX \rvert^{n+1}/(n + 1)!$. Multiply by $e^{it_0 X}$, which has the modulus $1$, and take the mean. By part 1 of @thm:chf-moments, $\mathbb{E}[(iX)^k e^{it_0 X}] = \varphi_X^{(k)}(t_0)$, so
$$ \Big\lvert \varphi_X(t_0 + y) - \sum_{k=0}^{n} \frac{\varphi_X^{(k)}(t_0)}{k!} y^k \Big\rvert \le \frac{\lvert y \rvert^{n+1} m_{n+1}}{(n + 1)!} \le C \Big( \frac{\lvert y \rvert}{h} \Big)^{n+1} \to 0 . $$
2. The moments of $Y$ satisfy a condition of the same form. For even $k$, $\mathbb{E} \lvert Y \rvert^k = \mathbb{E} X^k \le m_k$. For odd $k$, $\lvert y \rvert^k \le 1 + y^{k+1}$ gives $\mathbb{E} \lvert Y \rvert^k \le 1 + m_{k+1} \le 1 + C (k + 1)! \, h^{-k-1}$. Divided by $k!$ this is at most $C' (h/2)^{-k}$ for some $C'$, since $(k + 1) 2^{-k}$ is bounded. So part 1 holds for $X$ and for $Y$ with $h/2$ in place of $h$. Both have $\varphi^{(k)}(0) = i^k \mathbb{E} X^k$, so $\varphi_X = \varphi_Y$ on $(-h/2, h/2)$. The steps of the proof of @prop:chf-mgf-uniqueness extend the equality to $\mathbb{R}$, and @thm:chf-uniqueness finishes.
3. For the standard normal law, $m_{2j} = (2j)!/(2^j j!)$ and $m_{2j+1} = \sqrt{2/\pi} \, 2^j j!$. In both cases $m_k \le k!$, so $C = h = 1$ works. For the lognormal law, $m_k = e^{k^2/2}$, and $e^{k^2/2} h^k / k! \to \infty$ for every $h > 0$, as in @chk:chf-mgf. So no constants $C$ and $h$ exist.
:::

::: solution exr:chf-polya-general
1. Both sides are continuous, even and piecewise linear on $[0, \infty)$, with the corners at the points $s_j$, and both are $0$ on $[s_m, \infty)$. The function $\sum_j c_j (s_j - t)_+$ has, on $(s_{j-1}, s_j)$, the slope $-\sum_{l \ge j} c_l$. The slope of $g$ there is the same, since $g$ has the slope $0$ after $s_m$ and its slope increases by $c_l$ at each $s_l$. So the two functions are equal, and $c_j (s_j - t)_+ = c_j s_j (1 - t/s_j)_+$. At $t = 0$, $\sum_j c_j s_j = g(0) = 1$. The numbers $c_j$ are at least $0$ because $g$ is convex.
2. Linear interpolation of a convex nonincreasing function at increasing points gives nondecreasing slopes that are at most $0$. If $g(m) > 0$, then the last slope is negative: a slope $0$ on some interval would, by convexity, keep $g$ constant and positive after it, which contradicts $g(t) \to 0$. So the extension reaches $0$, and the final change of the slope to $0$ is an increase. Thus $g_m$ is as in part 1. For fixed $t \ge 0$ and $m$ large, $t$ lies between two grid points $k/m$ and $(k + 1)/m$ in $[0, m]$, and $g_m(t)$ lies between $g(k/m)$ and $g((k + 1)/m)$. Both tend to $g(t)$ by continuity.
3. By part 1 and part 3 of @prop:chf-polya, with $\nu = \sum_j c_j s_j \delta_{s_j}$, each $g_m$ is a characteristic function. They converge at each point to $g$, which is continuous at $0$. By @thm:chf-levy-continuity, $g$ is a characteristic function. For $g(t) = e^{-t^a}$ on $t > 0$, $g'(t) = -a t^{a-1} e^{-t^a} < 0$ and $g''(t) = a t^{a-2} e^{-t^a} (a t^a + 1 - a) \ge 0$ for $0 < a \le 1$. So $g$ is convex and decreasing, with the limit $0$.
:::

::: solution exr:chf-second-derivative
1. $\varphi(h) + \varphi(-h) = 2 \mathbb{E}[\cos hX]$, which gives the identity. Let $\psi(h) = \varphi(h) + \varphi(-h) - 2$, a real function with $\psi(0) = 0$ and $\psi'(h) = \varphi'(h) - \varphi'(-h)$ near $0$. Since
$$ \frac{\psi'(h)}{2h} = \frac12 \Big( \frac{\varphi'(h) - \varphi'(0)}{h} + \frac{\varphi'(-h) - \varphi'(0)}{-h} \Big) \to \varphi''(0) , $$
l'Hôpital's rule gives $\psi(h)/h^2 \to \varphi''(0)$.
2. The variables $2(1 - \cos hX)/h^2$ are at least $0$, and they tend to $X^2$ as $h \to 0$, since $1 - \cos y = y^2/2 + o(y^2)$. By Fatou's lemma along a sequence $h_n \to 0$, $\mathbb{E} X^2 \le \liminf \mathbb{E}[2(1 - \cos h_n X)/h_n^2] = -\varphi''(0)$. So $\mathbb{E} X^2 < \infty$, and @thm:chf-moments gives $\varphi''(0) = -\mathbb{E} X^2$.
:::

::: solution exr:chf-levy-1925
A guide to the reading. Lévy's book gives an inversion formula of the form of @thm:chf-inversion, with the half masses at the ends of the interval. His continuity theorem in this book asks for the convergence of the characteristic functions uniformly on each bounded interval, and concludes that the laws converge. Check the exact wording in the text. The form of @thm:chf-levy-continuity asks only for convergence at each point and continuity of the limit at $0$. It is stronger: a uniform limit of continuous functions on $[-K, K]$ is continuous, so his condition implies the one here. By @exr:chf-levy-uniform, the convergence is then uniform on bounded intervals anyway. Lévy proved the stronger form in later work.
:::

::: solution exr:chf-cramer-wold-1936
A guide to the reading. The paper proves that the laws of all the projections $\langle t, X \rangle$ fix a law on $\mathbb{R}^d$. It also proves that the convergence in law of all the projections gives the convergence in law of the vectors. The proof goes through the identity $\varphi_X(t) = \varphi_{\langle t, X \rangle}(1)$, as in the step from 2 to 3 of @thm:chf-cramer-wold, and a continuity theorem for characteristic functions on $\mathbb{R}^d$. The proof in this chapter replaces that continuity theorem by tightness of the coordinates and @thm:wconv-prokhorov, so only the uniqueness theorem in $\mathbb{R}^d$ is needed.
:::

::: solution exr:chf-three-uniforms
1. The density $f_3$ of $U_1 + U_2 + U_3$ is $f_3(x) = \int_{x-1}^{x} f_2(y) \, dy$, where $f_2$ is the triangle density. On $[0, 1]$, $f_3(x) = \int_0^x y \, dy = x^2/2$. On $[1, 2]$, $f_3(x) = \int_{x-1}^{1} y \, dy + \int_1^x (2 - y) \, dy = -x^2 + 3x - \frac32$. On $[2, 3]$, $f_3(x) = \int_{x-1}^{2} (2 - y) \, dy = (3 - x)^2/2$.
2. The Go program uses $20\,000$ trapezoid steps and $61$ points of $[-0.5, 3.5]$. The largest gaps are $0.00842$ for $T = 5$, $0.00099$ for $T = 20$ and $0.00002$ for $T = 100$. At $x = 0.5$, $1$ and $1.5$, $T = 100$ gives $0.125$, $0.5$ and $0.75$, the exact values.
3. $\lvert (e^{it} - 1)/(it) \rvert \le 2/\lvert t \rvert$, so $\lvert \varphi(t) \rvert \le 8/\lvert t \rvert^3$, and the cut costs at most $\frac{1}{2\pi} \cdot 2 \int_T^\infty 8 t^{-3} \, dt = \frac{4}{\pi T^2}$. This is $0.0509$, $0.0032$ and $0.00013$ for the three values of $T$, above the measured gaps. For two uniforms the gaps were $0.10449$, $0.03320$ and $0.00633$. The density of three uniforms is continuous with a continuous derivative, and its characteristic function falls like $1/t^3$ and not like $1/t^2$. A smoother density gives a faster fall and a smaller cut.
:::

::: solution exr:chf-lean
The two parts are `charFun_zero`, which gives `μ.real Set.univ`, simplified to $1$ by the simp lemma `probReal_univ`, and `norm_charFun_le_one`:

```lean
open MeasureTheory

example (μ : Measure ℝ) [IsProbabilityMeasure μ] (t : ℝ) :
    charFun μ 0 = 1 ∧ ‖charFun μ t‖ ≤ 1 :=
  ⟨by simp [charFun_zero], norm_charFun_le_one t⟩
```
:::
