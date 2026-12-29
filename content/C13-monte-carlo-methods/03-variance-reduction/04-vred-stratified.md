---
title: Stratification
---

A crude sample may put too many points in one part of the space and too few in another. Stratification removes this chance. We cut the space into pieces of known probability, sample each piece on its own, and weight the pieces by their probabilities.

::: definition def:vred-stratified-estimator (Stratified estimator) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Let $A_1, \dots, A_K$ be disjoint measurable sets that cover the space, with known $p_k = \pi(A_k) > 0$. They are the *strata*. Let $\pi_k = \pi(\cdot \mid A_k)$ be the law $\pi$ restricted to $A_k$ and divided by $p_k$. Choose integers $n_k \ge 1$ with $\sum_k n_k = n$, and let all $X_{k,i}$, $1 \le i \le n_k$, be independent with $X_{k,i} \sim \pi_k$. The **stratified estimator** is

$$ \hat{\theta}_{\mathrm{str}} = \sum_{k=1}^{K} p_k \, \frac{1}{n_k} \sum_{i=1}^{n_k} f(X_{k,i}) . $$

The numbers $n_k$ are the *allocation*.
:::

Let $\mu_k = \pi_k(f)$ and $\sigma_k^2 = \pi_k((f - \mu_k)^2)$ be the mean and the variance of $f$ in stratum $k$. Then $\sum_k p_k \mu_k = \theta$, so the estimator is unbiased. The inner means are independent, and by @thm:variance-of-sum,

$$ \operatorname{Var} \hat{\theta}_{\mathrm{str}} = \sum_{k=1}^{K} \frac{p_k^2 \sigma_k^2}{n_k} . $$ {#eq:vred-stratified-variance}

The program in examples/C13/varred samples a stratum $[a, b)$ of $[0, 1]$ as $a + (b - a)U$:

```go file=examples/C13/varred/varred.go region=stratified
est := 0.0
for k, nk := range alloc {
    a, b := edges[k], edges[k+1]
    s := 0.0
    for range nk {
        s += g(a + (b-a)*r.Float64())
    }
    est += (b - a) * s / float64(nk)
}
return est
```

## Proportional allocation

The plainest choice gives each stratum its share of the points.

::: proposition prop:vred-proportional (Proportional allocation never loses) {lean="none: elementary; not stated in Mathlib"}
Let $n_k = p_k n$ for all $k$. Then

$$ \operatorname{Var} \hat{\theta}_{\mathrm{str}} = \frac{1}{n} \sum_{k=1}^{K} p_k \sigma_k^2 = \frac{\sigma^2}{n} - \frac{1}{n} \sum_{k=1}^{K} p_k (\mu_k - \theta)^2 \le \frac{\sigma^2}{n} . $$
:::

::: proof
The first equality is @eq:vred-stratified-variance with $n_k = p_k n$. For the second, split the integral over the strata. For each $k$, $\pi_k((f - \theta)^2) = \sigma_k^2 + (\mu_k - \theta)^2$, since the cross term $2(\mu_k - \theta)\pi_k(f - \mu_k)$ is 0. So

$$ \sigma^2 = \pi((f - \theta)^2) = \sum_k p_k \, \pi_k((f - \theta)^2) = \sum_k p_k \sigma_k^2 + \sum_k p_k (\mu_k - \theta)^2 . $$
:::

The gain is the variance of the stratum means. Proportional allocation removes the part of the variance that comes from the differences between the strata, and keeps the part inside them. In general $p_k n$ is not an integer. The program then rounds by the largest remainders, and @eq:vred-stratified-variance gives the exact variance of the rounded allocation.

## Neyman allocation

If the $\sigma_k$ are known, we can do better: put more points where $f$ varies more.

::: proposition prop:vred-neyman (Neyman allocation) {lean="none: elementary; not stated in Mathlib"}
Let all $\sigma_k > 0$. Among real $n_k > 0$ with $\sum_k n_k = n$, the sum $\sum_k p_k^2 \sigma_k^2/n_k$ is smallest at

$$ n_k = n \, \frac{p_k \sigma_k}{\sum_j p_j \sigma_j} , \qquad \text{with the minimum } \frac{1}{n} \Big( \sum_{k=1}^{K} p_k \sigma_k \Big)^2 . $$
:::

::: proof
By the Cauchy-Schwarz inequality,

$$ \Big( \sum_k p_k \sigma_k \Big)^2 = \Big( \sum_k \frac{p_k \sigma_k}{\sqrt{n_k}} \sqrt{n_k} \Big)^2 \le \sum_k \frac{p_k^2 \sigma_k^2}{n_k} \sum_k n_k = n \sum_k \frac{p_k^2 \sigma_k^2}{n_k} . $$

Equality holds when the vectors $(p_k \sigma_k/\sqrt{n_k})_k$ and $(\sqrt{n_k})_k$ are proportional, that is, when $n_k$ is proportional to $p_k \sigma_k$. With $\sum_k n_k = n$ this is the stated allocation.
:::

The allocation of the proposition is the **Neyman allocation**. Its variance is never above the variance of proportional allocation:

$$ \frac{1}{n} \sum_k p_k \sigma_k^2 - \frac{1}{n} \Big( \sum_k p_k \sigma_k \Big)^2 = \frac{1}{n} \sum_k p_k (\sigma_k - \bar{\sigma})^2 \ge 0 , \qquad \bar{\sigma} = \sum_k p_k \sigma_k . $$

So proportional allocation removes the variance between the strata, and Neyman allocation also removes the spread of the $\sigma_k$. If some $\sigma_k = 0$, the proposition with $n_k > 0$ has no minimum, but the infimum is still $(\sum_k p_k \sigma_k)^2/n$. In practice a stratum with $\sigma_k = 0$ gets one point, so that the estimator stays unbiased.

## Two examples

*A step.* Let $f = \mathbf{1}\{x > 3/4\}$ on $[0, 1]$, with the strata $[0, \frac{1}{2})$ and $[\frac{1}{2}, 1]$. Then $\theta = \frac{1}{4}$ and $\sigma^2 = \frac{3}{16}$. In the first stratum $f = 0$, so $\sigma_1 = 0$. In the second, $f$ is the indicator of half of the stratum, so $\sigma_2^2 = \frac{1}{4}$. With $n$ points, the variance times $n$ is $\frac{3}{16}$ for crude sampling, $\frac{1}{2} \cdot \frac{1}{4} = \frac{1}{8}$ for proportional allocation, and $(\frac{1}{2} \cdot \frac{1}{2})^2 = \frac{1}{16}$ for Neyman allocation. Neyman allocation puts all the points in the second stratum. With $n = 100$ split as 1 and 99, @eq:vred-stratified-variance gives $\frac{1}{4} \cdot \frac{1}{4}/99 = 0.000631$. The program ran $10^5$ estimates with the seed $(7, 1)$, and their sample variance was $0.0006315 \pm 0.0000028$.

*The exponential with four strata.* For $e^x$ and the four quarters of $[0, 1]$, the program finds $\sigma_k = 0.0819$, $0.1052$, $0.1351$ and $0.1735$. Then $n \operatorname{Var}$ is $0.016535$ for proportional allocation and $0.015362$ for Neyman allocation, a further gain of only $1.076$. For $n = 100$ the Neyman allocation, rounded by the largest remainders, is $17$, $21$, $27$ and $35$. Both are far below the crude value $\sigma^2 = 0.242036$, so here the choice of strata matters more than the allocation.

Neyman allocation needs the $\sigma_k$, which are rarely known. A small pilot run can estimate them, and @exr:vred-pilot asks what this costs. If the strata are assigned only after sampling, we get post-stratification, the subject of @exr:vred-post-stratification.

::: check chk:vred-stratified

1. Let $K = 2$, $p_1 = p_2 = \frac{1}{2}$, $\sigma_1 = 1$ and $\sigma_2 = 3$. Give the Neyman allocation for $n = 100$ and its variance, and the variance of proportional allocation.
2. Why must each $n_k$ be at least 1?
3. Can stratification with proportional allocation be worse than crude sampling?
:::
