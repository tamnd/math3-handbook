---
title: Changing the probability
---

A density on the sample space turns one probability into another one. The simplest case turns a fair coin into a biased coin, and a simulation of fair tosses then computes means for the biased coin.

::: example ex:pexp-reweight-coin (A biased coin from fair tosses)
Toss a fair coin $10$ times and let $H$ be the number of heads. Give the outcome the weight
$$ Z = (2p)^H \, \big(2(1 - p)\big)^{10 - H} , \qquad p = 0.7 . $$
Each sequence with $H$ heads has the probability $2^{-10}$, and $2^{-10} Z = p^H (1 - p)^{10 - H}$, which is its probability for a coin with $\mathbb{P}(\text{head}) = p$. So the weighted mean of a function of the tosses is its mean for the biased coin. The program draws $200\,000$ runs of $10$ fair tosses with seed $5$ and takes the weighted mean of $H$:

```go file=examples/P3/integrability/integrability.go region=tilt
for range m {
    h := 0
    for range n {
        h += int(rng.Uint64() >> 63)
    }
    z := math.Pow(2*p, float64(h)) * math.Pow(2*(1-p), float64(n-h))
    mean += f(h) * z
    avgZ += z
}
return mean / float64(m), avgZ / float64(m)
```

It gives $7.0586$, and the exact mean for the biased coin is $10 \cdot 0.7 = 7$. The average weight is $1.0062$, near its exact mean $1$. The standard error of the weighted mean is about $0.037$. A direct simulation of the biased coin has the standard error $0.003$, because in the weighted mean a few runs with many heads carry large weights.
:::

## Probabilities with a density

::: definition def:pexp-change-measure (Change of probability)
Let $Z \ge 0$ be a random variable on $(\Omega, \mathcal{F}, \mathbb{P})$ with $\mathbb{E}[Z] = 1$. The probability $\mathbb{Q}$ with the density $Z$ is
$$ \mathbb{Q}(A) = \mathbb{E}\big[Z \mathbf{1}_A\big] , \qquad A \in \mathcal{F} . $$
We write $Z = d\mathbb{Q}/d\mathbb{P}$, and $\mathbb{E}_\mathbb{Q}$ for the expectation under $\mathbb{Q}$. The passage from $\mathbb{P}$ to $\mathbb{Q}$ is a **change of probability**.
:::

$\mathbb{Q}$ is a probability: $\mathbb{Q}(\Omega) = \mathbb{E}[Z] = 1$, and countable additivity follows from monotone convergence for series. This is the measure with density of N6 (@prop:mct-density-measure) on a probability space. It has the property that $\mathbb{P}(A) = 0$ implies $\mathbb{Q}(A) = 0$. The theorem of Radon and Nikodym (N6, @thm:radn-radon-nikodym) gives the converse: each probability $\mathbb{Q}$ on $\mathcal{F}$ with this property has a density $Z$, unique almost surely.

::: proposition prop:pexp-change-law (Means under a change of probability)
Let $\mathbb{Q}$ have the density $Z$ with respect to $\mathbb{P}$.

1. For each random variable $Y \ge 0$, $\mathbb{E}_\mathbb{Q}[Y] = \mathbb{E}[YZ]$. A random variable $Y$ is $\mathbb{Q}$-integrable if and only if $YZ$ is $\mathbb{P}$-integrable, and then the same formula holds.
2. If $Z > 0$ almost surely, then $\mathbb{P}$ has the density $1/Z$ with respect to $\mathbb{Q}$.
3. If $X$ is a random variable, its law under $\mathbb{Q}$ is $\mu_X^\mathbb{Q}(B) = \mathbb{E}[Z \mathbf{1}\{X \in B\}]$. If $Z = h(X)$ for a measurable $h \ge 0$, then $\mu_X^\mathbb{Q}$ has the density $h$ with respect to the law $\mu_X$ of $X$ under $\mathbb{P}$.
:::

::: proof
1. For $Y = \mathbf{1}_A$ the formula is the definition of $\mathbb{Q}$. It extends to simple $Y \ge 0$ by linearity, and to each $Y \ge 0$ by the standard machine: take simple $0 \le Y_k \uparrow Y$, and use monotone convergence under $\mathbb{Q}$ and under $\mathbb{P}$, since $Y_k Z \uparrow YZ$. The integrable case follows with $Y^+$ and $Y^-$.

2. By part 1 with $Y = \mathbf{1}_A / Z$, which is defined almost surely, $\mathbb{E}_\mathbb{Q}[\mathbf{1}_A / Z] = \mathbb{E}[\mathbf{1}_A \mathbf{1}\{Z > 0\}] = \mathbb{P}(A)$.

3. The first formula is part 1 with $Y = \mathbf{1}\{X \in B\}$. If $Z = h(X)$, then $\mathbb{E}[h(X) \mathbf{1}\{X \in B\}] = \int_B h \, d\mu_X$ by @thm:pexp-change-variables.
:::

In @ex:pexp-reweight-coin the density is $Z = h(H)$ with $h(k) = (2p)^k (2(1 - p))^{10 - k}$. By part 3 the law of $H$ under $\mathbb{Q}$ has the weights $h(k) \binom{10}{k} 2^{-10} = \binom{10}{k} p^k (1 - p)^{10 - k}$, the binomial law with the parameter $p$. @fig:pexp-tilt shows the density and the two laws.

::: figure fig:pexp-tilt {fig=p3-pexp-tilt width=1.0 panels=2}
A fair coin reweighted into a coin with $\mathbb{P}(\text{head}) = 0.7$, for ten tosses. (a) The density $Z$ against the number $H$ of heads, on a logarithmic scale: it is below the dashed level $1$ for $H \le 6$ and above it for $H \ge 7$. (b) The law of $H$ under $\mathbb{P}$, binomial with $p = \frac12$, and under $\mathbb{Q}$, binomial with $p = 0.7$. Each bar of the second law is the bar of the first one times $Z$.
:::

## Exponential tilting

The density in @ex:pexp-reweight-coin has a special form. With $\theta = \log\frac{p}{1 - p}$, it is $Z = e^{\theta H} / \mathbb{E}[e^{\theta H}]$, since $\mathbb{E}[e^{\theta H}] = \big(\frac{1 + e^\theta}{2}\big)^{10}$. In general, let $X$ be a random variable with a finite moment generating function $M(\theta) = \mathbb{E}[e^{\theta X}]$ near some $\theta$. The exponential tilt of $\mathbb{P}$ by $X$ is the change of probability with the density
$$ Z_\theta = \frac{e^{\theta X}}{M(\theta)} . $$ {#eq:pexp-tilt}
By part 1 of @prop:pexp-change-law, the mean of $X$ under the tilted probability is $\mathbb{E}[X e^{\theta X}] / M(\theta) = M'(\theta)/M(\theta)$, where the derivative under the integral is allowed by dominated convergence near an interior point. So the tilt moves the mean of $X$ to a chosen value. Chapter 8 uses this idea to prove Cramér's theorem: it tilts so that a rare value of a sample mean becomes the typical value, and pays for this with the density.

::: pitfall pit:pexp-singular-sequences (No density for the infinite sequence)
For $n$ tosses the density is $Z_n = (2p)^{H_n} (2(1 - p))^{n - H_n}$, and it is a density for each $n$. For the infinite sequence of tosses there is no density. By the strong law, $H_n/n \to \frac12$ almost surely under $\mathbb{P}$ and $H_n/n \to p$ almost surely under $\mathbb{Q}$, so the event $\{H_n/n \to p\}$ has the probability $0$ under $\mathbb{P}$ and $1$ under $\mathbb{Q}$. The two laws are mutually singular. The weights show this in a simulation: $\mathbb{E}[Z_n^2] = 1.16^n$, which is $4.41$ for $n = 10$ and about $2.8 \times 10^6$ for $n = 100$, so the weighted mean becomes useless for long runs.
:::

::: check chk:pexp-change-measure
1. Let $\mathbb{P}$ be uniform on $\{1, \ldots, 6\}$ and $Z(k) = k/3.5$. Find $\mathbb{Q}(\{6\})$ and $\mathbb{E}_\mathbb{Q}[X]$, where $X(k) = k$.
2. Let $X$ be standard normal under $\mathbb{P}$ and $Z = e^{\theta X - \theta^2/2}$. Find the law of $X$ under $\mathbb{Q}$.
3. Why must $\mathbb{E}[Z] = 1$ in @def:pexp-change-measure?
:::
