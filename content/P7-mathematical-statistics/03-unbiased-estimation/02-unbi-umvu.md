---
title: The best unbiased estimator
---

Let $\{P_\theta : \theta \in \Theta\}$ be a model for the data $X$, and let $\psi \colon \Theta \to \mathbb{R}$ be a function. An [[unbiased-estimator|unbiased estimator]] of $\psi(\theta)$ is a statistic $\delta = \delta(X)$ with $E_\theta \lvert \delta \rvert < \infty$ and $E_\theta \delta = \psi(\theta)$ for every $\theta \in \Theta$.

We call $\delta$ *best unbiased at* $\theta_0$ if $\operatorname{Var}_{\theta_0} \delta < \infty$ and no unbiased estimator of $\psi(\theta)$ has a smaller variance at $\theta_0$. If this holds at every $\theta_0 \in \Theta$, then $\delta$ is a *best unbiased* estimator, the [[umvu-estimator|minimum variance unbiased estimator]] of P2.

## Estimators of zero

::: definition def:unbi-zero (Unbiased estimator of zero)
An **unbiased estimator of zero** is a statistic $U = U(X)$ with $E_\theta \lvert U \rvert < \infty$ and $E_\theta U = 0$ for every $\theta \in \Theta$.
:::

If $\delta$ is an unbiased estimator of $\psi(\theta)$, then all others are $\delta + U$ with such a $U$. To find the best one at $\theta_0$ we look for the shortest vector in this set (@fig:unbi-zero-estimators).

::: theorem thm:unbi-zero-covariance (Best means uncorrelated with zero) {lean="none: the exercise at the end of the chapter has the algebraic part"}
Let $\delta$ be an unbiased estimator of $\psi(\theta)$, let $\theta_0 \in \Theta$, and let $\operatorname{Var}_{\theta_0} \delta < \infty$.

1. The estimator $\delta$ is best unbiased at $\theta_0$ if and only if $E_{\theta_0}(\delta U) = 0$ for every unbiased estimator $U$ of zero with $E_{\theta_0} U^2 < \infty$.
2. If $\delta$ and $\delta'$ are both best unbiased at $\theta_0$, then $\delta = \delta'$ $P_{\theta_0}$-almost surely.
:::

::: proof
Let $U$ be as in part 1. For real $t$ the statistic $\delta + tU$ is an unbiased estimator of $\psi(\theta)$, and at $\theta_0$
$$ \operatorname{Var}_{\theta_0} (\delta + tU) = \operatorname{Var}_{\theta_0} \delta + 2t \, E_{\theta_0}(\delta U) + t^2 E_{\theta_0} U^2 , $$ {#eq:unbi-parabola}
because $E_{\theta_0} U = 0$. Let $\delta$ be best unbiased at $\theta_0$. Then the right side is never below its value at $t = 0$, so its derivative at $t = 0$ vanishes. This is $E_{\theta_0}(\delta U) = 0$.

Conversely, suppose that $E_{\theta_0}(\delta U) = 0$ for all these $U$. Let $\delta'$ be an unbiased estimator of $\psi(\theta)$ with a finite variance at $\theta_0$. Then $U = \delta' - \delta$ is an unbiased estimator of zero with $E_{\theta_0} U^2 < \infty$. By @eq:unbi-parabola with $t = 1$ we get $\operatorname{Var}_{\theta_0} \delta' = \operatorname{Var}_{\theta_0} \delta + E_{\theta_0} U^2 \ge \operatorname{Var}_{\theta_0} \delta$. If the two variances are equal, then $E_{\theta_0} U^2 = 0$. This is part 2.
:::

Lehmann and Scheffé used this idea in 1950 [@lehmann1950]. The mean of $U$ must be $0$ under every $P_\theta$, but the variance and the covariance are taken only at $\theta_0$.

::: figure fig:unbi-zero-estimators {fig=p7-unbi-zero-estimators width=0.7}
Estimators as vectors, for the model of @ex:unbi-integers at $p = \frac12$. The origin is the constant $p$, and lengths are standard deviations at $p = \frac12$. The line contains all unbiased estimators $\delta + aX$ of $p$. The best one at $p = \frac12$ is the foot of the perpendicular from the origin. It has the length $0.354$, and $\delta$ has the length $0.5$.
:::

::: example ex:unbi-integers (A model on the integers from $-1$)
Let $0 < p < 1$ and $q = 1 - p$, and let $X$ have the values $-1, 0, 1, 2, \ldots$ with
$$ P_p(X = -1) = p , \qquad P_p(X = j) = q^2 p^j \quad (j = 0, 1, 2, \ldots) . $$ {#eq:unbi-integers}
The sum of the chances is $p + \frac{q^2}{q} = 1$.

*All estimators of zero.* Let $U$ be an unbiased estimator of zero. Then $\sum_{j \ge 0} U(j) p^j = -U(-1) \, p \, (1 - p)^{-2} = -U(-1) \sum_{j \ge 0} j p^j$ for all $p \in (0, 1)$. Both power series converge absolutely, so their coefficients agree (@cor:ps-uniqueness), and $U(j) = -U(-1) \, j$. With $a = -U(-1)$ this is $U(j) = aj$ for all $j \ge -1$. So the unbiased estimators of zero are exactly the multiples $aX$. In particular $X$ has the mean $0$, and its variance is $p + q^2 \sum_j j^2 p^j = \frac{2p}{q}$.

*The best estimators at each $p$.* Let $\delta$ be best unbiased for some function $\psi(p)$, at every $p$. By @thm:unbi-zero-covariance $E_p(\delta X) = 0$ for all $p$. So $\delta X$ is an unbiased estimator of zero, and $\delta(j) j = aj$ for some $a$. Hence $\delta(j) = a$ for $j \ne 0$, and $\delta(0) = b$ is free. Conversely, each such $\delta$ is bounded, and $\delta X = aX$ has the mean $0$, so $\delta$ is best unbiased. Its mean is $a + (b - a) q^2$. So the functions with a best unbiased estimator are exactly the functions $a + c \, (1 - p)^2$.

*The parameter itself.* The indicator $\delta$ of $\{X = -1\}$ is an unbiased estimator of $p$, with the variance $pq$. All others are $\delta + aX$. Since $E_p(\delta X) = -p$, the best one at a point $p_0$ has $a = \frac{p_0}{2p_0/q_0} = \frac{1 - p_0}{2}$. Its variance at $p_0$ is $p_0 q_0 - \frac{p_0^2}{2p_0/q_0} = \frac12 p_0 q_0$, half of the variance of $\delta$. The best $a$ depends on $p_0$. So there is no best unbiased estimator of $p$.
:::

## Complete statistics

If a [[sufficient-statistic|sufficient statistic]] is also [[complete-statistic|complete]], no estimator of zero gets in the way. P2 has the next theorem for real parameters and the variance (@thm:pest-lehmann-scheffe). It holds for vectors and for every convex loss.

::: theorem thm:unbi-convex-loss (Best for every convex loss) {lean="none: Mathlib has no complete statistics"}
Let $T$ be a complete sufficient statistic, let $\psi \colon \Theta \to \mathbb{R}^m$, and suppose that $\psi(\theta)$ has an unbiased estimator.

1. There is a measurable $\eta$ such that $\eta(T)$ is an unbiased estimator of $\psi(\theta)$. If $\eta_1(T)$ is another one, then $\eta_1(T) = \eta(T)$ $P_\theta$-almost surely for every $\theta$.
2. Let $a \mapsto L(\theta, a)$ be a convex loss on $\mathbb{R}^m$ for each $\theta$. Then $R(\theta, \eta(T)) \le R(\theta, \delta)$ for every $\theta$ and every unbiased estimator $\delta$ of $\psi(\theta)$.
3. In part 2 let $L(\theta, \cdot)$ be strictly convex at one $\theta$, and let $R(\theta, \eta(T)) < \infty$. If $R(\theta, \delta) = R(\theta, \eta(T))$, then $\delta = \eta(T)$ $P_\theta$-almost surely.
:::

::: proof
Let $\delta$ be any unbiased estimator of $\psi(\theta)$. Then $E_\theta \lvert \delta \rvert < \infty$ for every $\theta$, and the set of actions is $\mathbb{R}^m$. So part 2 of @thm:dcsn-rao-blackwell gives a measurable $\eta_\delta$ with $\eta_\delta(T) = E_\theta(\delta \mid T)$ for every $\theta$. Its mean is $E_\theta \delta = \psi(\theta)$, and $R(\theta, \eta_\delta(T)) \le R(\theta, \delta)$ for every $\theta$.

If $\eta(T)$ and $\eta_1(T)$ are both unbiased for $\psi(\theta)$, then each coordinate of $\eta(T) - \eta_1(T)$ has the mean $0$ under every $P_\theta$. By completeness it is $0$ almost surely under every $P_\theta$. This is part 1. So $\eta_\delta(T) = \eta(T)$ almost surely under every $P_\theta$, for every $\delta$, and part 2 follows. In part 3 the two risks are equal and finite, and part 3 of @thm:dcsn-rao-blackwell applies.
:::

For $m = 1$ and the squared loss the risk is the variance. If $\operatorname{Var}_\theta \eta(T) < \infty$ for all $\theta$, then $\eta(T)$ is the best unbiased estimator. For the ten counts $S$ is sufficient and complete (@thm:smod-full-rank-complete, with $\eta = \ln \lambda \in \mathbb{R}$). So $0.9^S$ is best among the unbiased estimates, and this holds also for the mean absolute error.

The theorem compares only estimators without bias. In @ex:unbi-integers the data $X$ is sufficient but not complete.

::: check chk:unbi-umvu
1. Let $\delta_1$ and $\delta_2$ be best unbiased estimators of $\psi_1(\theta)$ and $\psi_2(\theta)$. Why is $\delta_1 + \delta_2$ best unbiased for $\psi_1(\theta) + \psi_2(\theta)$?
2. In @ex:unbi-integers find the best unbiased estimator of $p(2 - p)$.
3. Let $X$ have the law $N(\theta, 1)$, $\theta \in \mathbb{R}$. Find an unbiased estimator of $\theta^2$, and show that it is the best one. Which of its values make no sense?
:::
