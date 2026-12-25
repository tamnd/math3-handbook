---
title: Finite mixtures
---

## Mixtures and latent variables

::: definition def:gmm-mixture (Finite mixture)
Let $f_1, \dots, f_k$ be densities on $\mathbb{R}^p$, and let $\pi_1, \dots, \pi_k \ge 0$ with $\pi_1 + \dots + \pi_k = 1$. The density
$$ f(x) = \sum_{j=1}^{k} \pi_j f_j(x) $$ {#eq:gmm-mixture}
is a **finite mixture** with the components $f_j$ and the weights $\pi_j$. A **mixture model** is a family of such densities in which each $f_j$ runs through a parametric family.
:::

::: lean def:gmm-mixture
:::

A mixture is the law of a two-stage experiment. First draw a label $z \in \{1, \dots, k\}$ with $P(z = j) = \pi_j$. Then draw $x$ from $f_z$. The pair $(x, z)$ has the joint density $\pi_z f_z(x)$, and summing over $z$ gives @eq:gmm-mixture as the [[marginal-distribution|marginal density]] of $x$. The label is a **latent variable**: it is part of the model, and it is not observed.

::: definition def:gmm-gaussian-mixture (Gaussian mixture)
A **Gaussian mixture** with $k$ components on $\mathbb{R}^p$ has the density
$$ f(x; \theta) = \sum_{j=1}^{k} \pi_j \, f(x; \mu_j, \Sigma_j) , \qquad f(x; \mu, \Sigma) = \frac{\exp\big( -\tfrac12 (x - \mu)^{\mathsf T} \Sigma^{-1} (x - \mu) \big)}{(2\pi)^{p/2} \det(\Sigma)^{1/2}} , $$ {#eq:gmm-density}
with the parameter $\theta = (\pi_1, \dots, \pi_k, \mu_1, \dots, \mu_k, \Sigma_1, \dots, \Sigma_k)$, where each $\mu_j \in \mathbb{R}^p$ and each $\Sigma_j$ is symmetric and [[positive-definite|positive definite]]. The family of these densities is the **Gaussian mixture model**.
:::

::: lean def:gmm-gaussian-mixture
:::

The exponent in @eq:gmm-density is $-\frac12$ times the squared [[mahalanobis-distance|Mahalanobis distance]] of $x$ from $\mu_j$ for $\Sigma_j$, as in @def:dmx-mahalanobis. The level sets of each component are ellipsoids. The model has
$$ d = (k - 1) + kp + k \, \frac{p(p+1)}{2} $$ {#eq:gmm-params}
free parameters: $k - 1$ weights, $k$ means and $k$ symmetric matrices. For $p = 2$ and $k = 2$ this is $d = 11$.

Given a sample $x_1, \dots, x_n$, the log-likelihood is
$$ \ell(\theta) = \sum_{i=1}^{n} \log \sum_{j=1}^{k} \pi_j \, f(x_i; \mu_j, \Sigma_j) . $$ {#eq:gmm-loglik}
The logarithm of a sum does not split, and the critical point equations couple all parameters, with no closed-form solution.

## Label switching

The order of the components is arbitrary. For a permutation $\sigma$ of $\{1, \dots, k\}$ write $\theta^\sigma$ for the parameter with the weights $\pi_{\sigma(j)}$, the means $\mu_{\sigma(j)}$ and the covariances $\Sigma_{\sigma(j)}$.

::: proposition prop:gmm-label-switching (Label switching)
For every permutation $\sigma$, $f(x; \theta^\sigma) = f(x; \theta)$ for all $x$, so $\ell(\theta^\sigma) = \ell(\theta)$. If the pairs $(\mu_j, \Sigma_j)$ are distinct, the $k!$ parameters $\theta^\sigma$ are distinct. So each maximizer of $\ell$ with distinct components is one of at least $k!$ maximizers.
:::

::: proof
The sum in @eq:gmm-density does not depend on the order of its terms, so the density is the same. The log-likelihood is a function of the density at the sample points, so it is also the same. If $\sigma \ne \tau$, there is a $j$ with $\sigma(j) \ne \tau(j)$, and then the $j$th component of $\theta^\sigma$ differs from that of $\theta^\tau$, because the pairs are distinct.
:::

::: lean prop:gmm-label-switching
:::

This is **label switching**. It does no harm to a single fit. It matters when we compare fits or average over them: component 1 of one run may be component 2 of another.

A component of weight 0, or two equal components, also give equal densities. A theorem of Yakowitz and Spragins says that there are no other cases [@yakowitz1968]. Two Gaussian mixtures with positive weights, distinct components and the same density have the same components and weights, up to the order [@mclachlan2000]. So the model is [[identifiable-model|identifiable]] up to the order of its components.

## The likelihood is unbounded

::: theorem thm:gmm-unbounded (The likelihood of a Gaussian mixture is unbounded)
Let $k \ge 2$ and let $x_1, \dots, x_n \in \mathbb{R}^p$.

1. The log-likelihood @eq:gmm-loglik has no upper bound over the parameters of @def:gmm-gaussian-mixture.
2. Let $\varepsilon > 0$. Over the parameters in which every [[eigenvalue|eigenvalue]] of every $\Sigma_j$ is at least $\varepsilon$, $\ell(\theta) \le -\frac{np}{2} \log(2\pi\varepsilon)$.
:::

::: proof
For part 1, fix any $\mu_1$ and any positive definite $\Sigma_1$, set $\pi_1 = \pi_2 = \frac12$ and $\pi_j = 0$ for $j > 2$, and put $\mu_2 = x_1$ and $\Sigma_2 = s^2 I$ with $s > 0$. Every term of the inner sum in @eq:gmm-loglik is at least 0. For $i \ge 2$ keep the first term: $f(x_i; \theta) \ge \frac12 f(x_i; \mu_1, \Sigma_1)$. For $i = 1$ keep the second term, where the exponent is 0:
$$ f(x_1; \theta) \ge \tfrac12 \, (2\pi s^2)^{-p/2} . $$
So $\ell(\theta) \ge c - p \log s$, where $c$ does not depend on $s$. As $s \to 0$ the right side tends to $+\infty$.

For part 2, let $\Sigma$ have all eigenvalues at least $\varepsilon$. Then $\det \Sigma \ge \varepsilon^p$, since the determinant is the product of the eigenvalues, and the exponent in @eq:gmm-density is at most 0, since $\Sigma^{-1}$ is positive definite. So $f(x; \mu, \Sigma) \le (2\pi\varepsilon)^{-p/2}$. The mixture density is an average of such values with the weights $\pi_j$, so it has the same bound. Take logarithms and add over the $n$ points.
:::

::: lean thm:gmm-unbounded
:::

@fig:gmm-unbounded shows part 1 on the waits. The first wait is 80 minutes, and 13 waits are exactly 80, since the waits are recorded in whole minutes. Each of the 13 gains $-\log s$, so the curve rises by $13 \log 10 \approx 29.93$ for each factor of 10 in $s$.

::: figure fig:gmm-unbounded {fig=c5-gmm-unbounded width=0.85}
The log-likelihood of the waits for the mixture $\frac12 \mathcal{N}(72.31, 13.87^2) + \frac12 \mathcal{N}(80, s^2)$ against $s$ on a log scale. It is least, $-1362.98$, near $s = 0.26$, and then it grows without bound as $s \to 0$. The dashed line is the log-likelihood $-1157.54$ of the fit of @sec:gmm-opening, which the curve passes at $s = 3.3 \cdot 10^{-8}$.
:::

A spike on one point is a bad model of data rounded to whole minutes. We can bound the eigenvalues below, as in part 2, add a prior that penalizes small variances, or start EM away from the spikes. This chapter does the first and the third. Every fit puts a variance floor $\varepsilon = 10^{-6}$ on the eigenvalues. In the fits that the text keeps, it is not active. @exr:gmm-waits-bic shows a fit where it is, and @sec:gmm-convergence discards such fits.

## Responsibilities

::: definition def:gmm-responsibility (Responsibility)
For a mixture @eq:gmm-mixture and a point $x$ with $f(x) > 0$, the **responsibility** of component $j$ for $x$ is
$$ \gamma_j(x) = P(z = j \mid x) = \frac{\pi_j f_j(x)}{\sum_{l=1}^{k} \pi_l f_l(x)} . $$ {#eq:gmm-responsibility}
For a sample we write $\gamma_{ij} = \gamma_j(x_i)$, and $N_j = \sum_{i=1}^n \gamma_{ij}$ for the soft count of component $j$.
:::

::: lean def:gmm-responsibility
:::

The responsibilities of a point are at least 0 and add to 1, so they are a soft label. The label of largest responsibility is a hard cluster. Of the 299 waits, 19 have both responsibilities between 0.1 and 0.9.

::: check chk:gmm-mixtures
1. How many free parameters has a Gaussian mixture with $k = 3$ components in $p = 2$ dimensions?
2. In the proof of @thm:gmm-unbounded, why may we drop all but one term of the inner sum?
3. A component has the weight 0.5 and covariance $\varepsilon I$ in $p = 2$. What is the largest value its part $\pi_j f(x; \mu_j, \Sigma_j)$ can take?
:::
