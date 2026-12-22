---
title: UMP tests
---

The Neyman-Pearson lemma compares two single laws. Real alternatives are composite: the second drug adds some sleep, but how much is unknown. In @ex:hyt-np-normal the best test against $\mu = \mu_1$ did not depend on $\mu_1$, so one test was best against every $\mu_1 > 0$ at once. This section names that property and finds when it holds.

::: definition def:hyt-ump (UMP test)
Let $\phi$ be a test of the level $\alpha$ for $H_0 : \theta \in \Theta_0$.
<!-- mhb:allow W002 the standard name of the test of Neyman and Pearson, not praise -->
The test $\phi$ is a **uniformly most powerful test** of the level $\alpha$ when $E_\theta \phi(X) \ge E_\theta \psi(X)$ for every $\theta \in \Theta_1$ and every test $\psi$ of the level $\alpha$.
:::

::: lean def:hyt-ump
:::

We write UMP test for short. A UMP test has the largest power among tests of the level $\alpha$ at each point of the alternative. Such a test need not exist; when it does, the choice of a test is settled.

## Monotone likelihood ratio

::: definition def:hyt-mlr (Monotone likelihood ratio)
Let $\Theta \subseteq \mathbb R$. The family $\{f_\theta : \theta \in \Theta\}$ has a **monotone likelihood ratio** in the statistic $T$ when, for all $\theta < \theta'$, there is a nondecreasing function $g$ with values in $[0, \infty]$ such that
$$ \frac{f_{\theta'}(x)}{f_\theta(x)} = g\bigl(T(x)\bigr) $$
for every $x$ at which $f_\theta(x)$ and $f_{\theta'}(x)$ are not both 0.
:::

::: lean def:hyt-mlr
:::

The ratio says how much better $\theta'$ explains the data than $\theta$. In a family with a monotone likelihood ratio, a larger $T$ always favours the larger parameter.

Every one-parameter exponential family of Chapter 3 has the property. Let $f_\theta(x) = h(x) \exp\bigl(\eta(\theta) T(x) - A(\theta)\bigr)$ with $\eta$ increasing (@def:pest-exponential-family). Then
$$ \frac{f_{\theta'}(x)}{f_\theta(x)} = \exp\Bigl(\bigl(\eta(\theta') - \eta(\theta)\bigr) T(x) - A(\theta') + A(\theta)\Bigr) , $$
which increases in $T(x)$, since $\eta(\theta') > \eta(\theta)$. For $n$ independent draws, the statistic is $\sum_i T(x_i)$, the sufficient statistic of the family. So the binomial $p$, the Poisson $\lambda$ and the normal mean all have a monotone likelihood ratio in the sum of the data (@fig:hyt-mlr). For the exponential rate, $\eta(\lambda) = -\lambda$ is decreasing, and the statistic is $-\sum_i x_i$.

::: figure fig:hyt-mlr {fig=p2-hyt-mlr width=1}
The likelihood ratios $\frac{f_\theta(x)}{f_{1/2}(x)}$ of the binomial law with $n = 10$, on a logarithmic scale, for $\theta = 0.6$, 0.7 and 0.8. Each ratio increases in $x$; a larger $\theta$ gives a steeper line, which reaches 110 at $x = 10$ for $\theta = 0.8$.
:::

A family need not be exponential. For a sample from the uniform law on $(0, \theta)$, $f_\theta(x) = \theta^{-n} \mathbf 1\{\max_i x_i \le \theta\}$ for positive $x_i$. For $\theta < \theta'$, the ratio is $(\frac{\theta}{\theta'})^n$ when $\max_i x_i \le \theta$ and $\infty$ when $\theta < \max_i x_i \le \theta'$. It is nondecreasing in $T = \max_i x_i$.

::: theorem thm:hyt-karlin-rubin (Karlin-Rubin)
Let the family have a monotone likelihood ratio in $T$, and test $H_0 : \theta \le \theta_0$ against $H_1 : \theta > \theta_0$ at the level $\alpha \in (0, 1)$. Let
$$ \phi^*(x) = \begin{cases} 1 & \text{if } T(x) > c , \\ \gamma & \text{if } T(x) = c , \\ 0 & \text{if } T(x) < c , \end{cases} $$
with $c$ and $\gamma$ chosen so that $E_{\theta_0} \phi^*(X) = \alpha$. Assume that the functions $g$ of @def:hyt-mlr are finite at $c$. Then the power function of $\phi^*$ is nondecreasing, and $\phi^*$ is a UMP test of the level $\alpha$.
:::

::: proof
The values $c$ and $\gamma$ exist by the argument of part 1 of @thm:hyt-neyman-pearson, applied to the law of $T$ under $\theta_0$.

Fix $\theta' < \theta''$, and let $g$ be the nondecreasing function with $\frac{f_{\theta''}}{f_{\theta'}} = g(T)$. Extend $g$ to a nondecreasing function on all of $\mathbb R$, and let $k = g(c)$. If $g(T(x)) > k$, then $T(x) > c$, since $T(x) \le c$ would give $g(T(x)) \le g(c)$; so $\phi^*(x) = 1$. In the same way, $g(T(x)) < k$ gives $T(x) < c$ and $\phi^*(x) = 0$. So $\phi^*$ has the form of part 2 of @thm:hyt-neyman-pearson for the pair $\theta'$, $\theta''$, with the size $\alpha' = E_{\theta'} \phi^*$.

First, the power function. The constant test $\phi \equiv \alpha'$ has the size $\alpha'$ under $\theta'$, and power $\alpha'$ under $\theta''$. Part 2 of the lemma gives $E_{\theta''} \phi^* \ge \alpha' = E_{\theta'} \phi^*$. So the power function $\beta$ is nondecreasing, and the size of $\phi^*$ for $H_0$ is $\sup_{\theta \le \theta_0} \beta(\theta) = \beta(\theta_0) = \alpha$.

Next, the UMP property. Let $\psi$ be a test of the level $\alpha$ for $H_0$, and let $\theta_1 > \theta_0$. Then $E_{\theta_0} \psi \le \alpha$, and part 2 of the lemma for the pair $\theta_0$, $\theta_1$ gives $E_{\theta_1} \phi^* \ge E_{\theta_1} \psi$.
:::

Samuel Karlin and Herman Rubin studied families with a monotone likelihood ratio in 1956, and the theorem carries their names [@karlin1956]. The assumption that $g$ is finite at $c$ excludes only edge cases, such as the uniform family, which @exr:hyt-uniform-ump treats directly.

In an exponential family, the theorem gives the UMP test of a one-sided hypothesis: reject when the sufficient statistic is large. For the normal mean with known $\sigma$, it is the z test of @prop:hyt-power-normal, now known to be best.

::: example ex:hyt-kenji-ump (Kenji's cars)
Kenji counted 12 cars in ten one-minute periods (@ex:cint-poisson-likelihood). The city says that the rate is at most 0.8 cars a minute; Kenji thinks it is higher. In the Poisson model, the total $T$ has the law $\text{Poisson}(10\lambda)$, and the family has a monotone likelihood ratio in $T$. So the UMP test of $H_0 : \lambda \le 0.8$ rejects for large $T$, and the p-value is
$$ P_{0.8}(T \ge 12) = \sum_{t \ge 12} e^{-8} \frac{8^t}{t!} = 0.112 . $$
The data do not reject the city's claim at 5 percent. The nonrandomized test of the level 0.05 rejects when $T \ge 14$, with the size $P_{0.8}(T \ge 14) = 0.034$, since $P_{0.8}(T \ge 13) = 0.064$ is too large. Its power at $\lambda = 1.2$ is only $P_{1.2}(T \ge 14) = 0.318$: ten minutes of counting cannot settle the question.
:::

## Two-sided alternatives

For $H_0 : \mu = 0$ against $H_1 : \mu \ne 0$, no single test is best.

::: proposition prop:hyt-no-two-sided-ump (No UMP test against a two-sided alternative)
Let $X_1, \ldots, X_n$ be independent with the law $\mathcal N(\mu, 1)$, and let $0 < \alpha < 1$. There is no UMP test of the level $\alpha$ of $H_0 : \mu = 0$ against $H_1 : \mu \ne 0$.
:::

::: proof
Let $\phi^+$ reject when $\sqrt n \bar X_n > z_\alpha$. By @ex:hyt-np-normal, it is a best test of $\mu = 0$ against $\mu = 1$, of the size $\alpha$. Suppose that $\phi$ is a UMP test. Then $E_1 \phi \ge E_1 \phi^+$, and $\phi$ is also a best test.

We show that $\phi = \phi^+$ almost everywhere. With $f_0$, $f_1$ the densities for $\mu = 0$ and $\mu = 1$, and $k$ as in the lemma, the function $D = (\phi^+ - \phi)(f_1 - k f_0)$ is at least 0. Its integral is
$$ E_1 \phi^+ - E_1 \phi - k\,(\alpha - E_0 \phi) \le 0 , $$
since $E_1 \phi \ge E_1 \phi^+$ and $E_0 \phi \le \alpha$. So $D = 0$ almost everywhere. The set $\{f_1 = k f_0\}$ is a hyperplane $\{\bar x = c\}$, of measure 0, so $\phi = \phi^+$ almost everywhere.

Now compare at $\mu = -1$. The power of $\phi^+$ there is $\Phi(-\sqrt n - z_\alpha) < \alpha$. The test $\phi^-$ that rejects when $\sqrt n \bar X_n < -z_\alpha$ has the size $\alpha$ and the power $\Phi(\sqrt n - z_\alpha) > \alpha$ at $\mu = -1$. So $\phi = \phi^+$ is not best at $\mu = -1$, and $\phi$ is not a UMP test.
:::

The usual two-sided z test rejects when $\sqrt n |\bar X_n| > z_{\alpha/2}$. @fig:hyt-two-sided compares it with the two one-sided tests. At $\delta = \sqrt n \mu = 2.5$ the upper test has the power $\Phi(2.5 - 1.645) = 0.804$, and the two-sided test has $\Phi(2.5 - 1.960) + \Phi(-2.5 - 1.960) = 0.705$. The two-sided test pays at each alternative for the protection on the other side.

::: figure fig:hyt-two-sided {fig=p2-hyt-two-sided width=1}
The power of three z tests of size 0.05 of $\mu = 0$, against $\delta = \sqrt n \mu$: the upper test, the lower test and the two-sided test. On each side, one one-sided test beats the two-sided test, and the other one has a power below 0.05. The two-sided test is never best, and never poor.
:::

The two-sided test is unbiased: its power is at least $\alpha$ at every alternative. P7 proves that it is best among unbiased tests.

::: check chk:hyt-ump
1. Show that the family of exponential laws with the rate $\lambda$ has a monotone likelihood ratio in $T = -\sum_i x_i$. What is the UMP test of $H_0 : \lambda \le 1$ against $H_1 : \lambda > 1$?
2. Does the family of Cauchy laws with the location $\theta$, $f_\theta(x) = \frac{1}{\pi(1 + (x - \theta)^2)}$, have a monotone likelihood ratio in $x$? Compute the ratio for $\theta = 0$ and $\theta' = 1$ at $x = 1$ and as $x \to \infty$.
3. In @ex:hyt-kenji-ump, what is the p-value if Kenji counted 15 cars?
:::
