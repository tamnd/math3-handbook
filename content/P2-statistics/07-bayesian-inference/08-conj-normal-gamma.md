---
title: "The normal model with unknown mean and variance"
---

In practice the variance of normal data is rarely known. With two unknown parameters, the prior is a law on the half plane $\{(\mu, \sigma^2)\}$. The algebra is simpler in the precision $\tau = \frac{1}{\sigma^2}$.

## The normal-gamma prior

We say that $(\mu, \tau)$ has the normal-gamma law $\operatorname{NG}(\mu_0, \kappa_0, a_0, b_0)$, with $\kappa_0, a_0, b_0 > 0$, if $\tau \sim \operatorname{Gamma}(a_0, b_0)$ and, given $\tau$, $\mu \sim \operatorname{N}(\mu_0, \frac{1}{\kappa_0 \tau})$. So the prior variance of $\mu$ is a multiple of the variance of the data: $\kappa_0$ acts as the number of earlier observations behind $\mu_0$. The joint density is
$$ \pi(\mu, \tau) \propto \tau^{a_0 - 1} e^{-b_0 \tau} \cdot \tau^{1/2} \exp\Big( -\frac{\kappa_0 \tau (\mu - \mu_0)^2}{2} \Big) . $$

::: theorem thm:conj-normal-gamma (The normal-gamma posterior) {lean="none: needs a posterior law in two variables and the Student law as a mixture of normal laws; the proof is long"}
Let $(\mu, \tau) \sim \operatorname{NG}(\mu_0, \kappa_0, a_0, b_0)$, and let $X_1, \dots, X_n$ be independent $\operatorname{N}(\mu, \frac1\tau)$ given $(\mu, \tau)$. Write $q = \sum_i (x_i - \bar x)^2$. Then:

1. Given the data, $(\mu, \tau) \sim \operatorname{NG}(\mu_n, \kappa_n, a_n, b_n)$ with
$$ \kappa_n = \kappa_0 + n , \quad \mu_n = \frac{\kappa_0 \mu_0 + n \bar x}{\kappa_n} , \quad a_n = a_0 + \frac n2 , \quad b_n = b_0 + \frac q2 + \frac{\kappa_0 n (\bar x - \mu_0)^2}{2 \kappa_n} . $$
2. The marginal posterior of $\mu$ is a shifted and scaled $t$ law: $\frac{\mu - \mu_n}{\sqrt{b_n / (a_n \kappa_n)}} \sim t(2a_n)$ given the data.
:::

The proof of part 1 is @exr:conj-normal-gamma-proof. It multiplies the prior by the likelihood $\tau^{n/2}\exp\big(-\frac\tau2 (q + n(\bar x - \mu)^2)\big)$ and completes the square in $\mu$, as in the proof of @thm:conj-normal-normal.

::: proof
Part 2. Given the data, let $(\mu, \tau)$ have the posterior law. Then $Z = \sqrt{\kappa_n \tau}(\mu - \mu_n)$ is $\operatorname{N}(0, 1)$ given $\tau$. Its conditional law does not depend on $\tau$, so $Z$ is $\operatorname{N}(0, 1)$ and independent of $\tau$. Since $\tau \sim \operatorname{Gamma}(a_n, b_n)$, the variable $V = 2b_n\tau$ has the law $\operatorname{Gamma}(a_n, \frac12)$, which is $\chi^2(2a_n)$ for any $a_n > 0$, by the scaling rule of the gamma laws. By @def:sdist-t,
$$ \frac{Z}{\sqrt{V / (2a_n)}} = \frac{\sqrt{\kappa_n \tau}(\mu - \mu_n)}{\sqrt{b_n \tau / a_n}} = \frac{\mu - \mu_n}{\sqrt{b_n/(a_n\kappa_n)}} $$
has the law $t(2a_n)$. Here $2a_n$ may be any positive real number, and @def:sdist-t extends to it with $\chi^2(k) = \operatorname{Gamma}(\frac k2, \frac12)$.
:::

The update has the same pattern as before. The precision weight $\kappa$ counts observations, the posterior mean $\mu_n$ is a weighted mean of $\mu_0$ and $\bar x$, and $b_n$ collects the squared deviations within the sample and the gap between $\bar x$ and $\mu_0$. The $t$ law has heavier tails than the normal law, because $\sigma$ is uncertain.

The package `examples/P2/bayes` does the update in a few lines. `Update` follows part 1 of the theorem, and `CredibleMu` uses part 2 with the $t$ quantile of the package `examples/P2/dist`.

```go file=examples/P2/bayes/bayes.go region=normal-gamma
// Update returns the posterior after the data xs (thm:conj-normal-gamma).
func (d NormalGamma) Update(xs []float64) NormalGamma {
    n := float64(len(xs))
    xbar := mean(xs)
    q := 0.0
    for _, x := range xs {
        q += (x - xbar) * (x - xbar)
    }
    k := d.Kappa + n
    return NormalGamma{
        Mu:    (d.Kappa*d.Mu + n*xbar) / k,
        Kappa: k,
        A:     d.A + n/2,
        B:     d.B + q/2 + d.Kappa*n*(xbar-d.Mu)*(xbar-d.Mu)/(2*k),
    }
}

// MarginalMu returns the location, the scale and the degrees of freedom of
// the t law of mu: (mu - loc)/scale ~ t(df).
func (d NormalGamma) MarginalMu() (loc, scale, df float64) {
    return d.Mu, math.Sqrt(d.B / (d.A * d.Kappa)), 2 * d.A
}

// CredibleMu returns the equal-tailed credible interval for mu.
func (d NormalGamma) CredibleMu(level float64) (lo, hi float64) {
    loc, scale, df := d.MarginalMu()
    t := dist.UpperT((1-level)/2, df)
    return loc - t*scale, loc + t*scale
}
```

## The flat prior and the $t$ interval

Take the improper prior $\pi(\mu, \sigma^2) \propto \frac{1}{\sigma^2}$, flat in $\mu$ and in $\ln \sigma$. In $\tau$ it is $\pi(\mu, \tau) \propto \frac1\tau$, since $d\sigma^2 = \tau^{-2} d\tau$ in absolute value.

::: corollary cor:conj-flat-t (The credible interval is the $t$ interval) {lean="none: rests on thm:conj-normal-gamma"}
With the prior $\pi(\mu, \tau) \propto \frac1\tau$ and $n \ge 2$, given the data,
$$ \frac{\mu - \bar x}{s / \sqrt n} \sim t(n - 1) , \qquad s^2 = \frac{q}{n - 1} . $$
So the $1 - \alpha$ equal-tailed credible interval for $\mu$ is $\bar x \pm t_{n-1, \alpha/2} \frac{s}{\sqrt n}$, the $t$ interval of @thm:cint-t-interval.
:::

::: proof
The posterior is proportional to $\tau^{-1} \cdot \tau^{n/2} \exp\big(-\frac\tau2(q + n(\mu - \bar x)^2)\big)$. This is the normal-gamma form with $\kappa_n = n$, $\mu_n = \bar x$, $a_n = \frac{n-1}{2}$ and $b_n = \frac q2$, since $\tau^{n/2 - 1} = \tau^{a_n - 1} \cdot \tau^{1/2}$. It is proper when $a_n > 0$ and $b_n > 0$, so for $n \ge 2$ and data that are not all equal. Then $2a_n = n - 1$ and $\frac{b_n}{a_n \kappa_n} = \frac{q}{(n-1) n} = \frac{s^2}{n}$, and part 2 of @thm:conj-normal-gamma gives the claim.
:::

::: example ex:conj-sleep (Student's sleep data)
For the ten differences of the sleep data (@ex:desc-sleep-pairs), $\bar x = 1.58$ hours and $s = 1.230$, so $\frac{s}{\sqrt{10}} = 0.389$. With $t_{9, 0.025} = 2.262$, the 95% credible interval is $[0.70, 2.46]$ hours, the same numbers as the [[t-interval|$t$ interval]] of Chapter 5. Here the Bayesian may say that $\mu$ lies in $[0.70, 2.46]$ with the probability 0.95. The posterior probability that the second drug helps is $P(\mu > 0 \mid x) = P(T_9 > -\frac{1.58}{0.389}) = P(T_9 < 4.06) = 0.9986$.
:::

The two methods reach the same interval by different reasoning. The confidence interval treats $\mu$ as fixed and the interval as random. The credible interval treats the interval as fixed and $\mu$ as random. For this one prior, both readings are correct at the same time. A prior with this property is called a probability matching prior.

::: check chk:conj-normal-gamma
1. In @thm:conj-normal-gamma, what happens to $\mu_n$ and $\kappa_n$ as $\kappa_0 \to 0$?
2. Why is the marginal posterior of $\mu$ a $t$ law and not a normal law?
:::
