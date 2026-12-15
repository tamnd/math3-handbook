---
title: Covariance and correlation
---

Roll two dice. Let $X$ be the red number and $S$ the sum of both numbers. When $X$ is large, $S$ tends to be large too, but it is not fixed: $X = 6$ allows every sum from 7 to 12. The two variables are dependent, and they move in the same direction. In this section we measure this with one number. First we need the expectation of a product.

## The expectation of a product

For independent variables, Chapter 4 promised the rule $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$. We prove it now for all random variables, with the part of the general expectation that N6 proves (part 1 of @thm:exp-general-agrees).

::: theorem thm:expectation-product-independent (Expectation of a product of independent variables)
Let $X$ and $Y$ be independent and integrable. Then $XY$ is integrable, and
$$ \mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y] . $$
The same holds for $X, Y \ge 0$ without the condition of integrability, with values in $[0, \infty]$.
:::

::: proof
Step 1: finitely many values. Let $X$ take the values $s \in S$ and $Y$ the values $t \in T$, with $S$ and $T$ finite. The variable $XY$ takes the value $st$ on the event $\{X = s, Y = t\}$, so by @thm:jd-lotus and independence
$$ \mathbb{E}[XY] = \sum_{s \in S} \sum_{t \in T} st \, \mathbb{P}(X = s) \, \mathbb{P}(Y = t) = \Big( \sum_{s} s \, \mathbb{P}(X = s) \Big) \Big( \sum_{t} t \, \mathbb{P}(Y = t) \Big) . $$

Step 2: $X, Y \ge 0$. Let $\psi_n$ be the rounding functions of @def:expectation-general. The variables $\psi_n(X)$ and $\psi_n(Y)$ are independent by @prop:jd-functions-independent, and they have finitely many values. The products $\psi_n(X) \psi_n(Y) \ge 0$ increase with $n$ and tend to $XY$. By part 1 of @thm:exp-general-agrees and Step 1,
$$ \mathbb{E}[XY] = \lim_n \mathbb{E}[\psi_n(X) \psi_n(Y)] = \lim_n \mathbb{E}[\psi_n(X)] \, \mathbb{E}[\psi_n(Y)] = \mathbb{E}[X] \, \mathbb{E}[Y] . $$

Step 3: the general case. By Step 2, $\mathbb{E}[|XY|] = \mathbb{E}[|X|] \, \mathbb{E}[|Y|] < \infty$, so $XY$ is integrable. Write $X = X^+ - X^-$ and $Y = Y^+ - Y^-$. Then $XY = X^+ Y^+ - X^+ Y^- - X^- Y^+ + X^- Y^-$, each $X^\pm$ is independent of each $Y^\pm$ by @prop:jd-functions-independent, and Step 2 applies to the four products. Linearity gives $\mathbb{E}[XY] = (\mathbb{E}[X^+] - \mathbb{E}[X^-])(\mathbb{E}[Y^+] - \mathbb{E}[Y^-])$.
:::

With @prop:jd-functions-independent, also $\mathbb{E}[g(X) h(Y)] = \mathbb{E}[g(X)] \, \mathbb{E}[h(Y)]$ for independent $X$ and $Y$ and integrable $g(X)$, $h(Y)$. Without independence the rule fails: for $X$ equal to $\pm 1$ with the probability $\frac12$ each, $\mathbb{E}[X \cdot X] = 1$ but $\mathbb{E}[X]^2 = 0$.

## Covariance

The difference $\mathbb{E}[XY] - \mathbb{E}[X] \, \mathbb{E}[Y]$ measures how far $X$ and $Y$ are from this rule. It is 0 for independent variables.

::: definition def:covariance (Covariance)
Let $X$ and $Y$ have finite second moments, $\mathbb{E}[X^2] < \infty$ and $\mathbb{E}[Y^2] < \infty$. The **covariance** of $X$ and $Y$ is
$$ \operatorname{Cov}(X, Y) = \mathbb{E}\big[(X - \mathbb{E}[X])(Y - \mathbb{E}[Y])\big] . $$
If $\operatorname{Cov}(X, Y) = 0$, the variables are **uncorrelated**.
:::

The product is integrable, since $|ab| \le \frac12 (a^2 + b^2)$ for real numbers $a$ and $b$. The covariance is positive when $X$ and $Y$ tend to be above their means together, and below together. It is negative when one tends to be above its mean when the other is below.

::: proposition prop:jd-covariance-rules (Rules for the covariance)
Let $X$, $Y$, $Z$ have finite second moments, and let $a, b, c \in \mathbb{R}$. Then:

1. $\operatorname{Cov}(X, Y) = \mathbb{E}[XY] - \mathbb{E}[X] \, \mathbb{E}[Y]$;
2. $\operatorname{Cov}(X, Y) = \operatorname{Cov}(Y, X)$ and $\operatorname{Cov}(X, X) = \operatorname{Var}(X)$;
3. $\operatorname{Cov}(aX + bY + c, Z) = a \operatorname{Cov}(X, Z) + b \operatorname{Cov}(Y, Z)$;
4. if $X$ and $Y$ are independent, then $\operatorname{Cov}(X, Y) = 0$.
:::

::: proof
Put $\mu = \mathbb{E}[X]$ and $\nu = \mathbb{E}[Y]$. Expand $(X - \mu)(Y - \nu) = XY - \nu X - \mu Y + \mu\nu$ and take expectations with linearity: $\mathbb{E}[XY] - \nu\mu - \mu\nu + \mu\nu$. This is part 1. Part 2 follows from the definition and @def:variance. For part 3, $aX + bY + c$ minus its mean is $a(X - \mu) + b(Y - \nu)$, and linearity gives the claim. Part 4 follows from part 1 and @thm:expectation-product-independent.
:::

::: example ex:jd-die-and-sum (A die and the sum)
Let $X$ and $Y$ be two independent fair dice and $S = X + Y$. By part 3, part 4 and part 2, $\operatorname{Cov}(X, S) = \operatorname{Cov}(X, X) + \operatorname{Cov}(X, Y) = \operatorname{Var}(X) = \frac{35}{12}$. The covariance is positive, as expected. For the density $x + y$ on the unit square (@ex:jd-x-plus-y), $\mathbb{E}[XY] = \frac13$ and $\mathbb{E}[X] = \mathbb{E}[Y] = \int_0^1 x(x + \frac12) \, dx = \frac{7}{12}$, so $\operatorname{Cov}(X, Y) = \frac13 - \frac{49}{144} = -\frac{1}{144}$, a small negative value.
:::

## The variance of a sum

Now we can compute the variance of a sum. This completes the means and variances of Chapter 5.

::: theorem thm:variance-of-sum (Variance of a sum)
Let $X_1, \ldots, X_n$ have finite second moments. Then
$$ \operatorname{Var}(X_1 + \cdots + X_n) = \sum_{i=1}^n \operatorname{Var}(X_i) + 2 \sum_{1 \le i < j \le n} \operatorname{Cov}(X_i, X_j) . $$
If the $X_i$ are pairwise uncorrelated, and in particular if they are independent, then $\operatorname{Var}(X_1 + \cdots + X_n) = \operatorname{Var}(X_1) + \cdots + \operatorname{Var}(X_n)$.
:::

::: proof
By part 2 and part 3 of @prop:jd-covariance-rules, applied in each of the two places,
$$ \operatorname{Var}\Big( \sum_i X_i \Big) = \operatorname{Cov}\Big( \sum_i X_i, \sum_j X_j \Big) = \sum_{i} \sum_{j} \operatorname{Cov}(X_i, X_j) . $$
The terms with $i = j$ are the variances. The terms with $i \ne j$ come in pairs, $\operatorname{Cov}(X_i, X_j) = \operatorname{Cov}(X_j, X_i)$. Independent variables are uncorrelated by part 4 of @prop:jd-covariance-rules.
:::

For two variables: $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2 \operatorname{Cov}(X, Y)$. The variance of a sum depends on the joint law through the covariance alone.

::: example ex:jd-negative-binomial-variance (The variance of the negative binomial law)
Let $N_r$ be the trial of the $r$-th success in independent trials with the success probability $p$, so that $N_r \sim \operatorname{NegBin}(r, p)$. By @ex:jd-geometric-gaps, $N_r = G_1 + \cdots + G_r$ with independent $G_i \sim \operatorname{Geom}(p)$, and each has the variance $(1 - p)/p^2$ (@prop:dl-geometric-mean-variance). By @thm:variance-of-sum,
$$ \operatorname{Var}(N_r) = r \, \frac{1 - p}{p^2} . $$
In the same way, a binomial variable is a sum of $n$ independent indicators with the variance $p(1 - p)$ each, which gives $\operatorname{Var}(X) = np(1 - p)$ again (@thm:binomial-mean-variance).
:::

::: example ex:jd-sample-mean (A worked example: the mean of many measurements)
Let $X_1, \ldots, X_n$ be independent with the same mean $\mu$ and the same variance $\sigma^2$, for example $n$ measurements of one length. Their mean $\bar X = (X_1 + \cdots + X_n)/n$ has $\mathbb{E}[\bar X] = \mu$ and
$$ \operatorname{Var}(\bar X) = \frac{1}{n^2} \operatorname{Var}(X_1 + \cdots + X_n) = \frac{1}{n^2} \cdot n \sigma^2 = \frac{\sigma^2}{n} . $$
So the standard deviation of the mean is $\sigma / \sqrt n$: four times as many measurements halve the error. Chebyshev's inequality (@thm:chebyshev-inequality) gives $\mathbb{P}(|\bar X - \mu| \ge \varepsilon) \le \sigma^2 / (n \varepsilon^2)$, which tends to 0 as $n \to \infty$. This is the weak law of large numbers, the topic of Chapter 10.
:::

## Correlation

The covariance has units: if $X$ and $Y$ are lengths in metres, the covariance is in square metres, and in centimetres it is $10^4$ times larger. To measure the strength of the dependence we divide by the standard deviations.

::: definition def:correlation (Correlation)
Let $X$ and $Y$ have finite second moments and positive variances. The **correlation coefficient** of $X$ and $Y$, or their **correlation**, is
$$ \rho(X, Y) = \frac{\operatorname{Cov}(X, Y)}{\sqrt{\operatorname{Var}(X) \operatorname{Var}(Y)}} . $$
:::

For $a, c > 0$, $\rho(aX + b, cY + d) = \rho(X, Y)$: the correlation does not change with the units. Its values lie in $[-1, 1]$, by an inequality for expectations that is the probabilistic form of the Cauchy-Schwarz inequality for vectors (@prop:rn-cauchy-schwarz-sums).

::: theorem thm:cauchy-schwarz-expectation (Cauchy-Schwarz inequality)
Let $X$ and $Y$ have finite second moments. Then
$$ \mathbb{E}[XY]^2 \le \mathbb{E}[X^2] \, \mathbb{E}[Y^2] . $$
Equality holds exactly when $\mathbb{P}(aX = bY) = 1$ for some numbers $a$ and $b$, not both 0.
:::

::: proof
If $\mathbb{E}[X^2] = 0$, then $X = 0$ with the probability 1 by Markov's inequality, applied to $X^2$ and each level $1/k$. Then $XY = 0$ with the probability 1, both sides are 0, and $a = 1$, $b = 0$ works. Now let $\mathbb{E}[X^2] > 0$. For each real $t$,
$$ 0 \le \mathbb{E}\big[(tX - Y)^2\big] = t^2 \, \mathbb{E}[X^2] - 2t \, \mathbb{E}[XY] + \mathbb{E}[Y^2] . $$
A quadratic polynomial in $t$ with a positive leading coefficient that is never negative has at most one real root, so its discriminant is at most 0: $4 \mathbb{E}[XY]^2 - 4 \mathbb{E}[X^2] \mathbb{E}[Y^2] \le 0$. Equality means a double root $t_0$, where $\mathbb{E}[(t_0 X - Y)^2] = 0$, so $t_0 X = Y$ with the probability 1. Conversely, if $aX = bY$ with the probability 1 and $b \ne 0$, put $t = a/b$: then $\mathbb{E}[(tX - Y)^2] = 0$, so the polynomial has a root and the discriminant is 0. If $b = 0$, then $a \neq 0$ and $X = 0$ with the probability 1, which is the first case.
:::

Augustin-Louis Cauchy proved the inequality for sums in 1821 [@cauchy1821], and Hermann Amandus Schwarz proved a form for integrals in 1888 [@steele2004, Chapter 1]. An expectation is a sum or an integral, and the proof above is the same proof.

::: proposition prop:correlation-bounds (Bounds for the correlation)
Let $X$ and $Y$ have finite second moments and positive variances. Then $-1 \le \rho(X, Y) \le 1$. Moreover $\rho(X, Y) = 1$ exactly when $Y = aX + b$ with the probability 1 for some $a > 0$ and $b$, and $\rho(X, Y) = -1$ exactly when this holds with some $a < 0$.
:::

::: proof
Apply @thm:cauchy-schwarz-expectation to $X' = X - \mathbb{E}[X]$ and $Y' = Y - \mathbb{E}[Y]$. It gives $\operatorname{Cov}(X, Y)^2 \le \operatorname{Var}(X) \operatorname{Var}(Y)$, so $\rho^2 \le 1$. If $|\rho| = 1$, there is equality, so $Y' = t X'$ with the probability 1 for some $t$ (here $b \ne 0$ in the theorem, since $\operatorname{Var}(Y) > 0$). Then $Y = tX + (\mathbb{E}[Y] - t\,\mathbb{E}[X])$, and $\operatorname{Cov}(X, Y) = t \operatorname{Var}(X)$ has the sign of $t$. Conversely, if $Y = aX + b$, then $\operatorname{Cov}(X, Y) = a \operatorname{Var}(X)$ and $\operatorname{Var}(Y) = a^2 \operatorname{Var}(X)$, so $\rho = a / |a|$.
:::

For the die and the sum, $\operatorname{Var}(S) = 2 \cdot \frac{35}{12}$ and $\rho(X, S) = \frac{35/12}{\sqrt{35/12 \cdot 35/6}} = \frac{1}{\sqrt2} \approx 0.71$. @fig:jd-correlation-gallery shows clouds of points with several correlations. The correlation measures how close the cloud is to a line. It does not measure the slope of the line.

::: figure fig:jd-correlation-gallery {fig=p1-correlation-gallery width=1}
200 simulated pairs from bivariate normal laws (@sec:jd-bivariate-normal) with the correlations $-0.9$, $-0.5$, $0$, $0.5$ and $0.9$. The closer $|\rho|$ is to 1, the closer the cloud is to a line. The sign gives the direction of the line.
:::

## Uncorrelated is not independent

Independent variables are uncorrelated. The converse is false. Let $X$ take the values $-1$, $0$, $1$ with the probability $\frac13$ each, and let $Y = X^2$. Then $\mathbb{E}[X] = 0$ and $XY = X^3 = X$, so $\operatorname{Cov}(X, Y) = \mathbb{E}[X] - \mathbb{E}[X] \, \mathbb{E}[Y] = 0$. But $Y$ is a function of $X$: $\mathbb{P}(X = 0, Y = 0) = \frac13$, while $\mathbb{P}(X = 0) \, \mathbb{P}(Y = 0) = \frac19$. @fig:jd-zero-correlation-dependent shows this example and a continuous one.

::: figure fig:jd-zero-correlation-dependent {fig=p1-zero-correlation-dependent width=1}
Uncorrelated but dependent. (a) $X$ uniform on $\{-1, 0, 1\}$ and $Y = X^2$: the three points of the joint pmf, each with the probability $\frac13$. (b) $X$ uniform on $[-1, 1]$ and $Y = X^2$, 200 simulated pairs. The best line through the points is the horizontal line $y = \mathbb{E}[Y] = \frac13$ (dashed): no linear trend, though $Y$ is a function of $X$.
:::

::: pitfall pit:jd-correlation-linear (Correlation measures linear dependence)
A correlation near 0 does not mean that $X$ and $Y$ are unrelated. It means that no line describes them, as in the parabola of the figure. A correlation near 1 does not mean that $X$ causes $Y$: both can follow a third variable, as the sales of ice cream and the number of sunburns both follow the weather.
:::

::: check chk:jd-covariance
1. Let $X$ and $Y$ be independent with $\operatorname{Var}(X) = 4$ and $\operatorname{Var}(Y) = 9$. Find $\operatorname{Var}(2X - Y)$ and $\operatorname{Cov}(X + Y, X - Y)$.
2. Find $\rho(X, -3X + 5)$ for a variable $X$ with a positive variance.
3. A fair coin is tossed 10 times; $H$ is the number of heads and $T$ the number of tails. Find $\operatorname{Cov}(H, T)$ and $\rho(H, T)$.
:::
