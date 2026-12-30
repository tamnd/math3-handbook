---
title: Exercises
---

::: exercise exr:popu-steepest {level=1}
A solution of $x' = f(x)$ with $f(x) = x g(x)$ climbs fastest where $f$ is largest.

1. For the Gompertz law $g(x) = r \ln(K/x)$ of @ex:popu-gompertz, show that the steepest point is $x = K/e$, and that a solution with $0 < x_0 < K/e$ passes it at the time $t^* = \ln(\ln(K/x_0))/r$.
2. Evaluate $t^*$ for $K = 100$, $r = 0.5$ and $x_0 = 1$.
3. Find the steepest point for the law $g(x) = r(1 - (x/K)^\theta)$ with $\theta > 0$. Check that $\theta = 1$ gives $K/2$.
:::

::: exercise exr:popu-return-time {level=1}
Find the return time at the carrying capacity $K$ for the logistic law, for the Gompertz law and for the law $g(x) = (1 - x/1000)(x/100 - 1)$ of @ex:popu-allee. For the last law, compute $f'(100)$ with $f(x) = x g(x)$, and explain why the threshold has no return time.
:::

::: exercise exr:popu-allee-graph {level=1}
Draw the graphs of $f(x) = x g(x)$ on $[0, 5]$ for the two laws below. Find the equilibria, draw the phase line, and say which equilibria attract. Which law has a strong Allee effect, and which one has an Allee effect that is not strong?

1. $g(x) = (x - 1)(4 - x)/4$.
2. $g(x) = (1 + x)(4 - x)/4$.
:::

::: exercise exr:popu-effort-yield {level=1}
Take @eq:popu-effort with $r = 0.4$ and $K = 1000$.

1. Let $0 < Y < rK/4$. Show that exactly two efforts give the yield $Y$ at equilibrium, namely $E_\pm = \frac{r}{2} \big( 1 \pm \sqrt{1 - 4Y/(rK)} \big)$.
2. For $Y = 75$, find the two efforts, the two stocks and the two return times.
3. Which of the two efforts would you choose, and why?
:::

::: exercise exr:popu-bh-hand {level=1}
Take the Beverton-Holt map @eq:popu-beverton-holt with $R = 2$ and $M = 50$, and $x_0 = 10$. Compute $x_1, \dots, x_4$ by hand. Then check $x_4$ with the recurrence for $u_n = 1/x_n$ from the proof of @prop:popu-beverton-holt, and find the limit.
:::

::: exercise exr:popu-slow-collapse {level=2}
Take @eq:popu-quota with $a = r/K$, $\delta = H - rK/4 > 0$ and a start $x_0 > K/2$, and let $T(\delta)$ be the time at which the stock is empty.

1. Show that $T(\delta) \sqrt{a \delta} \to \pi$ as $\delta \to 0$.
2. For $r = 0.4$, $K = 1000$, $x_0 = 1000$ and $H = 101$, compute $T$ from @eq:popu-collapse-time.
3. A quota 1 percent above the maximum yield empties the stock, but slowly. Where does the solution spend most of this time? Explain why a manager who watches the stock for twenty years can miss the danger.
:::

::: exercise exr:popu-budworm-scaling {level=2}
The budworm model in its own units reads $N' = \rho N (1 - N/\kappa) - B N^2/(A^2 + N^2)$, with positive constants $\rho$, $\kappa$, $A$ and $B$.

1. Put $x = N/A$ and $s = Bt/A$. Show that $x$ solves @eq:popu-budworm in the time $s$, with $r = \rho A/B$ and $q = \kappa/A$.
2. Take $q = 3\sqrt3$. Show that $S(\sqrt3) = S'(\sqrt3) = 0$ and $S''(\sqrt3) > 0$, with $S$ from the proof of @thm:popu-budworm-cusp.
3. Deduce that $R'(\sqrt3) = R''(\sqrt3) = 0$ and $R'''(\sqrt3) > 0$. So at the cusp, $R(x) - r$ has a triple zero at $\sqrt3$, where the three equilibria merge into one.
:::

::: exercise exr:popu-gompertz-effort {level=2}
Take the Gompertz law with a fixed effort, $x' = r x \ln(K/x) - E x$ with $E > 0$.

1. Show that every solution with $x_0 > 0$ tends to $x_E = K e^{-E/r}$.
2. Show that the yield $E x_E$ is largest at $E = r$, with the value $rK/e$, and that the return time is $1/r$ for every $E$.
3. Compare with @prop:popu-effort for $r = 0.4$ and $K = 1000$. Which law allows the larger yield, and which one keeps a stock that returns faster after a bad year?
:::

::: exercise exr:popu-rhythm-capacity {level=2}
Let $x^*$ be the periodic solution of @thm:popu-periodic, and write $\langle f \rangle$ for the mean over one period.

1. Show that $\langle r (1 - x^*/K) \rangle = 0$ and $\langle r/x^* \rangle = \langle r/K \rangle$.
2. Let $r > 0$ everywhere, and let $K$ be continuous. Show that $x^*$ increases exactly where $x^* < K$, and that $x^*(t_0) = K(t_0)$ for some $t_0$.
3. Deduce that the largest and the smallest values of $x^*$ lie on the graph of $K$. Check this with the numbers of @ex:popu-seasons.
:::

::: exercise exr:popu-period-map {level=2 compute=true}
Take $T = 1$ and $K(t) = 100(1 + 0.5 \sin 2\pi t)$, as in @ex:popu-seasons, with the constant rates $r = 0.25$ and $r = 4$.

1. Compute the map $P$ over one period with the function `Periodic` of the examples, or with your own Runge-Kutta program, and find $x^*(0)$ from its fixed point.
2. Iterate $P$ four times from $x(0) = 50$, and compare the speed of approach with the factor $e^{-r}$.
3. Find the largest value, the smallest value and the mean of $x^*$. Compare the mean with the bounds $86.60$ and $100$ of @prop:popu-variable-capacity, and explain the trend as $r$ grows.
:::

::: exercise exr:popu-ricker-two-cycle {level=2}
Prove directly that the Ricker map @eq:popu-ricker has no cycle of period $2$ for $0 < r \le 2$. Suppose that $p \ne q$ are positive with $f(p) = q$ and $f(q) = p$.

1. Take logarithms and show that $p + q = 2$.
2. Write $p = 1 - y$ and $q = 1 + y$ with $0 < y < 1$, and use @eq:popu-artanh to reach a contradiction.
3. Show that for $r > 2$ the map has exactly one cycle of period $2$, and find it to four decimals for $r = 2.3$.
:::

::: exercise exr:popu-critical-colony {level=2}
Take the linear birth and death process with $\lambda = \mu$.

1. Solve the Riccati equation $p' = \lambda (1 - p)^2$, $p(0) = 0$, by separation of variables, and so derive the formula $p(t) = \lambda t/(1 + \lambda t)$ of @prop:popu-extinct-by.
2. For $m$ colonists, find the median time to extinction, the time $t$ with $p(t)^m = 1/2$. Evaluate it for $\lambda = 1$ and $m = 1$ and $m = 10$.
3. For $m = 1$, show that $\mathbb{E}[\min(T, t)] = \ln(1 + \lambda t)/\lambda$. Explain how this agrees with $\mathbb{E}[T] = \infty$ in @prop:popu-mean-extinction.
:::

::: exercise exr:popu-delay-oscillation {level=3}
Take the linear delay equation $v'(s) = -\alpha v(s - 1)$ with $\alpha > 0$. Call a solution oscillating if it is neither positive on some interval $[s_0, \infty)$ nor negative on such an interval.

1. Let $\alpha \le 1/e$. Show that @eq:popu-characteristic has a real root $\lambda$, so that $e^{\lambda s}$ is a positive solution.
2. Let $\alpha > 1/e$, and suppose that $v > 0$ on $[s_0, \infty)$. Show that $v$ decreases on $[s_0 + 1, \infty)$. Then show that $w(s) = v(s - 1)/v(s)$ satisfies $1 \le w(s) \le 4/\alpha^2$ for large $s$.
3. Show that $w(s) = \exp \big( \alpha \int_{s-1}^{s} w(\sigma) \, d\sigma \big)$ for large $s$. Let $L = \liminf_{s \to \infty} w(s)$, show that $L \ge e^{\alpha L}$, and reach a contradiction with $e^y \ge e y$.
4. Deduce that for $\alpha > 1/e$ every solution oscillates.
:::

::: exercise exr:popu-periodic-effort {level=3}
A fleet works with an effort $E(t) \ge 0$ that is continuous with period $T$, so that $x' = r x (1 - x/K) - E(t) x$ with $r, K > 0$. Let $\bar E = \frac1T \int_0^T E(t) \, dt$. The rate $r - E(t)$ may be negative for part of the year.

1. Let $\bar E < r$. Show that there is exactly one positive solution $x^*$ with period $T$, and that $x(t) - x^*(t) \to 0$ for every solution with $x(0) > 0$. Use $y = 1/x$, as in the proof of @thm:popu-periodic, but do not assume $r - E(t) \ge 0$.
2. Show that the mean of $x^*$ over one period is $K(1 - \bar E/r)$.
3. Let $\bar E \ge r$. Show that every solution tends to $0$.
:::

::: exercise exr:popu-variance {level=3}
Take the linear birth and death process with $\lambda \ne \mu$, and let $F(s, t) = \mathbb{E}[s^{N(t)}]$ for $N(0) = 1$ and $0 \le s < 1$.

1. Show that $F$ solves $\partial_t F = \mu + \lambda F^2 - (\lambda + \mu) F$ with $F(s, 0) = s$. Use the backward equation, as in the proof of @prop:popu-extinct-by, for every target state.
2. Solve this equation, and show that $\mathbb{E}[N(t)] = e^{\rho t}$ and $\mathbb{E}[N(t)(N(t) - 1)] = 2\lambda e^{\rho t}(e^{\rho t} - 1)/\rho$, where $\rho = \lambda - \mu$.
3. Deduce that for $N(0) = m$ the variance is $m \frac{\lambda + \mu}{\lambda - \mu} e^{\rho t} (e^{\rho t} - 1)$. Evaluate the mean and the standard deviation for the ten colonists at $t = 5$, and compare them.
:::

::: exercise exr:popu-allee-chance {level=3}
Take a birth and death process on $\{0, 1, 2, \dots\}$ with the rates $q(n, n + 1) = \lambda_n > 0$ and $q(n, n - 1) = \mu_n > 0$ for $n \ge 1$, where the state $0$ absorbs. Let $L > m \ge 1$.

1. Let $h(n)$ be the probability that the chain from $n$ reaches $L$ before $0$. Show that
$$ h(m) = \frac{\sum_{k=0}^{m-1} \pi_k}{\sum_{k=0}^{L-1} \pi_k} , \qquad \pi_0 = 1 , \quad \pi_k = \prod_{i=1}^{k} \frac{\mu_i}{\lambda_i} . $$
2. Take $\lambda_n = 2n^2/(n + 5)$ and $\mu_n = n$. Show that the per capita rate $\lambda_n/n - \mu_n/n$ is negative below $5$ and positive above $5$, and that the law $g(x) = (x - 5)/(x + 5)$ has an Allee effect in the sense of @def:popu-allee. The size $5$ plays the part of the threshold $A$ there. The process has no carrying capacity; we only ask whether it reaches $L$.
3. Compute $h(m)$ for $L = 10$ and $m = 1, 3, 5, 8$, and compare it with the linear process with $\lambda = 2$ and $\mu = 1$.
:::

::: exercise exr:popu-lean {level=2 lean=true}
Prove in Lean, with Mathlib, the inequality $x e^{2(1 - x)} < 2 - x$ for $0 < x < 1$, which is the wedge of @lem:popu-ricker-wedge for $r = 2$. Put $y = 1 - x$. Bound $\ln(1 + y) - \ln(1 - y)$ from below by the first two terms of its series, with `Real.hasSum_log_sub_log_of_abs_lt_one` and `sum_le_hasSum`. Then apply the exponential.
:::

## Talk about it

- Pearl and Reed fitted three numbers and called the result a law of growth. What would make you trust a growth law more than a good fit to past counts?
- A quota and an effort can take the same catch from a stock. Explain to a fisheries manager why the two rules behave differently after a bad year.
- The logistic equation says that ten colonists with $\lambda = 1.2$ and $\mu = 1$ always succeed, and the birth and death process says that they fail with probability $0.16$. Which model is right, and when does the difference matter?
- The budworm model has an outbreak that a small change of $r$ can start and only a large change can stop. Can you name another system in nature or society that behaves in this way?
