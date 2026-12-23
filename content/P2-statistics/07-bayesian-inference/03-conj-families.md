---
title: "Conjugate families"
---

The beta prior worked for binomial data because the likelihood $p^k(1-p)^{n-k}$ has the same form as the beta density. This section names the property and finds it in other models.

::: definition def:conj-conjugate (Conjugate family)
Let $\mathcal{P}$ be a family of priors on $\Theta$ for the model $f(x \mid \theta)$. The family is conjugate for the model if, for every prior in $\mathcal{P}$ and all data $x$ with $m(x) > 0$, the posterior is again in $\mathcal{P}$. A member of such a family is a **conjugate prior**.
:::

::: lean def:conj-conjugate
:::

The family of all laws on $\Theta$ is conjugate for every model, so the definition is useful only for small families with few parameters. Then the update is a map from the old parameters and the data to the new parameters. @thm:conj-beta-binomial says that the beta laws are conjugate for binomial data, with the map $(a, b) \mapsto (a + k, b + n - k)$.

## Gamma priors for rates

::: proposition prop:conj-gamma-poisson (Gamma priors for Poisson and exponential data)
Let $\lambda \sim \operatorname{Gamma}(a, b)$ with the shape $a$ and the rate $b$, and let $x_1, \dots, x_n$ be independent given $\lambda$, with the sum $s = \sum_i x_i$.

1. If $X_i \sim \operatorname{Poisson}(\lambda)$, the posterior is $\operatorname{Gamma}(a + s, b + n)$.
2. If $X_i \sim \operatorname{Exp}(\lambda)$, the posterior is $\operatorname{Gamma}(a + n, b + s)$.
:::

::: proof
1. $\pi(\lambda \mid x) \propto \lambda^{a-1}e^{-b\lambda} \prod_i e^{-\lambda} \lambda^{x_i} \propto \lambda^{a+s-1}e^{-(b+n)\lambda}$, the gamma density with the shape $a + s$ and the rate $b + n$ up to a constant.
2. $\pi(\lambda \mid x) \propto \lambda^{a-1}e^{-b\lambda} \prod_i \lambda e^{-\lambda x_i} = \lambda^{a+n-1}e^{-(b+s)\lambda}$.
:::

::: lean prop:conj-gamma-poisson
:::

For Poisson data the shape counts events and the rate counts units of exposure. The posterior mean is $\frac{a+s}{b+n} = w_n \bar x + (1 - w_n)\frac ab$ with $w_n = \frac{n}{b+n}$, again a weighted mean of the prior mean and the maximum likelihood estimate.

::: example ex:conj-horse-kicks (The horse kicks)
Bortkiewicz counted the deaths by horse kicks in 200 corps-years of the Prussian army: 109 corps-years had no death, 65 had one, 22 had two, 3 had three and 1 had four [@bortkiewicz1898]. That is $s = 122$ deaths in $n = 200$ corps-years. Take the prior $\operatorname{Gamma}(2, 2)$, with the mean 1 death per corps-year and the weight of 2 corps-years. The posterior is $\operatorname{Gamma}(124, 202)$, with the mean $0.614$ and the standard deviation $\frac{\sqrt{124}}{202} = 0.055$. The maximum likelihood estimate is $0.61$, and the prior has moved it by less than 0.01 (@fig:conj-gamma-poisson).
:::

::: example ex:conj-bus (Waiting for the bus)
Lan times the gaps between 10 buses at her stop. The gaps add up to $s = 85$ minutes. She models them as independent $\operatorname{Exp}(\lambda)$, where $\lambda$ is the rate of buses per minute. Her prior is $\operatorname{Gamma}(2, 20)$, with the mean $0.1$, one bus in 10 minutes, and the weight of 2 gaps in 20 minutes. Part 2 of @prop:conj-gamma-poisson gives the posterior $\operatorname{Gamma}(12, 105)$. Its mean is $\frac{12}{105} = 0.114$ buses per minute, and its standard deviation is $\frac{\sqrt{12}}{105} = 0.033$. The maximum likelihood estimate is $\frac{10}{85} = 0.118$. The 95% equal-tailed interval for $\lambda$ is $[0.059, 0.187]$, so the mean gap $\frac1\lambda$ lies in $[5.3, 16.9]$ minutes with the probability 0.95.
:::

Here the roles of the two parameters change places. For exponential data, the shape counts the observations and the rate adds up the waiting times. In both cases the prior acts as earlier data: $a$ events in $b$ units of time.

::: figure fig:conj-gamma-poisson {fig=p2-conj-gamma-poisson width=0.8}
The rate $\lambda$ of deaths by horse kicks per corps-year. The prior $\operatorname{Gamma}(2, 2)$ (dashed, scaled up by 10 to be visible) is spread over $[0, 3]$. The posterior $\operatorname{Gamma}(124, 202)$ (solid) is a narrow peak at 0.614, beside the maximum likelihood estimate 0.61 (vertical line).
:::

## Normal data with a known variance

::: theorem thm:conj-normal-normal (Normal prior, normal data)
Let $\mu \sim \operatorname{N}(\mu_0, \tau_0^2)$, and let $X_1, \dots, X_n$ be independent $\operatorname{N}(\mu, \sigma^2)$ given $\mu$, with a known $\sigma^2$. Given the data, $\mu \sim \operatorname{N}(\mu_n, \tau_n^2)$, where
$$ \frac{1}{\tau_n^2} = \frac{1}{\tau_0^2} + \frac{n}{\sigma^2} , \qquad \mu_n = \tau_n^2 \Big( \frac{\mu_0}{\tau_0^2} + \frac{n \bar x}{\sigma^2} \Big) . $$
:::

::: proof
Since $\sum_i (x_i - \mu)^2 = \sum_i (x_i - \bar x)^2 + n(\bar x - \mu)^2$, the likelihood is proportional to $\exp\big(-\frac{n(\mu - \bar x)^2}{2\sigma^2}\big)$. So
$$ \pi(\mu \mid x) \propto \exp\Big( -\frac{(\mu - \mu_0)^2}{2\tau_0^2} - \frac{n(\mu - \bar x)^2}{2\sigma^2} \Big) . $$
The exponent is $-\frac12$ times a quadratic in $\mu$ with the leading coefficient $\frac{1}{\tau_0^2} + \frac{n}{\sigma^2} = \frac{1}{\tau_n^2}$ and the linear coefficient $-2\big(\frac{\mu_0}{\tau_0^2} + \frac{n\bar x}{\sigma^2}\big) = -\frac{2\mu_n}{\tau_n^2}$. Completing the square gives $-\frac{(\mu - \mu_n)^2}{2\tau_n^2}$ plus a constant. This is the exponent of the $\operatorname{N}(\mu_n, \tau_n^2)$ density.
:::

::: lean thm:conj-normal-normal
:::

The inverse of a variance is a precision. The theorem says that the precisions add: the posterior precision is the prior precision plus the precision $\frac{n}{\sigma^2}$ of $\bar x$. The posterior mean is the mean of $\mu_0$ and $\bar x$ weighted by their precisions.

::: example ex:conj-rice (Bags of rice)
A machine fills bags of rice, and the weight of a bag is normal with the known standard deviation $\sigma = 4$ g. Ana's prior for the mean $\mu$ is $\operatorname{N}(1000, 3^2)$ g. Nine bags have the mean weight $\bar x = 1004.2$ g. The precisions are $\frac19 = 0.111$ and $\frac{9}{16} = 0.5625$, with the sum $0.674$. So $\tau_n^2 = 1.485$, $\tau_n = 1.22$ g, and $\mu_n = 0.165 \cdot 1000 + 0.835 \cdot 1004.2 = 1003.51$ g (@fig:conj-normal-normal).
:::

::: figure fig:conj-normal-normal {fig=p2-conj-normal-normal width=0.8}
Ana's bags of rice. The prior $\operatorname{N}(1000, 9)$ (dashed), the likelihood of $\mu$ from nine bags, as the $\operatorname{N}(1004.2, \frac{16}{9})$ density (dotted), and the posterior $\operatorname{N}(1003.51, 1.485)$ (solid). The posterior is narrower than both, since the precisions add.
:::

## Several categories

For data in $m$ categories with the probabilities $p = (p_1, \dots, p_m)$, the counts $(n_1, \dots, n_m)$ have a multinomial law, and the likelihood is $\prod_j p_j^{n_j}$. The Dirichlet law $\operatorname{Dir}(a_1, \dots, a_m)$ on the simplex $\{p_j \ge 0, \sum_j p_j = 1\}$ has the density proportional to $\prod_j p_j^{a_j - 1}$. The same computation as for @thm:conj-beta-binomial gives the posterior $\operatorname{Dir}(a_1 + n_1, \dots, a_m + n_m)$. For $m = 2$ this is the beta-binomial pair.

## Exponential families

The pairs above are all instances of one theorem. Write the model as an exponential family in its natural form (@def:pest-exponential-family), $f(x \mid \eta) = h(x) \exp(\eta \cdot T(x) - A(\eta))$.

::: theorem thm:conj-expfam-conjugate (Conjugate priors of an exponential family)
For $\nu \in \mathbb{R}^k$ and $n_0 > 0$ with $c(\nu, n_0) = \int \exp(\eta \cdot \nu - n_0 A(\eta)) \, d\eta < \infty$, let
$$ \pi(\eta \mid \nu, n_0) = \frac{\exp(\eta \cdot \nu - n_0 A(\eta))}{c(\nu, n_0)} . $$
Given independent $x_1, \dots, x_n$ from the model, the posterior is $\pi(\eta \mid \nu + \sum_i T(x_i), \, n_0 + n)$. So this family is conjugate.
:::

::: lean thm:conj-expfam-conjugate
:::

The proof is @exr:conj-expfam. The prior acts like $n_0$ earlier observations with the total $\nu$ of the sufficient statistic. The data enter the posterior only through $\sum_i T(x_i)$, the sufficient statistic of @prop:pest-expfam-sufficient. For a Bernoulli model in the parameter $p$, the prior of the theorem becomes a beta law (@exr:conj-expfam).

::: pitfall pit:conj-parameter-change (A density depends on the parameter)
A prior density changes when we change the parameter. The theorem puts a density on $\eta = \ln \frac{p}{1-p}$, and the matching density for $p$ has an extra factor $\big|\frac{d\eta}{dp}\big| = \frac{1}{p(1-p)}$. A prior that is flat in one parameter is not flat in another (@exr:conj-flat-logit).
:::

::: check chk:conj-families
1. Fifteen calls arrive in 5 hours, as a Poisson process with the rate $\lambda$ per hour. Give the posterior from the prior $\operatorname{Gamma}(3, 1)$ and its mean.
2. In @thm:conj-normal-normal, what is the posterior when $\tau_0 \to \infty$?
:::
