---
title: Several intervals at once
---

A study rarely reports one interval. Ana may compare three brands of battery in pairs, a survey may give a proportion for each of twenty regions, and a model may have several parameters. @ex:cint-hundred showed that among many 95 percent intervals some miss. This section gives intervals that are right together.

Let $\theta_1, \ldots, \theta_k$ be parameters, and let $C_1, \ldots, C_k$ be sets computed from the same data. The **simultaneous coverage** of the family is
$$ P_\theta(\theta_1 \in C_1, \ldots, \theta_k \in C_k) , $$
the probability that every set covers its parameter. The family has the simultaneous level $1 - \alpha$ when this is at least $1 - \alpha$ for every $\theta$. If each set has the level 0.95 and the sets are independent, the simultaneous coverage is $0.95^k$: 0.86 for $k = 3$ and 0.36 for $k = 20$.

::: proposition prop:cint-bonferroni (Bonferroni's intervals)
If each $C_j$ is a confidence set for $\theta_j$ with the level $1 - \frac{\alpha}{k}$, then the family has the simultaneous level $1 - \alpha$, whatever the dependence between the sets.
:::

::: proof
The family fails when at least one set misses. By the union bound (@thm:union-bound),
$$ P_\theta\Bigl(\bigcup_{j=1}^k \{\theta_j \notin C_j\}\Bigr) \le \sum_{j=1}^k P_\theta(\theta_j \notin C_j) \le k \cdot \frac\alpha k = \alpha . $$
:::

::: lean prop:cint-bonferroni
:::

S22 met this rule as a correction for many tests. The cost is width. For $k = 3$ normal intervals the point $z_{\alpha/2}$ grows from 1.96 to $z_{0.0083} = 2.39$, and for $k = 20$ to $z_{0.00125} = 3.02$. The bound is close to exact when the misses rarely happen together. When the sets are strongly dependent, as in the band below, better families exist.

## A band for a distribution function

A band for $F$ is a family of intervals, one for each $x$, and there are infinitely many of them. Bonferroni's rule fails here. The inequality of Dvoretzky, Kiefer and Wolfowitz (@thm:desc-dkw) gives the band at once: with $\varepsilon = \sqrt{\frac{\ln(2/\alpha)}{2n}}$,
$$ P\bigl( F_n(x) - \varepsilon \le F(x) \le F_n(x) + \varepsilon \text{ for every } x \bigr) \ge 1 - \alpha . $$
So the band $F_n \pm \varepsilon$ has the simultaneous level $1 - \alpha$ for the whole function $F$. For $n = 100$ and $\alpha = 0.05$, $\varepsilon = 0.136$. A pointwise Wald interval for one value $F(x)$ near $\frac12$ has the half width about $1.96 \cdot 0.05 = 0.098$. The band is only 40 percent wider, and it covers all $x$ at once.

## A region for two parameters

For a normal sample, the intervals for $\mu$ and $\sigma$ use the same data, so the two statements are not independent. A joint confidence region for $(\mu, \sigma)$ can use the independence of $\bar X_n$ and $S_n^2$ (@thm:sdist-normal-sample).

::: example ex:cint-region (A region for the sleep data)
Let $c = \sqrt{0.95} = 0.9747$ and $a = 1 - c = 0.0253$. Consider the set $R$ of the $(\mu, \sigma)$ with
$$ \frac{(n-1) S_n^2}{\chi^2_{n-1, a/2}} \le \sigma^2 \le \frac{(n-1) S_n^2}{\chi^2_{n-1, 1-a/2}} \quad \text{and} \quad \lvert \bar X_n - \mu \rvert \le z_{a/2} \frac{\sigma}{\sqrt n} . $$
The first condition is an event about $S_n^2$ with the probability $c$. The second is an event about $\bar X_n$ with the probability $c$, since $\sigma$ is the true value there. The two are independent, so $P(R \ni (\mu, \sigma)) = c^2 = 0.95$ exactly.

For the sleep differences, $z_{a/2} = 2.236$ and the first condition gives $0.805 \le \sigma \le 2.472$. For each $\sigma$ the second condition gives $\mu \in 1.58 \pm 0.707\sigma$. So $R$ is a trapezoid: at $\sigma = 0.805$, $\mu$ runs from 1.01 to 2.15, and at $\sigma = 2.472$ from $-0.17$ to 3.33 (@fig:cint-region).

Bonferroni's rule gives another region: the 97.5 percent $t$ interval $[0.54, 2.62]$ for $\mu$ and the 97.5 percent interval $[0.805, 2.477]$ for $\sigma$, a rectangle with the simultaneous level at least 0.95.
:::

::: figure fig:cint-region {fig=p2-cint-region width=1}
Two 95 percent confidence regions for $(\mu, \sigma)$ from the sleep differences. The trapezoid (accent) is the exact region of @ex:cint-region: small values of $\sigma$ go with a narrow range of $\mu$. The rectangle (dashed) is the product of two 97.5 percent intervals, with the level at least 0.95 by Bonferroni's rule. The point marks the estimate $(1.58, 1.23)$.
:::

The trapezoid shows what the rectangle hides: the data allow a mean far from 1.58 only together with a large $\sigma$. Chapter 6 builds such regions from tests, and the duality of tests and confidence sets makes the step from one to the other routine.

::: pitfall pit:cint-selected (Intervals chosen after looking)
If a study computes twenty intervals and reports only the one that lies farthest from zero, its stated level is wrong. The reported interval was chosen because it was extreme, and its coverage is much less than 95 percent. Bonferroni's rule protects against this only when $k$ counts every interval that was computed, not only the ones in the report.
:::

::: check chk:cint-simultaneous
1. A report gives 95 percent intervals for 12 independent parameters. What is the probability that all of them cover?
2. Which level must each of 12 intervals have for a simultaneous level of 0.95 by Bonferroni's rule, and which normal point does each use?
3. Give the width $2\varepsilon$ of the 90 percent DKW band for $n = 400$.
:::
