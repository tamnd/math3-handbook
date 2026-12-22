---
title: Solutions
---

## Check yourself

::: answer chk:renw-opening
1. Each gap is 10 minutes, so the gap that you hit has the length 10. The wait is uniform on $[0, 10]$ and has the mean 5 minutes.
2. You hit the gap of 15 minutes with probability $\frac34$. The mean gap that you hit is $\frac34 \cdot 15 + \frac14 \cdot 5 = 12.5$ minutes. The mean wait is half of it, $6.25$ minutes, although the mean gap is 10.
3. The product is $87.12$. The failures up to $87.6$ leave out the bulb that still burns, and this bulb is not typical. Section 7.2 gives the exact relation: $2 \cdot (43.56 + 1) = 89.12$ is the mean time at which the present bulb fails, about $87.6 + 1.5$.
:::

::: answer chk:renw-process
1. $N_t = n$ means that $n$ is the last index with $S_n \le t$. Since the $S_k$ increase, this is $S_n \le t < S_{n+1}$. The event is decided by $X_1, \ldots, X_{n+1}$.
2. $N_t = U(t) = \lfloor t/c \rfloor$ and $R_t = c (\lfloor t/c \rfloor + 1) - t$. The right side of @eq:renw-count-residual is $\frac tc - 1 + \lfloor \frac tc \rfloor + 1 - \frac tc = \lfloor \frac tc \rfloor$.
3. $\mathbb{E}[R_t] = 2 (U(t) + 1) - t = \frac32 + \frac12 e^{-2t}$. At $t = 0$ it is $2$, the mean life, since the bulb is new.
:::

::: answer chk:renw-elementary
1. Let $Y = X_1 + X_2$. If $Y > t$, then $N_t$ is $0$ or $1$, and it is even if $X_1 > t$. If $Y \le t$, two renewals are over, and the parity starts afresh. So $Z(t) = \mathbb{P}(X_1 > t) + \mathbb{E}[Z(t - Y) \mathbf{1}_{\{Y \le t\}}]$.
2. The proof needs an upper bound of $\mathbb{E}[S_{N_t + 1}] - t$, the mean residual life. For a law with $\mathbb{E}[X^2] = \infty$ this mean is not bounded in $t$.
3. For $t \le 1$ the equation is $U(t) = t + \int_0^t U(s) \, ds$. So $U' = 1 + U$ with $U(0) = 0$, and $U(t) = e^t - 1$.
:::

::: answer chk:renw-key
1. The spans are $2$ and $\frac16$, since $\frac12 = \frac36$ and $\frac13 = \frac26$. The third law is non-arithmetic, since $\sqrt 2$ is irrational.
2. The gaps have the mean $7$, and the span is $1$, since both $2$ and $3$ are possible. So the probability tends to $\frac17$.
3. The first one is, by @lem:renw-dri-monotone. The second one is not, since its integral is infinite.
:::

::: answer chk:renw-age
1. $\frac12 \int_1^\infty (1 + s) e^{-s} \, ds = \frac12 \cdot 3 e^{-1} \approx 0.552$.
2. The density is $2 (1 + r)^{-3}$, so $\mathbb{P}(R_t > r) \to (1 + r)^{-2}$. Its mean is $\int_0^\infty (1 + r)^{-2} \, dr = 1$, twice the mean gap. This agrees with $\mathbb{E}[X^2] / (2 \mu) = 1$.
3. For whole gaps and whole $t$ the age is a whole number, so its limit law has no density. By part 2 of @thm:renw-key, $\mathbb{P}(A_n = i) \to \mathbb{P}(X > i)/\mu$ if the span is $1$. For real $t$ there is no limit, since the fractional part of $A_t$ is that of $t$.
:::

::: answer chk:renw-reward
1. It works $\frac{9}{10}$ of the time. The pairs of a work time and the next repair time must be i.i.d., but the two times in a pair may be dependent.
2. Take $Q_t = A_t$ and $B = (1, \infty)$. The mean time in $B$ in one cycle is $\mathbb{E}[(X - 1)^+] = \int_1^\infty \mathbb{P}(X > s) \, ds$, and over $\mu$ this is again $0.552$.
3. No. The income per hour tends to $\mathbb{E}[Y_1] / \mathbb{E}[X_1]$, by @thm:renw-reward. The mean of the ratios gives short trips too much weight.
:::

::: answer chk:renw-queues
1. $L = \lambda W = 40 \cdot 6 = 240$ beds.
2. Take $\mathbb{E}[B] = 1$ and $\lambda = \frac12$. For constant services $L = 0.5 + \frac{0.25}{2 \cdot 0.5} = 0.75$, and for exponential services $\mathbb{E}[B^2] = 2$ and $L = 0.5 + 0.5 = 1$.
3. The time at the server is $B$, and the number at the server is $0$ or $1$. So the fraction of time at which the server is busy is $\lambda \, \mathbb{E}[B] = \rho$. This agrees with $\pi(0) = 1 - \rho$.
:::

::: answer chk:renw-chain-clt
1. If $1 - a = b$, both rows of $P$ are $(b, a)$, so the next state does not depend on the present one. Then $\lambda = 0$ and $\sigma^2 = \pi_0 \pi_1 = ab$, the variance of one independent draw.
2. $\lambda = 0.98$, so $\sigma^2 = \pi_0 \pi_1 \cdot \frac{1.98}{0.02} = 99 \, \pi_0 \pi_1$. One needs about $9900$ steps.
3. $\lambda = -1$, so $\sigma^2 = 0$. The terms $\bar f(X_k)$ are $-\frac12$ and $\frac12$ in turn, so $|T_n| \le \frac12$ for all $n$.
:::

## Exercises

::: solution exr:renw-exponential
1. $S_n$ has the density $\lambda^n s^{n-1} e^{-\lambda s} / (n - 1)!$. The sum of these densities over $n \ge 1$ is $\lambda e^{-\lambda s} e^{\lambda s} = \lambda$. So $U(t) = \int_0^t \lambda \, ds = \lambda t$.
2. $1 - e^{-\lambda t} + \int_0^t \lambda (t - s) \lambda e^{-\lambda s} \, ds = 1 - e^{-\lambda t} + \lambda t - (1 - e^{-\lambda t}) = \lambda t$.
3. $\lambda t = \lambda t - 1 + \lambda \, \mathbb{E}[R_t]$, so $\mathbb{E}[R_t] = 1/\lambda$ for each $t$.
:::

::: solution exr:renw-cost
1. A cycle has the mean length $2$ and costs $15$. By @thm:renw-reward the cost is $7.5$ per thousand hours, or $7.5 \cdot 8.76 = 65.7$ per year.
2. The better bulb costs $20 / 3 \approx 6.67$ per thousand hours, or $58.4$ per year. It is cheaper, since it saves visits.
:::

::: solution exr:renw-uniform
Here $\mu = 1$ and $\mathbb{P}(X > s) = 1 - \frac s2$ on $[0, 2]$. The density of $R_t$ tends to $1 - \frac r2$ on $[0, 2]$, with the mean $\int_0^2 r (1 - \frac r2) \, dr = 2 - \frac43 = \frac23$. The density of $L_t$ tends to $x \cdot \frac12$ on $[0, 2]$, with the mean $\mathbb{E}[X^2]/\mu = \frac43$. So $\mathbb{P}(L_t \le 1) \to \frac14$, although half of all bulbs live at most 1. By @eq:renw-mean-residual, $U(t) - t \to \frac23 - 1 = -\frac13$.
:::

::: solution exr:renw-stock
The mean is $t / \mu = 43.8$, and the standard deviation is $\sqrt{t/4} = \sqrt{21.9} = 4.68$.

1. $\mathbb{P}(N_t \le 52) \approx \Phi\big( \frac{52.5 - 43.8}{4.68} \big) = \Phi(1.86) \approx 0.968$. The exact value is $0.969$: by @ex:renw-gamma it is the probability that a Poisson variable of mean $87.6$ is at most $105$.
2. We need $\frac{n + 0.5 - 43.8}{4.68} \ge 2.326$, so $n \ge 54.2$, and the normal law asks for $55$ bulbs. The exact probabilities are $0.988$ for $54$ and $0.993$ for $55$.
:::

::: solution exr:renw-finite-zero
1. Since $X \ge 0$ and $\mathbb{P}(X = 0) < 1$, we have $e^{-X} \le 1$ with a strict inequality of positive probability, so $q < 1$. The rest of the proof did not use $X > 0$.
2. $N_0 \ge n$ means $S_n = 0$, that is $X_1 = \cdots = X_n = 0$, with the probability $r^n$. So $U(0) = \sum_{n \ge 1} r^n = \frac{r}{1 - r}$.
:::

::: solution exr:renw-replace-exponential
1. $\mathbb{P}(X > c) = e^{-c/2}$ and $\mathbb{E}[\min(X, c)] = 2 (1 - e^{-c/2})$. With $v = e^{-c/2}$ the cost per time is $\frac{5 - 4v}{2 (1 - v)} = 2 + \frac{1}{2 (1 - v)}$. It decreases as $c$ grows, towards $\frac52$ for $c = \infty$.
2. For $c \le 2$ we have $\mathbb{P}(X \le c) = \frac c2$ and $\mathbb{E}[\min(X, c)] = \int_0^c (1 - \frac s2) \, ds = c - \frac{c^2}{4}$. The cost per time is $\frac{1 + 2c}{c - c^2/4}$. Its derivative vanishes for $2 (c - \frac{c^2}{4}) = (1 + 2c)(1 - \frac c2)$, that is $c^2 + c - 2 = 0$, so $c = 1$. The cost is $\frac{3}{3/4} = 4$. For $c = 2$ it is $5$, so the plan saves 20 percent.
:::

::: solution exr:renw-pk-wait
1. By Little's law and @eq:renw-pk, $W = L / \lambda = \mathbb{E}[B] + \frac{\lambda \mathbb{E}[B^2]}{2(1 - \rho)}$. The second form follows from $\lambda = \rho / \mathbb{E}[B]$. The factor $\mathbb{E}[B^2] / (2 \mathbb{E}[B])$ is the mean residual life of @eq:renw-mean-residual for the service in progress.
2. For $B = m$ we have $\lambda^2 \mathbb{E}[B^2] = \rho^2$. For exponential services $\mathbb{E}[B^2] = 2 m^2$, so $W_q$ is twice as large.
3. Take $\mathbb{E}[B] = 1$. Exponential services give $W_q = \frac{0.8}{0.2} = 4$. Equal lengths give $2$. Services that are 10 percent shorter have the load $0.72$, and $W_q = \frac{0.72}{0.28} \cdot 0.9 = 2.31$. Equal lengths are slightly better.
:::

::: solution exr:renw-last-first
1. The server takes the next service time, which is independent of the choice of the customer. So we can use the same arrivals and the same sequence of service times for both rules. Then the departures are at the same times, and the path $(Q_t)$ and the pair $(X_1, \nu_1)$ of a cycle are the same. Since $V_1 = \int_0^{X_1} Q_t \, dt$, @thm:renw-little gives the same $W$.
2. In the order of arrival the customers leave at $3$, $4$ and $6$ and stay for $3$, $3$ and $4$. With the new rule the third customer leaves at $4$ and the second at $6$, so they stay for $3$, $5$ and $2$. Both sums are $10$.
:::

::: solution exr:renw-on-off
1. The machine works at $t$ in the first cycle exactly when $Y_1 > t$. Given $X_1 = x \le t$, the machine starts afresh at $x$, so it works at $t$ with the probability $p(t - x)$. So $p$ satisfies @eq:renw-equation with $z(t) = \mathbb{P}(Y_1 > t)$.
2. $z$ is decreasing with $z(0) \le 1$, and its integral is $\mathbb{E}[Y_1] \le \mu < \infty$. By @lem:renw-dri-monotone and @thm:renw-key, $p(t) \to \mathbb{E}[Y_1] / \mu$.
3. Then $X = 2$, which is an arithmetic law. The machine works on $[0, 1)$, stands still on $[1, 2)$, and so on. So $p(t)$ is $1$ and $0$ in turn and has no limit. The fraction of the time in which it works still tends to $\frac12$ (@thm:renw-reward).
:::

::: solution exr:renw-two-state-check
1. An excursion from $1$ is $1$ and then, with the probability $b$, a number $H'$ of zeros, geometric with parameter $a$. So $Y = 1 - \pi_1 (1 + I' H') = \pi_0 - \pi_1 I' H'$ and $s^2 = \pi_1^2 \, b (1 + \lambda) / a^2$, as in the example with $a$ and $b$ exchanged. The mean return time is $1 / \pi_1$, so $\sigma^2 = \pi_1^3 b (1 + \lambda) / a^2$. With $b \pi_1 = a \pi_0$ and $a = \pi_1 (1 - \lambda)$ this is $\pi_0 \pi_1 \frac{1 + \lambda}{1 - \lambda}$.
2. The function $\bar f$ has the values $-\pi_1$ at $0$ and $\pi_0$ at $1$. We have $P \bar f(1) = (1 - b) \pi_0 - b \pi_1 = \pi_0 - b = \pi_0 \lambda$, since $b = \pi_0 (1 - \lambda)$. In the same way $P \bar f(0) = -\pi_1 \lambda$. So $P^k \bar f = \lambda^k \bar f$, and the covariance is $\pi(\bar f \, P^k \bar f) = \lambda^k \pi(\bar f^2) = \lambda^k \pi_0 \pi_1$. The variance of the sum is $\pi_0 \pi_1 \big( n + 2 \sum_{k=1}^{n-1} (n - k) \lambda^k \big)$, and $\sum_{k=1}^{n-1} (n - k) \lambda^k = \frac{n \lambda}{1 - \lambda} - \frac{\lambda (1 - \lambda^n)}{(1 - \lambda)^2}$.
3. The second term is $2 \cdot 0.1602 \cdot \frac{0.3748}{0.6252^2} = 0.307$. The variance falls from $31.70$ to $31.39$, and the standard deviation from $5.63$ to $5.60$.
:::

::: solution exr:renw-clt-infinite
The chain goes from $0$ to each state in one step and comes back down to $0$, so it is irreducible. The return time to $0$ has the law of $X$, with a finite mean, so the chain is positive recurrent with $\pi(0) = 1/\mu$. With $x = 0$ the block sum is $1 - X/\mu$, so $s^2 = \operatorname{Var}(X) / \mu^2$ and $\sigma^2 = \operatorname{Var}(X) / \mu^3$. It is infinite exactly if $\mathbb{E}[X^2] = \infty$. The sum $T_n$ is, up to one term, $N_n - n/\mu$, and $\sigma^2$ is the variance of @cor:renw-clt-counts.
:::

::: solution exr:renw-stationary
1. $V(t) = \sum_{n \ge 0} \mathbb{P}(S'_0 + S_n \le t)$. The term $n = 0$ is $G(t)$. In the term $n \ge 1$ condition on $X_1 = x$. It is the term $n - 1$ at $t - x$, so the sum over $n \ge 1$ is $\mathbb{E}[V(t - X) \mathbf{1}_{\{X \le t\}}]$. Also $V(t) \le 1 + U(t)$, so $V$ is locally bounded.
2. By @prop:renw-equation it is enough that $t / \mu$ is a solution. We have $G(t) = \frac1\mu \int_0^t \mathbb{P}(X > s) \, ds$ and $\mathbb{E}[(t - X)^+] = \int_0^t \mathbb{P}(X \le s) \, ds$. So $G(t) + \frac1\mu \mathbb{E}[(t - X)^+] = \frac1\mu \int_0^t 1 \, ds = \frac t\mu$.
3. Split by the last $S'_n \le t$. By part 2 the mean number of the $S'_n$ in a Borel set of times is its length over $\mu$. So
$$ \begin{aligned} \mathbb{P}(R'_t > r) &= \mathbb{P}(S'_0 > t + r) + \frac1\mu \int_0^t \mathbb{P}(X > t + r - s) \, ds \\ &= \frac1\mu \int_{t + r}^\infty \mathbb{P}(X > v) \, dv + \frac1\mu \int_r^{t + r} \mathbb{P}(X > v) \, dv . \end{aligned} $$
The sum is $\frac1\mu \int_r^\infty \mathbb{P}(X > v) \, dv = \mathbb{P}(S'_0 > r)$.
:::

::: solution exr:renw-blackwell-infinite
1. Let $p_k > 0$, and suppose that $\liminf_i u_{n_i - k} < \alpha$. Pass to a subsequence with $u_{n_i - k} \to \beta < \alpha$. For each $\varepsilon > 0$ all $u_m$ with $m$ large are at most $\alpha + \varepsilon$, and the terms $p_j u_{n - j}$ with $j$ large have a sum of at most $\varepsilon$. So $\alpha = \lim u_{n_i} \le p_k \beta + (1 - p_k)(\alpha + \varepsilon) + \varepsilon$. For small $\varepsilon$ this is less than $\alpha$, a contradiction. Since $\limsup u_{n_i - k} \le \alpha$, the limit is $\alpha$.
2. The shifted sequence $n_i - k$ has the same property, so part 1 can be repeated. So $u_{n_i - j} \to \alpha$ for each $j$ that is a sum of numbers $k$ with $p_k > 0$. These $k$ have the greatest common divisor $1$, since the span is $1$. So all large $j$ are such sums (@lem:markov-aperiodic-power).
3. The events that $n - j$ is the last renewal time up to $n$, for $j = 0, \ldots, n$, form a partition, and they have the probabilities $u_{n-j} \, \mathbb{P}(X > j)$. Apply this at $n = n_i - j_0$. For each $M$ the terms with $j \le M$ give $\sum_{j \le M} \mathbb{P}(X > j) \, u_{n_i - j_0 - j} \le 1$, and as $i \to \infty$, $\alpha \sum_{j \le M} \mathbb{P}(X > j) \le 1$. The sum tends to $\mu = \infty$ as $M \to \infty$, so $\alpha = 0$.
:::

::: solution exr:renw-uniform-split
1. In @eq:renw-age-z take $g(a, y) = 1$ if $a \le u y$ and $y \le x$, and else $0$. The condition $s \le uX$ implies $X > s$, so $z(s) = \mathbb{P}(\frac su \le X \le x)$. This is decreasing in $s$, and its integral is $\mathbb{E}[u X \mathbf{1}_{\{X \le x\}}]$, which is finite. So @lem:renw-dri-monotone and @thm:renw-key give the limit.
2. Let $(V, L)$ have the limit law: $V$ is uniform on $[0, 1]$ and independent of $L$, which has the size-biased law. The limit of $(A_t, R_t)$ is the law of $(VL, (1 - V) L)$, since $(A_t / L_t, L_t)$ converges in law. Given $L = y$, the event $VL > a$, $(1 - V) L > r$ has the probability $(y - a - r)^+ / y$. So the total is $\frac1\mu \mathbb{E}\big[X \cdot \frac{(X - a - r)^+}{X}\big] = \frac1\mu \int_{a + r}^\infty \mathbb{P}(X > s) \, ds$. The limit law has no mass on the boundary of the event, so the probabilities converge.
:::

::: solution exr:renw-blackwell-coupling
1. The steps $X_n - X'_n$ are i.i.d. with the mean $0$. Their law has a density, so no discrete group of numbers carries them, and the smallest closed group is $\mathbb{R}$. The two facts say that $D_n = S_n - S_n^\circ$ with $S_n^\circ = X'_1 + \cdots + X'_n$ comes close to each real number infinitely often. Now $S_n - S'_n = D_n - S'_0$, and $S'_0$ is independent of $(D_n)$. So $K < \infty$ almost surely.
2. $K$ is a stopping time for the $\sigma$-algebras $\mathcal{G}_n$ of $S'_0$ and the first $n$ pairs $(X_i, X'_i)$. Given $\mathcal{G}_K$, the gaps $X_{K+1}, X_{K+2}, \ldots$ and $X'_{K+1}, X'_{K+2}, \ldots$ are both i.i.d. with the law of $X$. So a change from the second list to the first after $K$ does not change the law.
3. Let $M = N_t + 1$ be the index of the first renewal of $S$ after $t$. The number of $n < K$ with $S_n \in J$ is $0$ unless $M < K$, an event in $\mathcal{G}_M$. Given $\mathcal{G}_M$, the mean number of all renewals of $S$ in $J$ is at most $1 + U(h)$. So the mean in question is at most $(1 + U(h)) \, \mathbb{P}(K > N_t + 1)$, which tends to $0$ since $N_t \to \infty$. The same proof works for $S''$ and the indices $n < K$, since $S''_n = S'_n$ there.
4. For $n \ge K$ we have $S_n - S''_n = S_K - S'_K$, so $|S_n - S''_n| < \varepsilon$. So up to errors that tend to $0$, the mean number of the $S_n$ in $(t, t + h]$ is at most the mean number of the $S''_n$ in $(t - \varepsilon, t + h + \varepsilon]$, which is $(h + 2 \varepsilon)/\mu$ by part 2 and @exr:renw-stationary. In the same way it is at least $(h - 2 \varepsilon)/\mu$, from the window $(t + \varepsilon, t + h - \varepsilon]$. So all limit points of $U(t + h) - U(t)$ lie in $[\frac{h - 2 \varepsilon}{\mu}, \frac{h + 2 \varepsilon}{\mu}]$, for each $\varepsilon > 0$.

For a general non-arithmetic law part 1 needs more care, since $X - X'$ can be arithmetic when $X$ is not.
:::

::: solution exr:renw-smith
1. The upper sums of $|z|$ are at most those of $g$, which are finite by @lem:renw-dri-monotone. Let $\varepsilon > 0$, and choose $b$ with $\int_{b - 1}^\infty g(s) \, ds \le \varepsilon$. For $\delta \le 1$ the intervals that start after $b$ add at most $2 \delta \sum_{k \delta \ge b} g(k \delta) \le 2 \int_{b - 1}^\infty g(s) \, ds \le 2 \varepsilon$ to the sum in @eq:renw-dri. The other intervals lie in $[0, b + 1]$. There $z$ is bounded and continuous at almost every point, so it is Riemann integrable, and their part tends to $0$ as $\delta \to 0$.
2. As in @eq:renw-age-z, $\mathbb{P}(Q_t = y) = \mathbb{E}\big[\sum_{n \le N_t} z(t - S_n)\big]$ with $z(s) = \mathbb{P}(X_1 > s, \, Q_s = y)$, where $Q_s$ is the path in the first cycle. We have $z(s) \le g(s) = \mathbb{P}(X > s)$, and $\int_0^\infty g(s) \, ds = \mu$. The function $\mathbf{1}_{\{X_1 > s, \, Q_s = y\}}$ is continuous at $s$ unless the path jumps at $s$ or $X_1 = s$. Each path has countably many such $s$. So by Fubini, for almost every $s$ a jump at $s$ has the probability $0$, and by dominated convergence $z$ is continuous at such $s$. Part 1 and @thm:renw-key give the limit $\frac1\mu \int_0^\infty z(s) \, ds$, which is the claim.
3. The number in the system is regenerative with the cycles of Section 7.7. A cycle is the sum of an exponential idle time and an independent busy time, so its law has a density and is non-arithmetic. Its mean is $\mu = \frac{1}{\lambda (1 - \rho)}$, and the mean time in the state $0$ in one cycle is $\frac1\lambda$. So the limit is $\frac{1/\lambda}{\mu} = 1 - \rho$. The proofs of $\pi(0) = 1 - \rho$ and of this mean use only $\mathbb{E}[B] < \infty$.
:::

::: solution exr:renw-compute
1. The program gives $U(1) = 0.1956$, $U(2) = 0.6646$ and $U(10) = 4.6667$.
2. From the seed 2 for each time, the simulated means are $0.1951$, $0.6639$ and $4.6651$. The variance of $N_{10}$ is close to $\sigma^2 t / \mu^3 = \frac43 \cdot \frac{10}{8} \approx 1.7$, so the standard error of the third mean is about $0.0013$. The difference $0.0016$ is of this size. The first two standard errors are about $0.0004$ and $0.0006$, and the differences $0.0005$ and $0.0007$ are typical too.
3. $\mathbb{E}[X^2] = \mu^2 + \sigma^2 = 4 + \frac43 = \frac{16}{3}$, so the line is $\frac t2 + \frac23 - 1 = \frac t2 - \frac13$. At $t = 10$ it is $4.6667$. The difference from $U(10)$ is far below the error of the simulation.
:::

::: solution exr:renw-lean-slln
Independence of the whole family gives independence of the pairs that the theorem asks for. For the second statement we write $S_n = (S_n / n) \cdot n$ for $n > 0$. The first factor tends to $\mu > 0$ and the second to infinity.

```lean
import Mathlib.Probability.StrongLaw
open MeasureTheory ProbabilityTheory Filter Topology

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} (X : ℕ → Ω → ℝ)
    (hint : Integrable (X 0) P) (hindep : iIndepFun X P)
    (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    ∀ᵐ ω ∂P, Tendsto (fun n : ℕ => (∑ i ∈ Finset.range n, X i ω) / n) atTop
      (𝓝 (∫ ω, X 0 ω ∂P)) :=
  strong_law_ae_real X hint (fun _ _ hij => hindep.indepFun hij) hident

example (S : ℕ → ℝ) (μ : ℝ) (hμ : 0 < μ)
    (h : Tendsto (fun n : ℕ => S n / n) atTop (𝓝 μ)) : Tendsto S atTop atTop := by
  have h2 : Tendsto (fun n : ℕ => S n / n * n) atTop atTop :=
    h.pos_mul_atTop hμ tendsto_natCast_atTop_atTop
  refine h2.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  have : (n : ℝ) ≠ 0 := by positivity
  field_simp
```
:::
