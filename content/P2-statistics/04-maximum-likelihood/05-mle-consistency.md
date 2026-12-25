---
title: Consistency
---

Why should the maximum of the likelihood be near the true parameter? The log-likelihood is a sum of $n$ independent terms. Divided by $n$, it converges by the law of large numbers to a mean that depends on $\theta$. This section shows that the limit is largest at the true value $\theta_0$, and that the maximum of $\ell_n$ follows the maximum of the limit. The tool is a measure of the distance between two laws.

## The Kullback-Leibler divergence

::: definition def:mle-kl (Kullback-Leibler divergence)
Let $f$ and $g$ be two densities, or two mass functions, on the same space. The **Kullback-Leibler divergence** of $g$ from $f$ is
$$ D(f \,\|\, g) = E_f \Big[ \ln \frac{f(X)}{g(X)} \Big] = \int f(x) \ln \frac{f(x)}{g(x)} \, dx , $$
where $X$ has the law $f$, the integral runs over the set where $f > 0$, and $D(f \,\|\, g) = \infty$ when $g = 0$ on a set of positive $f$-probability.
:::

::: lean def:mle-kl
:::

The divergence is not a distance in the sense of geometry. In general $D(f \,\|\, g) \neq D(g \,\|\, f)$, and it fails the triangle inequality. Solomon Kullback and Richard Leibler studied it in 1951, in a paper titled "On information and sufficiency" [@kullback1951]. Its first property is the one we need.

::: theorem thm:mle-gibbs (Gibbs' inequality)
For any two densities or mass functions $f$ and $g$, $D(f \,\|\, g) \ge 0$, with equality if and only if $g = f$ almost everywhere on the set where $f > 0$.
:::

::: proof
If $D(f \,\|\, g) = \infty$, there is nothing to prove. Otherwise $g > 0$ with $f$-probability 1, and $Y = \frac{g(X)}{f(X)}$ is a positive random variable with
$$ E_f Y = \int_{\{f > 0\}} f(x) \frac{g(x)}{f(x)} \, dx = \int_{\{f > 0\}} g(x) \, dx \le 1 . $$
The logarithm is concave, so Jensen's inequality (@thm:jensen) gives
$$ -D(f \,\|\, g) = E_f \ln Y \le \ln E_f Y \le \ln 1 = 0 . $$
The logarithm is strictly concave, so the first inequality is an equality only when $Y$ is constant, $Y = c$ with probability 1. The second is an equality only when $E_f Y = 1$, which forces $c = 1$. So $D = 0$ implies $g = f$ where $f > 0$, except on a set of $f$-probability 0. The converse is clear.
:::

::: lean thm:mle-gibbs
:::

::: example ex:mle-kl-exponential
Let $f$ be the exponential density with the rate 1 and $g$ the one with the rate $\lambda$. Then $\ln \frac{f(x)}{g(x)} = -x - \ln\lambda + \lambda x$, and with $E_f X = 1$,
$$ D(f \,\|\, g) = \lambda - 1 - \ln\lambda . $$
This is 0 at $\lambda = 1$ and positive elsewhere, since $\ln \lambda < \lambda - 1$ for $\lambda \neq 1$. In the other order, $D(g \,\|\, f) = \frac1\lambda - 1 + \ln\lambda$, which differs: at $\lambda = 2$ the two values are $0.31$ and $0.19$.
:::

## Why the likelihood points to the truth

Let $X_1, X_2, \dots$ be i.i.d. with the density $f(\cdot\,; \theta_0)$, and put
$$ M(\theta) = E_{\theta_0} \ln f(X; \theta) . $$
If $E_{\theta_0} |\ln f(X; \theta)| < \infty$, the strong law (@thm:strong-law) gives $\frac1n \ell_n(\theta) \to M(\theta)$ with probability 1, for each fixed $\theta$. The difference $M(\theta_0) - M(\theta)$ is exactly $D(f_{\theta_0} \,\|\, f_\theta)$, where $f_\theta = f(\cdot\,; \theta)$. By @thm:mle-gibbs it is positive when $f_\theta \neq f_{\theta_0}$, which holds for every $\theta \neq \theta_0$ when the model is [[identifiable-model|identifiable]] (@def:pest-identifiable). So the limit $M$ has its unique maximum at the true value.

@fig:mle-kl shows this for the exponential model. For one sample, $\frac1n \ell_n(\lambda) = \ln\lambda - \lambda \bar x$, with its peak at $\frac{1}{\bar x}$. The two simulated samples have $\bar x = 0.8355$ and $\bar x = 1.0377$, so the peaks are at $1.197$ and $0.964$. As $n$ grows, the random curve approaches $M$, and its peak approaches the peak of $M$. Maximizing the likelihood is, in the limit, minimizing the divergence from the true law.

::: figure fig:mle-kl {fig=p2-mle-kl width=1}
Exponential samples with the true rate 1. The solid curve is the limit $M(\lambda) = \ln\lambda - \lambda$, largest at 1; its drop from the top is the divergence $\lambda - 1 - \ln\lambda$. The other curves are $\frac1n \ell_n(\lambda)$ for simulated samples of size 10 and 100, with peaks at $1.20$ and $0.96$.
:::

## Two consistency theorems

For a finite parameter space the argument is short.

::: proposition prop:mle-consistency-finite (Consistency for a finite parameter space)
Let $\Theta = \{\theta_0, \theta_1, \dots, \theta_k\}$ be finite, let the model be identifiable, and let $E_{\theta_0} |\ln f(X; \theta_j)| < \infty$ for each $j$. Then, with probability 1 under $P_{\theta_0}$, the MLE is unique and equal to $\theta_0$ for all large $n$.
:::

::: proof
For each $j \ge 1$, the strong law gives $\frac1n \big(\ell_n(\theta_j) - \ell_n(\theta_0)\big) \to M(\theta_j) - M(\theta_0) = -D(f_{\theta_0} \,\|\, f_{\theta_j})$ with probability 1. The limit is negative by @thm:mle-gibbs and identifiability. So for each $j$ there is a random $N_j$, finite with probability 1, with $\ell_n(\theta_j) < \ell_n(\theta_0)$ for all $n \ge N_j$. For $n \ge \max_j N_j$, the value $\theta_0$ is the unique maximum.
:::

::: lean prop:mle-consistency-finite
:::

For an interval of parameters, the convergence at each fixed $\theta$ is not enough by itself: the random curves could have a high spike far from $\theta_0$. Concavity rules this out, and it holds in many models, such as the Bernoulli, Poisson and exponential models, and every exponential family in its natural parameter (@prop:mle-expfam).

::: theorem thm:mle-consistency (Consistency of the MLE)
Let $\Theta$ be an open interval, let the model be identifiable with $f(x; \theta) > 0$ for all $x$ and $\theta$, and let $E_{\theta_0} |\ln f(X; \theta)| < \infty$ for every $\theta \in \Theta$. Assume that $\theta \mapsto \ell_n(\theta)$ is concave for every sample. Let $\hat\theta_n$ be an MLE when one exists, and any point of $\Theta$ otherwise. Then $\hat\theta_n \to \theta_0$ in probability under $P_{\theta_0}$, so the MLE is a [[consistent-estimator|consistent estimator]].
:::

::: proof
Fix $\varepsilon > 0$ with $\theta_0 \pm \varepsilon \in \Theta$. By the weak law (@thm:weak-law), $\frac1n \ell_n(\theta) \to M(\theta)$ in probability at the three points $\theta_0 - \varepsilon$, $\theta_0$ and $\theta_0 + \varepsilon$. Since $M(\theta_0) > M(\theta_0 \pm \varepsilon)$, the event
$$ A_n = \{ \ell_n(\theta_0) > \ell_n(\theta_0 - \varepsilon) \text{ and } \ell_n(\theta_0) > \ell_n(\theta_0 + \varepsilon) \} $$
has $P_{\theta_0}(A_n) \to 1$. On $A_n$, take any $\theta > \theta_0 + \varepsilon$. Write $\theta_0 + \varepsilon = t\theta_0 + (1 - t)\theta$ with $0 < t < 1$. Concavity gives $\ell_n(\theta_0 + \varepsilon) \ge t\,\ell_n(\theta_0) + (1-t)\,\ell_n(\theta)$. If $\ell_n(\theta) \ge \ell_n(\theta_0 + \varepsilon)$, this would give $\ell_n(\theta_0 + \varepsilon) \ge \ell_n(\theta_0)$, which is false on $A_n$. So $\ell_n(\theta) < \ell_n(\theta_0 + \varepsilon) < \ell_n(\theta_0)$. The same holds for $\theta < \theta_0 - \varepsilon$. A concave function on an open interval is continuous, so $\ell_n$ has a maximum on $[\theta_0 - \varepsilon, \theta_0 + \varepsilon]$. That maximum lies inside the interval, so it is a local maximum, and for a concave function it is global. Hence on $A_n$ an MLE exists and every MLE lies in $(\theta_0 - \varepsilon, \theta_0 + \varepsilon)$, and $P_{\theta_0}(|\hat\theta_n - \theta_0| < \varepsilon) \ge P_{\theta_0}(A_n) \to 1$.
:::

::: lean thm:mle-consistency
:::

Without concavity, consistency needs control of $\ell_n$ over the whole parameter space at once. Abraham Wald proved the consistency of the MLE in 1949 under general conditions of this kind [@wald1949]. Van der Vaart's book gives general versions with complete proofs [@vandervaart1998].

::: pitfall pit:mle-consistency-model (Consistent for what?)
All these results assume that the data come from the model. If they do not, the MLE still converges in many cases, but to the parameter $\theta^*$ that minimizes $D(f_{\text{true}} \,\|\, f_\theta)$, the member of the model closest to the truth in the sense of the divergence. Fit an exponential law to data from a gamma law with the mean 2, and $\hat\lambda = \frac1{\bar X}$ converges to $\frac12$. The fitted law has the right mean and the wrong shape, and the probabilities computed from it can be far off in the tails.
:::

::: check chk:mle-consistency
1. Compute $D(f \,\|\, g)$ for $f = \operatorname{Bernoulli}(\frac12)$ and $g = \operatorname{Bernoulli}(\frac14)$, and in the other order.
2. In @prop:mle-consistency-finite, why is the condition of identifiability needed?
3. Is the log-likelihood of a sample from $\mathcal N(\mu, 1)$ concave in $\mu$?
:::
