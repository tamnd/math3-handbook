---
title: The bootstrap idea
---

Let $X_1, \dots, X_n$ be i.i.d. from $F$ and let $\hat\theta = s(X_1, \dots, X_n)$ be a statistic. Its sampling distribution depends on $F$, which we do not know. Its standard error, its bias and the quantiles of $\hat\theta - \theta$ are all functionals of $F$. The bootstrap estimates each of them by its plug-in value: the same quantity computed as if the data came from $F_n$ (@fig:boot-two-worlds).

::: figure fig:boot-two-worlds {fig=p2-boot-two-worlds width=0.85}
The real world (top) and the bootstrap world (bottom). In the real world an unknown law $F$ gives the sample and the estimate $\hat\theta$. In the bootstrap world the empirical law $F_n$ of the data plays the part of $F$. It gives bootstrap samples and replicates $\hat\theta^*$, and we can draw as many of them as we like.
:::

## Bootstrap samples and the bootstrap law

From now on the data $x_1, \dots, x_n$ are fixed. We write $P^*$, $E^*$ and $\operatorname{Var}^*$ for the probability, the mean and the variance of a draw from $F_n$, given the data.

::: definition def:boot-bootstrap-law (Bootstrap sample and bootstrap distribution)
A **bootstrap sample** is a sample $X_1^*, \dots, X_n^*$ that is i.i.d. from $F_n$: each $X_j^* = x_{J_j}$, where $J_1, \dots, J_n$ are independent and uniform on $\{1, \dots, n\}$. The value $\hat\theta^* = s(X_1^*, \dots, X_n^*)$ is a bootstrap replicate of $\hat\theta$. Its law under $P^*$ is the **bootstrap distribution** of $\hat\theta$. The **bootstrap** estimates a property of the sampling distribution of $\hat\theta$ by the same property of the bootstrap distribution.
:::

A bootstrap sample is also called a resample. It is determined by the counts $M_i = \#\{j : J_j = i\}$, the number of copies of $x_i$. The vector $(M_1, \dots, M_n)$ has the multinomial law with $n$ trials and the probabilities $\frac1n$, so a resample with the counts $m_1, \dots, m_n$ has the probability
$$ \frac{n!}{m_1! \cdots m_n!} \cdot \frac{1}{n^n} . $$ {#eq:boot-multinomial}

::: theorem thm:boot-distinct-resamples (The number of distinct resamples)
Count two resamples as the same when they have the same counts $(m_1, \dots, m_n)$. Then there are $\binom{2n - 1}{n}$ distinct resamples of $n$ points.
:::

::: proof
A resample is a vector of integers $m_i \ge 0$ with $m_1 + \dots + m_n = n$. Write it as a row of $n$ stars and $n - 1$ bars: $m_1$ stars, a bar, $m_2$ stars, a bar, and so on. Each vector gives one row of $2n - 1$ symbols, and each row with $n$ stars gives one vector. A row is fixed by the places of its $n$ stars among the $2n - 1$ places, so there are $\binom{2n-1}{n}$ rows.
:::

For $n = 3$ there are 10 distinct resamples, for $n = 10$ there are 92378, and for $n = 20$ about $6.9 \cdot 10^{10}$. The most likely resample is the data, with all counts 1, but even it has a small probability: $\frac{n!}{n^n}$, which is $0.00036$ for $n = 10$.

::: example ex:boot-three-points (All resamples of three points)
Take the data 1, 2, 6, with $\bar x = 3$ and $\hat\sigma^2 = \frac{4 + 1 + 9}{3} = \frac{14}{3}$. By @eq:boot-multinomial, the resample 1, 2, 6 has the probability $\frac{3!}{27} = \frac{6}{27}$. A resample with counts 2, 1, 0 in some order has $\frac{3}{27}$, and a resample with one value three times has $\frac{1}{27}$. @fig:boot-exact-n3 shows the ten resample means. The bootstrap law of $\bar x^*$ has the mean
$$ E^* \bar X^* = \tfrac{1}{27}\big( 1 + 2 + 6 \big) + \tfrac{3}{27}\big( \tfrac43 + \tfrac53 + \tfrac83 + \tfrac{10}{3} + \tfrac{13}{3} + \tfrac{14}{3} \big) + \tfrac{6}{27} \cdot 3 = 3 $$
and the variance $\frac{14}{9} = \frac{\hat\sigma^2}{3}$. This is no accident: the $X_j^*$ are i.i.d. with the mean $\bar x$ and the variance $\hat\sigma^2$ under $P^*$, so $E^* \bar X^* = \bar x$ and $\operatorname{Var}^* \bar X^* = \frac{\hat\sigma^2}{n}$ for every data set.
:::

::: figure fig:boot-exact-n3 {fig=p2-boot-exact-n3 width=0.85}
The exact bootstrap law of the mean of the data 1, 2, 6. Each stem is one of the 10 distinct resamples, labelled by its values, at its mean, with the height $27 P^*$.
:::

So for the mean the bootstrap standard error is $\frac{\hat\sigma}{\sqrt n}$, the plug-in value of $\frac{\sigma}{\sqrt n}$ (@prop:boot-plug-in-variance). For a statistic such as the median there is no formula, and the number of resamples is too large to list them all for $n$ beyond 15 or so.

## The Monte Carlo approximation

We approximate the bootstrap law by sampling from it, with the [[monte-carlo-estimator|Monte Carlo method]] of P1 (@def:monte-carlo-estimator). A computer draws $B$ independent bootstrap samples and computes the replicates $\hat\theta_1^*, \dots, \hat\theta_B^*$. Their histogram approximates the bootstrap law, as in @fig:boot-opening. The Go package of this chapter draws a resample with a seeded generator:

```go file=examples/P2/bootstrap/bootstrap.go region=resample
n := len(x)
xs := make([]float64, n)
for i := range xs {
    xs[i] = x[rng.IntN(n)]
}
return xs
```

The function `Replicates` calls it $B$ times and applies the statistic. The answer then carries two errors. The statistical error is the difference between the bootstrap law and the true sampling law. It comes from $F_n \ne F$, and only more data reduce it. The Monte Carlo error is the difference between the $B$ replicates and the bootstrap law. It comes from $B < \infty$, and more computing reduces it.

::: proposition prop:boot-mc-error (The two errors)
Fix $x \in \mathbb{R}$. Let $G_n(x) = P^*(\hat\theta^* - \hat\theta \le x)$, the bootstrap estimate of $P(\hat\theta - \theta \le x)$, and let $\hat G_B(x) = \frac1B \#\{b : \hat\theta_b^* - \hat\theta \le x\}$ be its Monte Carlo estimate. Given the data,
$$ E\big(\hat G_B(x) \mid \text{data}\big) = G_n(x) , \qquad \operatorname{Var}\big(\hat G_B(x) \mid \text{data}\big) = \frac{G_n(x)(1 - G_n(x))}{B} \le \frac{1}{4B} . $$
Over the random data, $\operatorname{Var} \hat G_B(x) = \operatorname{Var} G_n(x) + \frac1B E\big[G_n(x)(1 - G_n(x))\big]$.
:::

::: proof
Given the data, the indicators $\mathbf{1}\{\hat\theta_b^* - \hat\theta \le x\}$ are independent Bernoulli variables with the parameter $G_n(x)$. So $B \hat G_B(x)$ is binomial with $B$ trials, which gives the conditional mean and variance, and $p(1 - p) \le \frac14$. The law of total variance (@thm:total-variance) gives
$$ \operatorname{Var} \hat G_B(x) = E\big[\operatorname{Var}(\hat G_B(x) \mid \text{data})\big] + \operatorname{Var}\big(E(\hat G_B(x) \mid \text{data})\big) , $$
which is the last formula.
:::

The first term does not depend on $B$. For the mean and other smooth statistics it is of order $\frac1n$, for $x$ on the scale $\frac{1}{\sqrt n}$ of the error. The second term falls like $\frac1B$. So once $B$ is large compared with $n$, more resamples do not help: the statistical error dominates.

::: pitfall pit:boot-no-new-data (Resampling makes no new data)
Bootstrap samples contain no information beyond the data. The bootstrap law of $\hat\theta^*$ is centred near $\hat\theta$, not near $\theta$, so the mean of the replicates is not a better estimate of $\theta$. The bootstrap estimates the spread and the shape of the error $\hat\theta - \theta$, not the value of $\theta$.
:::

::: check chk:boot-idea
1. How many distinct resamples does a sample of 4 distinct values have? What is the probability of the resample equal to the data?
2. A resample of 10 points has the counts $(2, 2, 1, 1, 1, 1, 1, 1, 0, 0)$. What is its probability?
3. Given the data, how large must $B$ be so that the Monte Carlo standard deviation of $\hat G_B(x)$ is at most 0.005 for every $x$?
:::
