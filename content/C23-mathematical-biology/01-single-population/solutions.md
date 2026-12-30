---
title: Solutions
---

## Check yourself

::: answer chk:popu-opening
1. Put $u = c e^{-rt}$, so that $x = K/(1 + u)$ and $u' = -ru$. Then $x' = K r u/(1 + u)^2 = r x \cdot u/(1 + u)$, and $u/(1 + u) = 1 - 1/(1 + u) = 1 - x/K$.
2. Formula @eq:popu-three-points gives $K = (12000 - 16000)/(300 - 400) = 40$. Then $c = 40/10 - 1 = 3$, and $40/(1 + 3e^{-r}) = 20$ gives $e^{-r} = 1/3$. The curve is $x(t) = 40/(1 + 3 \cdot 3^{-t})$, and $x(2) = 40/(4/3) = 30$.
3. Here $c = 400/100 - 1 = 3$, and $400/(1 + 3 \cdot 3^{-t}) = 300$ gives $3^{1 - t} = 1/3$, so $t = 2$.
:::

::: answer chk:popu-growth-laws
1. The law $2 - x$ has the carrying capacity $2$. The law $(x - 1)(3 - x)$ has the zeros $1$ and $3$. It is positive on $(1, 3)$ and negative above $3$, so $3$ is a carrying capacity. It is negative below $1$, so $1$ is a threshold and not a carrying capacity.
2. The colony of 100 stays at 100 by part 2 of @prop:popu-allee, since $A = 100$. The colony of 2000 decreases to 1000 by part 3.
3. The law $g$ strictly decreases on $[0, \infty)$ and $K > 0$, so $g(0) > g(K) = 0$.
:::

::: answer chk:popu-harvest
1. Here $a = 0.0004$ and $\delta = 64 - 100 = -36$, so $\sqrt{-\delta/a} = 300$, and the equilibria are $200$ and $800$. By part 1 of @prop:popu-quota, $800$ attracts every start above $200$.
2. @prop:popu-effort gives the size $1000(1 - 0.25) = 750$ tonnes, the yield $75$ tonnes a year, and the return time $1/(0.4 - 0.1) = 3.33$ years.
3. The time is $2x_0/(r(K/2 - x_0))$. As $x_0 \to K/2$ from below, the numerator tends to $K > 0$ and the denominator tends to $0$ through positive values.
:::

::: answer chk:popu-budworm
1. Since $3\sqrt3 = 5.196 > 5$, part 1 of @thm:popu-budworm-cusp applies.
2. At $x = 2$, @eq:popu-fold gives $q = 16/3$ and $r = 16/(5^2) = 16/25$. Since $2 > \sqrt3$, the point lies on the branch $r_-$.
3. $R(3) = 30/(7 \cdot 10) = 0.4286 < 0.5 = r$. So $r - R(3) > 0$, and the population grows.
:::

::: answer chk:popu-seasons
1. The constant $x^* = K$.
2. The function $y^* = 1/x^*$ has period $1$ and solves $y' = -y + 1/K(t)$. Integrate over one year: $0 = -\langle y^* \rangle + \langle 1/K \rangle$. So the mean of $1/x^*$ is the mean of $(1 + 0.5 \sin 2\pi t)/100$, which is $0.01$.
3. Here $\langle 1/K \rangle = 1/(100\sqrt{0.84})$ and $\langle K \rangle = 100$. The proposition gives $100\sqrt{0.84} = 91.65 \le \langle x^* \rangle \le 100$.
:::

::: answer chk:popu-generations
1. The limit is $M(R - 1) = 100$. The orbit of $200$ decreases to it; for example $B(200) = 600/5 = 120$.
2. $f(0.5) = 0.5e = 1.359$, which lies between $0.5$ and $2 - 0.5 = 1.5$. Also $f(1.5) = 1.5/e = 0.5518$, which lies between $2 - 1.5 = 0.5$ and $1.5$.
3. $f'(x) = (1 - rx) e^{r(1 - x)}$, so $f'(1) = 1 - r$, and $\lvert 1 - r \rvert < 1$ exactly for $0 < r < 2$.
:::

::: answer chk:popu-delay
1. Here $r\tau = 1.5$. Since $1.5 > 1$, @thm:popu-delay-global does not apply. Since $1.5 \le \pi/2 = 1.5708$, @thm:popu-wright applies, and every positive solution tends to $K$.
2. For $a = 1/e$, $-1 + e^{-1} e^{1} = 0$. The derivative of $\lambda + a e^{-\lambda}$ is $1 - a e^{-\lambda}$, which is $1 - 1 = 0$ at $\lambda = -1$. The second derivative is $a e^{-\lambda} = 1 \ne 0$, so the root is double and not triple.
3. $K e^{r\tau} = 100 e = 271.8$.
:::

::: answer chk:popu-birth-death
1. By @thm:popu-extinction the family dies out with probability $\mu/\lambda = 1/2$. By @eq:popu-extinct-by with $e^{(\lambda - \mu) t} = e$, the probability of extinction by $t = 1$ is $(e - 1)/(2e - 1) = 0.3873$.
2. We need $(5/6)^m < 0.01$, that is, $m > \ln 100/\ln 1.2 = 25.26$. So 26 founders suffice, and 25 do not.
3. In state $n$ the birth rate is $\lambda n$ and the total rate is $(\lambda + \mu) n$. The factor $n$ cancels in the quotient.
:::

## Exercises

::: solution exr:popu-steepest
1. Here $f(x) = r x \ln(K/x)$, so $f'(x) = r(\ln(K/x) - 1)$ and $f''(x) = -r/x < 0$. Hence $f$ has its largest value on $(0, \infty)$ at the zero $x = K/e$ of $f'$. By @ex:popu-gompertz, $x(t) = K \exp(\ln(x_0/K) e^{-rt})$, and $x(t) = K/e$ when $\ln(K/x_0) e^{-rt} = 1$. This gives $t^* = \ln(\ln(K/x_0))/r$, which is positive because $\ln(K/x_0) > 1$ for $x_0 < K/e$. The solution increases, so it passes $K/e$ only once.
2. $t^* = \ln(\ln 100)/0.5 = \ln(4.6052)/0.5 = 3.054$.
3. Here $f(x) = r x - r x^{1 + \theta}/K^\theta$, so $f'(x) = r - r(1 + \theta) x^\theta/K^\theta$ and $f'' < 0$ on $(0, \infty)$. The steepest point is $x = K(1 + \theta)^{-1/\theta}$. For $\theta = 1$ it is $K/2$. As $\theta \to 0$ it tends to $K/e$, since $(1 + \theta)^{1/\theta} \to e$.
:::

::: solution exr:popu-return-time
At a zero $x^*$ of $g$, $f'(x^*) = g(x^*) + x^* g'(x^*) = x^* g'(x^*)$.

For the logistic law, $f'(K) = K \cdot (-r/K) = -r$, so the return time is $1/r$. For the Gompertz law, $g'(x) = -r/x$, so again $f'(K) = -r$ and the return time is $1/r$.

For the law of @ex:popu-allee,
$$ g'(x) = -\frac{1}{1000} \Big( \frac{x}{100} - 1 \Big) + \frac{1}{100} \Big( 1 - \frac{x}{1000} \Big) . $$
So $g'(1000) = -0.009$ and $f'(1000) = -9$: the return time is $1/9$ year, about six weeks. Also $g'(100) = 0.009$ and $f'(100) = 0.9 > 0$. The return time is defined only for $f'(x^*) < 0$. Near the threshold the distance to $100$ grows by the factor $e$ in about $1/0.9 = 1.1$ years, so the population moves away from it.
:::

::: solution exr:popu-allee-graph
1. Here $f(x) = x(x - 1)(4 - x)/4$, with the zeros $0$, $1$ and $4$. It is negative on $(0, 1)$, positive on $(1, 4)$ and negative on $(4, \infty)$. On the phase line, $0$ and $4$ attract and $1$ repels. Since $g(0) = -1 < 0$ and the signs are @eq:popu-allee-signs with $A = 1$ and $K = 4$, the Allee effect is strong.
2. Here $f(x) = x(1 + x)(4 - x)/4$, with the zeros $0$ and $4$ in $[0, \infty)$. It is positive on $(0, 4)$ and negative on $(4, \infty)$. So $0$ repels, $4$ attracts, and every positive start tends to $4$ by @thm:foe-phase-line. The law $g(x) = (4 + 3x - x^2)/4$ has $g'(x) = (3 - 2x)/4 > 0$ on $[0, 1.5)$, so it has an Allee effect by @def:popu-allee. The effect is not strong, since $g(0) = 1 > 0$. @thm:popu-carrying-capacity does not apply, because $g$ is not decreasing, but the phase line gives the same conclusion.
:::

::: solution exr:popu-effort-yield
1. For $E \ge r$ the stock tends to $0$ and the yield at equilibrium is $0$. For $0 < E < r$ the yield is $Y(E) = E K (1 - E/r)$, and $Y(E) = Y$ is the quadratic equation $(K/r) E^2 - K E + Y = 0$. Its roots are $E_\pm = \frac{r}{2}\big(1 \pm \sqrt{1 - 4Y/(rK)}\big)$. Both are real and lie in $(0, r)$, since the root lies in $(0, 1)$ for $0 < Y < rK/4$.
2. Here $4Y/(rK) = 0.75$, so $E_\pm = 0.2(1 \pm 0.5)$, that is, $E_- = 0.1$ and $E_+ = 0.3$. The stocks are $K(1 - E/r) = 750$ and $250$ tonnes. The return times are $1/(r - E) = 3.33$ and $10$ years.
3. The effort $0.1$ is the better choice. It takes the same catch with a third of the work, it keeps three times as much fish, and the stock recovers from a bad year three times faster.
:::

::: solution exr:popu-bh-hand
$x_1 = 20/1.2 = 16.667$, $x_2 = 33.333/1.3333 = 25$, $x_3 = 50/1.5 = 33.333$ and $x_4 = 66.667/1.6667 = 40$. The recurrence is $u_{n+1} = u_n/2 + 1/100$, with the fixed point $1/50$. So $u_n - 1/50 = (1/10 - 1/50)/2^n = 0.08/2^n$, and $u_4 = 0.02 + 0.005 = 0.025$, which gives $x_4 = 40$. The limit is $M(R - 1) = 50$.
:::

::: solution exr:popu-slow-collapse
1. Put $z_0 = x_0 - K/2 > 0$. As $\delta \to 0$, $\sqrt{a/\delta} \to \infty$, so both arctangents in @eq:popu-collapse-time tend to $\pi/2$. Hence $T(\delta) \sqrt{a\delta} \to \pi$.
2. Here $a = 0.0004$, $\delta = 1$, $\sqrt{a/\delta} = \sqrt{a\delta} = 0.02$ and $z_0 = 500$. So $T = 2\arctan(10)/0.02 = 2 \cdot 1.4711/0.02 = 147.1$ years. The bound of part 3 of @prop:popu-quota is $\pi/0.02 = 157.1$ years.
3. In the proof of @prop:popu-quota, $w = \arctan(z\sqrt{a/\delta})$ falls at the constant rate $\sqrt{a\delta} = 0.02$. The stock lies between $450$ and $550$ exactly when $\lvert z \rvert \le 50$, that is, when $\lvert w \rvert \le \arctan 1 = \pi/4$. So the stock spends $(\pi/2)/0.02 = 78.5$ years in this band, more than half of the whole time. There $\lvert x' \rvert = a z^2 + \delta \le 2$ tonnes a year, so twenty years change the stock by at most 40 tonnes. A manager sees a steady stock near $K/2$ and a catch close to the maximum yield, and nothing looks wrong.
:::

::: solution exr:popu-budworm-scaling
1. With $N = Ax$ and $t = As/B$, the chain rule gives $dN/dt = B \, dx/ds$. The right side becomes $\rho A x (1 - x/q) - B x^2/(1 + x^2)$ with $q = \kappa/A$. Divide by $B$ to get @eq:popu-budworm with $r = \rho A/B$.
2. With $q = 3\sqrt3$, $S(\sqrt3) = 6\sqrt3 - 9\sqrt3 + 3\sqrt3 = 0$. Next, $S'(x) = 6x^2 - 2qx$, so $S'(\sqrt3) = 18 - 18 = 0$. Last, $S''(x) = 12x - 2q$, so $S''(\sqrt3) = 6\sqrt3 > 0$.
3. By the proof of @thm:popu-budworm-cusp, $R' = \varphi S$ with $\varphi = R/(x(q - x)(1 + x^2))$, which is smooth and positive near $\sqrt3$. Then $R'' = \varphi' S + \varphi S'$ and $R''' = \varphi'' S + 2\varphi' S' + \varphi S''$. At $\sqrt3$ this gives $R' = R'' = 0$ and $R''' = \varphi(\sqrt3) S''(\sqrt3) > 0$. With $r = R(\sqrt3) = 3\sqrt3/8$, Taylor's theorem gives $R(x) - r = \frac16 R'''(\xi)(x - \sqrt3)^3$ for some $\xi$ between $x$ and $\sqrt3$. So $R(x) - r$ has a triple zero at $\sqrt3$, and so does the right side $x(1 - x/q)(r - R(x))$ of the equation.
:::

::: solution exr:popu-gompertz-effort
1. The right side is $x g(x)$ with $g(x) = r\ln(K/x) - E = r\ln(x_E/x)$, where $x_E = K e^{-E/r}$. This is the Gompertz law with the capacity $x_E$, so every solution with $x_0 > 0$ tends to $x_E$ by @ex:popu-gompertz.
2. The yield $Y(E) = E K e^{-E/r}$ has $Y'(E) = K e^{-E/r}(1 - E/r)$, which is positive for $E < r$ and negative for $E > r$. So $Y$ is largest at $E = r$, where $Y = rK/e$. Also $g'(x) = -r/x$, so $f'(x_E) = x_E g'(x_E) = -r$, and the return time is $1/r$ for every $E$.
3. For $r = 0.4$ and $K = 1000$, the Gompertz law gives the largest yield $400/e = 147.15$ tonnes at $E = 0.4$, with the stock $367.88$ and the return time $2.5$ years. The logistic law gives $100$ tonnes at $E = 0.2$, with the stock $500$ and the return time $5$ years. So the Gompertz law promises more fish and faster recovery. Under the Gompertz law no effort empties the stock, because its per capita rate is unbounded near $0$. A manager who chooses the law chooses part of the advice.
:::

::: solution exr:popu-rhythm-capacity
1. The function $\ln x^*$ has period $T$, and its derivative is $r(1 - x^*/K)$. Integrate over one period to get $\langle r(1 - x^*/K) \rangle = 0$. Next, $y^* = 1/x^*$ has period $T$ and solves @eq:popu-seasonal-linear with $a = r/K$. Integrate over one period: $0 = -\langle r y^* \rangle + \langle r/K \rangle$.
2. Since $r > 0$ and $x^* > 0$, the derivative $r x^* (1 - x^*/K)$ has the sign of $K - x^*$. If $x^* < K$ on all of $[0, T]$, then $r(1 - x^*/K) > 0$ there, and its mean is positive, which contradicts part 1. So $x^*(t_1) \ge K(t_1)$ for some $t_1$. In the same way $x^*(t_2) \le K(t_2)$ for some $t_2$. The function $x^* - K$ is continuous, so it has a zero $t_0$ by the intermediate value theorem.
3. The function $x^*$ is continuous and periodic, so it takes its largest and its smallest values. At such a point $x^{*\prime} = 0$, so $x^* = K$ by part 2. In @ex:popu-seasons the extremes are $94.40$ near $t = 0.518$ and $79.59$ near $t = 0.933$. A program with the step $1/20000$ gives $K = 94.40$ and $K = 79.60$ at the grid points of the extremes, which agree with the extremes to within $0.01$.
:::

::: solution exr:popu-period-map
A Runge-Kutta program with the step $1/20000$ for $y = 1/x$ gives the following numbers. Over one period, $y(1) = e^{-r} y(0) + d$, so the distances of $y$ shrink by the factor $e^{-r}$ each year.

| quantity | $r = 0.25$ | $r = 1$ | $r = 4$ |
| --- | --- | --- | --- |
| $x^*(0)$ | 84.84 | 80.16 | 70.85 |
| $P^k(50)$, $k = 1, \dots, 4$ | 55.00, 59.64, 63.83, 67.53 | 65.60, 74.11, 77.82, 79.29 | 70.31, 70.84, 70.85, 70.85 |
| factor $e^{-r}$ | 0.7788 | 0.3679 | 0.0183 |
| largest value, time | 88.50 at 0.537 | 94.40 at 0.518 | 117.12 at 0.444 |
| smallest value, time | 84.76 at 0.951 | 79.59 at 0.933 | 65.30 at 0.878 |
| mean | 86.62 | 86.92 | 90.33 |

All means lie between $86.60$ and $100$. For small $r$ the population changes slowly, it barely feels the season, and its mean stays close to the harmonic mean of $K$. For large $r$ it follows $K$ more closely, its swing grows, and its mean moves towards $100$. The column $r = 1$ repeats @ex:popu-seasons as a test of the program.
:::

::: solution exr:popu-ricker-two-cycle
1. We have $\ln q - \ln p = r(1 - p)$ and $\ln p - \ln q = r(1 - q)$. Add the two equations to get $r(2 - p - q) = 0$, so $p + q = 2$.
2. Let $p < q$. Since $p > 0$, we can write $p = 1 - y$ and $q = 1 + y$ with $0 < y < 1$. The first equation of part 1 reads $\ln((1 + y)/(1 - y)) = r y$. But @eq:popu-artanh gives $\ln((1 + y)/(1 - y)) > 2y \ge r y$ for $r \le 2$, which is a contradiction.
3. Conversely, if $0 < y < 1$ solves $h(y) = \ln((1 + y)/(1 - y)) - r y = 0$, then $f(1 - y) = (1 - y) e^{ry} = 1 + y$ and $f(1 + y) = (1 + y) e^{-ry} = 1 - y$, so $\{1 - y, 1 + y\}$ is a cycle of period $2$. We have $h(0) = 0$, $h'(y) = 2/(1 - y^2) - r$, so $h'(0) = 2 - r < 0$, and $h''(y) = 4y/(1 - y^2)^2 > 0$ on $(0, 1)$. Also $h(y) \to \infty$ as $y \to 1$. So $h$ is negative on some interval $(0, \varepsilon)$ and has a zero in $(0, 1)$. A strictly convex function with $h(0) = 0$ has at most one more zero, so the cycle is unique. Bisection for $r = 2.3$ gives $y = 0.5922$, so the cycle is $\{0.4078, 1.5922\}$, as in @ex:popu-ricker.
:::

::: solution exr:popu-critical-colony
1. The constant $1$ solves the equation but does not start at $0$. By uniqueness $p < 1$ for all $t$, and we may divide: $p'/(1 - p)^2 = \lambda$. Integrate from $0$ to $t$: $1/(1 - p(t)) - 1 = \lambda t$. So $1 - p = 1/(1 + \lambda t)$, and $p = \lambda t/(1 + \lambda t)$.
2. $p(t)^m = 1/2$ means $\lambda t/(1 + \lambda t) = 2^{-1/m}$, that is, $1 + 1/(\lambda t) = 2^{1/m}$. So the median is $t = 1/(\lambda(2^{1/m} - 1))$. For $\lambda = 1$ it is $1$ for $m = 1$ and $13.93$ for $m = 10$. For large $m$, $2^{1/m} - 1$ is close to $(\ln 2)/m$, so the median is close to $m/(\lambda \ln 2)$, which is $14.43$ for $m = 10$.
3. Since $\min(T, t) \ge 0$, its mean is $\int_0^t \mathbb{P}(T > s) \, ds = \int_0^t ds/(1 + \lambda s) = \ln(1 + \lambda t)/\lambda$. As $t \to \infty$, $\min(T, t)$ increases to $T$, and the mean tends to $\infty$ by monotone convergence. It grows only like a logarithm: the colony dies out with probability $1$, but a few colonies last a long time.
:::

::: solution exr:popu-delay-oscillation
1. Let $h(\lambda) = \lambda + \alpha e^{-\lambda}$. Then $h'(\lambda) = 1 - \alpha e^{-\lambda}$, so $h$ has its smallest value at $\lambda = \ln\alpha$, and $h(\ln\alpha) = \ln\alpha + 1 \le 0$ for $\alpha \le 1/e$. Since $h(0) = \alpha > 0$, $h$ has a zero $\lambda$ in $[\ln\alpha, 0)$. The function $v = e^{\lambda s}$ is positive, and $v'(s) = \lambda e^{\lambda s} = -\alpha e^{-\lambda} e^{\lambda s} = -\alpha v(s - 1)$.
2. For $s \ge s_0 + 1$ we have $s - 1 \ge s_0$, so $v'(s) = -\alpha v(s - 1) < 0$, and $v$ decreases on $[s_0 + 1, \infty)$. Hence $w(s) \ge 1$ for $s \ge s_0 + 2$. Let $s \ge s_0 + 5/2$. For $\sigma \in [s - \frac12, s]$ we have $s_0 + 1 \le \sigma - 1 \le s - 1$, so $v(\sigma - 1) \ge v(s - 1)$, and
$$ v(s - \tfrac12) \ge v(s - \tfrac12) - v(s) = \alpha \int_{s - 1/2}^{s} v(\sigma - 1) \, d\sigma \ge \frac{\alpha}{2} v(s - 1) . $$
In the same way, $v(s) \ge \alpha \int_s^{s + 1/2} v(\sigma - 1) \, d\sigma \ge \frac{\alpha}{2} v(s - \frac12)$. So $v(s) \ge (\alpha/2)^2 v(s - 1)$, that is, $w(s) \le 4/\alpha^2$.
3. For $\sigma \ge s_0 + 1$, $(\ln v)'(\sigma) = v'(\sigma)/v(\sigma) = -\alpha w(\sigma)$. Integrate over $[s - 1, s]$ for $s \ge s_0 + 2$: $\ln v(s) - \ln v(s - 1) = -\alpha \int_{s-1}^{s} w$, which is the formula. By part 2, $1 \le L \le 4/\alpha^2$. Let $0 < \varepsilon < L$. For large $S$, $w \ge L - \varepsilon$ on $[S, \infty)$, so $w(s) \ge e^{\alpha(L - \varepsilon)}$ for $s \ge S + 1$. Hence $L \ge e^{\alpha(L - \varepsilon)}$ for every such $\varepsilon$, and $L \ge e^{\alpha L}$. The tangent of $e^y$ at $y = 1$ gives $e^y \ge e y$, so $e^{\alpha L} \ge e\alpha L > L$, since $e\alpha > 1$ and $L > 0$. This is a contradiction.
4. Part 3 shows that no solution is positive on an interval $[s_0, \infty)$. If $v < 0$ on such an interval, then $-v$ is a solution that is positive there, since the equation is linear. So every solution oscillates. Together with @thm:popu-delay-roots: for $1/e < \alpha < \pi/2$ the solutions of the linearized Hutchinson equation decay, but they cross the equilibrium again and again.
:::

::: solution exr:popu-periodic-effort
Put $\rho(t) = r - E(t)$, $b = r/K$ and $P(t) = \int_0^t \rho$. Then $P(t + T) = P(t) + P(T)$, and $P(T) = T(r - \bar E)$. For a positive solution $x$, $y = 1/x$ solves $y' = -\rho(t) y + b$, and
$$ y(t) = e^{-P(t)} \Big( y_0 + b \int_0^t e^{P(s)} \, ds \Big) . $$
For $y_0 > 0$ this is positive and finite for all $t \ge 0$, so $x = 1/y$ exists for all $t \ge 0$.

1. Let $\bar E < r$, so $P(T) > 0$. Then $y(T) = e^{-P(T)} y_0 + c$ with $c = b e^{-P(T)} \int_0^T e^{P} > 0$. A solution with $y(T) = y(0)$ has period $T$, by uniqueness, since the equation has period $T$. The map $y_0 \mapsto e^{-P(T)} y_0 + c$ has the one fixed point $y_0^* = c/(1 - e^{-P(T)}) > 0$. So there is exactly one positive periodic solution $x^* = 1/y^*$. For every other solution, $y(t) - y^*(t) = e^{-P(t)}(y_0 - y_0^*)$. Since $P(t) = kP(T) + P(t - kT)$ with $0 \le t - kT < T$, $P(t) \to \infty$, and $y - y^* \to 0$. The function $y^*$ is continuous, periodic and positive, so $y^* \ge \eta$ for some $\eta > 0$. For large $t$, $y \ge \eta/2$, and $\lvert x - x^* \rvert = \lvert y - y^* \rvert/(y y^*) \le 2\lvert y - y^* \rvert/\eta^2 \to 0$. The argument nowhere uses the sign of $\rho(t)$.
2. The function $\ln x^*$ has period $T$ and the derivative $r - E(t) - (r/K) x^*$. Its mean over a period is $0$, so $r - \bar E - (r/K)\langle x^* \rangle = 0$, and $\langle x^* \rangle = K(1 - \bar E/r)$.
3. Let $\bar E \ge r$, and put $C = T \max \lvert \rho \rvert$. For $0 \le s \le t$, split $[s, t]$ into whole periods and a rest shorter than $T$. The whole periods contribute $T(r - \bar E) \le 0$ each, so $P(t) - P(s) = \int_s^t \rho \le C$. Hence $y(t) \ge b \int_0^t e^{P(s) - P(t)} \, ds \ge b t e^{-C} \to \infty$, and $x = 1/y \to 0$.
:::

::: solution exr:popu-variance
1. Write $P_t(i, j)$ for the transition probabilities. The chain does not explode, as the section shows, so by @thm:ctq-backward
$$ \frac{d}{dt} P_t(1, j) = \lambda P_t(2, j) + \mu P_t(0, j) - (\lambda + \mu) P_t(1, j) . $$
Multiply by $s^j$ and sum over $j$. For $0 \le s < 1$ the terms of the right side are bounded by $2(\lambda + \mu) s^j$, so its series converges uniformly in $t$, and the series $F = \sum_j P_t(1, j) s^j$ may be differentiated term by term. Since $0$ absorbs, $\sum_j P_t(0, j) s^j = 1$. By the branching property, $N(t)$ from $2$ is the sum of two independent copies from $1$, so $\sum_j P_t(2, j) s^j = F^2$. This gives the equation, and $F(s, 0) = s$.
2. Fix $s$, and write $E = e^{\rho t}$ and $u = s - 1 < 0$. Let $\kappa = \lambda(E - 1)/\rho$, which is $\ge 0$ for both signs of $\rho$. We claim that
$$ F(s, t) = 1 + \frac{E u}{1 - \kappa u} . $$
The denominator is at least $1$, since $\kappa u \le 0$. At $t = 0$, $E = 1$ and $\kappa = 0$, so the right side is $s$. Write $D = 1 - \kappa u$ and $G = 1 + Eu/D$. Then $G - 1 = Eu/D$ and $\lambda G - \mu = (\rho D + \lambda E u)/D = (\rho + \lambda u)/D$, since $\rho\kappa = \lambda(E - 1)$. Also $E' = \rho E$ and $\kappa' = \lambda E$, so
$$ G' = \frac{\rho E u D + E u \cdot \lambda E u}{D^2} = \frac{E u (\rho + \lambda u)}{D^2} = (G - 1)(\lambda G - \mu) . $$
This is the equation of part 1, since $(1 - G)(\mu - \lambda G) = (G - 1)(\lambda G - \mu)$. Its right side is a polynomial in $F$, so the solution is unique, and $F = G$. Expand $G$ in powers of $u$: $G = 1 + Eu + E\kappa u^2 + \cdots$. The derivatives $\partial_s F = \sum_j j P_t(1, j) s^{j-1}$ and $\partial_s^2 F$ increase as $s \uparrow 1$, so by monotone convergence $\mathbb{E}[N(t)] = E$ and $\mathbb{E}[N(t)(N(t) - 1)] = 2E\kappa = 2\lambda E(E - 1)/\rho$. As a test, $s = 0$ gives $F(0, t) = 1 - E/(1 + \kappa) = \mu(E - 1)/(\lambda E - \mu)$, which is @eq:popu-extinct-by.
3. For $N(0) = 1$, the variance is $2\lambda E(E - 1)/\rho + E - E^2 = E(E - 1)(2\lambda/\rho - 1) = E(E - 1)(\lambda + \mu)/\rho$. For $N(0) = m$, the branching property makes $N(t)$ a sum of $m$ independent copies, so the variances add. For the ten colonists at $t = 5$, $E = e$, the mean is $10e = 27.18$, and the variance is $10 \cdot 11 \cdot e(e - 1) = 513.8$, with the standard deviation $22.67$. The spread is almost as large as the mean. The curve $10 e^{0.2 t}$ describes the mean of many colonies, but one colony can be far from it, and $6.4$ percent are already extinct by @ex:popu-colonists-time.
:::

::: solution exr:popu-allee-chance
This exercise is ours; we did not take it from a source.

1. Reaching $L$ before $0$ depends only on the jump chain, which moves from $n$ up with the probability $p_n = \lambda_n/(\lambda_n + \mu_n)$ and down with $q_n = 1 - p_n$. From any state in $\{1, \dots, L - 1\}$, the chain goes straight up to $L$ within $L$ steps with probability at least $\eta = p_1 p_2 \cdots p_{L-1} > 0$. So it misses $\{0, L\}$ for $kL$ steps with probability at most $(1 - \eta)^k$, and it reaches $\{0, L\}$ almost surely. The Markov property at the first step gives $h(n) = p_n h(n + 1) + q_n h(n - 1)$ for $1 \le n \le L - 1$, with $h(0) = 0$ and $h(L) = 1$. Write $d_n = h(n + 1) - h(n)$. Then $p_n d_n = q_n d_{n-1}$, so $d_n = (\mu_n/\lambda_n) d_{n-1}$ and $d_n = \pi_n d_0$. Summing, $1 = h(L) = d_0 \sum_{k=0}^{L-1} \pi_k$ and $h(m) = d_0 \sum_{k=0}^{m-1} \pi_k$.
2. $\lambda_n/n - \mu_n/n = 2n/(n + 5) - 1 = (n - 5)/(n + 5)$. The law $g(x) = (x - 5)/(x + 5)$ strictly increases on $[0, \infty)$, and it is negative below $5$ and positive above.
3. Here $\mu_i/\lambda_i = (i + 5)/(2i)$, so $\pi_k = \binom{k + 5}{5}/2^k$. The values for $k = 0, \dots, 9$ are $1$, $3$, $5.25$, $7$, $7.875$, $7.875$, $7.2188$, $6.1875$, $5.0273$ and $3.9102$, with the sum $54.344$. For the linear process, $\pi_k = 2^{-k}$ and $h(m) = (1 - 2^{-m})/(1 - 2^{-10})$.

| $m$ | 1 | 3 | 5 | 8 |
| --- | --- | --- | --- | --- |
| Allee process | 0.0184 | 0.1702 | 0.4439 | 0.8355 |
| linear process | 0.5005 | 0.8759 | 0.9697 | 0.9971 |

Three animals pass $10$ with probability $0.17$ under the Allee effect, against $0.88$ without it. Even a start at the threshold $5$ succeeds less than half of the time.
:::

::: solution exr:popu-lean
Put $y = 1 - x$, so that $0 < y < 1$ and the claim reads $(1 - y)e^{2y} < 1 + y$. Mathlib's `Real.hasSum_log_sub_log_of_abs_lt_one` gives the series $\sum_k \frac{2}{2k + 1} y^{2k + 1}$ for $\ln(1 + y) - \ln(1 - y)$, and its terms are $\ge 0$. So `sum_le_hasSum` with the first two terms gives $2y + \frac23 y^3 \le \ln(1 + y) - \ln(1 - y)$, hence $2y < \ln((1 + y)/(1 - y))$. Apply the exponential and multiply by $1 - y > 0$.

The file was checked against Mathlib; it uses only the axioms `propext`, `Classical.choice` and `Quot.sound`.

```lean
import Mathlib

/-- The wedge inequality behind the Ricker map with `r = 2`:
for `0 < x < 1`, the image `x * exp (2 * (1 - x))` lies below `2 - x`. -/
theorem ricker_wedge (x : ℝ) (h0 : 0 < x) (h1 : x < 1) :
    x * Real.exp (2 * (1 - x)) < 2 - x := by
  obtain ⟨y, rfl⟩ : ∃ y, x = 1 - y := ⟨1 - x, by ring⟩
  have hy0 : 0 < y := by linarith
  have hy1 : y < 1 := by linarith
  have habs : |y| < 1 := by
    rw [abs_lt]
    constructor <;> linarith
  -- the series of `log (1 + y) - log (1 - y)` has positive terms
  have hs := Real.hasSum_log_sub_log_of_abs_lt_one habs
  have hle := sum_le_hasSum (Finset.range 2)
    (fun i _ => mul_nonneg (mul_nonneg (by norm_num) (by positivity))
      (pow_pos hy0 _).le) hs
  rw [Finset.sum_range_succ, Finset.sum_range_one] at hle
  norm_num at hle
  have hy3 : 0 < y ^ 3 := pow_pos hy0 3
  have hlog : 2 * y < Real.log (1 + y) - Real.log (1 - y) := by nlinarith
  have hm : 0 < 1 - y := by linarith
  have hp : 0 < 1 + y := by linarith
  have hexp : Real.exp (2 * y) < (1 + y) / (1 - y) := by
    calc Real.exp (2 * y)
        < Real.exp (Real.log (1 + y) - Real.log (1 - y)) := Real.exp_lt_exp.mpr hlog
      _ = (1 + y) / (1 - y) := by
        rw [Real.exp_sub, Real.exp_log hp, Real.exp_log hm]
  have key : (1 - y) * Real.exp (2 * y) < 1 + y := by
    rw [lt_div_iff₀ hm] at hexp
    linarith
  have e : 2 * (1 - (1 - y)) = 2 * y := by ring
  rw [e]
  linarith
```
:::
