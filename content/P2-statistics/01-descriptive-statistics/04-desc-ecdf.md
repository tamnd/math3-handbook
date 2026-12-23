---
title: The empirical distribution function
---

Each summary of the last two sections keeps a part of the data. One function keeps all of it except the order: for each $x$, the share of the sample at or below $x$. P1 Chapter 3 drew it for 20 simulated waiting times. Here it becomes the main estimate of $F$.

## Definition

::: definition def:desc-ecdf (Empirical distribution function)
Let $X_1, \ldots, X_n$ be a sample. Its **empirical distribution function** is
$$ F_n(x) = \frac1n \sum_{i=1}^n \mathbf{1}\{X_i \le x\} , \qquad x \in \mathbb{R} . $$
:::

::: lean def:desc-ecdf
:::

For each outcome $\omega$, $x \mapsto F_n(x)$ is a step function. It is 0 left of $X_{(1)}$, it is 1 from $X_{(n)}$ on, and it jumps by $\frac{m}{n}$ at a value that occurs $m$ times in the sample. It does not decrease, it is continuous from the right, and it has the limits 0 and 1. So it is a [[distribution-function|distribution function]]. It is the distribution function of one value picked at random from the data, each of the $n$ places with the probability $\frac1n$. We call this law the empirical law of the sample. @fig:desc-ecdf-steps draws $F_{10}$ for the sleep data.

::: figure fig:desc-ecdf-steps {fig=p2-desc-ecdf-steps width=1}
The empirical distribution function of the sleep data. It jumps by $\frac{1}{10}$ at each value and by $\frac{2}{10}$ at 1.3, which occurs twice. Each step is closed on the left and open on the right. The dashed lines read off $F_{10}(1) = 0.3$ and the sample quantile of order $0.5$, which is 1.3.
:::

::: example ex:desc-ecdf-three-points (Three values of the sleep function)
For the sleep data of @fig:desc-ecdf-steps, three values lie at or below 1: 0.0, 0.8 and 1.0. So $F_{10}(1) = 0.3$. Six values lie at or below 1.3, so $F_{10}(1.3) = 0.6$, while $F_{10}(1.29) = 0.4$. Nine values lie at or below 2.4, so $F_{10}(3) = 0.9$.
:::

The summaries of Sections 2 and 3 are summaries of the empirical law. Its mean is $\int x \, dF_n(x) = \frac1n \sum_i X_i = \overline{X}_n$, and its variance is $\hat{\sigma}_n^2$. Its quantile function is the sample quantile.

::: proposition prop:desc-ecdf-quantile (The sample quantile is a quantile of the empirical law)
For $0 < p \le 1$ and $k = \lceil np \rceil$, $\inf \{ x : F_n(x) \ge p \} = X_{(k)}$.
:::

::: proof
The number $n F_n(x)$ of sample values at most $x$ is a whole number. So $F_n(x) \ge p$ holds if and only if $n F_n(x) \ge \lceil np \rceil = k$, and this holds if and only if $X_{(k)} \le x$. So the set $\{ x : F_n(x) \ge p \}$ is $[X_{(k)}, \infty)$, and its least point is $X_{(k)}$.
:::

::: lean prop:desc-ecdf-quantile
:::

This gives a general rule for building estimators. If a number $T(F)$ describes the law, such as its mean, a quantile or $\mathbb{P}(X > 3)$, then $T(F_n)$ estimates it. The rule is called plug-in. Chapter 9 applies it a second time, to the law of an estimator, and calls the result the bootstrap.

## One point at a time

Fix a point $x$. Then $n F_n(x)$ is the number of successes in $n$ independent trials, each with the probability $F(x)$. This is all we need for the first results.

::: proposition prop:desc-ecdf-moments (Mean and variance of the empirical distribution function)
Let $X_1, \ldots, X_n$ be an i.i.d. sample from $F$, and fix $x$. Then $n F_n(x)$ has the binomial law with the parameters $n$ and $F(x)$. So
$$ \mathbb{E}[F_n(x)] = F(x), \qquad \operatorname{Var}(F_n(x)) = \frac{F(x) \bigl(1 - F(x)\bigr)}{n} \le \frac{1}{4n} . $$
:::

::: proof
The indicators $\mathbf{1}\{X_i \le x\}$ are independent, as functions of independent variables, and each one is 1 with the probability $F(x)$. Their sum is binomial with the parameters $n$ and $F(x)$, with the mean $nF(x)$ and the variance $nF(x)(1 - F(x))$. Divide the mean by $n$ and the variance by $n^2$. The bound holds because $t(1 - t) \le \frac14$ for every $t$.
:::

::: lean prop:desc-ecdf-moments
:::

So $F_n(x)$ is right on average, and its standard deviation is at most $\frac{1}{2\sqrt n}$. With 100 values, $F_n(x)$ is typically within 0.05 of $F(x)$, and with 10000 values within 0.005. The error is largest where $F(x)$ is near $\frac12$ and smallest in the tails, where both $F$ and $1 - F$ are small.

::: theorem thm:desc-ecdf-pointwise (Convergence at each point)
Let $X_1, X_2, \ldots$ be i.i.d. with the distribution function $F$, and fix $x$. Then $F_n(x) \to F(x)$ almost surely, and $F_n(x^-) \to F(x^-)$ almost surely, where $G(x^-)$ is the limit of $G$ from the left at $x$.
:::

::: proof
The indicators $\mathbf{1}\{X_i \le x\}$ are i.i.d., bounded, and have the mean $F(x)$. By the strong law of large numbers, @thm:strong-law, their mean $F_n(x)$ converges almost surely to $F(x)$. This is @cor:lln-frequency for the event $\{X \le x\}$. For the second claim use the indicators $\mathbf{1}\{X_i < x\}$, with the mean $\mathbb{P}(X_1 < x) = F(x^-)$. Their mean is $F_n(x^-)$, the limit from the left of the step function at $x$.
:::

::: lean thm:desc-ecdf-pointwise
:::

@fig:desc-ecdf-converge shows the theorem at work for normal samples of size 10, 100 and 1000. The step function comes close to the curve of $\Phi$ at every point, not at one point only. The theorem as stated is weaker than the picture. It gives one event of probability 1 for each $x$, and there are uncountably many points. A countable family of points is no problem: the intersection of countably many events of probability 1 has probability 1. So $F_n(q) \to F(q)$ for all rational $q$ at once, almost surely. The step from a countable set to the whole line, with a uniform distance, is the subject of Section 5.

::: figure fig:desc-ecdf-converge {fig=p2-desc-ecdf-converge width=1}
The empirical distribution functions of simulated standard normal samples of size 10, 100 and 1000, with the curve $\Phi$ dashed. A short dark segment marks the largest vertical distance $D_n$ between the steps and the curve. It is about 0.15, 0.06 and 0.03.
:::

::: pitfall pit:desc-ecdf-not-density (The steps are not a density)
The jumps of $F_n$ are at the data, so $F_n$ has no density, even when $F$ has one. Its derivative is 0 between the data values. To estimate a density we must smooth, and Section 6 shows how. The function $F_n$ estimates $F$ well with no smoothing at all.
:::

::: check chk:desc-ecdf
1. For the data 3, 1, 4, 1, 5, find $F_5(0)$, $F_5(1)$, $F_5(3.5)$ and $F_5(5)$.
2. A sample of 400 values comes from a law with $F(2) = 0.3$. Find the mean and the standard deviation of $F_{400}(2)$.
3. Explain why $\frac1n \sum_i \mathbf{1}\{X_i > x\} = 1 - F_n(x)$ converges almost surely to $1 - F(x)$.
:::
