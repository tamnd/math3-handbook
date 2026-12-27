---
title: "Link: the likelihood of a drift"
---

This section reads Girsanov's theorem as a statement of P2 Statistics. Nothing later depends on it.

## A likelihood on the space of paths {#sec:girs-likelihood link=P2}

Suppose a path $X_t = \theta t + B_t$ is seen on $[0, T]$, with an unknown drift $\theta \in \mathbb{R}$. Let $\mathbb{P}_\theta$ be its law on $C[0, T]$. There is no Lebesgue measure on the space of paths, so the likelihood of @def:mle-likelihood needs another reference measure. Take $\mathbb{P}_0$, Wiener measure. By @ex:girs-constant-drift,
$$ \frac{d\mathbb{P}_\theta}{d\mathbb{P}_0}(X) = \exp\Big( \theta X_T - \frac{\theta^2 T}{2} \Big) , $$ {#eq:girs-likelihood}
and this is the likelihood of $\theta$. It depends on the path only through $X_T$, so the end value is a sufficient statistic: given $X_T$, the path is a Brownian bridge whose law does not involve $\theta$.

The log-likelihood $\theta X_T - \theta^2 T/2$ is a parabola in $\theta$ with its maximum at
$$ \hat\theta = \frac{X_T}{T} , $$ {#eq:girs-mle}
the maximum likelihood estimator of @def:mle-mle. Under $\mathbb{P}_\theta$ it equals $\theta + B_T/T$, normal with mean $\theta$ and variance $1/T$ (@exr:girs-mle). The score is $X_T - \theta T$, with variance $T$, so the Fisher information of the path is $T$ (@def:mle-fisher-information). The Cramér-Rao bound $1/T$ of @thm:mle-cramer-rao is attained. @fig:girs-likelihood shows the log-likelihood for one path.

::: figure fig:girs-likelihood {fig=p6-girs-likelihood width=0.95}
(a) One path of $X_t = 0.5 t + B_t$ on $[0, 10]$. (b) Its log-likelihood $\theta X_{10} - 5 \theta^2$ as a function of $\theta$, with the maximum at $\hat\theta = X_{10}/10$ (dot) and the true drift $0.5$ (dashed line).
:::

The function `DriftEstimates` of `examples/P6/girsanov` draws $10000$ values of $\hat\theta$ for $\theta = 0.5$ and three lengths of observation, with the seed $76$.

| $T$ | mean of $\hat\theta$ | variance of $\hat\theta$ | $1/T$ |
|---|---|---|---|
| $1$ | $0.5086$ | $1.0109$ | $1$ |
| $10$ | $0.5027$ | $0.1011$ | $0.1$ |
| $100$ | $0.5009$ | $0.0101$ | $0.01$ |

The three rows rescale the same $10000$ standard normal draws by $1/\sqrt T$, so they show how the error scales with $T$, and they are not three independent checks.

Only the length $T$ helps. Watching the same interval more finely adds nothing, since $X_T$ is all the likelihood uses. The variance of the noise behaves in the opposite way. If $X = \theta t + \sigma B$, the laws for two values of $\sigma$ are singular, as for $B$ and $2B$ in Section 7.3. The sums of squared increments along a fine grid give $\sigma^2 T$ without error. So on a finite interval the diffusion coefficient is known exactly from one path, while the drift is known only up to an error of order $T^{-1/2}$.

The Kullback-Leibler divergence of @def:mle-kl between two drifts is the mean of the log-likelihood ratio,
$$ \mathbb{E}_\theta \log \frac{d\mathbb{P}_\theta}{d\mathbb{P}_{\theta'}} = (\theta - \theta') \, \mathbb{E}_\theta X_T - \frac{(\theta^2 - \theta'^2) T}{2} = \frac{(\theta - \theta')^2 T}{2} . $$
For a general shift $h$ of the Cameron-Martin space the divergence is $\frac12 \int_0^1 h'(s)^2 \, ds$ (@exr:girs-entropy). The same likelihood ratio, with a drift that depends on the state, is the starting point of statistics for diffusions [@kutoyants2004].
