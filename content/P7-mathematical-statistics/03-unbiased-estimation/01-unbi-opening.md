---
title: The chance of a silent second
---

Let $X_1, \ldots, X_{10}$ be the counts of @eq:smod-counts, independent with the Poisson law of mean $\lambda$. Their sum is $S = 36$. The chance of no particle in one second is $\psi(\lambda) = e^{-\lambda}$.

## Three estimates

1. The share of seconds without a particle, with the mean $e^{-\lambda}$.
2. The [[maximum-likelihood-estimator|maximum likelihood estimate]] $e^{-S/10}$.
3. The number $0.9^S$. It looks strange, but it also has the mean $e^{-\lambda}$.

The sum $S$ has the Poisson law of mean $10 \lambda$, so
$$ E_\lambda \, 0.9^S = \sum_{s=0}^\infty 0.9^s \, e^{-10 \lambda} \frac{(10 \lambda)^s}{s!} = e^{-10 \lambda} e^{9 \lambda} = e^{-\lambda} . $$ {#eq:unbi-silent-mean}

There is also a reason for it. If $36$ particles fall into ten seconds, each into one of them with the same chance, then the first second stays empty with the chance $0.9^{36}$.

The variance of the first estimate is $\frac{1}{10} e^{-\lambda} (1 - e^{-\lambda})$. The variance of $0.9^S$ follows from the mean of $0.81^S$, which is $e^{-1.9 \lambda}$ by the same sum:
$$ \operatorname{Var}_\lambda 0.9^S = e^{-1.9 \lambda} - e^{-2\lambda} = e^{-2\lambda} \big( e^{\lambda/10} - 1 \big) . $$ {#eq:unbi-silent-variance}

The table has the mean squared errors at $\lambda = 3.6$.

| estimate | value | mean | mean squared error |
| --- | --- | --- | --- |
| share of silent seconds | $0$ | $0.0273$ | $26.6 \cdot 10^{-4}$ |
| $e^{-S/10}$ | $0.0273$ | $0.0325$ | $4.35 \cdot 10^{-4}$ |
| $0.9^S$ | $0.0225$ | $0.0273$ | $3.24 \cdot 10^{-4}$ |

## Two questions

*Is there a better estimate without bias?* No: by @sec:unbi-umvu no unbiased estimate has a smaller variance than $0.9^S$, for any $\lambda$.

*How good can an estimate be?* By the Cramér-Rao bound of P2 (@thm:mle-cramer-rao) no unbiased estimate has a variance below $\frac{\lambda}{10} e^{-2\lambda}$. At $\lambda = 3.6$ this is $2.69 \cdot 10^{-4}$, so the bound is true, but no estimate reaches it. In @sec:unbi-hcr a bound without derivatives gives $3.24 \cdot 10^{-4}$ exactly.

Neither answer covers the second estimate, which has a bias. For all estimates together a bound at one $\lambda$ makes no sense: the constant $e^{-3.6}$ has the error $0$ at $\lambda = 3.6$. In @sec:unbi-van-trees we average over $\lambda$.

::: check chk:unbi-opening
1. Ten counts have the sum $20$, and two of them are $0$. Compute the three estimates.
2. For which numbers $a$ is the mean of $a^S$ equal to $e^{-2\lambda}$ for all $\lambda$? When is this estimate useful?
3. Show that the bound $\frac{\lambda}{10} e^{-2\lambda}$ is smaller than the variance @eq:unbi-silent-variance for every $\lambda > 0$.
:::
