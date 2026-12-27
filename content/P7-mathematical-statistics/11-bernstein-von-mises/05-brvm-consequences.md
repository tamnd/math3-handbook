---
title: What it gives
---

Ann speaks of a random parameter and Bob of random data. By @thm:brvm-main their normal laws agree. So some statements of Ann are true for Bob.

::: corollary cor:brvm-credible (Credible sets that are confidence sets) {lean="none: rests on thm:brvm-main"}
Let the conditions of @thm:brvm-main hold, and let $0 < \alpha < 1$.

1. For $a \ne 0$ in $\mathbb{R}^k$ let $q_n(\beta)$ be the $\beta$-quantile of $a^{\mathsf T} \theta$ under $\Pi_n$, and let $\sigma_a^2 = a^{\mathsf T} I^{-1} a$. For each $\beta \in (0, 1)$
$$ \sqrt n \, \big( q_n(\beta) - a^{\mathsf T} \theta_0 \big) = a^{\mathsf T} I^{-1} \Delta_n + \sigma_a \Phi^{-1}(\beta) + o_P(1) . $$ {#eq:brvm-quantile}
So the interval $[q_n(\frac\alpha2), q_n(1 - \frac\alpha2)]$ contains $a^{\mathsf T} \theta_0$ with a chance that goes to $1 - \alpha$.
2. Let $T_n$ and $\hat I_n$ be as in @thm:brvm-main, let $G_n(\theta) = n (\theta - T_n)^{\mathsf T} \hat I_n (\theta - T_n)$, and let $r_n$ be the $(1 - \alpha)$-quantile of $G_n(\theta)$ under $\Pi_n$. Then the ellipsoid $\{ \theta : G_n(\theta) \le r_n \}$ contains $\theta_0$ with a chance that goes to $1 - \alpha$.
:::

::: proof
Let $\delta_n$ be the distance in part 1 of @thm:brvm-main, and $\delta_n'$ the one in part 2.

*Part 1.* Let $m_n = a^{\mathsf T} I^{-1} \Delta_n$. Under the normal law of the theorem $a^{\mathsf T} h$ has the law $N(m_n, \sigma_a^2)$. So under $\Pi_n$ the distribution function of $\sqrt n \, (a^{\mathsf T} \theta - a^{\mathsf T} \theta_0)$ differs from $\Phi((t - m_n)/\sigma_a)$ by at most $\delta_n$, for all $t$. At its $\beta$-quantile $t_n$ this gives $\lvert \Phi((t_n - m_n)/\sigma_a) - \beta \rvert \le \delta_n$. The inverse $\Phi^{-1}$ is continuous at $\beta$, and @eq:brvm-quantile follows. The interval contains $a^{\mathsf T} \theta_0$ if the right side of @eq:brvm-quantile is at most $0$ for $\beta = \frac\alpha2$ and at least $0$ for $1 - \frac\alpha2$. Since $m_n/\sigma_a \Rightarrow N(0, 1)$, the chance goes to $1 - \alpha$ (@thm:wconv-slutsky).

*Part 2.* Under $N(T_n, (n \hat I_n)^{-1})$ the variable $G_n(\theta)$ has the $\chi^2_k$ law. So its distribution function under $\Pi_n$ differs from that of $\chi^2_k$ by at most $\delta_n'$, and $r_n$ goes to the $(1 - \alpha)$-quantile of $\chi^2_k$ in probability. And $G_n(\theta_0) = \Delta_n^{\mathsf T} I^{-1} \Delta_n + o_P(1) \Rightarrow \chi^2_k$ by @thm:lind-multivariate.
:::

::: pitfall pit:brvm-any-set (Not every credible set)
The corollary is false for a general set with the posterior mass $1 - \alpha$. Take the interval of part 1 for a coin and remove all rational numbers. The posterior mass does not change. But if the coin is fair, the set never contains the truth $\frac12$. The theorem controls the posterior law at a fixed $\theta_0$, and $\theta_0$ is one point.
:::

## Estimators from the posterior law

::: theorem thm:brvm-bayes-estimators (Posterior median and posterior mean) {lean="none: rests on thm:brvm-main"}
Let the conditions of @thm:brvm-main hold.

1. The posterior median $m_n$ of $a^{\mathsf T} \theta$ satisfies $\sqrt n \, (m_n - a^{\mathsf T} \theta_0) = a^{\mathsf T} I^{-1} \Delta_n + o_P(1)$.
2. If $\int \lvert \theta \rvert \, d\pi < \infty$, the posterior mean $\bar\theta_n = \int \theta \, d\Pi_n$ satisfies
$$ \sqrt n \, (\bar\theta_n - \theta_0) = I^{-1} \Delta_n + o_P(1) \Rightarrow N(0, I^{-1}) . $$ {#eq:brvm-mean}
:::

::: proof
*Part 1* is @eq:brvm-quantile with $\beta = \frac12$.

*Part 2.* The integral of $\int \lvert \theta \rvert L_n \, d\pi$ over $\mu^n$ is $\int \lvert \theta \rvert \, d\pi$. So $\bar\theta_n$ exists with the chance $1$. Let $\delta_n$ be as before. As in step 2 of the last proof there are $M_n \to \infty$ with $M_n \le \varrho \sqrt n$ and $M_n \delta_n \to 0$ in probability. Let $N_n = N(I^{-1} \Delta_n, I^{-1})$. The means of $\tilde\Pi_n$ and $N_n$ differ by at most
$$ 2 M_n \delta_n + \int_{\lvert h \rvert \ge M_n} \lvert h \rvert \, \tilde\Pi_n(dh) + \int_{\lvert h \rvert \ge M_n} \lvert h \rvert \, N_n(dh) . $$
The last term goes to $0$, because $\Delta_n$ is bounded in probability. For the middle term we repeat step 3 of the last proof with the extra factor $\lvert h \rvert = \sqrt n \, \lvert \theta - \theta_0 \rvert$. In place of the bracket there we now have
$$ 2 \pi(\theta_0) \int_{\lvert h \rvert \ge M_n} \lvert h \rvert \, e^{-c \lvert h \rvert^2} \, dh + n^{(k + 1)/2} \, e^{-cn \varrho^2} \int \lvert \theta - \theta_0 \rvert \, d\pi \to 0 . $$
The denominator is the same. The tests $\phi_n$ have only the values $0$ and $1$, and $\phi_n = 0$ has a chance that goes to $1$. So the middle term goes to $0$ in probability.
:::

This is the limit law of the maximum likelihood estimator under the conditions of @cor:mzes-mle. The difference of the two estimators is $o_P(1/\sqrt n)$. In which sense no other estimator does better is the subject of Chapter 12.

::: example ex:brvm-normal-prior (A normal mean)
Let $P_\theta = N(\theta, 1)$ with the prior $N(0, \tau^2)$. The posterior law is normal with the variance $(n + \tau^{-2})^{-1}$ and the mean $\bar\theta_n = \frac{n \bar X}{n + \tau^{-2}}$. So $\bar\theta_n - \bar X = -\frac{\bar X}{1 + n \tau^2}$, which has the order $\frac1n$ and not $\frac{1}{\sqrt n}$.
:::

## Hypotheses

*A half-line.* Let $k = 1$, and let $\theta_0$ be the boundary of the hypothesis $\theta \le \theta_0$. By part 1 of @thm:brvm-main
$$ \Pi_n \{ \theta \le \theta_0 \} = \Phi \Big( {-\frac{\Delta_n}{\sqrt I}} \Big) + o_P(1) \quad \text{under } P_{\theta_0} . $$ {#eq:brvm-one-sided}
The first term on the right is the p-value of the one-sided test that rejects for large values of the score statistic $\Delta_n/\sqrt I$, with its normal limit law. So the posterior chance of the hypothesis and this p-value have a difference that goes to $0$ in probability, and both have a uniform limit law. For $59$ heads in $100$ tosses and the uniform prior the posterior chance of $\theta \le \frac12$ is $0.0364$. The p-value from the score is $\Phi(-1.8) = 0.0359$, and the exact one is $0.0443$.

*A point.* For the hypothesis $\theta = \theta_0$ one needs a prior with a positive mass at the point $\theta_0$. Such a prior has no density there, so @thm:brvm-main does not apply, and the p-value and the posterior chance go separate ways. This is Lindley's paradox (@ex:conj-lindley). Section 11.7 has the rule behind it.

::: check chk:brvm-consequences
1. For $k = 1$, does the interval of the values with the highest posterior density have the limit coverage $1 - \alpha$, if it is an interval between two quantiles $q_n(\beta_n)$ and $q_n(1 - \alpha + \beta_n)$ with $\beta_n \to \frac\alpha2$?
2. Which part of @thm:brvm-bayes-estimators needs $\int \lvert \theta \rvert \, d\pi < \infty$, and why can $\bar\theta_n$ fail to exist without it?
3. Under a fixed $\theta < \theta_0$, where does $\Pi_n \{ \theta \le \theta_0 \}$ go?
:::
