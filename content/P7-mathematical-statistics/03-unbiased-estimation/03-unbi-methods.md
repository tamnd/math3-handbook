---
title: Three ways to find it
---

Let $T$ be a complete sufficient statistic. By @thm:unbi-convex-loss we need one function of $T$ with the right mean. There are three ways to it.

## Solve the equation

Write $E_\theta \eta(T) = \psi(\theta)$ as a sum or an integral, and compare coefficients.

::: example ex:unbi-bernoulli (Polynomials from coin tosses)
Let $X$ be the number of heads in $n$ tosses with the chance $p \in (0, 1)$. It is sufficient and complete. For every $\eta$
$$ E_p \, \eta(X) = \sum_{x=0}^n \eta(x) \binom{n}{x} p^x (1 - p)^{n - x} $$
is a polynomial in $p$ of degree at most $n$. Conversely, for $m \le n$ the statistic $\binom{X}{m}/\binom{n}{m}$ has the mean $p^m$, because it is the share of the sets of $m$ tosses with only heads. So $\psi(p)$ has an unbiased estimator exactly if $\psi$ is a polynomial of degree at most $n$.

- For $p(1 - p) = p - p^2$ the best unbiased estimator is $\frac{X}{n} - \frac{X(X - 1)}{n(n - 1)} = \frac{X(n - X)}{n(n - 1)}$. After $7$ heads in $10$ tosses it is $\frac{7 \cdot 3}{90} = 0.2333$. The estimate $\frac{X}{n}(1 - \frac{X}{n}) = 0.21$ is too small on average.
- The number $\frac1p$ of tosses that we wait on average for a head has no unbiased estimator from $n$ tosses, for any $n$: it is unbounded for $p \to 0$, and a polynomial is not.
:::

For the number of tanks the equation is solved step by step.

::: proposition prop:unbi-tanks (The largest serial number) {lean="none: Mathlib has no complete statistics"}
From the numbers $1, \ldots, N$ a sample of $n$ numbers is drawn without repetition, each set of $n$ numbers with the same chance. Here $n$ is known and $N \in \{n, n + 1, \ldots\}$ is not. Let $M$ be the largest number in the sample.

1. $M$ is sufficient and complete.
2. $\big( 1 + \frac1n \big) M - 1$ is the best unbiased estimator of $N$, with the variance $\frac{(N - n)(N + 1)}{n(n + 2)}$.
:::

::: proof
The chance of a set $x$ with the largest element $M(x)$ is $\binom{N}{n}^{-1}$ if $M(x) \le N$, and $0$ otherwise. So $M$ is sufficient by @thm:smod-factorization. There are $\binom{m - 1}{n - 1}$ sets with the largest element $m$, hence
$$ P_N(M = m) = \binom{m - 1}{n - 1} \Big/ \binom{N}{n} , \qquad m = n, \ldots, N . $$ {#eq:unbi-tanks}
Let $E_N g(M) = 0$ for all $N \ge n$. For $N = n$ this says $g(n) = 0$. If $g(n) = \cdots = g(N - 1) = 0$, then $E_N g(M) = 0$ leaves only the term with $m = N$, whose chance is positive. So $g(N) = 0$, and $M$ is complete.

For the mean use $m \binom{m - 1}{n - 1} = n \binom mn$ and @thm:hockey-stick: $E_N M = n \binom{N + 1}{n + 1} / \binom Nn = \frac{n(N + 1)}{n + 1}$. So the estimator is unbiased, and by @thm:unbi-convex-loss it is the best one. In the same way $m(m + 1) \binom{m - 1}{n - 1} = n(n + 1) \binom{m + 1}{n + 1}$ gives $E_N M(M + 1) = \frac{n(N + 1)(N + 2)}{n + 2}$. Hence $\operatorname{Var}_N M = \frac{n(N + 1)(N - n)}{(n + 1)^2 (n + 2)}$. Multiply by $(1 + \frac1n)^2$.
:::

If the largest of $4$ numbers is $60$, the estimate is $60 \cdot \frac54 - 1 = 74$. For $N = 74$ its standard deviation is $\sqrt{70 \cdot 75/24} = 14.8$ (@fig:unbi-tanks). In the Second World War such estimates were made from the serial numbers on captured equipment [@ruggles1947].

::: figure fig:unbi-tanks {fig=p7-unbi-tanks width=0.8}
The law of the largest of four numbers from $1, \ldots, 74$. The value $60$ (dashed line) is the mean of this law, and it gives the estimate $74$.
:::

## Take a conditional mean

Take any unbiased estimator $\delta$, even a poor one, and compute $E(\delta \mid T)$. The first statistic in @sec:unbi-opening is the indicator of $\{X_1 = 0\}$. Given $S = s$, each particle avoids the first second with the chance $1 - \frac1n$. So $P(X_1 = 0 \mid S) = (1 - \frac1n)^S$.

::: example ex:unbi-normal-chance (A chance under a normal law)
Let $X_1, \ldots, X_n$ be independent with the law $N(\theta, 1)$, $n \ge 2$, and let $c$ be a fixed number, for example the largest weight that is allowed. We want the chance $P_\theta(X_1 \le c) = \Phi(c - \theta)$. The mean $\bar X$ is sufficient and complete. The difference $X_1 - \bar X$ has the law $N(0, 1 - \frac1n)$ and is independent of $\bar X$. So
$$ P(X_1 \le c \mid \bar X) = P \big( X_1 - \bar X \le c - \bar X \mid \bar X \big) = \Phi \Big( \sqrt{\tfrac{n}{n - 1}} \, (c - \bar X) \Big) $$ {#eq:unbi-normal-chance}
is the best unbiased estimator. The maximum likelihood estimate is $\Phi(c - \bar X)$. The factor $\sqrt{n/(n - 1)}$ moves the estimate away from $\frac12$ and removes the bias.
:::

## Subtract an estimator of zero

Without a complete statistic we can still try to make $\delta + aU$ better for a known $U$. By @eq:unbi-parabola the best factor is $a = -E(\delta U)/E \, U^2$. In @ex:unbi-integers it depends on the parameter, but often it does not. Let two instruments measure the same $\theta$ with independent errors of the known variances $\sigma^2$ and $\tau^2$, and call the results $X$ and $Y$. Then $X - Y$ estimates zero. The best factor is $-\frac{\sigma^2}{\sigma^2 + \tau^2}$, and
$$ X - \frac{\sigma^2}{\sigma^2 + \tau^2} (X - Y) = \frac{\tau^2 X + \sigma^2 Y}{\sigma^2 + \tau^2} $$
is the weighted mean with weights in proportion to $\sigma^{-2}$ and $\tau^{-2}$. Its variance is $\frac{\sigma^2 \tau^2}{\sigma^2 + \tau^2}$.

## A best estimator that is useless

::: example ex:unbi-useless (Three silent seconds)
One second gives one count $X$ with the Poisson law of mean $\lambda$. We want the chance $e^{-3\lambda}$ that the next three seconds are silent. An unbiased estimator $\eta(X)$ must satisfy $\sum_x \eta(x) \frac{\lambda^x}{x!} = e^{\lambda} e^{-3\lambda} = e^{-2\lambda} = \sum_x (-2)^x \frac{\lambda^x}{x!}$ for all $\lambda > 0$. By @cor:ps-uniqueness
$$ \eta(X) = (-2)^X $$ {#eq:unbi-useless}
is the only one, so it is the best one. For the counts $0, 1, 2, 3$ it gives $1, -2, 4, -8$ as estimates of a chance.
:::

The condition $E_\theta \delta = \psi(\theta)$ for all $\theta$ leaves no choice here. The estimate $e^{-3X}$ has a bias, but its values lie in $(0, 1]$ and decrease with the count.

::: check chk:unbi-methods
1. Find the best unbiased estimator of $p^2$ from $7$ heads in $10$ tosses. Compare with $0.49$.
2. The largest of $4$ numbers is $4$. What is the estimate of $N$ in @prop:unbi-tanks, and what is its variance if this is the truth?
3. For ten Poisson counts with the sum $S$, find the best unbiased estimator of $e^{-3\lambda}$. Is it useful?
:::
