---
title: The lemma with several conditions
---

The proof of the lemma of Neyman and Pearson compares two tests point by point. The same comparison works if a test must satisfy several equations. We state it for integrable functions, because later a condition can be the derivative of a power function.

## The generalized lemma

Let $\mu$ be a measure on the sample space $\mathcal{X}$. By the **generalized Neyman-Pearson lemma** a test is best under several conditions if it rejects where one function is larger than a combination of the others.

::: theorem thm:umpt-generalized (Generalized Neyman-Pearson lemma) {lean="none: Mathlib has the law of the likelihood ratio, but no optimal tests"}
Let $f_0, f_1, \ldots, f_m$ be real functions that are integrable for $\mu$, let $c_1, \ldots, c_m$ be real numbers, and let $\mathcal{C}$ be the set of all tests $\phi$ with
$$ \int \phi f_i \, d\mu = c_i , \qquad i = 1, \ldots, m . $$ {#eq:umpt-constraints}
Suppose that a test $\phi^* \in \mathcal{C}$ and real numbers $k_1, \ldots, k_m$ satisfy, for almost every $x$,
$$ \phi^*(x) = 1 \ \text{ if } f_0(x) > \sum_{i = 1}^m k_i f_i(x) , \qquad \phi^*(x) = 0 \ \text{ if } f_0(x) < \sum_{i = 1}^m k_i f_i(x) . $$ {#eq:umpt-form}

1. Then $\int \phi^* f_0 \, d\mu \ge \int \phi f_0 \, d\mu$ for every $\phi \in \mathcal{C}$.
2. If $k_i \ge 0$ for all $i$, then the same inequality holds for every test $\phi$ with $\int \phi f_i \, d\mu \le c_i$ for all $i$.
:::

::: proof
Let $g = f_0 - \sum_i k_i f_i$, and let $\phi$ be any test. Where $g > 0$ we have $\phi^* = 1 \ge \phi$. Where $g < 0$ we have $\phi^* = 0 \le \phi$. So $(\phi^* - \phi) \, g \ge 0$ almost everywhere. Tests are bounded and the $f_i$ are integrable, so we may integrate and split:
$$ 0 \le \int (\phi^* - \phi) \, g \, d\mu = \int (\phi^* - \phi) f_0 \, d\mu - \sum_{i = 1}^m k_i \Big( c_i - \int \phi f_i \, d\mu \Big) . $$ {#eq:umpt-gnp-identity}
If $\phi \in \mathcal{C}$, all terms of the sum are $0$. This is part 1. If $k_i \ge 0$ and $\int \phi f_i \, d\mu \le c_i$, all terms of the sum are at least $0$, and part 2 follows.

:::

For $m = 1$ and two densities this is part 2 of @thm:hyt-neyman-pearson.

::: pitfall pit:umpt-existence (The constants are given)
The theorem does not say that numbers $k_i$ and a test $\phi^*$ exist. For $m = 1$, the densities $f_1$ and $f_0$ of $N(0, 1)$ and $N(1, 1)$ and $c_1 = 0$, only tests that are $0$ almost everywhere are in $\mathcal{C}$. But $f_0(x)/f_1(x) = e^{x - 1/2}$ is not bounded, so no $k_1$ gives the form @eq:umpt-form. In this chapter @lem:umpt-constants finds the constants.
:::

::: example ex:umpt-chord (A line under a convex curve)
Let $X$ have the law $N(\theta, 1)$, and let $\varphi_0$ be the density of $N(0, 1)$. We look for the test with the largest power at $\theta = 1$ among all tests with
$$ \int \phi(x) \, \varphi_0(x) \, dx = 0.05 , \qquad \int \phi(x) \, x \, \varphi_0(x) \, dx = 0 . $$ {#eq:umpt-two-conditions}
Here $f_1 = \varphi_0$ and $f_2 = x \varphi_0$, and $f_0(x) = \varphi_0(x - 1) = e^{x - 1/2} \varphi_0(x)$. After a division by $\varphi_0$ the test must reject where the convex curve $e^{x - 1/2}$ is above the line $k_1 + k_2 x$. A line through two points of a strictly convex curve is above the curve between the points and below it outside. So the best test rejects outside an interval. The symmetric interval with the ends $\pm z$, $z = 1.960$, satisfies both conditions. The line through the two points of the curve above $\pm z$ has
$$ k_1 = e^{-1/2} \cosh z = 2.196 , \qquad k_2 = e^{-1/2} \, \frac{\sinh z}{z} = 1.077 . $$
So the usual two-sided test is the best one under the conditions @eq:umpt-two-conditions. For every mean $\theta \ne 0$ the same argument gives the same test.
:::

::: figure fig:umpt-generalized {fig=p7-umpt-generalized width=1.0 panels=2}
(a) The ratio $f_0/\varphi_0 = e^{x - 1/2}$ (curve) and the line $k_1 + k_2 x$ of @ex:umpt-chord. The test rejects outside the two points, where the curve is above the line. (b) The density $f_0$ of $N(0, 1)$ (solid) and $k (f_1 + f_2)$ (dashed) with $k = 0.820$, for the densities $f_1$ and $f_2$ of $N(-1, 1)$ and $N(1, 1)$. The solid curve is above the dashed one for $\lvert x \rvert < 0.1033$ (shaded strip).
:::

The signs of the constants matter. Suppose that a test must have at most the chance $0.05$ under $N(-1, 1)$ and under $N(1, 1)$, and that we want the largest power at the mean $0$. The solution is to reject for $\lvert x \rvert < 0.1033$, with $k_1 = k_2 = 0.820$ (panel (b)). Both constants are positive, so by part 2 this test is best among all tests with *at most* the chance $0.05$ under the two laws. In @ex:umpt-chord the second condition is an equation for a derivative, and part 2 is of no use.

## A least favorable mixture

If the hypothesis has many laws, we can mix them to one law and use the lemma of Neyman and Pearson. For a good choice of the mixture, its best test is a test for the whole hypothesis. This is the idea of the least favorable prior in @thm:dcsn-minimax.

Let $p_\theta$, $\theta \in \Theta_0$, and $q$ be densities with respect to a σ-finite measure $\mu$. Let $\Theta_0$ be a Borel set in a Euclidean space, and let $(\theta, x) \mapsto p_\theta(x)$ be measurable. For a probability measure $\Pi$ on $\Theta_0$ let $p_\Pi(x) = \int_{\Theta_0} p_\theta(x) \, \Pi(d\theta)$. By Tonelli's theorem (@thm:fub-tonelli) $p_\Pi$ is a probability density.

::: theorem thm:umpt-least-favorable (Least favorable mixtures) {lean="none: Mathlib has no composite hypotheses"}
Let $0 < \alpha < 1$, let $\Pi$ be a probability measure on $\Theta_0$, and let $\phi^*$ be a test such that, for some $k \ge 0$, $\phi^* = 1$ where $q > k p_\Pi$ and $\phi^* = 0$ where $q < k p_\Pi$. Suppose that $\int \phi^* p_\Pi \, d\mu = \alpha$ and that $E_\theta \phi^* \le \alpha$ for every $\theta \in \Theta_0$.

1. Then $\phi^*$ has the largest power at $q$ among all tests with the level $\alpha$ for the hypothesis $\Theta_0$.
2. For every other probability measure $\Pi'$ on $\Theta_0$, the best test with the size $\alpha$ for the law $p_{\Pi'}$ against $q$ has at least the power of $\phi^*$.
:::

::: proof
Let $\phi$ be a test with $E_\theta \phi \le \alpha$ for all $\theta \in \Theta_0$. Tonelli's theorem gives $\int \phi \, p_\Pi \, d\mu = \int E_\theta \phi \, \Pi(d\theta) \le \alpha$. So $\phi$ is a test with the level $\alpha$ for the single law $p_\Pi$. By part 2 of @thm:umpt-generalized with $f_0 = q$, $f_1 = p_\Pi$ and $c_1 = \alpha$ its power at $q$ is at most the power of $\phi^*$.

The test $\phi^*$ satisfies $\int \phi^* p_{\Pi'} \, d\mu \le \alpha$ by the same computation. So the best test for $p_{\Pi'}$ is at least as good as $\phi^*$.
:::

Part 2 explains the name: the mixture $\Pi$ makes the problem of the statistician hardest. For the hypothesis $\theta \le \theta_0$ in a family with a monotone likelihood ratio it has all its mass at $\theta_0$. The next example needs a mixture that is spread out.

::: example ex:umpt-variance-mixture (A larger variance, with an unknown mean)
Test $\sigma \le \sigma_0$ against one alternative $(m_1, \sigma_1)$ with $\sigma_1 > \sigma_0$, from $n \ge 2$ independent values with the law $N(m, \sigma^2)$. Let $S = \sum_i (X_i - \bar X)^2$. The pair $(\bar X, S)$ is sufficient, $\bar X$ and $S$ are independent, and $S/\sigma^2$ has the law $\chi^2_{n - 1}$ (@thm:sdist-normal-sample). Let $\Pi$ fix $\sigma = \sigma_0$ and give $m$ the law $N \big( m_1, \frac{\sigma_1^2 - \sigma_0^2}{n} \big)$. Then $\bar X$ has the same law $N(m_1, \sigma_1^2/n)$ under $p_\Pi$ and under the alternative, and it is independent of $S$ in both cases. So $q/p_\Pi$ depends only on $S$, and it is increasing in $S$. The test that rejects for $S > c \, \sigma_0^2$, with $P(\chi^2_{n - 1} > c) = \alpha$, has the size $\alpha$ for $\sigma = \sigma_0$ and every $m$, and less for $\sigma < \sigma_0$. By @thm:umpt-least-favorable it is best against $(m_1, \sigma_1)$. Since it does not depend on $(m_1, \sigma_1)$, it is UMP.
:::

## Tests on counts need a draw

If the data are counts, a test without a draw can have only a few sizes. Given the sum $32$, the number $X$ of failures of the first machine is binomial. The binomial laws have a monotone likelihood ratio in $X$, so the UMP test of $p \ge \frac12$ against $p < \frac12$ rejects for small $X$, with a draw at the cut.

::: example ex:umpt-draw (The two machines with the size 0.05)
We have $P(X \le 10) = 0.0251$ and $P(X = 11) = 0.0300$ for $p = \frac12$. A test with the size $0.05$ rejects for $X \le 10$, and for $X = 11$ with the chance
$$ \gamma = \frac{0.05 - P(X \le 10)}{P(X = 11)} = 0.830 . $$
With $10$ failures it rejects, and no draw is needed. If the second machine fails twice as often as the first one, then $p = \frac13$, and the test has the power $0.605$. Without the draw, so with a rejection for $X \le 10$ only, the power is $0.484$, and the size is not $0.05$ but $0.0251$.
:::

In practice few people let a random number decide. The randomized test still has a use: the theorems hold for it, and it shows how much power the usual test gives away.

::: check chk:umpt-generalized
1. In @thm:umpt-generalized let $k_2 < 0$ and $k_1 \ge 0$, $m = 2$. Which inequality for $\int \phi f_2 \, d\mu$ may replace the equation?
2. Which test $\phi$ makes $\int \phi f \, d\mu$ as large as possible, if there are no conditions and $f$ is integrable?
3. Show in @ex:umpt-variance-mixture that the law of $\bar X$ under $p_\Pi$ is $N(m_1, \sigma_1^2/n)$.
:::
