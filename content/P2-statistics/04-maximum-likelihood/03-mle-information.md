---
title: Score and information
---

The MLE is where the slope of the log-likelihood is 0. Before we observe, that slope is a random function of $\theta$. This section studies its law at the true value. Its mean is 0, and its variance, the Fisher information, measures how much one observation tells us about $\theta$.

In this section and the next three, the parameter is one real number in an open interval $\Theta$. We assume regularity conditions: the set $\{x : f(x; \theta) > 0\}$ does not depend on $\theta$, the function $\theta \mapsto f(x; \theta)$ is twice continuously differentiable for each $x$, and we may differentiate $\int f(x; \theta) \, dx$ twice under the integral sign (@lem:tech-differentiate-under). For mass functions the integrals are sums. The uniform model on $(0, \theta)$ fails the first condition.

## The score

::: definition def:mle-score (Score)
The **score** of a sample is the derivative of the log-likelihood,
$$ S_n(\theta) = \ell_n'(\theta) = \sum_{i=1}^n \frac{\partial}{\partial\theta} \ln f(x_i; \theta) . $$
We write $S(\theta; x) = \frac{\partial}{\partial\theta} \ln f(x; \theta)$ for the score of one observation.
:::

::: lean def:mle-score
:::

::: example ex:mle-poisson-score
For Poisson counts, $\ln f(x; \lambda) = x \ln\lambda - \lambda - \ln x!$, so $S(\lambda; x) = \frac{x}{\lambda} - 1$ and $S_n(\lambda) = \frac{T}{\lambda} - n$ with $T = \sum_i x_i$. @fig:mle-score draws $S_{20}$ for five simulated samples of size 20 from the law with $\lambda = 3$. Each curve falls, and it crosses 0 at its own mean $\frac{T}{20}$: at 3.35, 2.6, 3.25, 2.8 and 3.3. At the true value $\lambda = 3$ the five scores are scattered around 0.
:::

::: figure fig:mle-score {fig=p2-mle-score width=1}
The score $S(\lambda) = \frac{T}{\lambda} - 20$ of five simulated Poisson samples of size 20 with the mean 3. Each curve crosses 0 at its sample mean, the MLE. At the true value $\lambda = 3$ the scores scatter around 0.
:::

::: proposition prop:mle-score-mean-zero (The score has mean 0)
Under the regularity conditions, $E_\theta S(\theta; X) = 0$ for every $\theta \in \Theta$.
:::

::: proof
On the set where $f > 0$, $S(\theta; x) f(x; \theta) = \frac{\partial}{\partial\theta} f(x; \theta)$. So
$$ E_\theta S(\theta; X) = \int \frac{\partial}{\partial\theta} f(x; \theta) \, dx = \frac{d}{d\theta} \int f(x; \theta) \, dx = \frac{d}{d\theta} 1 = 0 , $$
where we exchange the derivative and the integral by the regularity conditions.
:::

::: lean prop:mle-score-mean-zero
:::

In the Poisson example, $E_\lambda S(\lambda; X) = \frac{E X}{\lambda} - 1 = 0$. The mean is 0 only at the true value. Under $P_3$ the score at $\lambda = 2.5$ has the mean $\frac{3}{2.5} - 1 = 0.2$ per observation.

## Fisher information

::: definition def:mle-fisher-information (Fisher information)
The **Fisher information** of one observation is
$$ I(\theta) = E_\theta \big[ S(\theta; X)^2 \big] = \operatorname{Var}_\theta S(\theta; X) . $$
The information of a sample $X_1, \dots, X_n$ is $I_n(\theta) = \operatorname{Var}_\theta S_n(\theta)$.
:::

::: lean def:mle-fisher-information
:::

The two forms agree by @prop:mle-score-mean-zero. A large information means that the score varies strongly with the data. Then the slope of $\ell_n$ at $\theta$ is a sensitive signal, and the data separate $\theta$ well from its neighbours. The next theorem gives a second formula, which is often easier to compute and which ties the information to the curvature of $\ell$.

::: theorem thm:mle-information-identity (Information identity)
Under the regularity conditions,
$$ I(\theta) = -E_\theta \Big[ \frac{\partial^2}{\partial\theta^2} \ln f(X; \theta) \Big] . $$
:::

::: proof
Write $f'$ and $f''$ for the derivatives of $f(x; \theta)$ in $\theta$. Where $f > 0$,
$$ \frac{\partial^2}{\partial\theta^2} \ln f = \frac{\partial}{\partial\theta} \frac{f'}{f} = \frac{f''}{f} - \Big(\frac{f'}{f}\Big)^2 = \frac{f''}{f} - S^2 . $$
Take the mean under $P_\theta$. The first term has the mean $\int f''(x; \theta) \, dx = \frac{d^2}{d\theta^2} \int f(x; \theta) \, dx = 0$, by the second exchange of derivative and integral. So $E_\theta \frac{\partial^2}{\partial\theta^2} \ln f = -E_\theta S^2 = -I(\theta)$.
:::

::: lean thm:mle-information-identity
:::

::: example ex:mle-information-examples
For a Bernoulli trial, $\ln f(x; p) = x \ln p + (1 - x) \ln(1 - p)$, whose second derivative is $-\frac{x}{p^2} - \frac{1-x}{(1-p)^2}$. Its mean is $-\frac1p - \frac{1}{1-p}$, so $I(p) = \frac{1}{p(1-p)}$. For the Poisson law, the second derivative is $-\frac{x}{\lambda^2}$, so $I(\lambda) = \frac{1}{\lambda}$. For $\mathcal N(\mu, \sigma^2)$ with $\sigma$ known, the second derivative in $\mu$ is the constant $-\frac{1}{\sigma^2}$, so $I(\mu) = \frac{1}{\sigma^2}$. In each case the information is the inverse of the variance of one observation, a coincidence of these three models that the next section explains.
:::

::: proposition prop:mle-information-additive (Information adds up)
For an i.i.d. sample, $I_n(\theta) = n \, I(\theta)$.
:::

::: proof
$S_n(\theta) = \sum_i S(\theta; X_i)$ is a sum of independent terms, so its variance is the sum of the variances, by @thm:variance-of-sum.
:::

::: lean prop:mle-information-additive
:::

## Information and curvature

The information identity says that $I_n(\theta)$ is the mean curvature $-E_\theta \ell_n''(\theta)$. For the observed data, the curvature $-\ell_n''(\hat\theta)$ at the maximum measures how sharp the peak is. @fig:mle-information compares two Bernoulli samples of 40 trials. With 4 successes, $\hat p = 0.1$ and the curvature is $\frac{40}{0.1 \cdot 0.9} \approx 444$. With 20 successes, $\hat p = 0.5$ and the curvature is $\frac{40}{0.25} = 160$. The first peak is sharper. Near the edge of $[0, 1]$ a trial is more informative, since $p(1-p)$, the variance of a trial, is small there.

::: figure fig:mle-information {fig=p2-mle-information width=1}
Two Bernoulli log-likelihoods with $n = 40$, each shifted so that its maximum is 0. With 4 successes the peak at $\hat p = 0.1$ has the curvature 444; with 20 successes the peak at $0.5$ has the curvature 160. The dashed curves are the parabolas with these curvatures.
:::

A change of parameter changes the information. If $\theta = h(\psi)$ with $h$ differentiable, the chain rule gives the score $S(h(\psi); x) \, h'(\psi)$ in the parameter $\psi$, so
$$ I^{(\psi)}(\psi) = I(h(\psi)) \, h'(\psi)^2 . $$
For the Bernoulli model in the natural parameter $\eta = \ln\frac{p}{1-p}$, $p = \frac{e^\eta}{1 + e^\eta}$ has $\frac{dp}{d\eta} = p(1-p)$, and $I^{(\eta)} = \frac{p^2(1-p)^2}{p(1-p)} = p(1-p)$.

## Several parameters

For a parameter $\theta = (\theta_1, \dots, \theta_k)$ in an open set of $\mathbb R^k$, the score is the gradient $\nabla_\theta \ln f(x; \theta)$, a vector with mean 0. The Fisher information is the $k \times k$ matrix
$$ I(\theta)_{jl} = E_\theta \Big[ \frac{\partial \ln f}{\partial\theta_j} \, \frac{\partial \ln f}{\partial\theta_l} \Big] = -E_\theta \Big[ \frac{\partial^2 \ln f}{\partial\theta_j \, \partial\theta_l} \Big] , $$
the covariance matrix of the score. The proofs are those of @prop:mle-score-mean-zero and @thm:mle-information-identity, applied to each partial derivative. For $\mathcal N(\mu, \sigma^2)$ in the coordinates $(\mu, \sigma^2)$, the second derivatives of $\ln f = -\frac12 \ln \sigma^2 - \frac{(x - \mu)^2}{2\sigma^2} + c$ give
$$ I(\mu, \sigma^2) = \begin{pmatrix} 1/\sigma^2 & 0 \\ 0 & 1/(2\sigma^4) \end{pmatrix} . $$
The zero off the diagonal says that, to first order, the data inform us about $\mu$ and about $\sigma^2$ separately.

::: check chk:mle-information
1. Find the score and the information of one observation from the exponential law with the rate $\lambda$.
2. For the Poisson law, compute $I(\lambda)$ from $E S^2$ directly, and compare with @ex:mle-information-examples.
3. What is the information about $p$ in 40 Bernoulli trials when $p = 0.1$?
:::
