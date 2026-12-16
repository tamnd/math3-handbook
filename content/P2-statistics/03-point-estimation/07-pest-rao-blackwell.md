---
title: Rao-Blackwell and Lehmann-Scheffé
---

A help desk receives calls at random, and the numbers of calls in different minutes are independent with the law $\operatorname{Poisson}(\lambda)$. Tom wants the probability that a minute passes with no call, $g(\lambda) = P_\lambda(X = 0) = e^{-\lambda}$. He has the counts $X_1, \dots, X_n$ of $n$ minutes. A crude unbiased estimator looks at the first minute only:
$$ \delta = 1\{X_1 = 0\} , \qquad E_\lambda \delta = P_\lambda(X_1 = 0) = e^{-\lambda} . $$
It is unbiased, but it takes only the values 0 and 1, and it ignores $n - 1$ minutes of data. Its variance is $e^{-\lambda}(1 - e^{-\lambda})$, which does not fall as $n$ grows.

## Conditioning on a sufficient statistic

Let $T$ be sufficient for $\theta$, and let $\delta$ be any estimator of $g(\theta)$ with $E_\theta \delta^2 < \infty$. Put
$$ \delta^*(T) = E_\theta(\delta \mid T) . $$
In general a [[conditional-expectation|conditional expectation]] under $P_\theta$ depends on $\theta$. Here it does not, because the conditional law of the data given $T$ is the same for all $\theta$ (@def:pest-sufficient). So $\delta^*$ is a function of the data only: it is an estimator.

::: theorem thm:pest-rao-blackwell (Rao-Blackwell theorem)
Let $T$ be a sufficient statistic, let $\delta$ be an estimator of $g(\theta)$ with $E_\theta \delta^2 < \infty$ for all $\theta$, and let $\delta^* = E(\delta \mid T)$. Then for every $\theta$:

1. $E_\theta \delta^* = E_\theta \delta$, so $\delta^*$ has the same bias as $\delta$;
2. $\operatorname{MSE}_{\delta^*}(\theta) = \operatorname{MSE}_\delta(\theta) - E_\theta \operatorname{Var}_\theta(\delta \mid T) \le \operatorname{MSE}_\delta(\theta)$;
3. equality holds in 2 only if $\delta = \delta^*$ with probability 1 under $P_\theta$.
:::

::: proof
Fix $\theta$. The tower rule (@thm:tower-rule) gives $E_\theta \delta^* = E_\theta E_\theta(\delta \mid T) = E_\theta \delta$, which is 1. By the conditional variance formula (@thm:total-variance),
$$ \operatorname{Var}_\theta \delta = E_\theta \operatorname{Var}_\theta(\delta \mid T) + \operatorname{Var}_\theta E_\theta(\delta \mid T) = E_\theta \operatorname{Var}_\theta(\delta \mid T) + \operatorname{Var}_\theta \delta^* . $$
Since $\delta$ and $\delta^*$ have the same bias, @thm:pest-bias-variance turns this identity of variances into the identity of mean squared errors in 2. The term $\operatorname{Var}_\theta(\delta \mid T) = E_\theta\big( (\delta - \delta^*)^2 \mid T \big)$ is not negative (@def:conditional-variance), so the inequality holds. Equality means $E_\theta(\delta - \delta^*)^2 = 0$, so $\delta = \delta^*$ with probability 1.
:::

This is the **Rao-Blackwell theorem**. The result appeared in a paper of C. R. Rao in 1945 and in a paper of David Blackwell in 1947 [@rao2008; @blackwell1947]. Lehmann and Scheffé gave it the joint name in 1950 [@rao2008].

::: example ex:pest-poisson-rao-blackwell
In the Poisson model, $T = X_1 + \dots + X_n$ is sufficient (@ex:pest-poisson-sufficient). Given $T = t$, the counts are spread over the $n$ minutes like $t$ balls dropped at random into $n$ boxes. So $X_1$ given $T = t$ has the law $\operatorname{Bin}(t, \frac1n)$ (@def:binomial), and
$$ \delta^*(t) = P(X_1 = 0 \mid T = t) = \Big( 1 - \frac1n \Big)^t . $$
The improved estimator is $(1 - \frac1n)^T$. With $s = 1 - \frac1n$ and $T \sim \operatorname{Poisson}(n\lambda)$, the formula $E s^T = e^{n\lambda(s - 1)}$ gives $E_\lambda \delta^* = e^{-\lambda}$, as the theorem promises, and
$$ E_\lambda (\delta^*)^2 = E_\lambda \big( s^2 \big)^T = e^{n\lambda(s^2 - 1)} = e^{-2\lambda + \lambda/n} , \qquad \operatorname{Var}_\lambda \delta^* = e^{-2\lambda} \big( e^{\lambda/n} - 1 \big) . $$
With $n = 10$ and $\lambda = 1$, the crude estimator has the variance $e^{-1}(1 - e^{-1}) \approx 0.2325$, and the improved one has $e^{-2}(e^{0.1} - 1) \approx 0.01423$, about 16 times smaller. @fig:pest-rao-blackwell shows the two sampling laws. As $n \to \infty$, $n \operatorname{Var}_\lambda \delta^* \to \lambda e^{-2\lambda}$, so the error falls like $\frac{1}{\sqrt n}$.
:::

::: figure fig:pest-rao-blackwell {fig=p2-pest-rao-blackwell width=1}
The sampling laws of two unbiased estimators of $e^{-\lambda}$ for Poisson counts with $n = 10$ and $\lambda = 1$. The crude estimator $1\{X_1 = 0\}$ (grey) takes only the values 0 and 1. Its Rao-Blackwell version $(1 - \frac{1}{10})^T$ (colour) takes the values $0.9^t$, close to the target $e^{-1} \approx 0.37$ (dashed).
:::

The natural estimator $e^{-\bar X_n} = e^{-T/n}$ is biased upward, since $E_\lambda e^{-\bar X_n} = e^{n\lambda(e^{-1/n} - 1)} > e^{-\lambda}$. It differs from $(1 - \frac1n)^T$ only in the factor $-\frac1n$ against $\log(1 - \frac1n)$ in the exponent.

::: pitfall pit:pest-rb-needs-sufficiency (Condition only on a sufficient statistic)
If $T$ is not sufficient, then $E_\theta(\delta \mid T)$ depends on $\theta$, and it is not an estimator. In the Poisson model, condition $\delta = 1\{X_1 = 0\}$ on $U = X_2$, which is not sufficient. Then $X_1$ and $U$ are independent, and $E_\lambda(\delta \mid U) = e^{-\lambda}$: the unknown target itself. The variance inequality holds, but this cannot be computed.
:::

## Complete statistics and the best unbiased estimator

The Rao-Blackwell theorem improves an estimator, but different starting points may lead to different functions of $T$. To show that the result is the best one, we need a property of $T$ that allows only one unbiased function of it.

::: definition def:pest-complete (Complete statistic)
A statistic $T$ is complete for the model, or a **complete statistic**, when, for every function $\phi$ with $E_\theta |\phi(T)| < \infty$ for all $\theta$,
$$ E_\theta \phi(T) = 0 \ \text{ for all } \theta \in \Theta \quad \text{implies} \quad P_\theta\big( \phi(T) = 0 \big) = 1 \ \text{ for all } \theta \in \Theta . $$
:::

So no function of $T$ other than 0 is an unbiased estimator of 0. Equivalently, two functions of $T$ that are unbiased for the same $g(\theta)$ agree with probability 1, because their difference is unbiased for 0.

::: example ex:pest-complete-cases
1. Poisson. $T = \sum_i X_i$ has the law $\operatorname{Poisson}(n\lambda)$. If $E_\lambda \phi(T) = e^{-n\lambda} \sum_t \phi(t) \frac{(n\lambda)^t}{t!} = 0$ for all $\lambda > 0$, then the power series $\sum_t \phi(t) \frac{n^t}{t!} \lambda^t$ is 0 on $(0, \infty)$. So all its coefficients are 0, and $\phi(t) = 0$ for every $t$. The statistic $T$ is complete.
2. Uniform on $(0, \theta)$. $M_n$ has the density $n m^{n-1} \theta^{-n}$. If $\int_0^\theta \phi(m) m^{n-1} \, dm = 0$ for every $\theta > 0$ and $\phi$ is continuous, then the derivative in $\theta$ gives $\phi(\theta) \theta^{n-1} = 0$, so $\phi = 0$. Without continuity the same holds for almost all $\theta$, and $M_n$ is complete.
3. Not complete. For a Bernoulli sample with $n = 2$, the full data $(X_1, X_2)$ is sufficient, but $\phi(X_1, X_2) = X_1 - X_2$ has the mean 0 for every $p$ and is not 0.
:::

For exponential families there is a general result. If the natural parameter space of a $k$-parameter family contains an open set of $\mathbb{R}^k$, then the vector of sums of @prop:pest-expfam-sufficient is complete [@lehmann1998, Section 1.6]. This covers the Bernoulli, Poisson, exponential, normal and gamma models of @ex:pest-expfam-cases.

An unbiased estimator $\delta^*$ of $g(\theta)$ is a **minimum variance unbiased estimator** when $\operatorname{Var}_\theta \delta^* \le \operatorname{Var}_\theta \delta$ for every unbiased estimator $\delta$ of $g(\theta)$ and every $\theta \in \Theta$. Many books say uniformly minimum variance unbiased, or UMVU, because the inequality holds at each $\theta$.

::: theorem thm:pest-lehmann-scheffe (Lehmann-Scheffé theorem)
Let $T$ be a complete sufficient statistic, and let $\psi(T)$ be an unbiased estimator of $g(\theta)$ with $E_\theta \psi(T)^2 < \infty$ for all $\theta$. Then $\psi(T)$ is a minimum variance unbiased estimator of $g(\theta)$. It is the only one: any unbiased estimator with the same variance at every $\theta$ equals $\psi(T)$ with probability 1.
:::

::: proof
Let $\delta$ be any unbiased estimator of $g(\theta)$ with a finite variance, and let $\delta^* = E(\delta \mid T)$, a function of $T$. By @thm:pest-rao-blackwell, $\delta^*$ is unbiased and $\operatorname{Var}_\theta \delta^* \le \operatorname{Var}_\theta \delta$. Both $\delta^*$ and $\psi(T)$ are unbiased functions of $T$, so $E_\theta\big( \delta^* - \psi(T) \big) = 0$ for all $\theta$. Completeness gives $\delta^* = \psi(T)$ with probability 1. Hence $\operatorname{Var}_\theta \psi(T) = \operatorname{Var}_\theta \delta^* \le \operatorname{Var}_\theta \delta$ for every $\theta$. If equality holds for every $\theta$, then part 3 of @thm:pest-rao-blackwell gives $\delta = \delta^* = \psi(T)$ with probability 1.
:::

The theorem comes from the paper of Lehmann and Scheffé of 1950 [@lehmann1950]. It gives a recipe: find a complete sufficient statistic $T$, then solve $E_\theta \psi(T) = g(\theta)$, or condition any unbiased estimator on $T$.

::: example ex:pest-umvu-cases
1. Poisson. $(1 - \frac1n)^T$ is the minimum variance unbiased estimator of $e^{-\lambda}$, and $\bar X_n = \frac Tn$ is the one for $\lambda$.
2. Uniform. $\frac{n+1}{n} M_n$ is an unbiased function of the complete sufficient statistic $M_n$, so it is the minimum variance unbiased estimator of $\theta$. In particular it beats $2\bar X_n$, as @prop:pest-uniform-max found by direct computation.
3. Normal. $(\sum_i X_i, \sum_i X_i^2)$ is complete and sufficient, and $\bar X_n$ and $S_n^2$ are unbiased functions of it. So $\bar X_n$ is the minimum variance unbiased estimator of $\mu$, and $S_n^2$ is the one for $\sigma^2$.
:::

The third case and @prop:pest-s2-mse together show the limit of the theory. $S_n^2$ is the best unbiased estimator of $\sigma^2$, and the biased $\hat\sigma_n^2$ still has a smaller mean squared error. The theorem ranks only the unbiased estimators.

::: check chk:pest-rao-blackwell
1. For a Bernoulli sample, start from $\delta = X_1$ and condition on $T = \sum_i X_i$. What is $E(X_1 \mid T)$?
2. For a Bernoulli sample with $n \ge 2$, show that $\frac{T(T - 1)}{n(n - 1)}$ is unbiased for $p^2$. Why is it the minimum variance unbiased estimator?
3. With $n = 10$ Poisson minutes and $T = 4$ calls, compute $(1 - \frac1n)^T$ and $e^{-\bar X_n}$.
:::
