---
title: Effective sample size
---

After a run we want one number that says how much the weights have cost. If a few weights carry most of the sum, the run is worth only a few samples. The effective sample size makes this exact, and this section proves its limit. It also shows what the number cannot see.

## The definition

::: definition def:imps-effective-sample-size (Effective sample size) {lean="none: Mathlib has no name for this quantity"}
Let $w_1, \dots, w_n \ge 0$ be weights, not all 0. Their **effective sample size** is

$$ \mathrm{ESS} = \frac{\big( \sum_{i=1}^{n} w_i \big)^2}{\sum_{i=1}^{n} w_i^2} . $$
:::

The ESS does not change when all weights are multiplied by one constant, so the unnormalized weights $w_u(X_i)$ give the same value. By the inequality of Cauchy and Schwarz, $(\sum_i w_i)^2 \le n \sum_i w_i^2$, so $1 \le \mathrm{ESS} \le n$. It equals $n$ when all weights are equal, and 1 when one weight is positive and the others are 0.

Here is one reason for the name. Let the normalized weights $\bar{w}_i = w_i/\sum_j w_j$ be fixed, and let $f_1, \dots, f_n$ be independent with the variance $\sigma^2$. Then $\operatorname{Var}\sum_i \bar{w}_i f_i = \sigma^2 \sum_i \bar{w}_i^2 = \sigma^2/\mathrm{ESS}$. This is the variance of a plain mean of $\mathrm{ESS}$ values. In importance sampling the weights and the values $f(X_i)$ are not independent, so this is a guide and not a theorem. Kong, Liu and Wong gave this rule for sequential imputation [@kong1994; @liu1996, p. 922].

## The limit

For the limit we need one more quantity. Let $w = \pi/q$ be the normalized weight, so that $\mathbb{E}_q w = 1$ when $q > 0$ wherever $\pi > 0$. The *chi-square distance* of $\pi$ from $q$ is $\chi^2(\pi \| q) = \mathbb{E}_q w^2 - 1 = \operatorname{Var}_q w$.

::: proposition prop:imps-ess-limit (The limit of the effective sample size) {lean="none: the strong law is ProbabilityTheory.strong_law_ae; the statement is not in Mathlib"}
Let $q > 0$ wherever $\pi > 0$, let $X_1, X_2, \dots$ be independent with the density $q$, and let $\mathrm{ESS}_n$ be the effective sample size of $w_u(X_1), \dots, w_u(X_n)$. Then almost surely

$$ \frac{\mathrm{ESS}_n}{n} \to \frac{(\mathbb{E}_q w)^2}{\mathbb{E}_q w^2} = \frac{1}{1 + \chi^2(\pi \| q)} , $$

where the right side is 0 when $\mathbb{E}_q w^2 = \infty$.
:::

::: proof
Since $\mathrm{ESS}_n$ does not depend on the scale, take $w_u = w$. Let $W_i = w(X_i)$. Then

$$ \frac{\mathrm{ESS}_n}{n} = \frac{\big( \frac{1}{n}\sum_i W_i \big)^2}{\frac{1}{n}\sum_i W_i^2} . $$

The $W_i$ are independent with one law and the mean $\mathbb{E}_q w = \int \pi \, d\lambda = 1$, so the numerator tends to 1 almost surely by the strong law (@prop:slaw-iid-truncation). If $\mathbb{E}_q w^2 < \infty$, the strong law also gives $\frac{1}{n}\sum_i W_i^2 \to \mathbb{E}_q w^2 = 1 + \chi^2(\pi \| q)$, and the claim follows.

If $\mathbb{E}_q w^2 = \infty$, fix $M > 0$. The strong law for the bounded variables $\min(W_i^2, M)$ gives

$$ \liminf_{n} \frac{1}{n} \sum_i W_i^2 \ge \lim_n \frac{1}{n} \sum_i \min(W_i^2, M) = \mathbb{E}_q \min(w^2, M) $$

almost surely. By monotone convergence, $\mathbb{E}_q \min(w^2, M) \to \infty$ as $M \to \infty$. Take $M = 1, 2, \dots$; a countable union of null sets is null. So the denominator tends to $\infty$ and $\mathrm{ESS}_n/n \to 0$ almost surely.
:::

For the target $\mathcal{N}(0, 1)$ and the proposal $\mathcal{N}(0, s^2)$, $\mathbb{E}_q w^2 = s^2/\sqrt{2s^2 - 1}$ when $2s^2 > 1$, and $\infty$ otherwise (@exr:imps-normal-weights). So $\mathcal{N}(0, 2)$ gives $\mathbb{E}_q w^2 = 1.154701$ and the limit $0.866025$. The proposal $\mathcal{N}(0, 0.4)$ gives the limit 0. The shifted proposal $\mathcal{N}(1.5, 1)$ gives $\chi^2 = e^{2.25} - 1 = 8.4877$ and the limit $e^{-2.25} = 0.105399$ (@exr:imps-chi-gauss). @fig:imps-ess shows the three runs.

::: figure fig:imps-ess {fig=c13-imps-ess width=0.85}
The ratio $\mathrm{ESS}_n/n$ against $n$, on a log scale for $n$, for the target $\mathcal{N}(0, 1)$ and three proposals: $\mathcal{N}(0, 2)$, $\mathcal{N}(1.5, 1)$ and $\mathcal{N}(0, 0.4)$. The dashed lines are the limits $0.866$ and $0.105$ of @prop:imps-ess-limit. For $\mathcal{N}(0, 0.4)$ the ratio drifts down toward 0 in jumps, each at a draw far in a tail.
:::

## What the effective sample size cannot see

The ESS looks only at the weights of the points that were drawn. A region that $q$ almost never visits leaves no trace in a run. Let the target be the mixture $\frac{1}{2}\mathcal{N}(-5, 1) + \frac{1}{2}\mathcal{N}(5, 1)$, and the proposal $\mathcal{N}(5, 1)$. Then

$$ w(x) = \frac{1}{2}\big( 1 + e^{-10x} \big) . $$

Near 5, where the draws fall, $e^{-10x}$ is about $e^{-50}$, so all weights are nearly $\frac{1}{2}$. The program drew $n = 10^4$ points with the seed $(2026, 7)$. It found $\mathrm{ESS} = 10\,000.00$, and the ratio $\mathrm{ESS}/n$ equal to 1 to six digits. Yet the self-normalized estimate of $\pi(x < 0) = 0.5$ was 0, since no draw fell below 0.

The proposition is not wrong here: $\chi^2(\pi \| q) = (e^{100} - 1)/4 = 6.7 \cdot 10^{42}$, so the limit of $\mathrm{ESS}_n/n$ is $1.5 \cdot 10^{-43}$. But a run shows this only after it draws a point below 0. Under $q$ one draw falls below 0 with the probability $\mathbb{P}(Z > 5) = 2.9 \cdot 10^{-7}$ of @sec:imps-opening, so a run of $10^4$ draws sees such a point with the probability $0.003$. The ratio comes near its limit only when the draws fill the left mode near $-5$, and the density of $q$ there is of order $e^{-50}$.

::: pitfall pit:imps-ess-blind (A large effective sample size is not a proof)
An ESS near $n$ says that the drawn weights are even. It does not say that $q$ covers the target. A missed mode gives even weights and a wrong answer. Check the support and the modes of $\pi$ against $q$ by analysis, or run several proposals.
:::

::: check chk:imps-ess

1. Compute the ESS of the weights $1, 1, 1, 1$ and of the weights $3, 0, 0, 0$.
2. A run of $n = 1000$ draws has the ESS $12$. What does this suggest about the proposal?
3. Why is $\mathrm{ESS}_n/n \to 1/(1 + \chi^2)$ not a useful check in the example of the missed mode?
:::
