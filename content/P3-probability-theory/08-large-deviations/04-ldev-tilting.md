---
title: Exponential tilting
---

A rare event under one law can be a typical event under another. This section changes the law of each term so that the rare mean becomes the expected mean, and keeps track of the price with a density. It is the tilt of @eq:pexp-tilt, applied to each term of a sum.

## A coin that makes the rare event typical

For a fair coin, $600$ heads in $1000$ tosses is rare. For a coin with the head probability $0.6$ it is typical: the Go program gives $\mathbb{P}(S_{100} \ge 60) = 0.54329$ and $\mathbb{P}(S_{1000} \ge 600) = 0.51373$ for that coin. Compare the two coins on one toss with the result $h \in \{0, 1\}$:
$$ \frac{0.6^h \, 0.4^{1 - h}}{0.5} = \frac{e^{\theta h}}{M(\theta)} , \qquad \theta = \log 1.5 = 0.405465 , \quad M(\theta) = \frac{1 + e^\theta}{2} = 1.25 . $$
Indeed $e^\theta / M(\theta) = 1.2$ and $1/M(\theta) = 0.8$. So the biased coin is the fair coin with the density $e^{\theta h - \Lambda(\theta)}$, where $\Lambda(\theta) = \log 1.25$. For $n$ independent tosses the densities multiply, and the biased coin has the density $e^{\theta S_n - n\Lambda(\theta)}$ on the sequences of length $n$.

Write $\mathbb{P}_\theta$ for the biased coin and $W = e^{-\theta S_n + n\Lambda(\theta)}$ for the inverse density. Then
$$ \mathbb{P}(S_n \ge 0.6 n) = \mathbb{E}_\theta\big[ W \, \mathbf{1}\{S_n \ge 0.6n\} \big] . $$ {#eq:ldev-coin-tilt}
On the event, $S_n \ge 0.6n$ and $\theta > 0$, so $W \le e^{-n(0.6\theta - \Lambda(\theta))} = e^{-n I(0.6)}$, since $\theta = \log 1.5$ is the maximizing point of @ex:lln-chernoff-coin. This gives the Chernoff bound again. The lower bound of @sec:ldev-cramer comes from the same formula: under $\mathbb{P}_\theta$ the event has a probability near $\frac12$, and $W$ is not much smaller than $e^{-nI(0.6)}$ on a part of it.

## Tilted laws

::: definition def:ldev-tilted (Tilted law)
Let $X$ have the law $\mu$ and the cumulant generating function $\Lambda$, and let $\theta \in D_\Lambda$. The **tilted law** of $\mu$ with the parameter $\theta$ is
$$ \mu_\theta(dy) = e^{\theta y - \Lambda(\theta)} \, \mu(dy) . $$
The passage from $\mu$ to $\mu_\theta$ is called **exponential tilting**.
:::

::: lean def:ldev-tilted
:::

The density $e^{\theta y - \Lambda(\theta)}$ is positive and has the integral $\mathbb{E}[e^{\theta X}] e^{-\Lambda(\theta)} = 1$, so $\mu_\theta$ is a probability. It is the law of $X$ under the change of probability with the density $Z_\theta = e^{\theta X}/M(\theta)$ of @eq:pexp-tilt, by part 3 of @prop:pexp-change-law. For $\theta > 0$ it moves mass to the right, and for $\theta < 0$ to the left.

::: proposition prop:ldev-tilted-mean (The tilted law and its mean)
Let $\theta$ be an interior point of $D_\Lambda$.

1. $\mu_\theta$ has the cumulant generating function $t \mapsto \Lambda(\theta + t) - \Lambda(\theta)$, the mean $\Lambda'(\theta)$ and the variance $\Lambda''(\theta)$.
2. Let $X_1, \ldots, X_n$ be i.i.d. with the law $\mu$ under $\mathbb{P}$, and let $\mathbb{P}_\theta$ have the density $e^{\theta S_n - n\Lambda(\theta)}$ with respect to $\mathbb{P}$. Under $\mathbb{P}_\theta$, the variables $X_1, \ldots, X_n$ are i.i.d. with the law $\mu_\theta$.
3. For each event $A$ that depends only on $X_1, \ldots, X_n$, $\mathbb{P}(A) = \mathbb{E}_\theta\big[ e^{-\theta S_n + n\Lambda(\theta)} \mathbf{1}_A \big]$.
4. If $X$ is not constant almost surely, then $\Lambda'' > 0$ on the interior of $D_\Lambda$, and $\Lambda'$ is strictly increasing there.
:::

::: proof
1. $\int e^{ty} e^{\theta y - \Lambda(\theta)} \, \mu(dy) = e^{\Lambda(\theta + t) - \Lambda(\theta)}$, which is finite for $t$ near $0$. By part 3 of @prop:ldev-convex applied to $\mu_\theta$, the mean and the variance are the first two derivatives at $t = 0$, that is $\Lambda'(\theta)$ and $\Lambda''(\theta)$.
2. The density is a product: $e^{\theta S_n - n\Lambda(\theta)} = \prod_{i=1}^n e^{\theta X_i - \Lambda(\theta)}$. For Borel sets $B_1, \ldots, B_n$, independence under $\mathbb{P}$ (@thm:expectation-product-independent) gives
$$ \mathbb{P}_\theta(X_1 \in B_1, \ldots, X_n \in B_n) = \prod_{i=1}^n \mathbb{E}\big[ e^{\theta X_i - \Lambda(\theta)} \mathbf{1}_{B_i}(X_i) \big] = \prod_{i=1}^n \mu_\theta(B_i) . $$
The products of Borel sets determine the joint law, so the joint law under $\mathbb{P}_\theta$ is the product of $n$ copies of $\mu_\theta$.
3. The density is positive, so by part 2 of @prop:pexp-change-law, $\mathbb{P}$ has the density $e^{-\theta S_n + n\Lambda(\theta)}$ with respect to $\mathbb{P}_\theta$.
4. $\mu_\theta$ and $\mu$ have the same null sets, since the density is positive. So $\mu_\theta$ is a point mass only if $\mu$ is one, and otherwise its variance $\Lambda''(\theta)$ is positive.
:::

::: lean prop:ldev-tilted-mean
:::

So the tilt with $\Lambda'(\theta) = x$ makes $x$ the mean, and the sample mean concentrates at $x$ under $\mathbb{P}_\theta$ by the law of large numbers. By part 4, there is at most one such $\theta$. The tilted laws of the four laws of @prop:ldev-rate-table are again in the same families:

| law $\mu$ | tilted law $\mu_\theta$ | mean $\Lambda'(\theta)$ |
| --- | --- | --- |
| Bernoulli, $p$ | Bernoulli, $pe^\theta / (1 - p + pe^\theta)$ | $pe^\theta / (1 - p + pe^\theta)$ |
| Poisson, $\lambda$ | Poisson, $\lambda e^\theta$ | $\lambda e^\theta$ |
| normal, $(m, \sigma^2)$ | normal, $(m + \sigma^2\theta, \sigma^2)$ | $m + \sigma^2\theta$ |
| exponential, $\lambda$ | exponential, $\lambda - \theta$, for $\theta < \lambda$ | $1/(\lambda - \theta)$ |

For the normal law, $e^{\theta y - m\theta - \sigma^2\theta^2/2} e^{-(y - m)^2/(2\sigma^2)} = e^{-(y - m - \sigma^2\theta)^2/(2\sigma^2)}$, which shows the shift of the mean. The others are similar, and @exr:ldev-poisson-tilt asks for the Poisson case.

A die has no such family. Its tilted law has the masses $e^{\theta k}/\sum_{j=1}^6 e^{\theta j}$, and the mean $4$ needs $\theta = 0.174629$, from the Go function `Gibbs`. The masses are then $0.1031$, $0.1227$, $0.1461$, $0.1740$, $0.2072$ and $0.2468$, as in panel (a) of @fig:ldev-tilting.

::: figure fig:ldev-tilting {fig=p3-ldev-tilting width=1.0 panels=2}
Exponential tilting. (a) The fair die (outlined bars) and its tilted law with the mean $4$ (shaded bars), with the masses $e^{\theta k}/\sum_j e^{\theta j}$ for $\theta = 0.1746$. (b) The law of the number $S_{100}$ of heads for the fair coin (dots) and for its tilt with the head probability $0.6$ (circles). The event $S_{100} \ge 60$, at or right of the dashed line, has the probability $0.028$ under the first law and $0.543$ under the second.
:::

## A tilted simulation

Formula @eq:ldev-coin-tilt gives a way to simulate a rare event. Toss the biased coin $n$ times, and record $W \mathbf{1}\{S_n \ge 0.6n\}$. The mean of these records over many runs estimates $\mathbb{P}(S_n \ge 0.6n)$ under the fair coin, since the expectation of each record is that probability. The plain method tosses the fair coin and counts the runs with $S_n \ge 0.6n$.

::: algorithm alg:ldev-tilted (A rare tail by the tilted law) {lean="none: checked by the Go tests"}
```go file=examples/P3/largedev/largedev.go region=tilted
// TiltedCoinTail estimates P(S_n >= x n) for a coin with success probability
// p < x by importance sampling. It tosses a coin with success probability x,
// the tilted law with theta = log(x(1-p)/(p(1-x))), and weights each hit by
// the likelihood ratio exp(-theta S + n cgf(theta)). It returns the estimate
// and its relative standard error.
func TiltedCoinTail(rng *rand.Rand, n int, x, p float64, samples int) (float64, float64) {
    k := Threshold(n, x)
    theta := math.Log(x * (1 - p) / (p * (1 - x)))
    lam := math.Log(1 - p + p*math.Exp(theta))
    sum, sum2 := 0.0, 0.0
    for s := 0; s < samples; s++ {
        h := heads(rng, n, x)
        if h >= k {
            w := math.Exp(-theta*float64(h) + float64(n)*lam)
            sum += w
            sum2 += w * w
        }
    }
    m := sum / float64(samples)
    v := sum2/float64(samples) - m*m
    return m, math.Sqrt(v/float64(samples)) / m
}

```
:::

With $10^4$ runs for each method and the seed $n$, the Go program gives:

| $n$ | exact | plain | relative error | tilted | relative error |
| --- | --- | --- | --- | --- | --- |
| $100$ | $0.028444$ | $0.0275$ | $0.060$ | $0.0281$ | $0.015$ |
| $500$ | $4.4700 \times 10^{-6}$ | $0$ | (no hit) | $4.5779 \times 10^{-6}$ | $0.022$ |
| $1000$ | $1.3642 \times 10^{-10}$ | $0$ | (no hit) | $1.3758 \times 10^{-10}$ | $0.026$ |

The relative error is the estimated standard deviation of the mean, divided by the mean. The plain method needs about $1/p$ runs for one hit, which is $7 \times 10^9$ runs for $n = 1000$. The tilted method has an error of a few percent with $10^4$ runs for each $n$. @sec:ldev-uses explains why the error stays small as $n$ grows.

::: check chk:ldev-tilting
1. Find the tilted law of the exponential law with the rate $1$ that has the mean $2$, and the corresponding $\theta$.
2. Show that the tilted law of $\mu_\theta$ with the parameter $t$ is $\mu_{\theta + t}$.
3. In @eq:ldev-coin-tilt, what is $W$ when $S_n = 0.6n$ exactly? Compute it for $n = 100$.
:::
