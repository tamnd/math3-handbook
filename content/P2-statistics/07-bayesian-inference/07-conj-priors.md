---
title: "Choosing a prior"
---

The posterior depends on the prior, and two analysts with different priors reach different conclusions from the same data. This section discusses where priors come from, priors that are not laws at all, and a rule that does not depend on how we write the parameter.

## Informative and flat priors

An informative prior summarizes earlier knowledge: earlier trials of the same seed variety, the specification of a filling machine, or the opinion of an expert. A conjugate prior makes this easy, since its parameters act as earlier data. Minh's $\operatorname{Beta}(2, 2)$ is worth 4 seeds. If 200 earlier seeds of a similar variety had a rate near 0.6, the prior $\operatorname{Beta}(60, 40)$ would express them, with the weight of 100 seeds after a discount for the difference between the varieties.

When little is known, a flat prior seems natural. For $p \in [0, 1]$ this is $\operatorname{Beta}(1, 1)$. For a parameter with an unbounded range, such as a normal mean, a flat prior is not a law.

::: definition def:conj-improper (Improper prior)
An **improper prior** is a function $\pi(\theta) \ge 0$ with $\int_\Theta \pi(\theta) \, d\theta = \infty$. If $\int_\Theta \pi(\theta) f(x \mid \theta) \, d\theta < \infty$, the posterior $\pi(\theta \mid x) \propto \pi(\theta) f(x \mid \theta)$ is a proper law, and we use it as in @def:conj-posterior.
:::

::: lean def:conj-improper
:::

::: example ex:conj-flat-normal (A flat prior on a normal mean)
In @thm:conj-normal-normal, let $\pi(\mu) = 1$ on $\mathbb{R}$. The posterior is proportional to $\exp\big(-\frac{n(\mu - \bar x)^2}{2\sigma^2}\big)$, so $\mu \mid x \sim \operatorname{N}(\bar x, \frac{\sigma^2}{n})$. This is the limit of the theorem as $\tau_0 \to \infty$. The 95% credible interval $\bar x \pm 1.96 \frac{\sigma}{\sqrt n}$ is the confidence interval for a normal mean with a known $\sigma$.
:::

An improper prior is safe only when the posterior is proper, and this must be checked for each model and data set.

::: pitfall pit:conj-improper-posterior (An improper posterior)
For Poisson counts with the prior $\pi(\lambda) = \frac1\lambda$ on $(0, \infty)$, the posterior is proportional to $\lambda^{s-1}e^{-n\lambda}$. For $s \ge 1$ this is $\operatorname{Gamma}(s, n)$. For $s = 0$, when no event was seen, the integral of $\lambda^{-1}e^{-n\lambda}$ diverges at 0, and there is no posterior. A program that samples from such a "posterior" still prints numbers, and they mean nothing.
:::

## Flat in which parameter?

A flat prior on $p$ is not flat on the log odds $\eta = \ln\frac{p}{1-p}$. If $p \sim \operatorname{Unif}(0, 1)$, then $\eta$ has the logistic density $\frac{e^\eta}{(1 + e^\eta)^2}$, which has a peak at 0 (@exr:conj-flat-logit). So "flat" is not a property of our knowledge. It depends on the parameter that we chose to write down. Jeffreys proposed a rule that gives the same answer in every parameter [@jeffreys1946].

::: definition def:conj-jeffreys (Jeffreys prior)
For a model with one real parameter and the Fisher information $I(\theta)$ of @def:mle-fisher-information, the **Jeffreys prior** is $\pi_J(\theta) \propto \sqrt{I(\theta)}$.
:::

::: lean def:conj-jeffreys
:::

::: proposition prop:conj-jeffreys-invariant (Invariance of the Jeffreys prior)
Let $\phi = g(\theta)$ with $g$ smooth and strictly monotone, with $g' \ne 0$. The Jeffreys prior computed in the parameter $\phi$ is the law of $g(\theta)$ when $\theta$ has the Jeffreys prior computed in $\theta$.
:::

::: proof
Write $\theta = h(\phi)$ with $h = g^{-1}$. The log-likelihood in $\phi$ is $\ell(h(\phi))$, so its score is $\ell'(h(\phi)) h'(\phi)$. The information is the variance of the score, so $I_\phi(\phi) = I_\theta(h(\phi)) h'(\phi)^2$, and
$$ \sqrt{I_\phi(\phi)} = \sqrt{I_\theta(h(\phi))} \, |h'(\phi)| . $$
The right side is the density of $\phi = g(\theta)$ when $\theta$ has the density $\sqrt{I_\theta}$, by the change of variables formula for densities. Both sides may be improper; the identity holds as an identity of functions.
:::

::: lean prop:conj-jeffreys-invariant
:::

::: example ex:conj-jeffreys-cases (Three Jeffreys priors)
1. Bernoulli. $I(p) = \frac{1}{p(1-p)}$, so $\pi_J(p) \propto p^{-1/2}(1-p)^{-1/2}$. This is the proper law $\operatorname{Beta}(\frac12, \frac12)$, and after $k$ successes in $n$ trials the posterior is $\operatorname{Beta}(k + \frac12, n - k + \frac12)$ (@fig:conj-jeffreys).
2. Normal mean with a known $\sigma$. $I(\mu) = \frac{1}{\sigma^2}$ is constant, so $\pi_J$ is the flat prior of @ex:conj-flat-normal.
3. Normal standard deviation with a known mean. $I(\sigma) = \frac{2}{\sigma^2}$, so $\pi_J(\sigma) \propto \frac{1}{\sigma}$, an improper prior that is flat in $\ln \sigma$.
:::

::: figure fig:conj-jeffreys {fig=p2-conj-jeffreys width=0.8}
The Jeffreys prior $\operatorname{Beta}(\frac12, \frac12)$ (solid) beside the uniform prior (dashed). The Jeffreys prior puts more weight near 0 and 1, where a few trials tell us most about $p$, since the Fisher information $\frac{1}{p(1-p)}$ is largest there.
:::

The equal-tailed interval from the Jeffreys posterior is a good frequentist interval for a binomial proportion. For 14 of 20 it is $[0.483, 0.864]$, close to the uniform-prior interval $[0.478, 0.854]$ and shorter than the Clopper-Pearson interval $[0.457, 0.881]$ of @sec:conj-summaries. For several parameters, Jeffreys used $\sqrt{\det I(\theta)}$. This rule has its own problems, and later volumes discuss reference priors.

## Sensitivity to the prior

A careful analysis repeats the computation with several reasonable priors. If the conclusions agree, the prior does not matter. If they disagree, the data are too few to settle the question, and the report should say so.

::: example ex:conj-sensitivity (Three priors, two sample sizes)
Take the priors $\operatorname{Beta}(1, 1)$, $\operatorname{Beta}(\frac12, \frac12)$ and $\operatorname{Beta}(10, 10)$. With 4 successes in 5 trials, the posterior means are $0.714$, $0.750$ and $0.560$, and the 95% intervals are $[0.36, 0.96]$, $[0.37, 0.98]$ and $[0.37, 0.74]$. With 70 successes in 100, the means are $0.696$, $0.698$ and $0.667$, and the intervals are $[0.60, 0.78]$, $[0.61, 0.78]$ and $[0.58, 0.75]$ (@fig:conj-priors). The data of 100 trials overrule the prior; the data of 5 trials do not.
:::

::: figure fig:conj-priors {fig=p2-conj-priors width=0.8}
Posteriors from three priors: uniform (solid), Jeffreys (dashed) and $\operatorname{Beta}(10, 10)$ (dotted). (a) After 4 successes in 5 trials the three curves differ. (b) After 70 successes in 100 trials they nearly coincide.
:::

::: check chk:conj-priors
1. Is the prior $\pi(\mu) = 1$ for a normal mean proper? Is its posterior proper?
2. Find the Jeffreys prior for the rate $\lambda$ of an exponential model, where $I(\lambda) = \frac{1}{\lambda^2}$.
:::
