---
title: Solutions
---

## Check yourself

::: answer chk:mle-likelihood
1. $L_4(\lambda) = \prod_i e^{-\lambda} \frac{\lambda^{x_i}}{x_i!} \propto \lambda^6 e^{-4\lambda}$, since the counts add up to 6.
2. $L_2(3) = 0$, because the value 5 is impossible when $\theta = 3$. $L_2(6) = \frac{1}{6^2} = \frac{1}{36}$.
3. $\frac{L(0.2)}{L(0.5)} = 0.4^7 \cdot 1.6^{13} \approx 0.74$, so $p = 0.5$ is more likely, by a factor of about 1.36.
:::

::: answer chk:mle-estimators
1. $\hat\lambda = \bar x = 1.5$, and by @prop:mle-invariance the MLE of $e^{-\lambda}$ is $e^{-1.5} \approx 0.22$.
2. $\ell_n(v) = -\frac n2 \log v - \frac{1}{2v} \sum x_i^2$ has its maximum at $\hat v = \frac1n \sum_i x_i^2$.
3. $L_5(\theta) = \theta^{-5}$ when $\theta < \min_i x_i = 0.8$ and $2\theta > \max_i x_i = 4.7$, and 0 otherwise. No $\theta$ satisfies both, so $L_5 = 0$ everywhere: the data contradict the model, and no MLE exists.
:::

::: answer chk:mle-information
1. $\log f = \log\lambda - \lambda x$, so $S(\lambda; x) = \frac1\lambda - x$, and $I(\lambda) = \operatorname{Var} X = \frac{1}{\lambda^2}$.
2. $E\big(\frac X\lambda - 1\big)^2 = \frac{\operatorname{Var} X}{\lambda^2} = \frac{1}{\lambda}$, as in the example.
3. $I_{40}(0.1) = \frac{40}{0.1 \cdot 0.9} \approx 444$, by @prop:mle-information-additive.
:::

::: answer chk:mle-cramer-rao
1. The bound is $\frac{p(1-p)}{n}$, and $\bar X$ reaches it.
2. $\frac{\sigma^2}{n} = \frac{4}{25} = 0.16$.
3. No. $\operatorname{Var} X_1 = \lambda$, five times the bound $\frac\lambda5$.
:::

::: answer chk:mle-consistency
1. $D = \frac12 \log 2 + \frac12 \log\frac23 \approx 0.144$. In the other order, $\frac14 \log\frac12 + \frac34 \log\frac32 \approx 0.131$.
2. If $f_{\theta_j} = f_{\theta_0}$, then $\ell_n(\theta_j) = \ell_n(\theta_0)$ for every sample, and the likelihood cannot separate the two values.
3. Yes: $\ell_n(\mu) = -\frac12 \sum_i (x_i - \mu)^2 + c$ has $\ell_n'' = -n < 0$.
:::

::: answer chk:mle-asymptotic
1. $\frac{1}{I(p)} = p(1-p)$. For $g(p) = \log\frac{p}{1-p}$, $g'(p) = \frac{1}{p(1-p)}$, so the asymptotic variance is $\frac{g'(p)^2}{I(p)} = \frac{1}{p(1-p)}$.
2. With $g(\lambda) = e^{-\lambda}$ and $I = \frac1\lambda$, the limit is $\mathcal N(0, \lambda e^{-2\lambda})$.
3. The support $(0, \theta)$ depends on $\theta$, so the regularity conditions fail. The MLE converges at the rate $\frac1n$, not $\frac{1}{\sqrt n}$.
:::

::: answer chk:mle-computing
1. $S_n = \frac T\lambda - n$ and $\ell_n'' = -\frac{T}{\lambda^2}$, so Newton gives $\lambda_1 = 2\lambda_0 - \frac{n\lambda_0^2}{T}$, which is $\bar x$ only if $\lambda_0 = \bar x$. Scoring with $I_n = \frac n\lambda$ gives $\lambda_1 = \frac Tn = \bar x$ from any start.
2. Between the peaks $\ell$ is convex, with $\ell'' > 0$, and the Newton step $-\frac{S}{\ell''}$ then points downhill, towards a minimum. The scoring step $\frac{S}{I_n}$ has the sign of $S$, so it points uphill.
3. Each $r_i$ is close to 1, so $w_{k+1}$ is close to 1 whatever $w_k$ is.
:::

::: answer chk:mle-standard-errors
1. $I_4(\hat\lambda) = \frac{4}{1.5}$ and $J_4(\hat\lambda) = \frac{T}{\hat\lambda^2} = \frac{6}{2.25} = \frac{4}{1.5}$, so both give $\operatorname{se} = \sqrt{0.375} \approx 0.61$.
2. $I^{-1} = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$, so the asymptotic variance is 1. With $\theta_2$ known it is $\frac{1}{2}$.
3. For large $\sigma$ the term $-10\log\sigma$ falls slowly; for small $\sigma$ the term $-\frac{W}{2\sigma^2}$ falls fast. The curve is steeper on the left.
:::

## Exercises

::: solution exr:mle-three-models
1. $\hat p = \frac{7}{20} = 0.35$, with $\ell'' < 0$ as in @ex:mle-bernoulli.
2. $\ell_8(\lambda) = 16 \log\lambda - 8\lambda + c$, so $\hat\lambda = 2$, and $\ell_8'' = -\frac{16}{\lambda^2} < 0$.
3. The sum is 15, so $\ell_4(\lambda) = 4\log\lambda - 15\lambda$ and $\hat\lambda = \frac{4}{15} \approx 0.267$ per year, with $\ell_4'' = -\frac{4}{\lambda^2} < 0$.
:::

::: solution exr:mle-uniform-max
1. $M \le t$ exactly when every $X_i \le t$, so $P(M \le t) = (\frac t\theta)^n$. The density is $\frac{n t^{n-1}}{\theta^n}$, and $E M = \int_0^\theta \frac{n t^n}{\theta^n} \, dt = \frac{n}{n+1}\theta$.
2. By invariance, the MLE of $\frac\theta2$ is $\frac{4.7}{2} = 2.35$. The sample mean is $2.94$, which is the moment estimate of $\frac\theta2$.
3. It is biased, since $E M < \theta$. It is consistent: $P(M \le \theta - \varepsilon) = (1 - \frac\varepsilon\theta)^n \to 0$.
:::

::: solution exr:mle-bernoulli-information
1. See @ex:mle-information-examples.
2. $p(1-p)$ is largest at $p = \frac12$, so the information is smallest there, with the value 4.
3. The standard error is $\sqrt{\frac{p(1-p)}{n}} \le \frac{1}{2\sqrt n}$, which is at most $0.02$ when $n \ge 625$.
:::

::: solution exr:mle-normal-hessian
1. $\ell_n = -\frac n2 \log v - \frac{1}{2v}\sum_i (x_i - \mu)^2 + c$. The equations $\frac1v \sum_i (x_i - \mu) = 0$ and $-\frac{n}{2v} + \frac{1}{2v^2} \sum_i (x_i - \mu)^2 = 0$ give $\hat\mu = \bar x$ and $\hat v = \frac Wn$.
2. The second derivatives are $-\frac nv$, $-\frac{1}{v^2}\sum_i(x_i - \mu)$ and $\frac{n}{2v^2} - \frac{1}{v^3}\sum_i (x_i - \mu)^2$. At the MLE they are $-\frac{n}{\hat v}$, $0$ and $-\frac{n}{2\hat v^2}$. A diagonal matrix with negative entries is negative definite.
3. In $(\mu, \sigma)$ the Hessian at the MLE is diagonal with the entries $-\frac{n}{\hat\sigma^2}$ and $-\frac{2n}{\hat\sigma^2}$. Both are negative, as in @ex:mle-normal.
:::

::: solution exr:mle-function
1. $\hat\lambda = \frac{4}{15}$, so the MLE of the median is $3.75 \log 2 \approx 2.60$ years.
2. $P(X > 5) = e^{-5\lambda}$, with the MLE $e^{-5 \cdot 4/15} = e^{-4/3} \approx 0.264$.
3. With $g(\lambda) = e^{-5\lambda}$, $g'(\lambda) = -5e^{-5\lambda}$ and $I(\lambda) = \frac{1}{\lambda^2}$, the asymptotic variance of $\sqrt n(g(\hat\lambda) - g(\lambda))$ is $25\lambda^2 e^{-10\lambda}$. The plug-in standard error for $n = 4$ is about $0.18$.
:::

::: solution exr:mle-normal-information
1. The second derivative of $\log f$ in $\mu$ is $-\frac{1}{\sigma^2}$, so $I = \frac{1}{\sigma^2}$, and $\operatorname{Var}\bar X = \frac{\sigma^2}{n}$ is the bound.
2. $\log f = -\frac12 \log v - \frac{x^2}{2v} + c$ has the second derivative $\frac{1}{2v^2} - \frac{x^2}{v^3}$, with the mean $-\frac{1}{2v^2}$. So $I(v) = \frac{1}{2v^2}$. The MLE is $\hat v = \frac1n \sum_i X_i^2$, unbiased with the variance $\frac{2v^2}{n}$, which is the bound. It is efficient.
3. With $v = \sigma^2$, $\frac{dv}{d\sigma} = 2\sigma$, so $I(\sigma) = \frac{4\sigma^2}{2\sigma^4} = \frac{2}{\sigma^2}$.
:::

::: solution exr:mle-poisson-cr
1. $\frac\lambda n$ for $\lambda$, and $\frac{\lambda e^{-2\lambda}}{n}$ for $e^{-\lambda}$.
2. $E(1 - \frac1n)^T = e^{n\lambda(-1/n)} = e^{-\lambda}$.
3. $E(1 - \frac1n)^{2T} = e^{n\lambda((1 - 1/n)^2 - 1)} = e^{-2\lambda + \lambda/n}$, so the variance is $e^{-2\lambda}(e^{\lambda/n} - 1)$. Since $e^u - 1 > u$ for $u > 0$, it is above $e^{-2\lambda}\frac\lambda n$.
:::

::: solution exr:mle-kl-normal
1. $\log\frac{f_1}{f_2} = \log\frac{\sigma_2}{\sigma_1} - \frac{(x - \mu_1)^2}{2\sigma_1^2} + \frac{(x - \mu_2)^2}{2\sigma_2^2}$. Under $f_1$, $E(X - \mu_1)^2 = \sigma_1^2$ and $E(X - \mu_2)^2 = \sigma_1^2 + (\mu_1 - \mu_2)^2$. Take the mean.
2. $\frac{(\mu_1 - \mu_2)^2}{2\sigma^2}$.
3. $D(\mathcal N(0, 1) \,\|\, \mathcal N(0, 4)) = \log 2 + \frac18 - \frac12 \approx 0.318$, and in the other order $-\log 2 + 2 - \frac12 \approx 0.807$.
:::

::: solution exr:mle-hardy-weinberg
1. $\ell = (2n_1 + n_2)\log\theta + (n_2 + 2n_3)\log(1 - \theta) + c$, the log-likelihood of $2n_1 + n_2$ successes in $2n$ trials. So $\hat\theta = \frac{2n_1 + n_2}{2n}$.
2. One person gives the score $\frac{Y}{\theta} - \frac{2 - Y}{1 - \theta}$, where $Y$, the number of A genes, has the law $\operatorname{Bin}(2, \theta)$. Its variance is $\frac{2}{\theta(1 - \theta)}$.
3. $\hat\theta = \frac{596 + 489}{2000} = 0.5425$ and $\operatorname{se} = \sqrt{\frac{0.5425 \cdot 0.4575}{2000}} \approx 0.011$.
:::

::: solution exr:mle-gamma-compute
1. Newton's method on `GammaProfile` and scoring with the information $\psi'(a) - \frac1a$ take the same steps, since the curvature of the profile does not depend on the data beyond $a$. From the moment start, a handful of steps reach the tolerance $10^{-10}$.
2. With $\psi'(2.5) \approx 0.490$, the formula gives the variance $0.111$ for $n = 100$, a standard deviation of $0.33$. The simulated variance should be close to it, and a little larger, because $\hat a$ has a bias of order $\frac1n$.
3. The formula gives $\frac{2 \cdot 2.5 \cdot 3.5}{100} = 0.175$ for the moment estimator. The ratio $\frac{0.111}{0.175} \approx 0.63$ is the asymptotic efficiency of the moment estimator: it needs about $1.6$ times as many observations as the MLE for the same precision.
:::

::: solution exr:mle-biased-bound
1. In the proof of @thm:mle-cramer-rao, replace $g'(\theta)$ by $\frac{d}{d\theta} E_\theta T = g'(\theta) + b'(\theta)$, and $T - g(\theta)$ by $T - E_\theta T$.
2. $T$ has the bias $-\frac{\lambda}{n+1}$, so $g' + b' = \frac{n}{n+1}$, and the bound is $\frac{n\lambda}{(n+1)^2}$. The variance of $T$ is $\frac{n^2}{(n+1)^2} \cdot \frac\lambda n$, the same. Both are below $\frac\lambda n$.
3. The mean squared error is $\frac{n\lambda + \lambda^2}{(n+1)^2}$, which is below $\frac\lambda n$ when $n^2 + n\lambda < (n+1)^2$, that is $\lambda < 2 + \frac1n$. The bound $\frac\lambda n$ applies only to unbiased estimators.
:::

::: hint exr:mle-gibbs-discrete
1. Apply $\log u \le u - 1$ to $u = \frac{g(x)}{f(x)}$, multiply by $f(x)$ and add over the $x$ with $f(x) > 0$. 2. Fix $p$ and let $h(q) = D - 2(p - q)^2$. Then $h(p) = 0$ and $h'(q) = (q - p)\big(\frac{1}{q(1-q)} - 4\big)$, which has the sign of $q - p$ because $q(1 - q) \le \frac14$.
:::

::: solution exr:mle-exponential-asymptotic
1. $\sqrt n(\bar X_n - \frac1\lambda) \to \mathcal N(0, \frac{1}{\lambda^2})$, and $g(u) = \frac1u$ has $g'(\frac1\lambda)^2 = \lambda^4$, so the limit is $\mathcal N(0, \lambda^2)$. The theorem gives $\frac{1}{I(\lambda)} = \lambda^2$, the same.
2. For $G \sim \operatorname{Gamma}(n, \lambda)$, $E G^{-1} = \frac{\lambda}{n-1}$ and $E G^{-2} = \frac{\lambda^2}{(n-1)(n-2)}$, from the gamma integral. Multiply by $n$ and $n^2$, and subtract the square of the mean.
3. $E\frac{n-1}{G} = \lambda$ and $\operatorname{Var}\frac{n-1}{G} = \frac{\lambda^2}{n-2}$, above the bound $\frac{\lambda^2}{n}$. So it is not efficient, but $n$ times its variance tends to $\lambda^2$, so it is asymptotically efficient.
:::

::: solution exr:mle-cauchy-two
1. The score is $\frac{2(-a - \theta)}{1 + (a + \theta)^2} + \frac{2(a - \theta)}{1 + (a - \theta)^2}$. Setting it to 0 and expanding gives $2\theta(a^2 - 1 - \theta^2) = 0$.
2. The likelihood is symmetric about 0, so $\pm\sqrt{a^2 - 1}$ have the same value. At $\theta = 0$ the second derivative of $\ell$ is $\frac{4(a^2 - 1)}{(1 + a^2)^2} > 0$, a local minimum. The likelihood tends to 0 as $|\theta| \to \infty$, so the two other roots are the global maxima.
3. For $a \le 1$ the only root is 0, and it is the unique MLE.
:::

::: solution exr:mle-laplace-median
1. $\ell_n(\theta) = -\sum_i |x_i - \theta| + c$. The slope of $\sum_i |x_i - \theta|$ is the number of $x_i$ below $\theta$ minus the number above, so the sum is smallest at a median. For odd $n$ the median is one point.
2. $E\operatorname{sign}(X - \theta) = P(X > \theta) - P(X < \theta) = 0$, and $\operatorname{sign}^2 = 1$ with probability 1, so $I = 1$.
3. $f(\theta) = \frac12$ gives $\frac{1}{4f(\theta)^2} = 1 = \frac{1}{I}$. The theorem fails because $\log f$ has no derivative at $x = \theta$.
:::

::: solution exr:mle-fisher-likelihood
1. $\int_0^1 p^7(1-p)^{13} \, dp = \frac{7! \, 13!}{21!}$, and $\binom{20}{7}\frac{7! \, 13!}{21!} = \frac{20!}{21!} = \frac{1}{21}$.
2. The posterior density is a constant times the likelihood, so its mode is $\hat p = 0.35$.
3. The MLE of $\phi$ is $\log\frac{0.35}{0.65} \approx -0.619$ by invariance. With $p = \frac{e^\phi}{1 + e^\phi}$ and $\frac{dp}{d\phi} = p(1-p)$, the density of $\phi$ is proportional to $p^8(1-p)^{14}$. Its mode is at $p = \frac{8}{22}$, that is $\phi = \log\frac{8}{14} \approx -0.560$. A density changes with the parameter; a likelihood does not.
:::

::: solution exr:mle-rao-cramer
1. $\operatorname{Cov}(T, S_{n,j}) = \frac{\partial}{\partial\theta_j} E_\theta T = u_j$, as in the proof for one parameter. Take the linear combination.
2. Cauchy-Schwarz gives $(c \cdot u)^2 \le \operatorname{Var} T \operatorname{Var}(c \cdot S_n) = \operatorname{Var} T \; c^\top I_n c$. Choose $c = I_n^{-1} u$: then $c \cdot u = c^\top I_n c = u^\top I_n^{-1} u$.
3. $I_n = n \operatorname{diag}(\frac{1}{\sigma^2}, \frac{1}{2\sigma^4})$, so the bounds are $\frac{\sigma^2}{n}$ for $\mu$ and $\frac{2\sigma^4}{n}$ for $\sigma^2$. $\bar X$ reaches its bound. $S^2$ has the variance $\frac{2\sigma^4}{n-1}$ and does not, although it is the minimum variance unbiased estimator.
:::
