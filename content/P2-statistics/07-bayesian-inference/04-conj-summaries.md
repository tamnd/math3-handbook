---
title: "Summaries of the posterior"
---

The posterior is a whole law, and a report needs a few numbers. The usual point summaries are the **posterior mean** $E(\theta \mid x) = \int \theta \, \pi(\theta \mid x) \, d\theta$, the posterior median, and the posterior mode, the value that maximizes $\pi(\theta \mid x)$. With a flat prior the mode is the maximum likelihood estimate. For a symmetric law with one peak the three agree. For a skewed posterior they differ, and @sec:conj-decision explains how a loss function chooses between them.

::: example ex:conj-point-summaries (Three summaries of one posterior)
For Minh's posterior $\operatorname{Beta}(16, 8)$, the mean is $0.667$, the median is $0.671$ and the mode is $0.682$. A skewed posterior separates them more. Kenji sees 2 successes in 12 trials, and the uniform prior gives $\operatorname{Beta}(3, 11)$. Its mean is $\frac{3}{14} = 0.214$, its median is $0.200$ and its mode is $\frac{2}{12} = 0.167$.
:::

## Credible intervals

::: definition def:conj-credible (Credible set)
Let $0 < \alpha < 1$. A set $C(x) \subseteq \Theta$ is a $1 - \alpha$ **credible interval** (or credible set) if $P(\theta \in C(x) \mid x) = \int_{C(x)} \pi(\theta \mid x) \, d\theta \ge 1 - \alpha$. For a real parameter with the posterior quantile function $Q(\cdot \mid x)$, the equal-tailed interval is $[Q(\frac\alpha2 \mid x), Q(1 - \frac\alpha2 \mid x)]$.
:::

::: lean def:conj-credible
:::

The equal-tailed interval puts the probability $\frac\alpha2$ in each tail. For the beta and gamma posteriors, the quantiles come from the incomplete beta and gamma functions, as in the package `dist` of Chapter 2.

::: example ex:conj-equal-tailed (Equal-tailed intervals)
For $\operatorname{Beta}(16, 8)$ the 95% equal-tailed interval is $[0.471, 0.836]$. Minh can say: given the data and the prior, the rate lies in this interval with the probability 0.95. For the horse kicks of @ex:conj-horse-kicks, the posterior $\operatorname{Gamma}(124, 202)$ gives the 95% interval $[0.511, 0.727]$ deaths per corps-year.
:::

The equal-tailed interval is not the shortest one when the posterior is skewed. The shortest set with a given probability contains the points where the density is largest.

::: definition def:conj-hpd (Highest posterior density set)
A $1 - \alpha$ **highest posterior density interval** (HPD set) is a set $C = \{\theta : \pi(\theta \mid x) \ge c\}$, where $c$ is the largest number with $P(\theta \in C \mid x) \ge 1 - \alpha$.
:::

::: lean def:conj-hpd
:::

Every point inside an HPD set has a higher posterior density than every point outside it. For a continuous posterior, the HPD set has the smallest length among the sets with the probability $1 - \alpha$ (@exr:conj-compute-hpd). If the density has a single peak, the HPD set is an interval $[l, u]$ with $\pi(l \mid x) = \pi(u \mid x)$. To find it, search among the intervals with the probability $1 - \alpha$ for the shortest one.

::: algorithm alg:conj-hpd (HPD interval of a posterior with one peak)
Input: the posterior quantile function $Q$ and the level $1 - \alpha$.

1. For $u \in [0, \alpha]$, let $w(u) = Q(u + 1 - \alpha) - Q(u)$, the length of the interval with the probability $1 - \alpha$ that starts at the quantile $u$.
2. Minimize $w$ on $[0, \alpha]$ by golden section search: keep two inner points, compare $w$ at them, and drop the part of the bracket beyond the larger value. Stop when the bracket is shorter than a tolerance.
3. Return $[Q(u^*), Q(u^* + 1 - \alpha)]$ for the final $u^*$.
:::

For a density with one peak, $w$ has one minimum on $[0, \alpha]$. At the minimum, $w'(u) = \frac{1}{\pi(Q(u + 1 - \alpha))} - \frac{1}{\pi(Q(u))} = 0$, so the two ends have equal densities. The Go code follows the algorithm.

```go file=examples/P2/bayes/bayes.go region=hpd
// HPD returns the shortest interval [q(u), q(u+level)] with the posterior
// probability level, for a posterior with one peak and the quantile
// function q (alg:conj-hpd). It minimizes the length over u in
// [0, 1-level] by golden section search.
func HPD(q func(float64) float64, level float64) (lo, hi float64) {
    width := func(u float64) float64 { return q(u+level) - q(u) }
    g := (math.Sqrt(5) - 1) / 2
    a, b := 0.0, 1-level
    for b-a > 1e-12 {
        u1, u2 := b-g*(b-a), a+g*(b-a)
        if width(u1) < width(u2) {
            b = u2
        } else {
            a = u1
        }
    }
    u := (a + b) / 2
    return q(u), q(u + level)
}
```

::: example ex:conj-hpd (A skewed posterior)
For Kenji's posterior $\operatorname{Beta}(3, 11)$, the 95% equal-tailed interval is $[0.050, 0.454]$, with the length $0.404$. The HPD interval is $[0.032, 0.421]$, with the length $0.389$. It moves to the left, towards the peak, and drops part of the long right tail (@fig:conj-credible). For Minh's $\operatorname{Beta}(16, 8)$ the HPD interval is $[0.481, 0.845]$, and the two intervals differ by 0.01.
:::

::: figure fig:conj-credible {fig=p2-conj-credible width=0.8}
Two 95% intervals for the posterior $\operatorname{Beta}(3, 11)$. The equal-tailed interval $[0.050, 0.454]$ leaves 2.5% in each tail. The HPD interval $[0.032, 0.421]$ is shorter, and its two ends have the same density (the horizontal line).
:::

## Intervals for a function of the parameter

Often the question is about a function of $\theta$, such as the odds $\frac{p}{1-p}$ or the mean gap $\frac1\lambda$ of @ex:conj-bus. The posterior of $g(\theta)$ follows from the posterior of $\theta$, and no new data or new prior is needed. For an increasing $g$, the $u$-quantile of $g(\theta)$ is $g$ of the $u$-quantile of $\theta$. So the equal-tailed interval for $g(\theta)$ is the image of the equal-tailed interval for $\theta$. For a decreasing $g$ the two ends change places.

The HPD interval does not have this property. The density of $g(\theta)$ has the factor $|\frac{d}{dy} g^{-1}(y)|$, which changes the heights at the two ends. So the image of the HPD interval for $\theta$ is in general not the HPD interval for $g(\theta)$.

::: example ex:conj-odds (The odds of germination)
For Minh's posterior $\operatorname{Beta}(16, 8)$, the 95% equal-tailed interval for $p$ is $[0.471, 0.836]$. The map $p \mapsto \frac{p}{1-p}$ is increasing, so the equal-tailed interval for the odds is $[\frac{0.471}{0.529}, \frac{0.836}{0.164}] = [0.890, 5.11]$. The HPD interval for $p$ is $[0.481, 0.845]$, and its image is $[0.927, 5.44]$. The HPD interval of the odds themselves, computed from their quantiles by @alg:conj-hpd, is $[0.671, 4.46]$. The odds have a long right tail, and the shortest interval moves to the left.
:::

A confidence interval from the maximum likelihood estimate needs a new standard error for each $g$, by the delta method. The Bayesian answer needs only the quantiles of the posterior.

## Credible and confidence intervals

A confidence interval and a credible interval answer different questions. The confidence level of Chapter 5 is a probability over repeated samples with $\theta$ fixed (@def:cint-coverage). A credible level is a probability over $\theta$ with the data fixed. For 14 germinations in 20, the uniform prior gives the 95% credible interval $[0.478, 0.854]$, and the Clopper-Pearson interval (@def:cint-clopper-pearson) is $[0.457, 0.881]$. They are close but not equal.

A credible interval can have a coverage of its own. For $n = 20$, the equal-tailed interval from the uniform prior has the [[coverage-probability|coverage probability]] $0.975$ at $p = 0.3$ and $0.925$ at $p = 0.05$. Averaged over the prior, its coverage is exactly $0.95$, since $P(\theta \in C(X)) = E\big(P(\theta \in C(X) \mid X)\big) = 0.95$ by the tower rule. For a single fixed $\theta$ there is no such guarantee. @sec:conj-normal-gamma finds a case where the two intervals coincide.

::: pitfall pit:conj-credible-confidence (Reading a confidence interval as a credible interval)
"The true mean lies in $[0.70, 2.46]$ with the probability 0.95" is a statement about a posterior. A confidence interval does not support it, unless a prior is given that makes the interval a credible interval. A credible interval does not support a claim about long-run coverage at every $\theta$.
:::

::: check chk:conj-summaries
1. Why is the HPD interval of a symmetric posterior with one peak equal to the equal-tailed interval?
2. A posterior has two separate peaks. Is its HPD set an interval?
:::
