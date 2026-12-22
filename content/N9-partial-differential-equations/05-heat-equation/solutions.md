---
title: Solutions
---

## Check yourself

::: answer chk:pht-opening
1. After $9$ hours. Three times the distance needs nine times the time.
2. For $u = x$ both sides are $0$. For $u = x^2 + 2t$ both sides are $2$. We have $x = t^{1/2} \cdot \frac{x}{\sqrt t}$, so $\alpha = -\frac12$, and $x^2 + 2t = t \big( \frac{x^2}{t} + 2 \big)$, so $\alpha = -1$.
3. $K_1(0) = (4\pi)^{-1/2} = 0.2821$. It falls by the factor $\sqrt{100} = 10$.
:::

::: answer chk:pht-cauchy
1. $u(x, t) = 3 + e^{-4t} \cos 2x$, by linearity and @ex:pht-gaussian.
2. Here $a = \frac18$, so for $0 < t < T_a = 2$.
3. The bound in @eq:pht-envelope has the factor $(4\pi\tau_0)^{-n/2}$, and $p(z, \frac1t)$ is bounded only for $\frac1t \le \frac{1}{\tau_0}$. As $t \to 0$ the kernel and its derivatives are not bounded.
4. $u(x, t) = \int_{-\infty}^x K_t(z) \, dz = \frac12 \big( 1 + \operatorname{erf}\big( \frac{x}{\sqrt{4t}} \big) \big)$. For fixed $x$ this tends to $\frac12$.
:::

::: answer chk:pht-duhamel
1. The start $e^{-s} \cos x$ at the time $s$ becomes $e^{-(t-s)} e^{-s} \cos x = e^{-t} \cos x$. So $u = t e^{-t} \cos x$. Check: $u_t = e^{-t} \cos x - u$ and $u_{xx} = -u$.
2. In Step 2 for the bounds of $h_{x_i}$ and $h_{x_i x_j}$, which allow differentiation under the integrals. In Step 3 for the integrable bound, and in Step 4 for the size of the piece that is cut off.
3. Only the first one, $h(x, t, t - \varepsilon) = 1$. Here $h = 1$ and $\Delta h = 0$.
:::

::: answer chk:pht-half-line
1. $\frac{x}{\sqrt{4kt}} = \frac{0.1}{\sqrt{4 \cdot 10^{-6} \cdot 10^4}} = 0.5$. The temperature is $20 \cdot 0.5205 = 10.4$ degrees.
2. To the square, $T_0^2$. Half the temperature gives a quarter of the age, $24$ million years.
3. The length is proportional to the square root of the period, and $35 \, \mathrm{m}$ is $10$ times $3.5 \, \mathrm{m}$. So the period is $100$ years.
:::

::: answer chk:pht-maximum
1. The maximum is $1$ at $(0, 0)$, on the bottom. The minimum is $-2$ at $(\pm 1, 1)$, on the sides.
2. Yes. For each $T' < T$ the theorem holds on $\overline{U_{T'}}$, so $u \le \max_{\Gamma_T} u$ for $t < T$. By continuity this holds at $t = T$ too.
3. Let $w = \frac{x(1-x)}{2}$. Then $w_t = 0 = w_{xx} + 1$, and $w \ge 0 = u$ on $\Gamma_T$. Part 3 of @cor:pht-uniqueness-bounded gives $u \le w$.
:::

::: answer chk:pht-growth
1. Let $\sigma = S - t$, so $\Phi_S = \sigma^{-1/2} e^{x^2/(4\sigma)}$. Then $\partial_t \Phi_S = \big( \frac{1}{2\sigma} + \frac{x^2}{4\sigma^2} \big) \Phi_S$. Also $\partial_x \Phi_S = \frac{x}{2\sigma} \Phi_S$, and $\partial_x^2 \Phi_S = \big( \frac{1}{2\sigma} + \frac{x^2}{4\sigma^2} \big) \Phi_S$.
2. The bound from below, $u \ge -Ae^{a|x|^2}$, which is the bound from above for $-u$. It holds because $u$ is bounded.
3. Yes. Choose $a > 0$ with $4aT < 1$. There is a number $A$ with $|x| \le Ae^{ax^2}$ for all $x$. So both $u$ and the data satisfy the bounds, and @cor:pht-well-posed applies.
:::

::: answer chk:pht-tychonoff
1. Here $\varphi' = 2t$, $\varphi'' = 2$ and the later derivatives are $0$. So $u = t^2 + tx^2 + \frac{x^4}{12}$, and $u_t = 2t + x^2 = u_{xx}$.
2. For the uniform convergence in Step 1 near $t = 0$. The first bound with $\frac8t$ in it gives uniform convergence only for $t \ge \tau_0 > 0$, and then we would know nothing about the derivatives at $t = 0$.
3. All terms of $u_x$ have odd powers of $x$, so $v(0, t) = 0$. But $v$ is not $0$. Otherwise $u(x, t) = \varphi(t)$ for all $x$, and then $u_{xx} = 0$ is not $u_t = \varphi'(t)$.
:::

::: answer chk:pht-smoothing
1. For $|x|$ no, since it is not analytic at $0$ (@prop:pht-interior). For $x^2$ yes: $u = x^2 + 2(t - 1)$.
2. There $\zeta = 1$ on an open set, so $\zeta_s$, $\nabla\zeta$ and $\Delta\zeta$ are $0$.
3. It is $\varepsilon e^{100 \cdot 0.1} = \varepsilon e^{10}$, about $22000 \, \varepsilon$.
:::

::: answer chk:pht-schemes
1. For $\tau \le 5 \cdot 10^{-5}$. So it needs at least $20000$ steps.
2. For $\lambda = \frac12$ the values are $0, \frac12, 0, \frac12, 0$. For $\lambda = 1$ they are $0, 1, -1, 1, 0$. The second result has a value below $0$.
3. If the largest $W_i$ is at an end, it is $0$, which gives the $0$ in the first bound of @eq:pht-implicit-maximum. For the error it is used that $E_0^k = E_N^k = 0$.
:::

::: answer chk:pht-p4-link
1. $\int_{-1}^1 K_{1/2}(x) \, dx = \operatorname{erf}\big( \frac{1}{\sqrt2} \big) = 0.683$.
2. $u(x, t) = \mathbb{E} \, g(x + B_t) = (K_{t/2} * g)(x)$.
3. It is $(K_{t/2} * \cos)(0) = e^{-t/2}$.
:::

## Exercises

::: solution exr:pht-kernel-solves
Both are $\big( \frac{x^2}{4t^2} - \frac{1}{2t} \big) K_t(x)$. For the second one, $\partial_x K_t = -\frac{x}{2t} K_t$, and one more derivative gives $-\frac{1}{2t} K_t + \frac{x^2}{4t^2} K_t$. The temperature rises where $x^2 > 2t$, outside the root of the mean square distance, and it falls inside.
:::

::: solution exr:pht-polynomial
They are $x^2 + 2t$, $x^3 + 6xt$ and $x^4 + 12x^2 t + 12t^2$. For the last one $u_t = 12x^2 + 24t = u_{xx}$. Let $T > 0$ and choose $a > 0$ with $4aT < 1$. A polynomial $q$ satisfies $|q(x, t)| \le Be^{ax^2}$ for all $x$ and $0 \le t \le T$, with a number $B$. So the data satisfy the hypothesis of the corollary, and $q$ lies in $\mathcal{E}_T$, where the solution is unique. This holds for every $T$.
:::

::: solution exr:pht-gaussian-width
With $c = -1$ and $n = 3$, $u = (1 + 4t)^{-3/2} e^{-|x|^2/(1 + 4t)}$. The largest value is $(1 + 4t)^{-3/2} = \frac18$ for $1 + 4t = 4$, so at $t = \frac34$. The integral of $e^{-|x|^2/q}$ over $\mathbb{R}^3$ is $(\pi q)^{3/2}$, so the integral of $u$ is $\pi^{3/2}$ at all times.
:::

::: solution exr:pht-half-time
We need $\frac{1}{2\sqrt t} = 0.47694$, so $t = \frac{1}{4 \cdot 0.47694^2} = 1.099$. For the layer $|x| < b$ the function $u(bx, b^2 t)$ is the solution of the first problem, so the time is $1.099 \, b^2$.
:::

::: solution exr:pht-semigroup
We have
$$ -\frac{|x - y|^2}{4s} - \frac{|y|^2}{4t} = -\frac{s + t}{4st} \Big| y - \frac{t}{s + t} x \Big|^2 - \frac{|x|^2}{4(s + t)} . $$
Indeed, the terms with $|y|^2$ and $x \cdot y$ agree, and for $|x|^2$ we need $\frac{1}{4s} = \frac{t}{4s(s + t)} + \frac{1}{4(s + t)}$, which is true. The integral over $y$ of the first exponential is $\big( \frac{4\pi st}{s + t} \big)^{n/2}$. Together with the factors $(4\pi s)^{-n/2} (4\pi t)^{-n/2}$ this gives $(4\pi(s + t))^{-n/2}$. So the convolution is $K_{s+t}(x)$.
:::

::: solution exr:pht-decay
1. $K_t(z) \le (4\pi t)^{-n/2}$ for all $z$, and $|u| \le \int K_t(x - y) |g(y)| \, dy$.
2. The function $K_t(x - y) g(y)$ is integrable over $\mathbb{R}^n \times \mathbb{R}^n$ by @thm:fub-tonelli, since $\iint K_t(x - y) |g(y)| \, dx \, dy = \int |g|$. So @thm:fub-fubini gives $\int u \, dx = \int g(y) \int K_t(x - y) \, dx \, dy = m$.
3. Let $\phi(z) = e^{-|z|^2/4}$. Its gradient has the length $\frac{|z|}{2} \phi(z) \le 1$, so $|\phi(z) - \phi(z')| \le |z - z'|$ by the mean value theorem. Also $|\phi(z) - \phi(z')| \le 1$. Since $t^{n/2} K_t(z) = (4\pi)^{-n/2} \phi(z/\sqrt t)$,
$$ t^{n/2} |u(x, t) - mK_t(x)| \le (4\pi)^{-n/2} \int_{\mathbb{R}^n} \min\Big( 1, \frac{|y|}{\sqrt t} \Big) |g(y)| \, dy . $$
The right side does not depend on $x$. Its integrand is at most $|g|$ and tends to $0$ as $t \to \infty$ for each $y$. By @thm:mct-dominated the integral tends to $0$.
:::

::: solution exr:pht-reaction
1. Let $v = e^{-ct} u$. Then $v_t = e^{-ct}(u_t - cu) = v_{xx}$ and $v(\cdot, 0) = g$. So $u = e^{ct} (K_t * g)$ is a solution, and it is the only one in $\mathcal{E}_T$, because $v$ is.
2. The function solves the equation if $\mu = c - \frac{\pi^2}{L^2}$. It grows if and only if $L > \frac{\pi}{\sqrt c}$. In a shorter interval more bacteria leave through the ends than are born.
:::

::: solution exr:pht-drift
If $v_t = v_{xx}$ and $u(x, t) = v(x + bt, t)$, then $u_t = bv_x + v_t = bu_x + u_{xx}$. So $u(x, t) = (K_t * g)(x + bt)$. For $g = e^{-x^2}$ we get $u = (1 + 4t)^{-1/2} e^{-(x + bt)^2/(1 + 4t)}$, with the largest value at $x = -bt$. The bump is carried with the velocity $-b$ and spreads at the same time.
:::

::: solution exr:pht-odd
1. Substitute $y \to -y$ in $u(-x, t) = \int K_t(-x - y) g(y) \, dy$, and use that $K_t$ is even. The result is $\int K_t(x - y) g(-y) \, dy$, which is $-u(x, t)$ or $u(x, t)$.
2. For $g$ on $(0, \infty)$, bounded and measurable, let $u(x, t) = \int_0^\infty (K_t(x - y) + K_t(x + y)) g(y) \, dy$. This is $K_t * \tilde g$ with the even extension $\tilde g$, so @thm:pht-cauchy gives the equation and the limit $g(x_0)$ at the points $x_0 > 0$ where $g$ is continuous. By part 1 and smoothness, $u(\cdot, t)$ is an even smooth function, so $u_x(0, t) = 0$.
3. The even extension is the hot layer. So $u(0, t) = \operatorname{erf}\big( \frac{1}{2\sqrt t} \big)$.
:::

::: solution exr:pht-explicit
1. Let $\lambda \le \frac12$, and let all $U_j^k$ lie in $[a, b]$ with $a \le 0 \le b$. For $0 < j < N$ the value $U_j^{k+1}$ is a mean of three of them with weights $\ge 0$ and the sum $1$, so it lies in $[a, b]$ too, and so do the two end values $0$. Induction gives part 1. In the same way $\max_j |E_j^{k+1}| \le \max_j |E_j^k| + r$, and induction gives the bound with $kr$.
2. Let $u_j^k = u(jh, t_k)$. Taylor's formula in $t$ gives $\frac{u_j^{k+1} - u_j^k}{\tau} = u_t(jh, t_k) + \frac\tau2 u_{tt}(jh, \xi)$ with a time $\xi$ between $t_k$ and $t_{k+1}$. Taylor's formula in $x$ up to the order $4$, for $u_{j+1}^k$ and $u_{j-1}^k$, gives a second difference that differs from $u_{xx}(jh, t_k)$ by at most $\frac{h^2}{12} M$. Since $u_t = u_{xx}$ (at $t = 0$ by continuity),
$$ u_j^{k+1} = \lambda u_{j-1}^k + (1 - 2\lambda) u_j^k + \lambda u_{j+1}^k + \tau\varrho_j^k , \qquad |\varrho_j^k| \le M \Big( \frac\tau2 + \frac{h^2}{12} \Big) . $$
The error $E_j^k = U_j^k - u_j^k$ is $0$ at the ends and for $k = 0$. So step 1 with $r = \tau M \big( \frac\tau2 + \frac{h^2}{12} \big)$ gives the bound, since $k\tau = t_k$.
3. If $U_j^k = q(-1)^j$, then $U_j^{k+1} = q(-1)^j(-\lambda + 1 - 2\lambda - \lambda) = (1 - 4\lambda) q (-1)^j$. For $\lambda > \frac12$ we have $1 - 4\lambda < -1$, so the powers are unbounded.
:::

::: solution exr:pht-ancient
Let $|u| \le M$.

1. Fix $t \le 0$ and $\tau > 0$. The function $(x, s) \mapsto u(x, t - \tau + s)$ for $0 \le s \le \tau$ is a bounded solution with the start $u(\cdot, t - \tau)$, and $K_s * u(\cdot, t - \tau)$ is another one. By @thm:pht-growth for the difference and its negative they are equal. Take $s = \tau$.
2. For real $x, x'$ we have
$$ |u(x, t) - u(x', t)| \le M \int_{\mathbb{R}} |K_\tau(x - y) - K_\tau(x' - y)| \, dy \le M |x - x'| \int_{\mathbb{R}} |K_\tau'(z)| \, dz = \frac{M|x - x'|}{\sqrt{\pi\tau}} . $$
For the second step write the difference as an integral of $K_\tau'$ and exchange the integrals. The last step is @eq:pht-kernel-gradient. Now $\tau \to \infty$, and the left side does not depend on $\tau$. So $u(\cdot, t)$ is constant for each $t$. Then $u_t = u_{xx} = 0$, and $u$ is constant.
3. $u = e^{x + t}$.
:::

::: solution exr:pht-periodic
Cut the integral over $\mathbb{R}$ into integrals over intervals of the length $1$. Since $g$ has the period $1$,
$$ u(x, t) = \sum_{j \in \mathbb{Z}} \int_0^1 K_t(x - y + j) g(y) \, dy = \int_0^1 P(x - y) g(y) \, dy , \qquad P(z) = \sum_{j \in \mathbb{Z}} K_t(z + j) . $$
Now $\int_{\mathbb{R}} K_t = \sum_j \int_0^1 K_t(z + j + s) \, ds$. The difference $|K_t(z + j) - K_t(z + j + s)|$ is at most $\int_{z+j}^{z+j+1} |K_t'|$ for $0 \le s \le 1$. We sum over $j$:
$$ |P(z) - 1| \le \int_{\mathbb{R}} |K_t'| = 2K_t(0) = \frac{1}{\sqrt{\pi t}} . $$
So $|u - m| = \big| \int_0^1 (P(x - y) - 1) g(y) \, dy \big| \le \frac{1}{\sqrt{\pi t}} \max |g|$.

The bound is not sharp. The function $u(\cdot, s) - m$ is periodic with the mean $0$. If we start from it, the bound says that after the time $\frac4\pi$ its maximum is at most half as large. We repeat this, and find that $\max |u(\cdot, t) - m|$ decays exponentially. The start $\cos 2\pi x$ gives the true rate $e^{-4\pi^2 t}$.
:::

::: solution exr:pht-mean-value
1. Put $\sigma = -s$. The condition $(4\pi\sigma)^{-n/2} e^{-|y|^2/(4\sigma)} > r^{-n}$ means $|y|^2 < 2n\sigma \log\frac{r^2}{4\pi\sigma}$. So $E(r)$ is not empty only for $0 < \sigma < \frac{r^2}{4\pi}$, and its slice at the time $-\sigma$ is a ball with the radius $\rho(\sigma)$, where $\rho(\sigma)^2 = 2n\sigma \log\frac{r^2}{4\pi\sigma} \to 0$ as $\sigma \to 0$. For small $r$ the closure of $E(r)$ lies where $u$ is smooth.
2. Since $K_t$ solves the heat equation, $k_s = -\Delta k$. So $w_s + \Delta w = \frac{k_s}{k} + \frac{\Delta k}{k} - \frac{|\nabla k|^2}{k^2} = -|\nabla w|^2$. From $w = -\frac n2 \log(4\pi\sigma) - \frac{|y|^2}{4\sigma}$ we get $\nabla w = -\frac{y}{2\sigma}$.
3. The function $\psi$ is positive in $E(r)$ and $0$ on the edge of each slice, and $\nabla\psi = \nabla w$, $\psi_s = w_s$. In each slice we integrate by parts, first with $\psi$ and then with $\frac{\psi^2}{2}$:
$$ \int u |\nabla w|^2 \, dy = -\int \psi (\nabla u \cdot \nabla w + u \Delta w) \, dy = \int \Big( \frac{\psi^2}{2} \Delta u + u \psi w_s + u \psi |\nabla w|^2 \Big) \, dy . $$
Here we used $-\int \psi \nabla\psi \cdot \nabla u = \int \frac{\psi^2}{2} \Delta u$ and part 2. Now $u\psi w_s = u \big( \frac{\psi^2}{2} \big)_s$. We integrate over $s < -\varepsilon$, and by parts in $s$ with $\frac{\psi^2}{2}$ extended by $0$ outside $E(r)$, which has a continuous derivative. The result is $-\iint u_s \frac{\psi^2}{2}$ plus the term $\int u \frac{\psi^2}{2} \, dy$ at $s = -\varepsilon$. There $\psi \le \frac n2 \log\frac{r^2}{4\pi\varepsilon}$, and the volume of the slice is a constant times $\big( \varepsilon \log\frac{r^2}{4\pi\varepsilon} \big)^{n/2}$, so this term tends to $0$. Since $u_s = \Delta u$, the terms with $\frac{\psi^2}{2}$ cancel. All integrals converge: on the slice $|\nabla w|^2 \le \frac{n}{2\sigma} \log\frac{r^2}{4\pi\sigma}$, so its integral is at most a power of the logarithm times $\sigma^{n/2 - 1}$.
4. Let $\psi_+ = \max(\psi, 0)$. By part 3, $I(r) = \iint u |\nabla w|^2 \psi_+ \, dy \, ds$ over all $(y, s)$ with $s < 0$. As a function of $r$, $\psi_+$ is $0$ or $w + n\log r$, with the derivative $0$ or $\frac nr$, except on the set $\psi = 0$, which has the measure $0$. By dominated convergence $I'(r) = \frac nr \iint_{E(r)} u |\nabla w|^2 = \frac nr I(r)$. So $r^{-n} I(r)$ is constant.

It remains to let $r \to 0$. Let $c$ be the value of $r^{-n} I(r)$ for $u = 1$. Since $E(r)$ shrinks to the origin and $u$ is continuous there, $r^{-n} I(r) \to c \, u(0, 0)$, and so $r^{-n} I(r) = c \, u(0, 0)$ for all small $r$. For $c$ we use $\int_{|y| < \rho} |y|^2 \, dy = \frac{n\omega_n}{n + 2} \rho^{n+2}$ and the variable $l = \log\frac{r^2}{4\pi\sigma}$, with $\rho^2 = 2n\sigma l$ and $d\sigma = -\sigma \, dl$:
$$ c = r^{-n} \int \frac{1}{4\sigma^2} \, \frac{n\omega_n}{n + 2} (2n\sigma l)^{n/2 + 1} \, d\sigma = \frac{n\omega_n (2n)^{n/2+1}}{4(n + 2)(4\pi)^{n/2}} \int_0^\infty l^{n/2+1} e^{-nl/2} \, dl . $$
The last integral is $\big( \frac2n \big)^{n/2+2} \Gamma\big( \frac n2 + 2 \big)$, and $\Gamma\big( \frac n2 + 2 \big) = \frac{n + 2}{2} \Gamma\big( \frac n2 + 1 \big)$. So $c = \pi^{-n/2} \omega_n \Gamma\big( \frac n2 + 1 \big) = 1$. As $|\nabla w|^2 = \frac{|y|^2}{4s^2}$, this is @eq:pht-mean-value.
:::

::: solution exr:pht-slow
1. Substitute $\sqrt t \, y$ for $y$ in $\int K_t(y) g(y) \, dy$. Since $\sqrt t \, K_t(\sqrt t \, y) = K_1(y)$, this is the claim.
2. Let $y \ne 0$, and let $p = \sqrt{\log(1 + ty^2)}$ and $q = \sqrt{\log(1 + t)}$. Then
$$ p - q = \frac{1}{p + q} \log\frac{1 + ty^2}{1 + t} \to 0 \qquad (t \to \infty) , $$
since the logarithm tends to $\log y^2$ and $p + q \to \infty$. So $g(\sqrt t \, y) - g(\sqrt t) \to 0$ for each $y \ne 0$. The integrand $K_1(y) \big( g(\sqrt t \, y) - g(\sqrt t) \big)$ is at most $2K_1(y)$, so @thm:mct-dominated gives $u(0, t) - g(\sqrt t) \to 0$. The number $q$ grows to $\infty$ continuously, so $g(\sqrt t) = \cos q$ takes the values $1$ and $-1$ at arbitrarily large times. Hence $u(0, t)$ comes near to $1$ and to $-1$ again and again.
3. The data are neither integrable nor periodic. At the time $t$ the solution is a mean of $g$ over a distance of about $\sqrt t$, and these means have no limit.
:::

::: solution exr:pht-widder
1. Fix $t$, and let $S \le T - t$. Let $\chi$ be continuous with $0 \le \chi \le 1$, $\chi = 1$ for $|y| \le R$ and $\chi = 0$ for $|y| \ge R + 1$. Let $v(x, s) = \int K_s(x - y) \chi(y) u(y, t) \, dy$. The data $\chi u(\cdot, t)$ are continuous and at most some $M$, so $v$ is a solution, continuous for $s \ge 0$. For $|x| \ge r > R + 1$ and $0 < s \le S$, part 2 of @prop:pht-kernel gives $v(x, s) \le M \int_{|z| \ge r - R - 1} K_s(z) \, dz \le \frac{2SM}{(r - R - 1)^2}$. For large $r$ this is at most a given $\varepsilon > 0$. On the cylinder over $(-r, r)$ the solution $v - \varepsilon$ is at most $u(x, t + s)$ on the parabolic boundary: at $s = 0$ since $\chi \le 1$, and at $|x| = r$ since $u \ge 0$. By @thm:pht-maximum this holds inside. Let $r \to \infty$ and $\varepsilon \to 0$. So $v \le u(\cdot, t + \cdot)$. Let $R \to \infty$. By monotone convergence the claim follows.
2. Let $g = u(\cdot, 0)$. By part 1, $\int K_T(y) g(y) \, dy \le u(0, T)$ is finite, so $G(y) = g(y) e^{-y^2/(4T)}$ is integrable. The proof of @thm:pht-cauchy works with $a = \frac{1}{4T}$ and the bound $g = G e^{ay^2}$, where the integrable function $G$ takes the place of the constant $A$. In Step 1 the integrand gets the factor $G(y)$. In Step 3 the bound for $|z| > \delta$ and $|x| \le R$ is
$$ K_t(z) \, e^{|x - z|^2/(4T)} \le e^{R^2/(2T)} \, (4\pi t)^{-1/2} \, e^{-\delta^2/(8t)} \qquad \Big( t \le \frac T4 \Big) , $$
which tends to $0$. So $K_t * g$ is a solution for $0 < t < T$, continuous for $t \ge 0$ with the start $g$. By part 1 it is at most $u$. So the difference is a solution $\ge 0$ on $[0, T)$ with the start $0$.
3. The function $u$ is continuous, so $w$ has the continuous derivative $w_t = u$. For $\varepsilon > 0$ let $w_\varepsilon(x, t) = \int_\varepsilon^t u \, ds$. We may differentiate under the integral, so $\partial_x^2 w_\varepsilon = \int_\varepsilon^t u_s \, ds = u(x, t) - u(x, \varepsilon)$. Hence with numbers $\alpha_\varepsilon, \beta_\varepsilon$
$$ w_\varepsilon(x, t) = \alpha_\varepsilon + \beta_\varepsilon x + \int_0^x (x - y) \big( u(y, t) - u(y, \varepsilon) \big) \, dy . $$
Let $\varepsilon \to 0$. The left side tends to $w$, and $u(y, \varepsilon) \to 0$ uniformly on bounded sets. So $\alpha_\varepsilon$ and $\beta_\varepsilon$ converge too, and $w = \alpha + \beta x + \int_0^x (x - y) u(y, t) \, dy$. So $w_{xx} = u = w_t \ge 0$, and $w$ is convex in $x$.
4. By convexity $w(x, t) \le \frac12 \big( w(x + z, t) + w(x - z, t) \big)$. The mean over $0 \le z \le 1$ gives $w(x, t) \le \frac12 \int_{x-1}^{x+1} w(y, t) \, dy$. On this interval $K_s(y) \ge (4\pi s)^{-1/2} e^{-(|x| + 1)^2/(4s)}$. The function $w$ satisfies the hypotheses of part 1, so for $t \le T - s$
$$ w(x, t) \le \sqrt{\pi s} \, e^{(|x| + 1)^2/(4s)} \int_{\mathbb{R}} K_s(y) w(y, t) \, dy \le \sqrt{\pi s} \, e^{(|x| + 1)^2/(4s)} \, w(0, T) . $$
Since $(|x| + 1)^2 \le 2x^2 + 2$, this is a bound of the form @eq:pht-growth-solution. By @thm:pht-growth, $w \le 0$ on $[0, T - s]$. So $w = 0$ and $u = w_t = 0$ there. The number $s > 0$ was arbitrary, and $u$ is continuous, so $u = 0$ on $[0, T]$. In part 2 the interval was $[0, T)$. We use the result on $[0, T']$ for each $T' < T$.
5. It takes negative values in $\mathbb{R} \times (0, T]$ for each $T > 0$, however small.
:::

::: solution exr:pht-tychonoff-1935
1. On $\operatorname{Re} z > 0$ the function $z^{-p}$ is holomorphic with the main branch of the logarithm. The function $(1 + w)^{-p}$ is continuous at $w = 0$ with the value $1$, so there is a $\theta \in (0, 1)$ with $\operatorname{Re} (1 + w)^{-p} \ge \frac12$ for $|w| \le \theta$. On the circle $|z - t| = \theta t$ we have $z = t(1 + w)$ and $|e^{-1/z^p}| \le e^{-1/(2t^p)}$. Cauchy's estimate (@thm:cif-estimates) gives the claim.
2. Put $s = \frac1t$. The maximum of $s^k e^{-s^p/2}$ is at $s^p = \frac{2k}{p}$, so $|\varphi_p^{(k)}| \le k! \, C_1^k \, k^{k/p}$ with a constant $C_1$. This also holds at $t \le 0$, where all derivatives are $0$. The bounds of the terms in Step 1 of the proof of @thm:pht-tychonoff now have ratios of the size of $k^{1 + 1/p}/k^2$. They tend to $0$ because $p > 1$. So the series converges as before. As in part 3 there, $|u| \le \exp\big( \frac{x^2 s}{\theta} - \frac{s^p}{2} \big)$. For $x \ne 0$ put $s = |x|^{2/(p-1)} \sigma$. The exponent is $|x|^{2p/(p-1)} \big( \frac\sigma\theta - \frac{\sigma^p}{2} \big)$, and the bracket has a finite maximum $C$ over $\sigma > 0$.
3. Take $p \ge 1 + \frac2\varepsilon$. Then $\frac{2p}{p-1} = 2 + \frac{2}{p-1} \le 2 + \varepsilon$. Since $|x|^q \le 1 + |x|^{2+\varepsilon}$ for $q \le 2 + \varepsilon$, the solution of part 2 lies in the class, and so does $0$. Both have the start $0$.
4. Repeat Step 1 of the proof of @thm:pht-growth on the interval $U = (0, r)$ in place of the ball, with $v = u - \mu\Phi_S$. On the bottom and at $x = 0$ we have $v \le 0$, and at $x = r$ we have $v \le 0$ for large $r$. So $v \le 0$, and $\mu \to 0$ gives $u \le 0$ for $t \le \frac{1}{8a}$. The same holds for $-u$. Then go on in steps.
:::

::: solution exr:pht-orders
1. The sine coefficients of $x(1 - x)$ are $\frac{8}{(m\pi)^3}$ for odd $m$ and $0$ for even $m$. The largest errors at the grid points are these.

| $N$ | explicit, $\lambda = 0.4$ | explicit, $\lambda = \frac16$ | implicit, $\lambda = 0.4$ | implicit, $\tau = h$ |
|---|---|---|---|---|
| $16$ | $4.19 \cdot 10^{-4}$ | $2.11 \cdot 10^{-7}$ | $1.01 \cdot 10^{-3}$ | $2.36 \cdot 10^{-2}$ |
| $32$ | $1.04 \cdot 10^{-4}$ | $1.32 \cdot 10^{-8}$ | $2.53 \cdot 10^{-4}$ | $1.29 \cdot 10^{-2}$ |
| $64$ | $2.61 \cdot 10^{-5}$ | $8.22 \cdot 10^{-10}$ | $6.33 \cdot 10^{-5}$ | $6.79 \cdot 10^{-3}$ |
| $128$ | $6.51 \cdot 10^{-6}$ | $5.14 \cdot 10^{-11}$ | $1.58 \cdot 10^{-5}$ | $3.48 \cdot 10^{-3}$ |

The logarithms to the base $2$ of the quotients give the orders $2$, $4$, $2$ and, slowly, $1$.

2. The coefficients are now $\frac{2}{m\pi} \big( \cos \frac{m\pi}{4} - \cos \frac{3m\pi}{4} \big)$. With the value $1$ at the jumps the error for $\lambda = 0.4$ is $2.33 \cdot 10^{-2}$ for $N = 16$ and $3.18 \cdot 10^{-3}$ for $N = 128$, and the order is only $1$. The start on the grid is a block that is too wide by about $h$. With the value $\frac12$ there the errors are $2.30 \cdot 10^{-3}$ and $3.59 \cdot 10^{-5}$, and the order is $2$ again. For $\lambda = \frac16$ the order is also $1$ or $2$, and no longer $4$. The program is right, but the data on the grid are not exact enough. The test `TestOrdersAtJump` of the package repeats part 2.
:::

::: solution exr:pht-lean-mass
Mathlib states `integral_gaussian b : ∫ x : ℝ, Real.exp (-b * x ^ 2) = √(π / b)`. We use it with $b = \frac{1}{4t}$ and take the constant factor out of the integral.

```lean
import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral

open Real MeasureTheory

theorem heat_kernel_mass {t : ℝ} (ht : 0 < t) :
    ∫ x : ℝ, (√(4 * π * t))⁻¹ * exp (-(1 / (4 * t)) * x ^ 2) = 1 := by
  rw [integral_const_mul, integral_gaussian]
  have h : π / (1 / (4 * t)) = 4 * π * t := by field_simp
  rw [h]
  exact inv_mul_cancel₀ (by positivity)
```

On paper this is the substitution $x = \sqrt{4t} \, z$ in part 2 of @prop:pht-kernel.
:::
