---
title: "Exercises"
---

::: exercise exr:conj-beta-data {level=1}
Lan follows 25 patients on a new medicine, and 7 of them report a headache. Her prior for the rate $p$ is $\operatorname{Beta}(1, 4)$. Find the posterior, its mean and its mode, and compare them with the maximum likelihood estimate.
:::

::: exercise exr:conj-weights {level=1}
A prior $\operatorname{Beta}(6, 4)$ meets 30 successes in 40 trials. Write the posterior mean as a weighted mean of the prior mean and $\frac kn$. How many trials make the weight of the data 0.95?
:::

::: exercise exr:conj-gamma-rate {level=1}
Tom counts the emails that arrive in five hours: 3, 5, 2, 4 and 6. He models the counts as Poisson with the rate $\lambda$ per hour and takes the prior $\operatorname{Gamma}(4, 1)$. Find the posterior, its mean and its standard deviation.
:::

::: exercise exr:conj-bus-more {level=1}
Lan of @ex:conj-bus times 5 more gaps, with the sum 30 minutes. Update her posterior $\operatorname{Gamma}(12, 105)$, and give the new posterior mean and standard deviation of $\lambda$. Check that the result is the same as one update from the prior $\operatorname{Gamma}(2, 20)$ with all 15 gaps.
:::

::: exercise exr:conj-normal-posterior {level=2}
Sara weighs a sample on a scale with the normal error of the standard deviation 2 mg. Her prior for the true weight is $\operatorname{N}(20, 1)$ mg. Four readings have the mean 22.5 mg.

1. Find the posterior and a 95% credible interval.
2. How many readings make the posterior standard deviation at most 0.2 mg, whatever the readings are?
:::

::: exercise exr:conj-equal-tailed {level=2}
1. Let $p \sim \operatorname{Beta}(a, b)$. Show that $\frac{b\,p}{a(1 - p)}$ has the law $F(2a, 2b)$. (Write $p = \frac{U}{U + V}$ with independent $U \sim \operatorname{Gamma}(a, 1)$ and $V \sim \operatorname{Gamma}(b, 1)$.)
2. Kenji sees 4 successes in 10 trials, with the uniform prior. Use part 1 and the points $F_{10, 14, 0.025} = 3.147$ and $F_{14, 10, 0.025} = 3.550$ to find the 95% equal-tailed interval.
:::

::: exercise exr:conj-predictive-prob {level=2}
In @pit:conj-succession-zero, 30 patients had no side effect, and the posterior is $\operatorname{Beta}(1, 31)$. Find the predictive probability that the next 10 patients also have none. Compare it with the plug-in answer from $\hat p = 0$.
:::

::: exercise exr:conj-odds {level=2}
The posterior of $p$ is $\operatorname{Beta}(a, b)$ with $b > 1$.

1. Show that $E\big(\frac{p}{1-p} \bigm| x\big) = \frac{a}{b - 1}$.
2. For Minh's $\operatorname{Beta}(16, 8)$, compare this posterior mean of the odds with the odds $\frac{E(p \mid x)}{1 - E(p \mid x)}$ of the posterior mean.
3. Give the 95% equal-tailed interval for the log odds $\log\frac{p}{1-p}$ from the interval of @ex:conj-odds.
:::

::: exercise exr:conj-median {level=2}
Prove @prop:conj-posterior-median. (For $a < c$, compare $|\theta - c| - |\theta - a|$ with $c - a$ on the three parts $\theta \le a$, $a < \theta < c$ and $\theta \ge c$.)
:::

::: exercise exr:conj-jeffreys-poisson {level=2}
For the Poisson model, $I(\lambda) = \frac1\lambda$. Find the Jeffreys prior and the posterior after the counts $x_1, \dots, x_n$ with the sum $s$. Show that the posterior is proper for every $s$, unlike the posterior of @pit:conj-improper-posterior.
:::

::: exercise exr:conj-bus-predictive {level=2}
Let the waiting times be $\operatorname{Exp}(\lambda)$ and let the posterior of $\lambda$ be $\operatorname{Gamma}(a, b)$, as in @ex:conj-bus.

1. Show that the predictive density of the next waiting time is $\frac{a b^a}{(b + t)^{a+1}}$ for $t > 0$.
2. Show that its mean is $\frac{b}{a - 1}$ for $a > 1$.
3. For Lan's posterior $\operatorname{Gamma}(12, 105)$, compare this mean with $\frac{1}{E(\lambda \mid x)}$ and with the sample mean gap $8.5$ minutes.
:::

::: exercise exr:conj-expfam {level=3}
1. Prove @thm:conj-expfam-conjugate.
2. For the Bernoulli model with $\eta = \log\frac{p}{1-p}$ and $A(\eta) = \log(1 + e^\eta)$, change the variable from $\eta$ to $p$ in the prior $\pi(\eta \mid \nu, n_0)$, and show that $p \sim \operatorname{Beta}(\nu, n_0 - \nu)$. For which $(\nu, n_0)$ is it proper?
:::

::: exercise exr:conj-normal-gamma-proof {level=3}
Prove part 1 of @thm:conj-normal-gamma. (Use $\kappa_0(\mu - \mu_0)^2 + n(\mu - \bar x)^2 = \kappa_n(\mu - \mu_n)^2 + \frac{\kappa_0 n}{\kappa_n}(\bar x - \mu_0)^2$.)
:::

::: exercise exr:conj-concentration {level=3}
State and prove the analogue of @prop:conj-concentration for Poisson($\lambda_0$) data and a $\operatorname{Gamma}(a, b)$ prior.
:::

::: exercise exr:conj-flat-logit {level=3}
1. Let $p \sim \operatorname{Unif}(0, 1)$. Show that $\eta = \log\frac{p}{1-p}$ has the density $\frac{e^\eta}{(1 + e^\eta)^2}$ on $\mathbb{R}$. Is this prior flat?
2. Let $p \sim \operatorname{Beta}(\frac12, \frac12)$. Find the density of $\eta$, and check @prop:conj-jeffreys-invariant with $I(\eta) = \frac{e^\eta}{(1 + e^\eta)^2}$.
:::

::: exercise exr:conj-unbiased-bayes {level=3}
Let $\delta(X) = E(\theta \mid X)$ with $E\theta^2 < \infty$, and suppose that $\delta$ is unbiased: $E(\delta(X) \mid \theta) = \theta$. Compute $E(\delta(X)\theta)$ in two ways, with the tower rule conditioning on $X$ and on $\theta$, and show that the Bayes risk $E(\delta(X) - \theta)^2$ is 0.
:::

::: exercise exr:conj-bayes-essay {level=4 source=bayes1763}
In Bayes's essay, a ball $W$ is thrown on a level table, and its position $p$ along one side is uniform on $[0, 1]$. A second ball is then thrown $n$ times, and each throw lands to the left of $W$ with the probability $p$, independently.

1. Let $K$ be the number of throws to the left. Show that $P(K = k) = \frac{1}{n+1}$ for $k = 0, \dots, n$.
2. Show that, given $K = k$, the position $p$ has the law $\operatorname{Beta}(k + 1, n - k + 1)$.
3. Bayes argued in the other direction: if, before any throw, every $k$ is equally likely, then the uniform prior is the right one. Show that a prior with $P(K = k) = \frac{1}{n+1}$ for every $n$ and $k$ has all its moments equal to those of the uniform law, and conclude that it is uniform.
:::

::: exercise exr:conj-jeffreys-essay {level=4 source=jeffreys1946}
Jeffreys's paper extends the rule to several parameters with $\pi(\theta) \propto \sqrt{\det I(\theta)}$.

1. For $\operatorname{N}(\mu, \sigma^2)$ with both parameters unknown, show that $\det I(\mu, \sigma) = \frac{2}{\sigma^4}$, so the rule gives $\pi(\mu, \sigma) \propto \frac{1}{\sigma^2}$.
2. Show that this prior gives $\frac{\mu - \bar x}{\sqrt{q}/n} \sim t(n)$, with $q = \sum_i(x_i - \bar x)^2$. Compare the interval with the $t$ interval that the prior $\frac1\sigma$ gives in @cor:conj-flat-t.
:::

::: exercise exr:conj-lindley {level=4 source=lindley1957}
In the setting of @ex:conj-lindley, let $k = \frac n2 + \frac z2 \sqrt n$ for a fixed $z$.

1. Use the normal approximation of the binomial probability $\binom nk 2^{-n}$ to show that $B_{01} \approx \sqrt{\frac{2n}{\pi}} e^{-z^2/2}$.
2. For $z = 1.96$, find the $n$ at which $B_{01} \approx 1$. Explain the claim that a fixed p-value means less evidence in a larger sample.
:::

::: exercise exr:conj-compute-hpd {level=3 compute=true}
(Compute)

1. Let $\pi$ be a continuous density, and let $C = \{\theta : \pi(\theta) \ge c\}$ have the probability $1 - \alpha$. Show that every set $D$ with $P(\theta \in D) \ge 1 - \alpha$ has a length at least that of $C$. (Compare $\pi$ on $C \setminus D$ and on $D \setminus C$.)
2. Program @alg:conj-hpd. Find the 90% and 95% HPD intervals of $\operatorname{Beta}(3, 11)$ and of $\operatorname{Gamma}(124, 202)$, and compare them with the equal-tailed intervals. Check that the densities at the two ends agree.
:::

## Talk about it

- Two doctors with different priors see the same trial. When should their posteriors agree, and what should they report when they do not?
- A credible interval and a confidence interval give the same numbers for the sleep data. Does it matter which reading a paper uses?
- Should a regulator accept a drug trial analysed with an informative prior?
