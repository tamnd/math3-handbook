---
title: Bounds without derivatives
---

The Cramér-Rao bound compares $P_\theta$ with laws very near to it. If we compare $P_\theta$ with one other law $P_{\theta'}$, no derivative is needed.

## Two laws are enough

::: theorem thm:unbi-hcr (Hammersley-Chapman-Robbins bound) {lean="none: not in Mathlib"}
Let $\{P_\theta : \theta \in \Theta\}$ be any model, let $\theta, \theta' \in \Theta$, let $P_{\theta'}$ be absolutely continuous with respect to $P_\theta$, and let $L = \frac{dP_{\theta'}}{dP_\theta}$. Suppose that
$$ \chi^2 = E_\theta (L - 1)^2 $$ {#eq:unbi-chi}
is positive and finite. Let $T$ be an unbiased estimator of a real $\psi(\theta)$ with $E_\theta T^2 < \infty$. Then
$$ \operatorname{Var}_\theta T \ge \frac{(\psi(\theta') - \psi(\theta))^2}{\chi^2} . $$ {#eq:unbi-hcr}
Equality holds if and only if $T = \psi(\theta) + c \, (L - 1)$ $P_\theta$-almost surely for a number $c$.
:::

::: proof
We have $E_\theta (L - 1) = 0$. Since $T$ and $L$ are square integrable under $P_\theta$, $\psi(\theta') = E_{\theta'} T = E_\theta (T L)$. So
$$ \psi(\theta') - \psi(\theta) = E_\theta \big( T (L - 1) \big) = E_\theta \big( (T - \psi(\theta))(L - 1) \big) . $$
The square is at most $\operatorname{Var}_\theta T \cdot \chi^2$ by @thm:cauchy-schwarz-expectation. Equality means that $T - \psi(\theta)$ is a multiple of $L - 1$, because $\chi^2 > 0$.
:::

The number $\chi^2$ is called the chi-squared distance of $P_{\theta'}$ from $P_\theta$. We may take the supremum over $\theta'$. Both @eq:unbi-hcr and this supremum are called the **Hammersley-Chapman-Robbins bound** [@hammersley1950; @chapmanrobbins1951].

::: example ex:unbi-hcr-poisson (The chance of a silent second again)
For $n$ Poisson counts with the sum $S$ and two rates $\lambda$ and $\lambda'$
$$ L = e^{-n(\lambda' - \lambda)} \Big( \frac{\lambda'}{\lambda} \Big)^S , \qquad \chi^2 = E_\lambda L^2 - 1 = e^{n (\lambda' - \lambda)^2/\lambda} - 1 . $$ {#eq:unbi-chi-poisson}
Take $\psi(\lambda) = e^{-\lambda}$ and $\lambda' = \lambda (1 - \frac1n)$. The numerator of @eq:unbi-hcr is $e^{-2\lambda} (e^{\lambda/n} - 1)^2$ and $\chi^2 = e^{\lambda/n} - 1$. So the bound is exactly the variance @eq:unbi-silent-variance of the best unbiased estimator. The reason is that $L$ is a multiple of $(1 - \frac1n)^S$.

For $\lambda' \to \lambda$ the bound tends to $\frac{\lambda}{n} e^{-2\lambda}$, the Cramér-Rao bound (@fig:unbi-hcr (b)).
:::

## A density with a moving end

::: example ex:unbi-uniform (Uniform laws on an interval)
Let $X_1, \ldots, X_n$ be independent and uniform on $(0, \theta)$, $\theta > 0$. The maximum $M$ is sufficient with the density $n m^{n - 1} \theta^{-n}$ on $(0, \theta)$. It is complete: if $\int_0^\theta g(m) m^{n - 1} \, dm = 0$ for all $\theta > 0$, then $g = 0$ almost everywhere (@thm:ldiff-ftc). From $E_\theta M = \frac{n}{n + 1} \theta$ and $E_\theta M^2 = \frac{n}{n + 2} \theta^2$, the best unbiased estimator of $\theta$ is
$$ \frac{n + 1}{n} M , \qquad \text{with the variance } \frac{\theta^2}{n(n + 2)} . $$ {#eq:unbi-uniform-variance}
For $\theta' > \theta$ the law $P_{\theta'}$ is not absolutely continuous with respect to $P_\theta$. So let $\theta' = (1 - u) \theta$ with $0 < u < 1$. Then $L = (1 - u)^{-n}$ if $M \le \theta'$ and $0$ otherwise, and $\chi^2 = (1 - u)^{-n} - 1$. Each unbiased estimator has at least the variance
$$ \theta^2 \sup_{0 < u < 1} \frac{u^2}{(1 - u)^{-n} - 1} . $$ {#eq:unbi-uniform-bound}
For $n = 10$ the largest value is $0.00559 \, \theta^2$, at the distance $u = 0.131$. The best unbiased estimator has $\frac{\theta^2}{120} = 0.00833 \, \theta^2$ (@fig:unbi-hcr (a)).
:::

::: figure fig:unbi-hcr {fig=p7-unbi-hcr width=1.0 panels=2}
The bound as a function of the distance of the two laws, for $n = 10$. (a) Uniform laws with $\theta = 1$. The bound (curve) has its largest value $0.00559$ at $u = 0.131$ (dot). The best unbiased estimator has the variance $0.00833$ (dashed line). (b) Poisson counts with $\lambda = 3.6$ and the target $e^{-\lambda}$, in units of $10^{-4}$. The bound (curve) starts at the Cramér-Rao bound $2.69$ (open dot). At the distance $0.36$ (dot) it reaches the variance $3.24$ of the best unbiased estimator (dashed line).
:::

The variance is of the order $\frac{1}{n^2}$, not $\frac1n$. The supremum in @eq:unbi-uniform-bound times $n^2$ tends to $0.6476$ by @exr:unbi-hcr-constant, and the best variance times $n^2$ tends to $\theta^2$.

The Cramér-Rao formula would give the "bound" $\frac{\theta^2}{n^2}$, from the constant derivative $-\frac n\theta$ of the log-density. The variance @eq:unbi-uniform-variance is below it.

::: check chk:unbi-hcr
1. Let $X$ have the law $N(\theta, 1)$. Show that $\chi^2 = e^{h^2} - 1$ for $\theta' = \theta + h$, and find the best bound @eq:unbi-hcr for $\psi(\theta) = \theta$.
2. Compute the bound @eq:unbi-uniform-bound for $n = 1$. What is the variance of the best unbiased estimator then?
3. Let $\Theta$ be the set of the integers, and let $X$ have the law $N(\theta, 1)$. Which bound for the variance of an unbiased estimator of $\theta$ does @thm:unbi-hcr give?
:::
