---
title: Computing
---

The third lemma is also a method. One set of simulated samples under the hypothesis gives the power at many alternatives.

By @eq:cgla-split the power at a parameter $\theta$ is a mean under $\theta_0$ if the densities have the same zeros: $E_\theta \phi = E_{\theta_0} \phi L$ with the likelihood ratio $L$. So we give each sample the weight $L$.

::: algorithm alg:cgla-weights (Power from weights)
Input: a test $\phi$, a law $P_{\theta_0}$ from which we can draw, densities $p_\theta$ with the same zeros as $p_{\theta_0}$, the sample size $n$, the number $N$ of samples and a vector $h$. Output: an estimate of the power at $\theta = \theta_0 + h/\sqrt n$ and its standard error.

1. For $j = 1, \ldots, N$ draw $x_1, \ldots, x_n$ from $P_{\theta_0}$, and compute $l_j = \sum_i \ln \frac{p_\theta(x_i)}{p_{\theta_0}(x_i)}$.
2. Let $w_j = e^{l_j} \phi(x_1, \ldots, x_n)$.
3. Return the mean $\bar w$ and $\big( \frac1N \sum_j w_j^2 - \bar w^2 \big)^{1/2}/\sqrt N$.
:::

```go file=examples/P7/local/local.go region=weights
for range reps {
    l := 0.0 // the logarithm of the likelihood ratio
    for i := range x {
        x[i] = draw(rng)
        l += logRatio(x[i], shift)
    }
    if reject(x) {
        w := math.Exp(l)
        sum += w
        squares += w * w
    }
}
power = sum / float64(reps)
se = math.Sqrt((squares/float64(reps) - power*power) / float64(reps))
```

The weights use the exact likelihood ratio, so the estimate has no error from a limit. But its variance grows fast. In the Gaussian shift experiment the weight has the variance $e^{h^{\mathsf T} I h} - 1$. We tried the sign test for $n = 100$ values from $N(h/10, 1)$ with $N = 20{,}000$ samples. It rejects for at least $59$ positive values.

| $h$ | estimate | standard error | exact power | limit |
| --- | --- | --- | --- | --- |
| $1$ | $0.180$ | $0.008$ | $0.1825$ | $0.1985$ |
| $2$ | $0.451$ | $0.040$ | $0.4559$ | $0.4804$ |
| $3$ | $0.695$ | $0.137$ | $0.7522$ | $0.7730$ |

At $h = 3$ the variance of the weight is about $e^9 - 1 = 8102$, and the estimate is of little use. For large $h$ one draws under the alternative itself. The size of this test is $0.0443$, not $0.05$. This is one reason why the exact power is below the limit.

*Sample sizes.* By @eq:cgla-sample-size and the slope $c$ of a test the number of data for the power $\beta$ at the shift $\theta$ is about $(z_\alpha + \Phi^{-1}(\beta))^2/(c \theta)^2$. For normal data, $\alpha = 0.05$, $\beta = 0.8$ and $\theta = 0.2 \sigma$ the formula gives $154.6$ for the t test, $161.9$ for Wilcoxon's signed-rank test and $242.8$ for the sign test. So one needs about $155$, $162$ and $243$ data. These are values of a limit formula and not exact sample sizes.

::: check chk:cgla-computing
1. In the Gaussian shift experiment with $k = 1$ and $I = 1$ compute the mean and the second moment of the weight $e^{hX - h^2/2}$ under $h = 0$.
2. By which factor does $N$ have to grow so that the standard error at $h = 2$ falls from $0.040$ to $0.008$?
3. Can @alg:cgla-weights find the power for uniform laws on $(0, \theta)$ with $\theta > \theta_0$ from samples under $\theta_0$?
:::
