---
title: Why the bootstrap works
---

The bootstrap replaces $F$ with $F_n$ in the sampling law of a statistic. This is safe when the sampling law depends continuously on $F$ in a suitable sense, because $F_n$ is close to $F$. This section proves that the bootstrap of the mean is consistent: its law approaches the true sampling law as $n$ grows. Then it shows a statistic for which the bootstrap fails for every $n$.

## The mean

Let $H_n(x) = P\big( \sqrt n (\bar X_n - \mu) \le x \big)$ be the distribution function of the scaled error of the mean. Its bootstrap estimate is
$$ \hat H_n(x) = P^*\big( \sqrt n (\bar X_n^* - \bar X_n) \le x \big) , $$
a random function, since it depends on the data $X_1, \dots, X_n$. We show that the largest distance between the two functions tends to 0.

::: theorem thm:boot-mean-consistent (The bootstrap of the mean is consistent) {lean="none: Mathlib has no theorem of Berry and Esseen"}
Let $X_1, X_2, \dots$ be i.i.d. with the mean $\mu$, the variance $\sigma^2 > 0$ and $\rho = E|X_1 - \mu|^3 < \infty$. Then, almost surely,
$$ \sup_{x \in \mathbb{R}} \big| \hat H_n(x) - H_n(x) \big| \to 0 . $$
:::

The proof compares both functions with a normal distribution function. It uses the Berry-Esseen bound of P1 twice: once for the true law, and once for the law $F_n$, given the data. We need a fact about normal laws with different scales.

::: lemma lem:boot-normal-scale (Normal laws with close scales)
For $c > 0$, $\sup_u |\Phi(cu) - \Phi(u)| \le \dfrac{|c - 1|}{\min(1, c) \sqrt{2\pi e}}$.
:::

::: proof
Fix $u \ne 0$. By the mean value theorem, $\Phi(cu) - \Phi(u) = (c - 1) u \, \varphi(\xi)$ for some $\xi$ between $u$ and $cu$. With $k = \min(1, c)$ we have $|\xi| \ge k|u|$, so $\varphi(\xi) \le \varphi(ku)$. The function $y \mapsto |y| \varphi(y)$ has its largest value $\varphi(1) = \frac{1}{\sqrt{2\pi e}}$ at $y = \pm 1$. So $|u| \varphi(ku) = \frac1k |ku| \varphi(ku) \le \frac{1}{k\sqrt{2\pi e}}$.
:::

::: lean lem:boot-normal-scale
:::

::: proof (Proof of the theorem)
Fix the data. Under $P^*$ the $X_j^*$ are i.i.d. from $F_n$, with the mean $\bar X_n$, the variance $\hat\sigma_n^2$ and the third absolute central moment $\hat\rho_n = \frac1n \sum_i |X_i - \bar X_n|^3$. When $\hat\sigma_n > 0$, the Berry-Esseen bound (@prop:berry-esseen) for this law gives
$$ \sup_y \Big| P^*\Big( \frac{\sqrt n (\bar X_n^* - \bar X_n)}{\hat\sigma_n} \le y \Big) - \Phi(y) \Big| \le \frac{C \hat\rho_n}{\hat\sigma_n^3 \sqrt n} . $$
Put $y = \frac{x}{\hat\sigma_n}$. As $x$ runs over $\mathbb{R}$, so does $y$, and so $\sup_x |\hat H_n(x) - \Phi(\frac{x}{\hat\sigma_n})| \le \frac{C\hat\rho_n}{\hat\sigma_n^3 \sqrt n}$. In the same way, the bound for the true law gives $\sup_x |H_n(x) - \Phi(\frac{x}{\sigma})| \le \frac{C\rho}{\sigma^3 \sqrt n}$.

Now let the data vary. By the strong law of large numbers (@thm:strong-law), $\hat\sigma_n^2 = \frac1n \sum_i X_i^2 - \bar X_n^2 \to \sigma^2$ almost surely. For $\hat\rho_n$ we use the triangle inequality for the norm $\|a\| = \big( \frac1n \sum_i |a_i|^3 \big)^{1/3}$ on $\mathbb{R}^n$, Minkowski's inequality. With $a_i = X_i - \mu$ and the constant vector with entries $\bar X_n - \mu$, it gives
$$ \hat\rho_n^{1/3} \le \Big( \frac1n \sum_{i=1}^n |X_i - \mu|^3 \Big)^{1/3} + |\bar X_n - \mu| \to \rho^{1/3} + 0 $$
almost surely, again by the strong law. So $\hat\rho_n$ stays bounded, $\hat\sigma_n$ stays away from 0, and $\frac{C\hat\rho_n}{\hat\sigma_n^3\sqrt n} \to 0$ almost surely.

Finally put $u = \frac{x}{\sigma}$ and $c = \frac{\sigma}{\hat\sigma_n}$ in @lem:boot-normal-scale. Since $c \to 1$ almost surely, $\sup_x |\Phi(\frac{x}{\hat\sigma_n}) - \Phi(\frac{x}{\sigma})| \to 0$. By the triangle inequality, $\sup_x |\hat H_n(x) - H_n(x)|$ is at most the sum of the three distances, and each tends to 0 almost surely.
:::

The proof gives a distance of order $\frac{1}{\sqrt n}$, the same order as the error of the normal approximation. A finer analysis shows that the bootstrap of the studentized mean does better than the normal approximation for skewed laws, which agrees with the coverage of the bootstrap-t interval in @fig:boot-coverage. We do not prove this. @fig:boot-consistency compares the two functions for exponential samples.

::: figure fig:boot-consistency {fig=p2-boot-consistency width=0.82}
The true distribution function of $\sqrt n(\bar X_n - 1)$ for the exponential law with the mean 1 (black) and the bootstrap distribution function from one sample, with $B = 4000$ (blue), for $n = 10$, 50 and 250. The largest vertical distances are about 0.065, 0.038 and 0.010.
:::

## The maximum

Let $X_1, \dots, X_n$ be uniform on $(0, \theta)$. The maximum $X_{(n)}$ estimates $\theta$, and its error $\theta - X_{(n)}$ is of order $\frac1n$ (Chapter 3). The bootstrap copy of the error is $X_{(n)} - X_{(n)}^*$, where $X_{(n)}^*$ is the largest value of a resample.

::: theorem thm:boot-max-fails (The bootstrap of the maximum fails) {lean="none: this library has only the chance that the resample keeps the maximum, not the comparison with the true law"}
Let $X_1, \dots, X_n$ be i.i.d. uniform on $(0, \theta)$. For every sample with distinct values,
$$ P^*\big( X_{(n)}^* = X_{(n)} \big) = 1 - \Big( 1 - \frac1n \Big)^n \ge 1 - e^{-1} , $$
and this probability tends to $1 - e^{-1} \approx 0.632$. The true law of $n(\theta - X_{(n)})$ has no atom: for $0 \le t \le n\theta$,
$$ P\big( n(\theta - X_{(n)}) \le t \big) = 1 - \Big( 1 - \frac{t}{n\theta} \Big)^n \to 1 - e^{-t/\theta} . $$
So the bootstrap distribution function of $n(X_{(n)} - X_{(n)}^*)$ differs from the true distribution function of $n(\theta - X_{(n)})$ by at least $1 - e^{-1}$ at the point 0, for every $n$.
:::

::: proof
The resample misses the largest data value exactly when none of the $n$ independent indices $J_j$ points to it. Each index misses it with the probability $1 - \frac1n$, so $P^*(X_{(n)}^* < X_{(n)}) = (1 - \frac1n)^n$. Since $\ln(1 - u) \le -u$, we get $(1 - \frac1n)^n \le e^{-1}$, and @lem:clt-exp-limit with $c_n = -1$ gives the limit $e^{-1}$.

For the true law, $n(\theta - X_{(n)}) > t$ exactly when all $X_i < \theta - \frac tn$. This has the probability $(1 - \frac{t}{n\theta})^n$, and @lem:clt-exp-limit with $c_n = -\frac t\theta$ gives the limit. At $t = 0$ the true distribution function is 0, while the bootstrap one is $P^*(X_{(n)}^* = X_{(n)}) \ge 1 - e^{-1}$.
:::

@fig:boot-max shows the jump at 0 for one sample.

::: figure fig:boot-max {fig=p2-boot-max width=0.68}
For one uniform sample with $n = 50$ and $\theta = 1$: the bootstrap distribution function of $n(X_{(n)} - X_{(n)}^*)$, a step function with a jump of 0.636 at 0, and the true distribution function $1 - (1 - \frac tn)^n$ of $n(1 - X_{(n)})$.
:::

The failure has a plain cause. The functional $T(F)$, the right end of the support of $F$, does not depend continuously on $F$: a tiny mass far to the right changes it by a large amount. The bootstrap law sticks to the largest data value. Two repairs exist. Section 6 resamples from a fitted uniform law instead of $F_n$. Another repair draws resamples of a size $m$ much smaller than $n$, which we do not treat. The same failure occurs for other statistics that depend on a few extreme values.

::: check chk:boot-consistency
1. For $n = 20$, what is the probability that a resample contains the largest data value?
2. In the proof of @thm:boot-mean-consistent, why is $\hat\rho_n$ not equal to $\frac1n \sum_i |X_i - \mu|^3$?
3. Does @thm:boot-max-fails depend on the law being uniform? What does its first part need?
:::
