---
title: What it gives
---

By @thm:brvm-main the normal laws of Ann and Bob agree. So some statements of Ann are true for Bob.

::: corollary cor:brvm-credible (Credible sets that are confidence sets) {lean="none: rests on thm:brvm-main"}
Let the conditions of @thm:brvm-main hold, and let $0 < \alpha < 1$.

1. For $a \ne 0$ in $\mathbb{R}^k$ let $\psi = a^{\mathsf T} \theta$, $\psi_0 = a^{\mathsf T} \theta_0$ and $\sigma_a^2 = a^{\mathsf T} I^{-1} a$, and let $q_n(\beta)$ be the $\beta$-quantile of $\psi$ under $\Pi_n$. For each $\beta \in (0, 1)$
$$ \sqrt n \, ( q_n(\beta) - \psi_0 ) = a^{\mathsf T} I^{-1} \Delta_n + \sigma_a \Phi^{-1}(\beta) + o_P(1) . $$ {#eq:brvm-quantile}
So the interval $[q_n(\frac\alpha2), q_n(1 - \frac\alpha2)]$ contains $\psi_0$ with a chance that goes to $1 - \alpha$.
2. Let $T_n$ and $\hat I_n$ be as in @thm:brvm-main, let $G_n(\theta) = n (\theta - T_n)^{\mathsf T} \hat I_n (\theta - T_n)$, and let $r_n$ be the $(1 - \alpha)$-quantile of $G_n(\theta)$ under $\Pi_n$. Then the ellipsoid $\{ \theta : G_n(\theta) \le r_n \}$ contains $\theta_0$ with a chance that goes to $1 - \alpha$.
:::

::: proof
Let $\delta_n$ be the distance in part 1 of @thm:brvm-main, and $\delta_n'$ that in part 2.

*Part 1.* Let $z_n = a^{\mathsf T} I^{-1} \Delta_n$. Under the normal law of the theorem $a^{\mathsf T} h$ has the law $N(z_n, \sigma_a^2)$. So under $\Pi_n$ the distribution function of $\sqrt n \, (\psi - \psi_0)$ differs from $\Phi((t - z_n)/\sigma_a)$ by at most $\delta_n$, for all $t$. At its $\beta$-quantile $t_n$ this gives $\lvert \Phi((t_n - z_n)/\sigma_a) - \beta \rvert \le \delta_n$. So @eq:brvm-quantile follows. The interval contains $\psi_0$ if @eq:brvm-quantile is at most $0$ for $\beta = \frac\alpha2$ and at least $0$ for $1 - \frac\alpha2$. Since $z_n/\sigma_a \Rightarrow N(0, 1)$, the chance goes to $1 - \alpha$ (@thm:wconv-slutsky).

*Part 2.* Under $N(T_n, (n \hat I_n)^{-1})$ the variable $G_n(\theta)$ has the $\chi^2_k$ law. So its distribution function under $\Pi_n$ differs from that of $\chi^2_k$ by at most $\delta_n'$, and $r_n$ goes to the $(1 - \alpha)$-quantile of $\chi^2_k$ in probability. And $G_n(\theta_0) = \Delta_n^{\mathsf T} I^{-1} \Delta_n + o_P(1) \Rightarrow \chi^2_k$ by @thm:lind-multivariate.
:::

::: pitfall pit:brvm-any-set (Not every credible set)
The corollary is false for general sets with the posterior mass $1 - \alpha$. Take the interval of part 1 for a coin and remove the point $\frac12$. The posterior mass does not change, but for a fair coin the set never contains the truth.
:::

## Estimators from the posterior law

::: theorem thm:brvm-bayes-estimators (Posterior median and posterior mean) {lean="none: rests on thm:brvm-main"}
Let the conditions of @thm:brvm-main hold, and let $\psi = a^{\mathsf T} \theta$ and $\psi_0$ be as in @cor:brvm-credible.

1. The posterior median $m_n$ of $\psi$ satisfies $\sqrt n \, (m_n - \psi_0) = a^{\mathsf T} I^{-1} \Delta_n + o_P(1)$.
2. If $\int \lvert \theta \rvert \, d\pi < \infty$, the posterior mean $\bar\theta_n = \int \theta \, d\Pi_n$ satisfies
$$ \sqrt n \, (\bar\theta_n - \theta_0) = I^{-1} \Delta_n + o_P(1) \Rightarrow N(0, I^{-1}) . $$ {#eq:brvm-mean}
:::

::: proof
*Part 1* is @eq:brvm-quantile with $\beta = \frac12$.

*Part 2.* The integral of $\int \lvert \theta \rvert L_n \, d\pi$ over $\mu^n$ is finite, so $\bar\theta_n$ exists with the chance $1$. Let $\delta_n$ be as before. As in step 2 of the last proof there are $M_n \to \infty$ with $M_n \le \varrho \sqrt n$ and $M_n \delta_n \to 0$ in probability. Let $N_n = N(I^{-1} \Delta_n, I^{-1})$. The means of $\tilde\Pi_n$ and $N_n$ differ by at most
$$ 2 M_n \delta_n + \int_{\lvert h \rvert \ge M_n} \lvert h \rvert \, \tilde\Pi_n(dh) + \int_{\lvert h \rvert \ge M_n} \lvert h \rvert \, N_n(dh) . $$
The last term goes to $0$, because $\Delta_n$ is bounded in probability. For the middle term we repeat step 3 of the last proof with the extra factor $\lvert h \rvert$. In place of the bracket there we have
$$ 2 \pi(\theta_0) \int_{\lvert h \rvert \ge M_n} \lvert h \rvert \, e^{-c \lvert h \rvert^2} \, dh + n^{(k + 1)/2} \, e^{-cn \varrho^2} \int \lvert \theta - \theta_0 \rvert \, d\pi \to 0 . $$
And $\phi_n = 0$ has a chance that goes to $1$. So the middle term goes to $0$ in probability.
:::

The maximum likelihood estimator has the same limit law under the conditions of @cor:mzes-mle.

## Hypotheses

*A half-line.* Let $k = 1$, and let the truth $\theta_0$ be the boundary of the hypothesis $\theta \le \theta_0$. By part 1 of @thm:brvm-main $\Pi_n \{ \theta \le \theta_0 \} = \Phi(-\Delta_n/\sqrt I) + o_P(1)$. The first term is the p-value of the one-sided test with the score statistic $\Delta_n/\sqrt I$ and its normal limit law. For $59$ heads in $100$ tosses and the uniform prior the posterior chance of $\theta \le \frac12$ is $0.0364$. The p-value from the score is $\Phi(-1.8) = 0.0359$.

*A point.* The hypothesis $\theta = \theta_0$ needs a prior with a positive mass at the point $\theta_0$. Then @thm:brvm-main does not apply, and the p-value and the posterior chance go separate ways. This is Lindley's paradox (@ex:conj-lindley).

::: check chk:brvm-consequences
1. Which part of @thm:brvm-bayes-estimators needs $\int \lvert \theta \rvert \, d\pi < \infty$, and why can $\bar\theta_n$ fail to exist without it?
2. Under a fixed $\theta < \theta_0$, where does $\Pi_n \{ \theta \le \theta_0 \}$ go?
:::
