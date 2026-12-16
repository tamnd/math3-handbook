---
title: Exercises
---

::: exercise exr:mle-three-models {level=1}
Find the MLE in each case, and check with the second derivative that it is a maximum.

1. Bernoulli trials with 7 successes in 20.
2. Poisson counts 2, 0, 3, 1, 1, 4, 2, 3.
3. The lifetimes of four batteries, in years, modelled as exponential with the rate $\lambda$: 3.1, 5.4, 2.2, 4.3.
:::

::: exercise exr:mle-uniform-max {level=1}
Let $X_1, \dots, X_n$ be uniform on $(0, \theta)$, and $M = \max_i X_i$.

1. Show that $P(M \le t) = (\frac t\theta)^n$ for $0 \le t \le \theta$, and that $E M = \frac{n}{n+1}\theta$.
2. Find the MLE of the mean $\frac\theta2$ of the law for Tom's data 2.1, 4.7, 0.8, 3.9, 3.2, and compare it with $\bar x$.
3. Is the MLE of $\theta$ unbiased? Is it consistent?
:::

::: exercise exr:mle-bernoulli-information {level=1}
1. Show that one Bernoulli trial has the information $I(p) = \frac{1}{p(1-p)}$.
2. For which $p$ is the information smallest, and what is its value there?
3. How many trials make the asymptotic standard error of $\hat p$ at most $0.02$ for every $p$?
:::

::: exercise exr:mle-normal-hessian {level=2}
Let $x_1, \dots, x_n$ be a sample from $\mathcal N(\mu, v)$, with $v = \sigma^2$.

1. Find the MLE of $(\mu, v)$ by solving the two likelihood equations.
2. Compute the Hessian of $\ell_n(\mu, v)$ at the MLE, and show that it is negative definite.
3. Compute the Hessian in the coordinates $(\mu, \sigma)$ at the MLE, and compare with @ex:mle-normal.
:::

::: exercise exr:mle-function {level=2}
Use the battery lifetimes of @exr:mle-three-models with the exponential model.

1. Find the MLE of the median lifetime $\frac{\log 2}{\lambda}$.
2. Find the MLE of the probability that a battery lasts more than 5 years.
3. Use the delta method to find the asymptotic variance of the estimator in part 2.
:::

::: exercise exr:mle-normal-information {level=2}
1. For $\mathcal N(\mu, \sigma^2)$ with $\sigma$ known, show that $I(\mu) = \frac{1}{\sigma^2}$ and that $\bar X$ is efficient.
2. For $\mathcal N(0, v)$ with $v$ unknown, find $I(v)$, the MLE $\hat v$, and its variance. Is $\hat v$ efficient?
3. For $\mathcal N(0, \sigma^2)$, find the information about $\sigma$, using the rule for a change of parameter.
:::

::: exercise exr:mle-poisson-cr {level=2}
Let $X_1, \dots, X_n$ be Poisson with the mean $\lambda$, and $T = \sum_i X_i$.

1. Find the Cramér-Rao bound for $\lambda$ and for $g(\lambda) = e^{-\lambda}$.
2. Show that $\big(1 - \frac1n\big)^T$ is unbiased for $e^{-\lambda}$, using the generating function $E s^T = e^{n\lambda(s - 1)}$.
3. Show that its variance is $e^{-2\lambda}(e^{\lambda/n} - 1)$, and that this is above the bound.
:::

::: exercise exr:mle-kl-normal {level=2}
1. Show that $D\big(\mathcal N(\mu_1, \sigma_1^2) \,\|\, \mathcal N(\mu_2, \sigma_2^2)\big) = \log\frac{\sigma_2}{\sigma_1} + \frac{\sigma_1^2 + (\mu_1 - \mu_2)^2}{2\sigma_2^2} - \frac12$.
2. Simplify when $\sigma_1 = \sigma_2$.
3. Compute both divergences between $\mathcal N(0, 1)$ and $\mathcal N(0, 4)$.
:::

::: exercise exr:mle-hardy-weinberg {level=2}
In a population in equilibrium, the genotypes AA, Aa and aa have the probabilities $\theta^2$, $2\theta(1 - \theta)$ and $(1 - \theta)^2$. A sample of $n$ people has the counts $n_1$, $n_2$ and $n_3$.

1. Show that the MLE is $\hat\theta = \frac{2n_1 + n_2}{2n}$, the fraction of A among the $2n$ genes.
2. Show that the information of one person is $\frac{2}{\theta(1 - \theta)}$.
3. For the invented counts 298, 489 and 213, compute $\hat\theta$ and its standard error.
:::

::: exercise exr:mle-gamma-compute {level=2 compute=true}
Use the package `examples/P2/mle`.

1. Draw 100 values with `GammaSample` from the gamma law with the shape 2.5 and the rate 1, with a fixed seed. Fit them with `GammaFit`, and run `Newton` on `GammaProfile` with and without an information function. Compare the paths.
2. Repeat 2000 times. Compare the variance of $\hat a$ with the formula $\frac{a}{n(a\psi'(a) - 1)}$.
3. Compute the moment estimator $\frac{m^2}{v}$ on the same samples, and compare its variance with the formula $\frac{2a(a+1)}{n}$ from the delta method. Which estimator is better, and by how much?
:::

::: exercise exr:mle-biased-bound {level=3}
1. Let $T$ have the mean $g(\theta) + b(\theta)$. Prove that $\operatorname{Var}_\theta T \ge \frac{(g'(\theta) + b'(\theta))^2}{n I(\theta)}$, under the assumptions of @thm:mle-cramer-rao.
2. For Poisson counts and $T = \frac{n}{n+1}\bar X$, compare the variance of $T$ with this bound and with $\frac{\lambda}{n}$.
3. Show that the mean squared error of $T$ is below $\frac\lambda n$ when $\lambda < 2 + \frac1n$. Why does this not contradict the Cramér-Rao bound?
:::

::: exercise exr:mle-gibbs-discrete {level=3}
1. Prove @thm:mle-gibbs for mass functions with the inequality $\log u \le u - 1$, with equality only at $u = 1$, instead of Jensen's inequality.
2. For Bernoulli laws, show that $D(\operatorname{Ber}(p) \,\|\, \operatorname{Ber}(q)) \ge 2(p - q)^2$.
:::

::: exercise exr:mle-exponential-asymptotic {level=3}
Let $X_1, \dots, X_n$ be exponential with the rate $\lambda$, and $\hat\lambda_n = \frac{1}{\bar X_n}$.

1. Find the asymptotic law of $\sqrt n(\hat\lambda_n - \lambda)$ from the central limit theorem and the delta method, and again from @thm:mle-asymptotic-normal.
2. Using that $G = \sum_i X_i$ has the law $\operatorname{Gamma}(n, \lambda)$, show that $E \hat\lambda_n = \frac{n\lambda}{n-1}$ and $\operatorname{Var} \hat\lambda_n = \frac{n^2 \lambda^2}{(n-1)^2(n-2)}$ for $n \ge 3$.
3. Show that $\frac{n-1}{G}$ is unbiased with the variance $\frac{\lambda^2}{n-2}$. Is it efficient? Is it asymptotically efficient?
:::

::: exercise exr:mle-cauchy-two {level=3}
Two observations $-a$ and $a$, with $a > 0$, come from the Cauchy law with the centre $\theta$ and the scale 1.

1. Show that the score is 0 exactly at $\theta = 0$ and, when $a > 1$, at $\theta = \pm\sqrt{a^2 - 1}$.
2. Show that for $a > 1$ the MLE is not unique, and that $\theta = 0$ is a local minimum.
3. What happens for $a \le 1$?
:::

::: exercise exr:mle-laplace-median {level=3}
The Laplace law with the centre $\theta$ has the density $\frac12 e^{-|x - \theta|}$.

1. Show that every MLE of $\theta$ is a sample median, and that the MLE is unique when $n$ is odd.
2. The log density is not differentiable at $x = \theta$. Show that the score $\operatorname{sign}(x - \theta)$ still has the mean 0, and that $I(\theta) = 1$.
3. The sample median of a law with a density $f$ and the median $\theta$ has the asymptotic variance $\frac{1}{4f(\theta)^2}$. Show that the MLE is asymptotically efficient here, although @thm:mle-asymptotic-normal does not apply.
:::

::: exercise exr:mle-fisher-likelihood {level=4 source=fisher1922}
Fisher introduced the method of maximum likelihood in 1922 [@fisher1922]. In the decade before, his justification of the method changed, and he gave up inverse probability, which treats $\theta$ as random with a prior law [@aldrich1997]. This exercise shows that a likelihood behaves differently from a density of $\theta$. Take 7 successes in 20 trials.

1. Show that $\int_0^1 \binom{20}{7} p^7 (1-p)^{13} \, dp = \frac{1}{21}$.
2. With the uniform prior law on $p$, the posterior density of $p$ is $21 \binom{20}{7} p^7 (1-p)^{13}$. Show that its mode is $\hat p = 0.35$.
3. Let $\phi = \log\frac{p}{1-p}$. Find the MLE of $\phi$. Then find the density of $\phi$ under the posterior law of part 2, and show that its mode is not at the MLE of $\phi$.
:::

::: exercise exr:mle-rao-cramer {level=4 source=rao1945}
C. R. Rao proved the bound of @thm:mle-cramer-rao in 1945 with the Cauchy-Schwarz inequality, and Harald Cramér found it independently in his book of 1946 [@rao1945; @cramer1946; @kannan2021]. This exercise proves the version for a parameter $\theta \in \mathbb R^k$.

1. Let $T$ be unbiased for $g(\theta)$, with the gradient $u = \nabla g(\theta)$, and let $I_n$ be invertible. Show that $\operatorname{Cov}(T, c \cdot S_n) = c \cdot u$ for every $c \in \mathbb R^k$, where $S_n$ is the score vector.
2. Deduce that $(c \cdot u)^2 \le \operatorname{Var} T \; c^\top I_n c$, and that $\operatorname{Var} T \ge u^\top I_n^{-1} u$.
3. For a normal sample with both parameters unknown, find the bound for $\mu$ and for $\sigma^2$. Which of $\bar X$ and $S^2$ reaches its bound?
:::

## Talk about it

- The MLE of a variance is biased, and the unbiased $S^2$ is not the MLE. Which would you report, and does the answer change when you only want a standard error?
- A program fits a model by maximum likelihood and prints an estimate with a standard error. Make a list of the questions you would ask before you trust the output.
- @pit:mle-consistency-model says that a wrong model still has a best fit. Discuss when the best fit inside a wrong model is useful, and when it misleads.
