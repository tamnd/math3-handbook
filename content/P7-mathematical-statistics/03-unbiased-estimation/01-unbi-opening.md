---
title: The chance of a silent second
---

Let $X_1, \ldots, X_{10}$ be the counts of @eq:smod-counts, independent with the Poisson law of mean $\lambda$. Their sum is $S = 36$. The chance of no particle in one second is $\psi(\lambda) = e^{-\lambda}$.

## Three estimates

1. The share of seconds without a particle. It has the mean $e^{-\lambda}$, whatever $\lambda$ is. Here it is $0$, since every second had a particle.
2. The [[maximum-likelihood-estimator|maximum likelihood estimate]] $e^{-S/10}$. Here it is $e^{-3.6} = 0.0273$.
3. The number $0.9^S$. Here it is $0.9^{36} = 0.0225$.

The third one looks strange, but it also has the mean $e^{-\lambda}$. The sum $S$ has the Poisson law of mean $10 \lambda$, so
$$ E_\lambda \, 0.9^S = \sum_{s=0}^\infty 0.9^s \, e^{-10 \lambda} \frac{(10 \lambda)^s}{s!} = e^{-10 \lambda} e^{9 \lambda} = e^{-\lambda} . $$ {#eq:unbi-silent-mean}

There is also a reason for it. Suppose that $S = 36$ particles fell into ten seconds, each into one of the seconds with the same chance. Then the first second stays empty with the chance $0.9^{36}$. The estimate depends only on $S$, and $S$ is sufficient.

The first estimate uses less than the data contain. Its variance is $\frac{1}{10} e^{-\lambda} (1 - e^{-\lambda})$. The variance of $0.9^S$ follows from the mean of $0.81^S$, which is $e^{-1.9 \lambda}$ by the same sum:
$$ \operatorname{Var}_\lambda 0.9^S = e^{-1.9 \lambda} - e^{-2\lambda} = e^{-2\lambda} \big( e^{\lambda/10} - 1 \big) . $$ {#eq:unbi-silent-variance}

The table has the mean squared errors at $\lambda = 3.6$.

| estimate | value | mean | mean squared error |
| --- | --- | --- | --- |
| share of silent seconds | $0$ | $0.0273$ | $26.6 \cdot 10^{-4}$ |
| $e^{-S/10}$ | $0.0273$ | $0.0325$ | $4.35 \cdot 10^{-4}$ |
| $0.9^S$ | $0.0225$ | $0.0273$ | $3.24 \cdot 10^{-4}$ |

## Two questions

*Is there a better estimate without bias?* No: we prove in @sec:unbi-umvu that no unbiased estimate has a smaller variance than $0.9^S$, for any $\lambda$.

*How good can an estimate be?* The Cramér-Rao bound of P2 (@thm:mle-cramer-rao) says that no unbiased estimate has a variance below $\frac{\lambda}{10} e^{-2\lambda}$. At $\lambda = 3.6$ this is $2.69 \cdot 10^{-4}$, less than $3.24 \cdot 10^{-4}$. So the bound is true, but no estimate reaches it. In @sec:unbi-hcr a bound without derivatives gives $3.24 \cdot 10^{-4}$ exactly.

Neither answer covers the second estimate, which has a bias. For estimates with a bias a bound at one $\lambda$ makes no sense: the constant $e^{-3.6}$ has the error $0$ at $\lambda = 3.6$. In @sec:unbi-van-trees we average over $\lambda$, and then a bound holds for every estimate.

::: check chk:unbi-opening
1. Compute the share of silent seconds, $e^{-S/10}$ and $0.9^S$ for ten counts with the sum $20$ of which two are $0$.
2. For which numbers $a$ is the mean of $a^S$ equal to $e^{-2\lambda}$ for all $\lambda$? When is this estimate useful?
3. Show that the bound $\frac{\lambda}{10} e^{-2\lambda}$ is smaller than the variance @eq:unbi-silent-variance for every $\lambda > 0$.
:::
