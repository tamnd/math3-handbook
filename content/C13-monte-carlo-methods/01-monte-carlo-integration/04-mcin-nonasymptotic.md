---
title: Bounds for a fixed n
---

The interval of @sec:mcin-clt is a limit statement. Sometimes we need a guarantee for the $n$ that we use: "with $n$ samples, the error is at most $\varepsilon$ with probability at least $1 - \delta$". This section gives three such bounds and compares their costs.

## Chebyshev and Hoeffding

If $\pi(f^2) < \infty$, Chebyshev's inequality (@thm:chebyshev-inequality) and @prop:mcin-consistency give

$$ \mathbb{P}(\lvert \hat{\theta}_n - \theta \rvert \ge \varepsilon) \le \frac{\sigma^2}{n \varepsilon^2} . $$ {#eq:mcin-chebyshev}

So $n \ge \sigma^2/(\delta \varepsilon^2)$ samples are enough. For $\varepsilon = 0.01$, $\delta = 0.05$ and $\sigma = 1$ this asks for $n = 200\,000$. The central limit theorem suggests $n = z^2 \sigma^2/\varepsilon^2 = 38\,415$ with $z = 1.959964$, but it gives no guarantee.

If $f$ takes its values in $[b_1, b_2]$, we can do better for small $\delta$. Apply Hoeffding's inequality (@thm:hoeffding) to the sum of the $Y_i$ with $s = n\varepsilon$, and again to the sum of the $-Y_i$. Each tail is at most $\exp(-2 n^2 \varepsilon^2 / (n (b_2 - b_1)^2))$, so

$$ \mathbb{P}(\lvert \hat{\theta}_n - \theta \rvert \ge \varepsilon) \le 2 \exp\Big( -\frac{2 n \varepsilon^2}{(b_2 - b_1)^2} \Big) , \qquad n \ge \frac{(b_2 - b_1)^2 \ln(2/\delta)}{2 \varepsilon^2} \ \text{ is enough.} $$ {#eq:mcin-hoeffding}

For an indicator, $b_2 - b_1 = 1$. With $\varepsilon = 0.01$ and $\delta = 0.05$ this gives $n = 18\,445$. The central limit theorem with the largest variance $p(1 - p) \le 1/4$ suggests $n = 9604$. So the guarantee costs about a factor 2 here. Hoeffding's $n$ grows only like $\ln(1/\delta)$ as $\delta$ falls, while Chebyshev's $n$ grows like $1/\delta$. The factor against the central limit theorem even falls toward 1 (@exr:mcin-hoeffding-clt).

Hoeffding's bound needs a bounded $f$. Chebyshev's bound needs only a variance, but its $n$ grows like $1/\delta$. Can we have the variance as the only assumption and still pay only $\ln(1/\delta)$? Yes, if we change the estimator.

## The median of means

The idea is old and short. Split the sample into $k$ groups, take the mean of each group, and report the median of the $k$ means. The method is called the median of means. One group with a wild value spoils its own mean, but not the median.

::: proposition prop:mcin-median-of-means (The bound of the median of means) {lean="none: ProbabilityTheory.meas_ge_le_variance_div_sq is Chebyshev's inequality; the estimator is not in Mathlib"}
Let $\pi(f^2) < \infty$, and let $n = km$ with integers $k, m \ge 1$. Split $Y_1, \dots, Y_n$ into $k$ groups of $m$ consecutive values, and let $M_1, \dots, M_k$ be the group means. Let $\hat{\theta}$ be the $\lceil k/2 \rceil$-th smallest of $M_1, \dots, M_k$. Then

$$ \mathbb{P}\Big( \lvert \hat{\theta} - \theta \rvert > \frac{2\sigma}{\sqrt{m}} \Big) \le e^{-k/8} . $$ {#eq:mcin-median-of-means}
:::

::: proof
Let $r = 2\sigma/\sqrt{m}$. If $\sigma = 0$, every $Y_i$ equals $\theta$ almost surely, and the claim holds. So let $\sigma > 0$. Call group $j$ *bad* if $\lvert M_j - \theta \rvert > r$, and let $B_j$ be the indicator of this event.

*Each group is bad with probability at most 1/4.* $M_j$ is a crude estimator from $m$ samples, so $\operatorname{Var} M_j = \sigma^2/m$ by @prop:mcin-consistency. Chebyshev's inequality gives $\mathbb{P}(B_j = 1) \le (\sigma^2/m)/r^2 = 1/4$.

*A large error needs half the groups to be bad.* Sort the means as $M_{(1)} \le \dots \le M_{(k)}$, so $\hat{\theta} = M_{(q)}$ with $q = \lceil k/2 \rceil$. If $\hat{\theta} > \theta + r$, then the $k - q + 1 \ge k/2$ means $M_{(q)}, \dots, M_{(k)}$ all exceed $\theta + r$, and they are bad. If $\hat{\theta} < \theta - r$, then the $q \ge k/2$ means $M_{(1)}, \dots, M_{(q)}$ all lie below $\theta - r$, and they are bad. In both cases $B = B_1 + \dots + B_k \ge k/2$.

*Half the groups are rarely bad.* The groups use disjoint sets of samples, so $B_1, \dots, B_k$ are independent. They take values in $[0, 1]$, and $\mathbb{E} B \le k/4$. So $B \ge k/2$ implies $B - \mathbb{E} B \ge k/4$. Hoeffding's inequality (@thm:hoeffding) with $s = k/4$ gives

$$ \mathbb{P}\Big( \lvert \hat{\theta} - \theta \rvert > r \Big) \le \mathbb{P}\Big( B - \mathbb{E} B \ge \frac{k}{4} \Big) \le \exp\Big( -\frac{2 (k/4)^2}{k} \Big) = e^{-k/8} . $$
:::

To reach the level $\delta$, take $k = \lceil 8 \ln(1/\delta) \rceil$ groups. The radius is then $2\sigma/\sqrt{m} = 2\sigma \sqrt{k/n}$, which is about $\sigma \sqrt{32 \ln(1/\delta)/n}$. Compare the radius $\sigma/\sqrt{n\delta}$ of Chebyshev's bound for the plain mean. For $n = 1000$ and $\sigma = 1$ the program gives this table; when $k$ does not divide $n$, it uses $m = \lfloor n/k \rfloor$ and drops the remaining samples.

| $\delta$ | $k$ | $m$ | radius of the median of means | radius of Chebyshev |
| --- | --- | --- | --- | --- |
| $10^{-2}$ | 37 | 27 | $0.385$ | $0.316$ |
| $10^{-3}$ | 56 | 17 | $0.485$ | $1.000$ |
| $10^{-4}$ | 74 | 13 | $0.555$ | $3.162$ |
| $10^{-6}$ | 111 | 9 | $0.667$ | $31.62$ |
| $10^{-9}$ | 166 | 6 | $0.816$ | $1000$ |

Is Chebyshev's radius only a weakness of the proof? No. [@catoni2012, Proposition 6.2] gives, for each $n$ and each small $\delta$, a law with the variance $\sigma^2$ under which the plain mean misses by about $\sigma/\sqrt{n\delta}$ with probability at least $\delta$. With only a variance known, the plain mean cannot do better.

## The Student law with three degrees of freedom

The Student law $t_3$ has the mean 0, the variance 3, and an infinite third moment. So Hoeffding's bound and @prop:mcin-berry-esseen do not apply. Take $n = 1000$ in $k = 40$ groups of $m = 25$. The radius is $r = 2\sqrt{3}/5 = 0.6928$, and @eq:mcin-median-of-means bounds the chance of a larger error by $e^{-5} = 0.0067$. @fig:mcin-median-means shows one such sample.

::: figure fig:mcin-median-means {fig=c13-mcin-median-means width=0.9}
One sample of $n = 1000$ values of the Student law $t_3$, in $k = 40$ groups of $m = 25$. Each dot is a group mean, at the height of its group number. The vertical line is the median of the 40 means, the grey dashed line is the true mean 0, and the band is $\pm 2\sigma/\sqrt{m} = \pm 0.6928$. The group means scatter, but the median stays near 0.
:::

The program ran $10^5$ such samples with the seeds $(55, r)$. The plain mean missed by more than $r$ in 2 runs, and the median of means in none. The plain mean was in fact better in the bulk. Its error had the quantiles $0.090$, $0.144$ and $0.197$ at the levels $0.9$, $0.99$ and $0.999$. For the median of means they were $0.103$, $0.162$ and $0.204$. The gain of the median of means is the guarantee, which holds for every law with the variance $\sigma^2$. For $t_3$ the plain mean behaves better than its guarantee, because the central limit theorem already acts at $n = 1000$.

::: check chk:mcin-nonasymptotic

1. With $f$ in $[0, 4]$, $\varepsilon = 0.1$ and $\delta = 0.01$, what $n$ does @eq:mcin-hoeffding ask for?
2. In the proof of @prop:mcin-median-of-means, why are $B_1, \dots, B_k$ independent?
3. How many groups does the median of means need for $\delta = 10^{-6}$?
:::
