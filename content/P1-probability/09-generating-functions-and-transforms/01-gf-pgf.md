---
title: Probability generating functions
---

Roll a fair die, and let $X$ be the number that comes up. Write the six probabilities as the coefficients of a polynomial:
$$ G(s) = \tfrac16 s + \tfrac16 s^2 + \tfrac16 s^3 + \tfrac16 s^4 + \tfrac16 s^5 + \tfrac16 s^6 . $$
The polynomial holds the whole law of $X$: the coefficient of $s^k$ is $\mathbb{P}(X = k)$. It also gives more. At $s = 1$ the coefficients add up, so $G(1) = 1$. The derivative is $G'(s) = \frac16 (1 + 2s + 3s^2 + 4s^3 + 5s^4 + 6s^5)$, and at $s = 1$ it is $\frac{21}{6} = 3.5$, the mean of $X$. In the next section the polynomial will also give the law of the sum of two dice.

## The definition

By @thm:lotus, $G(s)$ is the expectation of the random variable $s^X$. This form makes sense for every variable with values in $\{0, 1, 2, \ldots\}$.

::: definition def:pgf (Probability generating function)
Let $X$ be a random variable with values in $\{0, 1, 2, \ldots\}$, and let $p_k = \mathbb{P}(X = k)$. The **probability generating function** of $X$ is
$$ G_X(s) = \mathbb{E}[s^X] = \sum_{k=0}^{\infty} p_k s^k , $$
for each real number $s$ for which the series converges absolutely. Here $s^0 = 1$, also for $s = 0$.
:::

::: lean def:pgf
:::

We write pgf for short. For $|s| \le 1$ we have $\sum_k p_k |s|^k \le \sum_k p_k = 1$. So the series converges absolutely on $[-1, 1]$, and its [[radius-of-convergence]] $R$ is at least 1 (@prop:ps-radius). The pgf depends only on the law of $X$, so we also speak of the pgf of a law.

::: example ex:gf-pgf-examples (Example: pgfs of the classic laws)
Let $0 < p < 1$, $q = 1 - p$ and $\lambda > 0$.

1. For $X \sim \operatorname{Ber}(p)$, $G_X(s) = q + ps$.
2. For $X \sim \operatorname{Bin}(n, p)$, the binomial theorem gives $G_X(s) = \sum_{k=0}^{n} \binom{n}{k} (ps)^k q^{n-k} = (q + ps)^n$, for all $s$.
3. For $X \sim \operatorname{Poisson}(\lambda)$, the exponential series gives $G_X(s) = \sum_{k \ge 0} e^{-\lambda} (\lambda s)^k / k! = e^{\lambda (s - 1)}$, for all $s$.
4. For $X \sim \operatorname{Geom}(p)$, the geometric series gives $G_X(s) = \sum_{k \ge 1} q^{k-1} p s^k = \dfrac{ps}{1 - qs}$ for $|s| < 1/q$. Here $R = 1/q$.
5. Let $p_k = \frac{6}{\pi^2 k^2}$ for $k \ge 1$. These numbers add up to 1, because $\sum 1/k^2 = \pi^2/6$. The pgf $\frac{6}{\pi^2} \sum_{k \ge 1} s^k / k^2$ converges at $s = 1$ but not for $s > 1$, so $R = 1$.
:::

A non-example: let $X$ take the values $-1$, 0 and 1 with probability $\frac13$ each. Then $\mathbb{E}[s^X] = \frac13 (s^{-1} + 1 + s)$ for $s \ne 0$, and this is not a power series in $s$. A variable with the values $\frac12$ and 1 gives $\frac12 (\sqrt{s} + s)$, again not a power series. The pgf is a tool for counts. For other variables, @sec:gf-mgf uses $\mathbb{E}[e^{tX}]$ instead.

## Probabilities and moments from the pgf

@fig:gf-pgf-curve shows the pgfs of three Poisson laws on $[0, 1]$. Each curve starts at the height $p_0 = G(0)$, rises, bends upward and ends at the point $(1, 1)$. The next proposition proves these facts, and it shows that the curve fixes the law.

::: figure fig:gf-pgf-curve {fig=p1-pgf-curve width=1}
Probability generating functions on $[0, 1]$. (a) The pgfs $e^{\lambda(s-1)}$ of $\operatorname{Poisson}(\lambda)$ for $\lambda = 0.5$, 1 and 2, with the diagonal $y = s$ dashed. Each curve starts at $p_0 = e^{-\lambda}$ and ends at $(1, 1)$. The curve for $\lambda = 2$ also meets the diagonal at $s \approx 0.203$. (b) The tangent at $s = 1$ to the pgf of $\operatorname{Poisson}(2)$ has the slope 2, the mean.
:::

We first need a lemma on a power series with nonnegative coefficients near the end point $s = 1$. It is a form of @thm:abel that also allows an infinite sum.

::: lemma lem:gf-limit-at-one (Limits at 1)
Let $a_k \ge 0$, and let $f(s) = \sum_{k \ge 0} a_k s^k$ converge for $0 \le s < 1$. Then $f(s) \to \sum_{k \ge 0} a_k$ as $s$ increases to 1, where the sum may be $+\infty$.
:::

::: proof
Each term $a_k s^k$ increases with $s$, so $f$ is increasing on $[0, 1)$, and its limit $L$ at 1 exists in $[0, \infty]$. Each term is at most $a_k$, so $f(s) \le \sum a_k$ and $L \le \sum a_k$. Fix $N$. Then $f(s) \ge \sum_{k \le N} a_k s^k$, and this finite sum tends to $\sum_{k \le N} a_k$ as $s \to 1$. So $L \ge \sum_{k \le N} a_k$ for each $N$, and $L \ge \sum a_k$.
:::

::: lean lem:gf-limit-at-one
:::

::: proposition prop:gf-pgf-properties (Properties of a pgf)
Let $X$ have values in $\{0, 1, 2, \ldots\}$, with $p_k = \mathbb{P}(X = k)$ and the pgf $G$.

1. $G(0) = p_0$ and $G(1) = 1$. On $[0, 1]$, $G$ is increasing, convex and continuous, with values in $[p_0, 1]$.
2. $G$ has derivatives of all orders on $(-1, 1)$, and $p_k = G^{(k)}(0) / k!$ for each $k$.
3. If $Y$ is another such variable and $G_X(s) = G_Y(s)$ for all $s$ in an interval $[0, \varepsilon)$ with $\varepsilon > 0$, then $X$ and $Y$ have the same law.
:::

::: proof
Part 2. The radius of the series is at least 1. So @thm:power-series-differentiable, applied again and again, gives derivatives of all orders on $(-1, 1)$, with $G^{(k)}(s) = \sum_{j \ge k} j (j-1) \cdots (j - k + 1) \, p_j s^{j-k}$. At $s = 0$ only the term $j = k$ remains, so $G^{(k)}(0) = k! \, p_k$.

Part 1. The values at 0 and 1 follow from the definition. On $[0, 1)$ the derivatives $G'$ and $G''$ are sums of nonnegative terms, so $G$ is increasing and convex there. On $[0, 1]$ we have $0 \le s^k \le 1$, so $p_0 \le G(s) \le 1$. Continuity at 1 is the case $a_k = p_k$ of @lem:gf-limit-at-one. Then $G$ is increasing and convex on all of $[0, 1]$, because both properties pass to the limit at the end point.

Part 3. The functions $G_X$ and $G_Y$ are equal on the open interval $(0, \varepsilon)$, so their derivatives of each order are equal there. The derivatives of a power series are continuous inside the radius. Let $s \to 0$ from the right: $G_X^{(k)}(0) = G_Y^{(k)}(0)$ for each $k$. By part 2, $\mathbb{P}(X = k) = \mathbb{P}(Y = k)$ for each $k$.
:::

::: lean prop:gf-pgf-properties
:::

For the die, $G'(1)$ was the mean. The same holds for every pgf, with a limit in place of the value when the radius is 1.

::: proposition prop:gf-pgf-moments (Moments from a pgf)
Let $X$ have values in $\{0, 1, 2, \ldots\}$ and the pgf $G$. As $s$ increases to 1,
$$ G'(s) \to \mathbb{E}[X] \qquad \text{and} \qquad G''(s) \to \mathbb{E}[X (X - 1)] , $$
where the limits may be $+\infty$. Write $G'(1)$ and $G''(1)$ for these limits. If $\mathbb{E}[X^2] < \infty$, then
$$ \operatorname{Var}(X) = G''(1) + G'(1) - G'(1)^2 . $$
:::

::: proof
For $0 \le s < 1$, $G'(s) = \sum_{k \ge 1} k p_k s^{k-1}$, a series with nonnegative coefficients. By @lem:gf-limit-at-one its limit is $\sum_k k p_k = \mathbb{E}[X]$. In the same way $G''(s) = \sum_{k \ge 2} k (k-1) p_k s^{k-2}$ tends to $\sum_k k(k-1) p_k = \mathbb{E}[X(X-1)]$ (@thm:lotus). If $\mathbb{E}[X^2] < \infty$, then $\mathbb{E}[X^2] = \mathbb{E}[X(X-1)] + \mathbb{E}[X]$ by linearity, and @prop:variance-formula gives $\operatorname{Var}(X) = \mathbb{E}[X^2] - \mathbb{E}[X]^2$.
:::

::: lean prop:gf-pgf-moments
:::

If $R > 1$, then $G$ is differentiable at 1, and the limits are the values $G'(1)$ and $G''(1)$. In the same way the $k$-th derivative at 1 gives the factorial moment $\mathbb{E}[X (X-1) \cdots (X - k + 1)]$.

::: example ex:gf-poisson-geometric-moments (Example: two means and variances from pgfs)
For $X \sim \operatorname{Poisson}(\lambda)$, $G(s) = e^{\lambda(s-1)}$, so $G' = \lambda G$ and $G'' = \lambda^2 G$. At $s = 1$ they give $\mathbb{E}[X] = \lambda$ and $\mathbb{E}[X(X-1)] = \lambda^2$. So $\operatorname{Var}(X) = \lambda^2 + \lambda - \lambda^2 = \lambda$, as in @thm:poisson-mean-variance.

For $X \sim \operatorname{Geom}(p)$, $G(s) = ps / (1 - qs)$. The quotient rule gives
$$ G'(s) = \frac{p}{(1 - qs)^2} , \qquad G''(s) = \frac{2pq}{(1 - qs)^3} . $$
At $s = 1$, $1 - q = p$, so $\mathbb{E}[X] = 1/p$ and $\mathbb{E}[X(X-1)] = 2q/p^2$. Then $\operatorname{Var}(X) = \frac{2q}{p^2} + \frac{1}{p} - \frac{1}{p^2} = \frac{2q + p - 1}{p^2} = \frac{q}{p^2}$. Chapter 5 needed a sum with $k^2$ for this (@prop:dl-geometric-mean-variance); here two derivatives are enough.
:::

::: pitfall pit:gf-infinite-mean (A pgf can be finite at 1 when the mean is infinite)
Every pgf has $G(1) = 1$, but $G'(1)$ can be $+\infty$. Let $p_k = \frac{1}{k(k+1)}$ for $k \ge 1$. These numbers add up to 1, since $\frac{1}{k(k+1)} = \frac1k - \frac{1}{k+1}$. But $\mathbb{E}[X] = \sum_k \frac{1}{k+1} = \infty$, and $G'(s) \to \infty$ as $s \to 1$. So do not compute $G'(1)$ from a formula that is valid only for $s < 1$ without checking the limit.
:::

::: check chk:gf-pgf
1. The variable $X$ has the pgf $G(s) = (1 + s)^3 / 8$. Name its law, and find $\mathbb{P}(X = 2)$ and $\mathbb{E}[X]$.
2. Find the pgf of a variable that is uniform on $\{0, 1, \ldots, n\}$, as a quotient for $s \ne 1$.
3. Which of these functions are pgfs: (a) $s^2$; (b) $\frac12 (2 + s - s^2)$; (c) $s \, e^{s - 1}$? For each pgf, describe the law.
:::
