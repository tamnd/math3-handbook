---
title: The EM algorithm
---

The EM algorithm works for any model with a latent variable, so we state it in general. Write $x$ for all the observed data and $z$ for all the latent variables, with values in a finite set $\mathcal{Z}$. The model gives a joint density $f(x, z; \theta)$, and we assume that $f(x, z; \theta) > 0$ for all $z$ and all $\theta$. The data have the density
$$ f(x; \theta) = \sum_{z \in \mathcal{Z}} f(x, z; \theta) , $$
and the log-likelihood is $\ell(\theta) = \log f(x; \theta)$. The [[conditional-density|conditional law]] of $z$ given the data is $f(z \mid x; \theta) = f(x, z; \theta) / f(x; \theta)$. When $z$ has a density, the sums over $z$ become integrals, and the proofs below hold with the same steps.

## The complete-data likelihood

::: definition def:gmm-complete-likelihood (Complete-data likelihood)
The **complete-data log-likelihood** is $\ell_c(\theta; z) = \log f(x, z; \theta)$, the log-likelihood that we could use if $z$ were observed.
:::

For a sample $x_1, \dots, x_n$ from a Gaussian mixture, $z = (z_1, \dots, z_n)$ holds the labels, so $\mathcal{Z}$ has $k^n$ elements. The pairs $(x_i, z_i)$ are independent, so
$$ \ell_c(\theta; z) = \sum_{i=1}^{n} \sum_{j=1}^{k} [z_i = j] \big( \log \pi_j + \log f(x_i; \mu_j, \Sigma_j) \big) , $$ {#eq:gmm-complete}
where $[z_i = j]$ is 1 when $z_i = j$ and 0 otherwise. It splits into one problem for the weights and one for each component, the first easy problem of @sec:gmm-opening. The conditional law of $z$ given $x$ is a product over the points, with the factors $P(z_i = j \mid x_i) = \gamma_{ij}$ of @def:gmm-responsibility.

## Expectation and maximization

We do not see $z$, so we replace $\ell_c$ by its [[conditional-expectation|conditional expectation]] given the data, computed with a current guess $\theta'$.

::: definition def:gmm-em (The EM algorithm)
For two parameters $\theta$ and $\theta'$, let
$$ Q(\theta \mid \theta') = \sum_{z \in \mathcal{Z}} f(z \mid x; \theta') \, \log f(x, z; \theta) . $$ {#eq:gmm-q}
The **EM algorithm** starts from $\theta_0$ and repeats two steps for $t = 0, 1, 2, \dots$. The E step computes the function $Q(\cdot \mid \theta_t)$. The M step sets $\theta_{t+1}$ to a maximizer of $Q(\theta \mid \theta_t)$ over $\theta$. A generalized EM algorithm only asks for $Q(\theta_{t+1} \mid \theta_t) \ge Q(\theta_t \mid \theta_t)$.
:::

For a Gaussian mixture, $[z_i = j]$ has the conditional expectation $\gamma_{ij}$, so @eq:gmm-complete gives
$$ Q(\theta \mid \theta') = \sum_{i=1}^{n} \sum_{j=1}^{k} \gamma_{ij}(\theta') \big( \log \pi_j + \log f(x_i; \mu_j, \Sigma_j) \big) . $$ {#eq:gmm-q-mixture}
So the E step computes the $nk$ responsibilities $\gamma_{ij}(\theta_t)$, and the M step fits each component with point $i$ counted $\gamma_{ij}$ times.

## Each step raises the likelihood

::: theorem thm:gmm-em-ascent (EM does not decrease the likelihood)
Let $\theta_{t+1}$ satisfy $Q(\theta_{t+1} \mid \theta_t) \ge Q(\theta_t \mid \theta_t)$. Then
$$ \ell(\theta_{t+1}) - \ell(\theta_t) \ge Q(\theta_{t+1} \mid \theta_t) - Q(\theta_t \mid \theta_t) \ge 0 . $$
Equality in the first inequality needs $f(\cdot \mid x; \theta_{t+1}) = f(\cdot \mid x; \theta_t)$.
:::

::: proof
For any $\theta$ and $z$, $\log f(x, z; \theta) = \ell(\theta) + \log f(z \mid x; \theta)$. Multiply by $f(z \mid x; \theta_t)$ and add over $z$. The weights add to 1, so
$$ Q(\theta \mid \theta_t) = \ell(\theta) + H(\theta \mid \theta_t) , \qquad H(\theta \mid \theta_t) = \sum_{z \in \mathcal{Z}} f(z \mid x; \theta_t) \log f(z \mid x; \theta) . $$
Subtract this identity at $\theta = \theta_t$ from the one at $\theta = \theta_{t+1}$:
$$ \ell(\theta_{t+1}) - \ell(\theta_t) = \big( Q(\theta_{t+1} \mid \theta_t) - Q(\theta_t \mid \theta_t) \big) + \big( H(\theta_t \mid \theta_t) - H(\theta_{t+1} \mid \theta_t) \big) . $$
The last bracket is $\sum_z f(z \mid x; \theta_t) \log \frac{f(z \mid x; \theta_t)}{f(z \mid x; \theta_{t+1})}$, the [[kullback-leibler-divergence|Kullback-Leibler divergence]] $D\big( f(\cdot \mid x; \theta_t) \,\|\, f(\cdot \mid x; \theta_{t+1}) \big)$ of @def:mle-kl. Gibbs' inequality (@thm:mle-gibbs) says that it is at least 0, with equality only when the two conditional laws are equal.
:::

So $\ell(\theta_t)$ never decreases, and it converges when $\ell$ is bounded above, as under the floor of @thm:gmm-unbounded. The theorem does not say that $\theta_t$ converges, or that the limit is a global maximum.

## The evidence lower bound

Let $q$ be any mass function on $\mathcal{Z}$ with $q(z) > 0$ for all $z$.

::: definition def:gmm-elbo (Evidence lower bound)
The **evidence lower bound**, or **ELBO**, of $q$ and $\theta$ is
$$ F(q, \theta) = \sum_{z \in \mathcal{Z}} q(z) \log \frac{f(x, z; \theta)}{q(z)} . $$ {#eq:gmm-elbo}
:::

In Bayesian statistics $f(x; \theta)$ is the evidence for the model.

::: proposition prop:gmm-elbo (The ELBO is a lower bound)
For every $q$ and $\theta$, $F(q, \theta) \le \ell(\theta)$, with equality if and only if $q = f(\cdot \mid x; \theta)$.
:::

::: proof
Let $Z$ be a random label with the law $q$ and put $Y = f(x, Z; \theta) / q(Z)$. Then $F(q, \theta) = E \log Y$ and
$$ E \, Y = \sum_{z} q(z) \frac{f(x, z; \theta)}{q(z)} = f(x; \theta) . $$
The logarithm is concave, so Jensen's inequality (@thm:jensen) gives $E \log Y \le \log E \, Y = \ell(\theta)$. The logarithm is strictly concave, so equality holds only when $Y$ is constant, $f(x, z; \theta) = c \, q(z)$ for all $z$. Adding over $z$ gives $c = f(x; \theta)$, so $q(z) = f(z \mid x; \theta)$. Conversely, for this $q$ the ratio $Y$ equals $f(x; \theta)$ for all $z$, and $F = \ell(\theta)$.
:::

@exr:gmm-elbo-kl gives a second proof, from the identity $\ell(\theta) - F(q, \theta) = D(q \,\|\, f(\cdot \mid x; \theta))$.

::: proposition prop:gmm-coordinate-ascent (EM is coordinate ascent on the ELBO)
1. For fixed $\theta$, the largest value of $F(q, \theta)$ over $q$ is $\ell(\theta)$, at $q = f(\cdot \mid x; \theta)$.
2. For $q_t = f(\cdot \mid x; \theta_t)$, $F(q_t, \theta) = Q(\theta \mid \theta_t) + c_t$, where $c_t$ does not depend on $\theta$.
3. So the E step maximizes $F$ over $q$ with $\theta = \theta_t$, the M step maximizes $F$ over $\theta$ with $q = q_t$, and $\ell(\theta_{t+1}) \ge F(q_t, \theta_{t+1}) \ge F(q_t, \theta_t) = \ell(\theta_t)$.
:::

::: proof
Part 1 is @prop:gmm-elbo. For part 2, split the logarithm in @eq:gmm-elbo:
$$ F(q_t, \theta) = \sum_z q_t(z) \log f(x, z; \theta) - \sum_z q_t(z) \log q_t(z) , $$
and the first sum is $Q(\theta \mid \theta_t)$ by @eq:gmm-q. In part 3, the first inequality is @prop:gmm-elbo, the second holds because $\theta_{t+1}$ maximizes $Q(\cdot \mid \theta_t)$ and so $F(q_t, \cdot)$ by part 2, and the equality is part 1.
:::

This is [[coordinate-descent|coordinate ascent]] on $F$ (@fig:gmm-elbo), with the two blocks $q$ and $\theta$, and it is the view of Neal and Hinton [@neal1998]. Part 3 is a second proof of @thm:gmm-em-ascent. It also justifies variants that update $q$ for some points only, or raise $F$ without maximizing it.

::: figure fig:gmm-elbo {fig=c5-gmm-elbo width=0.85}
EM on the 299 waits with $k = 2$, started at the weights $\frac12$, the means 84 and 50, and both variances 192.30. The solid curve is $\ell$ as a function of the second mean $\mu_2$ with the other parameters fixed. The dashed curve is $F(q_0, \theta)$ along the same line, with $q_0$ the responsibilities at the start. It lies below $\ell$ and touches it at $\mu_2 = 50$, where $\ell = -1268.08$. Its top is at $\mu_2 = 58.81$, where $\ell = -1232.45$.
:::

In @fig:gmm-elbo the bound touches $\ell$ at the current parameter, and its maximum lies where $\ell$ is higher. The full M step moves all five parameters and reaches $\ell = -1184.25$.

::: check chk:gmm-em
1. For a mixture with $n = 299$ and $k = 2$, how many elements has $\mathcal{Z}$, and how many responsibilities does the E step compute?
2. Which inequality of P2 proves @thm:gmm-em-ascent?
3. If $q$ is the conditional law of $z$ given $x$ for $\theta_t$, what is $F(q, \theta_t)$?
:::
