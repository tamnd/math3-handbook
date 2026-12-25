---
title: Standard errors and profile likelihood
---

An estimate needs a measure of its precision. By @thm:mle-asymptotic-normal, the MLE has approximately the variance $\frac{1}{n I(\theta_0)}$. The true $\theta_0$ is unknown, so we put an estimate in its place. This section compares two ways to do that, and then handles models with more than one parameter.

## Two standard errors

::: definition def:mle-observed-information (Observed information)
The **observed information** of a sample is $J_n(\theta) = -\ell_n''(\theta)$, the curvature of the log-likelihood. At the MLE we write $J_n(\hat\theta)$. For a vector parameter, $J_n(\theta) = -\nabla^2 \ell_n(\theta)$ is minus the Hessian matrix.
:::

::: lean def:mle-observed-information
:::

The expected information $I_n(\theta) = E_\theta J_n(\theta)$ is the mean of the observed one, by @thm:mle-information-identity. Both lead to a [[standard-error|standard error]] of the MLE:
$$ \operatorname{se}_I = \frac{1}{\sqrt{I_n(\hat\theta)}} , \qquad \operatorname{se}_J = \frac{1}{\sqrt{J_n(\hat\theta)}} . $$
If $I$ is continuous and $\hat\theta_n$ is consistent, then $\frac{I(\hat\theta_n)}{I(\theta_0)} \to 1$ in probability. So $\frac{\hat\theta_n - \theta_0}{\operatorname{se}_I}$ tends to $\mathcal N(0, 1)$ by @thm:sdist-slutsky, and under the conditions of @thm:mle-asymptotic-normal the same holds for $\operatorname{se}_J$. Then
$$ P_{\theta_0}\big( |\hat\theta_n - \theta_0| \le 1.96 \, \operatorname{se} \big) \to 0.95 , $$
and $\hat\theta_n \pm 1.96 \, \operatorname{se}$ is an approximate 95% interval for $\theta_0$. Chapter 5 studies such intervals in general.

::: example ex:mle-seeds-se
For Minh's seeds, $\hat p = 0.35$ and $n = 20$. In the Bernoulli model the two informations agree at the MLE: $J_{20}(\hat p) = \frac{7}{\hat p^2} + \frac{13}{(1 - \hat p)^2} = \frac{20}{\hat p(1 - \hat p)} = I_{20}(\hat p)$. So $\operatorname{se} = \sqrt{\frac{0.35 \cdot 0.65}{20}} \approx 0.107$, and the approximate 95% interval is $0.35 \pm 0.21$, from $0.14$ to $0.56$. For Lan's call times, $I_n(\lambda) = \frac{n}{\lambda^2}$ gives $\operatorname{se} = \frac{\hat\lambda}{\sqrt 5} \approx 0.34$ around $\hat\lambda = 0.77$. Five observations say little about a rate.
:::

In exponential families with the natural parameter the two standard errors are equal, by @prop:mle-fisher-scoring. Elsewhere they differ. For Ana's Cauchy data, $I_6 = 3$ gives $\operatorname{se}_I = 0.577$. The curvature at $\hat\theta = 0.509$ is $J_6(\hat\theta) = 2.55$, which gives $\operatorname{se}_J = 0.626$. The observed curvature describes the sample we have. Here four of the six points lie more than 1 from $\hat\theta$, and for the Cauchy law such points make the curvature smaller.

::: pitfall pit:mle-se-boundary (A standard error of 0)
Tom tests 15 parts and all of them pass. The MLE of the failure rate is $\hat p = 0$, and the plug-in standard error is $\sqrt{\frac{0 \cdot 1}{15}} = 0$. The interval $0 \pm 0$ claims that no part ever fails, which 15 tests cannot show. The asymptotic theory needs $\theta_0$ inside $\Theta$ and enough data for the normal shape. At the boundary, use the likelihood itself: $L(p) = (1 - p)^{15}$ falls to $e^{-1.92}$ of its top at $p = 1 - e^{-1.92/15} \approx 0.12$.
:::

## Several parameters and nuisance parameters

For a parameter $\theta \in \mathbb R^k$, the asymptotic covariance matrix is $\frac1n I(\theta_0)^{-1}$, and the standard error of the coordinate $\hat\theta_j$ is the square root of the diagonal entry $(I_n(\hat\theta)^{-1})_{jj}$ or $(J_n(\hat\theta)^{-1})_{jj}$. Often only one coordinate interests us, and the others are nuisance parameters. In the gamma model of @ex:mle-gamma-shape, the information of one observation in $(a, b)$ is
$$ I(a, b) = \begin{pmatrix} \psi'(a) & -1/b \\ -1/b & a/b^2 \end{pmatrix} , \qquad (I^{-1})_{11} = \frac{a}{a\psi'(a) - 1} . $$
For the simulated sample with $n = 500$ and $\hat a = 2.623$, this gives $\operatorname{se}(\hat a) = 0.157$, the value that `GammaFit` returns. If the rate were known, the standard error would be $\frac{1}{\sqrt{n\psi'(\hat a)}} = 0.066$. Not knowing $b$ more than doubles the error for $a$, because the two parameters trade off: a larger shape with a larger rate keeps the mean $\frac ab$ fixed.

## Profile likelihood

::: definition def:mle-profile (Profile likelihood)
Let the parameter be $(\psi, \lambda)$, where $\psi$ is of interest and $\lambda$ is a nuisance parameter. The **profile likelihood** of $\psi$ is
$$ \ell_p(\psi) = \sup_{\lambda} \ell_n(\psi, \lambda) . $$
:::

::: lean def:mle-profile
:::

The maximum of $\ell_p$ is at the MLE $\hat\psi$, since maximizing over $\lambda$ and then over $\psi$ is maximizing over both. In the gamma model, $n\,p(a)$ of @ex:mle-gamma-shape is the profile log-likelihood of the shape. Its curvature $n(\psi'(\hat a) - \frac{1}{\hat a})$ is the inverse of $(I_n^{-1})_{11}$ above. This holds in general: the curvature of the profile at its maximum gives the standard error that accounts for the nuisance parameters.

The profile also gives intervals that need no normal approximation. The set of values within $1.92$ of the top,
$$ \{ \psi : \ell_p(\psi) \ge \ell_p(\hat\psi) - 1.92 \} , $$
is an approximate 95% interval. The number $1.92$ is half of $3.84$, the 0.95 quantile of the chi-squared law with one degree of freedom. Chapter 6 explains why. When $\ell_p$ is a parabola, this set is the interval $\hat\psi \pm 1.96\,\operatorname{se}$. When $\ell_p$ is skewed, the set follows the skew.

::: example ex:mle-profile-sigma
For Sara's ten weights, take $\psi = \sigma$ and the nuisance $\mu$. For each $\sigma$ the best $\mu$ is $\bar x$, so $\ell_p(\sigma) = -10 \ln\sigma - \frac{15.54}{2\sigma^2}$, up to a constant. It is largest at $\hat\sigma = 1.247$. @fig:mle-profile draws it. The set within 1.92 of the top is the interval from $0.850$ to $2.081$. The plug-in standard error, from $I(\sigma) = \frac{2}{\sigma^2}$ for one observation, is $\frac{\hat\sigma}{\sqrt{20}} = 0.279$, and $\hat\sigma \pm 1.96 \cdot 0.279$ is the interval from $0.700$ to $1.793$. The profile interval reaches further up, where the likelihood falls slowly, and less far down.
:::

::: figure fig:mle-profile {fig=p2-mle-profile width=1}
The profile log-likelihood of $\sigma$ for Sara's ten weights, shifted so that its maximum is 0. The values of $\sigma$ within 1.92 of the top form the interval from 0.85 to 2.08, which is not symmetric about $\hat\sigma = 1.25$.
:::

For the seeds, the same rule on $\ell(p) = 7\ln p + 13 \ln(1 - p)$ gives the interval from $0.168$ to $0.568$, close to $0.14$ to $0.56$ from the standard error, but shifted away from 0. The two methods agree when the sample is large, and the profile is better when it is small or the parameter is near a boundary.

::: check chk:mle-standard-errors
1. Kenji's four counts 2, 0, 3, 1 have $\hat\lambda = 1.5$. Find $\operatorname{se}_I$ and $\operatorname{se}_J$.
2. In a model with $I(\theta) = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ for one observation, find the asymptotic variance of $\hat\theta_1$, and the one when $\theta_2$ is known.
3. Why is the profile interval for $\sigma$ in @ex:mle-profile-sigma longer above $\hat\sigma$ than below?
:::
