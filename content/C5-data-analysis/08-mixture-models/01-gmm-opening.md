---
title: Two kinds of eruption
---

Write $x_1, \dots, x_{299}$ for the waits of @fig:gmm-opening, in minutes. Their mean is 72.31 and their standard deviation is 13.87, with the divisor $n$. A single normal model $\mathcal{N}(\mu, \sigma^2)$ puts its peak at the mean, where the histogram has a valley. Its log-likelihood at the maximum is $-1210.49$.

## A model with a hidden kind

Each eruption $i$ has a kind $z_i \in \{1, 2\}$, and the kinds of different eruptions are independent with $P(z_i = j) = \pi_j$. Given its kind $j$, the wait $x_i$ is normal with the mean $\mu_j$ and the variance $\sigma_j^2$. By the law of total probability, the wait then has the density
$$ f(x) = \pi_1 \, f(x; \mu_1, \sigma_1^2) + \pi_2 \, f(x; \mu_2, \sigma_2^2) , $$ {#eq:gmm-two}
where $f(x; \mu, \sigma^2)$ is the normal density. The model has five parameters: one weight, since $\pi_2 = 1 - \pi_1$, two means and two variances.

The maximum likelihood fit of @eq:gmm-two to the 299 waits is
$$ \pi_1 = 0.3076 , \quad \mu_1 = 54.20 , \quad \sigma_1 = 4.95 , \qquad \pi_2 = 0.6924 , \quad \mu_2 = 80.36 , \quad \sigma_2 = 7.51 . $$
Its log-likelihood is $-1157.54$, higher by $52.95$ than that of the single normal, at the cost of three more parameters. @fig:gmm-opening shows this density scaled to counts.

The fit says that about 31 percent of the eruptions are of a kind with a short wait near 54 minutes, and 69 percent are of a kind with a long wait near 80 minutes. The kind is a property of the model, and the data never show it. Azzalini and Bowman studied how the waits and the durations of successive eruptions depend on each other [@azzalini1990], and the two kinds are a rough summary of that dependence.

## Two easy problems and one hard one

With known kinds, the problem splits. The weight $\pi_1$ is the share of kind 1, and $\mu_j$ and $\sigma_j^2$ are the mean and the variance of the waits of kind $j$. These are the estimates of P2 for one normal sample, used twice.

With known parameters, Bayes' formula gives the chance that eruption $i$ is of kind 1, given its wait:
$$ P(z_i = 1 \mid x_i) = \frac{\pi_1 \, f(x_i; \mu_1, \sigma_1^2)}{\pi_1 \, f(x_i; \mu_1, \sigma_1^2) + \pi_2 \, f(x_i; \mu_2, \sigma_2^2)} . $$
For the fitted parameters and a wait of 65 minutes this chance is 0.336.

The real problem has neither the kinds nor the parameters. The EM algorithm alternates between the two easy problems. It computes the chances of the kinds from the current parameters, and then it fits the parameters with each eruption split between the kinds in proportion to those chances. @sec:gmm-em proves that each round raises the likelihood.

::: check chk:gmm-opening
1. In the model of @eq:gmm-two with the fitted values, what share of eruptions have a wait from the long kind?
2. Why does a single normal curve fit the waits badly, though it has the right mean and variance?
3. A wait of 54 minutes is at the mean of the short kind. Is the chance that it comes from the short kind equal to 1? Why or why not?
:::
