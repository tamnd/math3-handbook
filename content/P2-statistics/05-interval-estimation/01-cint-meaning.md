---
title: What an interval says
---

S22 met the confidence interval as an estimate plus or minus a margin of error, and P1 gave it a definition with a probability (@def:confidence-interval). This section restates the definition for a model with a parameter, and fixes what the level means.

Let $X = (X_1, \ldots, X_n)$ be the data, with a law $P_\theta$ from a model $\{P_\theta : \theta \in \Theta\}$. An interval for $\theta$ has random end points $L(X)$ and $U(X)$, computed from the data. After the data come, we compute the numbers $L(x)$ and $U(x)$.

::: definition def:cint-confidence-set (Confidence set)
Let $0 < \alpha < 1$. A confidence set for $\theta$ with the level $1 - \alpha$ is a set $C(X) \subseteq \Theta$, computed from the data, such that
$$ P_\theta\bigl(\theta \in C(X)\bigr) \ge 1 - \alpha \quad \text{for every } \theta \in \Theta . $$
When $C(X) = [L(X), U(X)]$, it is a [[confidence-interval|confidence interval]]. The level is exact when equality holds for every $\theta$.
:::

::: lean def:cint-confidence-set
:::

The condition must hold for every $\theta$, because we do not know which $\theta$ produced the data. A set that covers the true value often for some $\theta$ and rarely for others has the level of its worst case.

::: definition def:cint-coverage (Coverage probability)
The **coverage probability** of a confidence set $C$ is the function
$$ \gamma(\theta) = P_\theta\bigl(\theta \in C(X)\bigr), \quad \theta \in \Theta . $$
Its infimum over $\Theta$ is the confidence coefficient of $C$. A set has the level $1 - \alpha$ exactly when its confidence coefficient is at least $1 - \alpha$.
:::

::: lean def:cint-coverage
:::

In $\gamma(\theta)$ the same $\theta$ appears twice: it gives the law of the data, and it is the point that the set must cover. For continuous data, we can often make $\gamma$ equal to $1 - \alpha$ for every $\theta$. For discrete data, $\gamma$ jumps as $\theta$ moves, and @sec:cint-proportion shows how far it can fall.

::: example ex:cint-uniform-max (An exact interval from the maximum)
Tom's five numbers 2.1, 4.7, 0.8, 3.9, 3.2 are uniform on $(0, \theta)$ (@ex:mle-uniform). Let $M = \max_i X_i$. For $0 < t < 1$, $P_\theta(M \le t\theta) = t^5$, and this does not depend on $\theta$. Take $t = \alpha^{1/5}$. Then
$$ P_\theta\Bigl(M \le \theta \le \frac{M}{\alpha^{1/5}}\Bigr) = P_\theta(M \ge \alpha^{1/5} \theta) = 1 - \alpha $$
for every $\theta$, since $M \le \theta$ always. So $[M, M \alpha^{-1/5}]$ is an interval with the exact level $1 - \alpha$. For $\alpha = 0.05$, $\alpha^{1/5} = 0.5493$, and Tom's data give $[4.7, 8.56]$. The interval is not symmetric about any estimate. It starts at the smallest value of $\theta$ that the data allow.
:::

## The level belongs to the method

The interval $[0.70, 2.46]$ of the sleep data is two fixed numbers. The true mean $\mu$ is a fixed number too. So the statement "$\mu$ lies in $[0.70, 2.46]$" is true or false, and it has no probability in the model of this chapter. The probability 0.95 is about the random interval $[L(X), U(X)]$, before the data come. If many studies each use the method, then in the long run about 95 percent of their intervals contain their own true values.

::: example ex:cint-hundred (One hundred studies)
In @fig:cint-hundred-intervals each of 100 simulated studies gives a 95 percent interval. The intervals cover the true mean independently, each with the probability 0.95. So the number of misses has the binomial law with $n = 100$ and $p = 0.05$, with the mean 5 and the standard deviation $\sqrt{100 \cdot 0.05 \cdot 0.95} = 2.18$. The figure shows six misses, a typical count. The probability that all 100 intervals cover is $0.95^{100} = 0.006$. In a long report with many intervals, some of them miss, and we do not know which ones. @sec:cint-simultaneous returns to this problem.
:::

::: pitfall pit:cint-probability-of-mu (The level is not a probability for $\mu$)
After the data, it is wrong to say "there is a 95 percent probability that $\mu$ lies in $[0.70, 2.46]$". It is also wrong to say "95 percent of the patients gain between 0.70 and 2.46 hours", or "95 percent of repeated studies give a mean in $[0.70, 2.46]$". The interval is about the mean $\mu$, not about single patients, and other studies give other intervals. A probability statement for $\mu$ given the data needs a prior law, which is the subject of Chapter 7.
:::

## Width and level

A larger level gives a wider interval: the whole space $\Theta$ is a confidence set with the level 1, and it is of no use. For a fixed level, we want a short interval, or one that covers false values of $\theta$ rarely. These two aims usually agree. The width shrinks with the sample size, mostly like $\frac{1}{\sqrt n}$, so four times as many data halve it.

There are other ways to read an interval. Fisher proposed fiducial intervals in 1930, and Neyman's theory of 1934 and 1937 gave the reading by repeated sampling that this chapter uses (notes). Bayesian intervals, in Chapter 7, carry a probability for $\theta$ but need a prior law.

::: check chk:cint-meaning
1. A method gives 90 percent intervals. Ten independent studies use it. What is the probability that all ten intervals cover their true values?
2. Find the interval of @ex:cint-uniform-max with the level 0.99.
3. An interval has the coverage $\gamma(\theta) = 0.96$ for $\theta < 1$ and $\gamma(\theta) = 0.93$ for $\theta \ge 1$. What is its confidence coefficient? Is it a 95 percent interval?
:::
