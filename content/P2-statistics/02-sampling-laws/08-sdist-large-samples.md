---
title: Large samples
---

The exact laws of the previous sections need normal data. Real data are often skewed or have heavy tails, and then the studentized mean does not have the $t$ law. For a large sample the central limit theorem helps: $\frac{\sqrt n(\overline{X} - \mu)}{\sigma}$ is close to $\mathcal{N}(0, 1)$ for any law with a finite variance. But $\sigma$ is unknown, and we replace it by $S$. Does the ratio stay close to $\mathcal{N}(0, 1)$? **Slutsky's theorem** says yes, and the delta method extends the answer to smooth functions of $\overline{X}$. We write $\xrightarrow{d}$ for convergence in distribution (@def:convergence-in-distribution) and $\xrightarrow{\mathbb{P}}$ for convergence in probability (@def:convergence-in-probability).

## Slutsky's theorem

::: theorem thm:sdist-slutsky (Slutsky's theorem)
Let $X_n \xrightarrow{d} X$ and $Y_n \xrightarrow{\mathbb{P}} c$, where $c$ is a constant. Then

1. $X_n + Y_n \xrightarrow{d} X + c$;
2. $Y_nX_n \xrightarrow{d} cX$;
3. $\frac{X_n}{Y_n} \xrightarrow{d} \frac Xc$ if $c \ne 0$.
:::

::: proof
Let $F_n$ and $F$ be the distribution functions of $X_n$ and $X$. A distribution function has at most countably many points of discontinuity, so every interval contains points of continuity of $F$.

Part 1. The distribution function of $X + c$ is $x \mapsto F(x - c)$. Let $x - c$ be a point of continuity of $F$, and let $\varepsilon > 0$ be such that $x - c \pm \varepsilon$ are also points of continuity. If $X_n + Y_n \le x$ and $|Y_n - c| \le \varepsilon$, then $X_n \le x - c + \varepsilon$. So
$$ \mathbb{P}(X_n + Y_n \le x) \le F_n(x - c + \varepsilon) + \mathbb{P}(|Y_n - c| > \varepsilon) . $$
In the same way, $X_n \le x - c - \varepsilon$ and $|Y_n - c| \le \varepsilon$ give $X_n + Y_n \le x$, so
$$ \mathbb{P}(X_n + Y_n \le x) \ge F_n(x - c - \varepsilon) - \mathbb{P}(|Y_n - c| > \varepsilon) . $$
As $n \to \infty$, the probabilities $\mathbb{P}(|Y_n - c| > \varepsilon)$ tend to 0 and $F_n \to F$ at the two points. All limit points of $\mathbb{P}(X_n + Y_n \le x)$ lie in $[F(x - c - \varepsilon), F(x - c + \varepsilon)]$. Let $\varepsilon \to 0$ through admissible values; by the continuity of $F$ at $x - c$, both ends tend to $F(x - c)$.

Part 2. First we show that $X_n$ stays bounded in probability. Let $\eta > 0$, and choose $M > 0$ with $\pm M$ points of continuity of $F$ and $F(-M) + 1 - F(M) < \eta$. Then $\mathbb{P}(|X_n| > M) \le F_n(-M) + 1 - F_n(M)$, which tends to a number less than $\eta$, so it is less than $2\eta$ for all large $n$. Now write $Y_nX_n = cX_n + (Y_n - c)X_n$. For $\varepsilon > 0$,
$$ \mathbb{P}(|(Y_n - c)X_n| > \varepsilon) \le \mathbb{P}(|X_n| > M) + \mathbb{P}\Big(|Y_n - c| > \frac{\varepsilon}{M}\Big) < 3\eta $$
for all large $n$, so $(Y_n - c)X_n \xrightarrow{\mathbb{P}} 0$. For $c > 0$, $cX_n \xrightarrow{d} cX$ by @prop:clt-affine. For $c = 0$ this is clear, and for $c < 0$ it follows from the case $c > 0$ applied to $-X_n \xrightarrow{d} -X$. Part 1, with $cX_n$ in place of $X_n$ and the constant 0, gives $Y_nX_n \xrightarrow{d} cX$.

Part 3. Since $y \mapsto \frac1y$ is continuous at $c \ne 0$, $\frac{1}{Y_n} \xrightarrow{\mathbb{P}} \frac1c$ (@exr:sdist-slutsky-quotient). Apply part 2 to $\frac{1}{Y_n}$ and $X_n$.
:::

The theorem needs a constant limit for $Y_n$. With a random limit it fails, as the pitfall at the end of this section shows. Evgeny Slutsky published the result in 1925, in a paper on the limits of random sequences [@slutsky1925].

## The studentized mean of any law

::: corollary cor:sdist-studentized-mean (The studentized mean is approximately normal)
Let $X_1, X_2, \ldots$ be i.i.d. with the mean $\mu$ and the variance $\sigma^2$, $0 < \sigma^2 < \infty$. Then
$$ \frac{\sqrt n(\overline{X}_n - \mu)}{S_n} \xrightarrow{d} \mathcal{N}(0, 1) . $$
:::

::: proof
By the central limit theorem (@thm:clt), $Z_n = \frac{\sqrt n(\overline{X}_n - \mu)}{\sigma} \xrightarrow{d} Z$ with $Z$ standard normal. Next, expand the square in $S_n^2$:
$$ S_n^2 = \frac{n}{n - 1} \Big(\frac1n \sum_{i=1}^n X_i^2 - \overline{X}_n^2\Big) . $$
The variables $X_i^2$ are i.i.d. with the finite mean $\sigma^2 + \mu^2$. By the strong law (@thm:strong-law), $\frac1n\sum_i X_i^2 \to \sigma^2 + \mu^2$ and $\overline{X}_n \to \mu$ almost surely. So $S_n^2 \to \sigma^2$ almost surely, and then in probability (@prop:as-implies-probability). Since $|\sqrt u - 1| \le |u - 1|$ for $u \ge 0$, also $\frac{S_n}{\sigma} \xrightarrow{\mathbb{P}} 1$. Part 3 of @thm:sdist-slutsky gives $\frac{Z_n}{S_n/\sigma} \xrightarrow{d} Z$, and this ratio is the studentized mean.
:::

The corollary is the reason why $t$ intervals and $t$ tests work for many laws other than the normal law. For a large $n$, the points of $t(n - 1)$ and of $\mathcal{N}(0, 1)$ are close (@cor:sdist-t-limit), and both describe the studentized mean well. The corollary says nothing about the speed. @fig:sdist-slutsky shows that for skewed data the speed can be slow.

::: figure fig:sdist-slutsky {fig=p2-sdist-slutsky width=1}
The distribution function of the studentized mean $\frac{\sqrt n(\overline{X} - \mu)}{S}$ for exponential samples of size $n = 5, 20, 80$, each from 40000 simulated samples, with the standard normal $\Phi$ as a dashed curve. The law is skewed to the left, because a sample with a small mean also tends to have a small $S$. The largest distance from $\Phi$ is 0.12, 0.06 and 0.03.
:::

For the exponential law, $\mathbb{P}(T \le -1.96)$ with $n = 20$ is about 0.06, against 0.025 for the normal law. The left tail is too heavy, for the reason that @fig:sdist-opening shows: $\overline{X}$ and $S$ move together, so a small $\overline{X}$ is divided by a small $S$. The error decreases like $\frac{1}{\sqrt n}$, with a constant proportional to the skewness of the law. Chapter 9 uses the bootstrap to correct for it.

## The delta method

Often the quantity of interest is a function of the mean. The rate of a Poisson process is $\frac1\mu$, where $\mu$ is the mean waiting time, and a log transform is common for positive data. The **delta method** gives the approximate law of $g(\overline{X})$ by a Taylor expansion of the first order.

::: proposition prop:sdist-delta-method (The delta method)
Let $\sqrt n(Y_n - \theta) \xrightarrow{d} \mathcal{N}(0, \tau^2)$, and let $g$ be differentiable at $\theta$. Then
$$ \sqrt n\big(g(Y_n) - g(\theta)\big) \xrightarrow{d} \mathcal{N}\big(0, g'(\theta)^2\tau^2\big) . $$
When $g'(\theta) = 0$, the limit is the point 0.
:::

::: proof
Define $r(y) = \frac{g(y) - g(\theta)}{y - \theta} - g'(\theta)$ for $y \ne \theta$ and $r(\theta) = 0$. Since $g$ is differentiable at $\theta$, $r$ is continuous at $\theta$, and for every $y$
$$ g(y) - g(\theta) = \big(g'(\theta) + r(y)\big)(y - \theta) . $$
First, $Y_n \xrightarrow{\mathbb{P}} \theta$. Indeed, the bound of part 2 of the proof of @thm:sdist-slutsky, applied to $\sqrt n(Y_n - \theta)$, gives an $M$ with $\mathbb{P}(\sqrt n|Y_n - \theta| > M) < 2\eta$ for all large $n$, and $\mathbb{P}(|Y_n - \theta| > \varepsilon) \le \mathbb{P}(\sqrt n|Y_n - \theta| > M)$ once $\sqrt n\,\varepsilon \ge M$. Next, $r(Y_n) \xrightarrow{\mathbb{P}} 0$: for $\varepsilon > 0$ choose $\delta > 0$ with $|r(y)| < \varepsilon$ when $|y - \theta| < \delta$; then $\mathbb{P}(|r(Y_n)| \ge \varepsilon) \le \mathbb{P}(|Y_n - \theta| \ge \delta) \to 0$. Now
$$ \sqrt n\big(g(Y_n) - g(\theta)\big) = \big(g'(\theta) + r(Y_n)\big) \cdot \sqrt n(Y_n - \theta) , $$
and part 2 of @thm:sdist-slutsky, with the factor $g'(\theta) + r(Y_n) \xrightarrow{\mathbb{P}} g'(\theta)$, gives the limit $g'(\theta)W$ with $W \sim \mathcal{N}(0, \tau^2)$. By @thm:normal-affine, $g'(\theta)W \sim \mathcal{N}(0, g'(\theta)^2\tau^2)$.
:::

@fig:sdist-delta shows the idea. Near $\theta$, the graph of $g$ is close to its tangent, and a narrow law around $\theta$ only sees this part of the graph. The tangent is a linear map, which takes a normal law to a normal law with the standard deviation multiplied by $|g'(\theta)|$.

::: figure fig:sdist-delta {fig=p2-sdist-delta width=1}
The graph of $g(y) = \ln y$ near $\theta = 2$ with its tangent. Below the horizontal axis, the density of $Y \sim \mathcal{N}(2, 0.2^2)$. Left of the vertical axis, the density of $g(Y)$, solid, and the normal density with the mean $\ln 2$ and the standard deviation $|g'(2)| \cdot 0.2 = 0.1$ that the delta method gives, dashed. The two curves differ by at most 0.13 in height, on a peak of 4.0.
:::

::: example ex:sdist-rate (Estimating a rate)
Sara records the times between the buses at a stop. She models them as i.i.d. exponential with the rate $\lambda$, so $\mu = \frac1\lambda$ and $\sigma^2 = \frac{1}{\lambda^2}$. Her estimate of the rate is $\frac{1}{\overline{X}}$. By the central limit theorem $\sqrt n(\overline{X} - \mu) \xrightarrow{d} \mathcal{N}(0, \sigma^2)$, and with $g(y) = \frac1y$, $g'(\mu) = -\frac{1}{\mu^2} = -\lambda^2$. The delta method gives
$$ \sqrt n\Big(\frac{1}{\overline{X}} - \lambda\Big) \xrightarrow{d} \mathcal{N}\Big(0, \lambda^4 \cdot \frac{1}{\lambda^2}\Big) = \mathcal{N}(0, \lambda^2) . $$
With $n = 50$ waiting times and the mean 4 minutes, the estimate is 0.25 buses per minute with the approximate standard error $\frac{0.25}{\sqrt{50}} \approx 0.035$.
:::

## The sample quantile

The same idea gives the law of a sample quantile for a large sample. Let $F$ be the distribution function of the law, and let $\xi_p = F^{-1}(p)$ be its quantile of the order $p$ (@def:quantile-function). The sample quantile $\hat\xi_p$ is the order statistic $X_{(\lceil np \rceil)}$ of Chapter 1.

::: proposition prop:sdist-quantile-asymptotic (The sample quantile is approximately normal)
Let $X_1, X_2, \ldots$ be i.i.d. with the distribution function $F$, let $0 < p < 1$, and let $F$ have a density $f$ that is continuous and positive at $\xi_p$. Then
$$ \sqrt n(\hat\xi_p - \xi_p) \xrightarrow{d} \mathcal{N}\Big(0, \frac{p(1 - p)}{f(\xi_p)^2}\Big) . $$
:::

We state the proposition without a full proof; van der Vaart proves it as Corollary 21.5 [@vandervaart1998]. The idea is this. The event $\hat\xi_p \le \xi_p + \frac{x}{\sqrt n}$ says that at least $\lceil np \rceil$ of the $X_i$ are at most $\xi_p + \frac{x}{\sqrt n}$. The number of these $X_i$ is binomial with the probability $F(\xi_p + \frac{x}{\sqrt n}) \approx p + f(\xi_p)\frac{x}{\sqrt n}$, and the central limit theorem for the binomial count gives the normal limit. The variance $p(1 - p)$ of one indicator is divided by $f(\xi_p)^2$: where the density is high, the data are dense and the quantile is well determined.

For the median of a normal sample, $p = \frac12$ and $f(\mu) = \frac{1}{\sigma\sqrt{2\pi}}$, so the variance of the limit is $\frac14 \cdot 2\pi\sigma^2 = \frac{\pi}{2}\sigma^2$. The mean has the variance $\sigma^2$. For normal data the median needs about $\frac\pi2 \approx 1.57$ times as many observations as the mean for the same precision. For data with heavy tails the order can reverse, as @exr:sdist-median shows.

::: pitfall pit:sdist-slutsky-constant (Slutsky's theorem needs a constant limit)
Let $Z$ be standard normal, $X_n = Z$ and $Y_n = -Z$ for all $n$. Then $X_n \xrightarrow{d} Z$ and $Y_n \xrightarrow{d} Z$, since $-Z$ has the law of $Z$. But $X_n + Y_n = 0$, while $Z + Z = 2Z$ has the law $\mathcal{N}(0, 4)$. Convergence in distribution of each sequence says nothing about their joint law. Slutsky's theorem escapes this because a sequence that converges to a constant fixes its joint law with anything in the limit.
:::

::: check chk:sdist-large-samples
1. Let $X_n \xrightarrow{d} \mathcal{N}(0, 1)$ and $Y_n \xrightarrow{\mathbb{P}} 3$. Find the limit laws of $X_n + Y_n$ and of $Y_nX_n$.
2. For a Poisson law with the mean $\mu$, use the delta method to find the limit law of $\sqrt n(\sqrt{\overline{X}} - \sqrt\mu)$. What is special about the variance?
3. Minh's data come from the uniform law on $[0, 1]$. Give the asymptotic variance of the sample median, and compare it with the variance $\frac{1}{12}$ of one observation, which is also the asymptotic variance of the scaled sample mean.
:::
