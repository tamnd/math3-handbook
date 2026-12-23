---
title: Exercises
---

::: exercise exr:sgv-constant {level=1}
Let $X = a$ with probability 1. Find $\lVert X \rVert_{\psi_2}$, $\lVert X \rVert_{\psi_1}$ and $\lVert X \rVert_{L^p}$. What is $\lVert X - \mathbb{E}[X] \rVert_{\psi_2}$?
:::

::: exercise exr:sgv-sixes {level=1}
Roll a fair die 600 times. Bound the probability of at least 140 sixes with the inequalities of Chebyshev, Hoeffding and Bernstein. The exact value is $1.7 \cdot 10^{-5}$. Which property of the die does each bound use?
:::

::: exercise exr:sgv-which {level=1}
Let $X$ be a standard Gaussian variable. Which of the variables $X$, $X^2$ and $e^X$ are sub-Gaussian, and which are sub-exponential?
:::

::: exercise exr:sgv-best-lambda {level=1}
In the proof of @thm:sgv-bernstein, find the minimum of $V\lambda^2 - \lambda t$ over $0 \le \lambda \le \frac{1}{M}$ for each $t \ge 0$. How much is lost for large $t$ by the simpler exponent $-\frac{t}{2M}$ of the theorem?
:::

::: exercise exr:sgv-tails-moments {level=2}
Prove "(1) gives (2)" in @thm:sgv-equivalence: if $\mathbb{P}(|X| \ge t) \le 2e^{-t^2/K^2}$ for all $t \ge 0$, then $\lVert X \rVert_{L^p} \le K\sqrt{p}$ for $p \ge 2$ and $\lVert X \rVert_{L^p} \le K\sqrt{2p}$ for $1 \le p < 2$.
:::

::: exercise exr:sgv-uniform {level=2}
Let $X$ be uniform on $[-1, 1]$, and let $z = \lVert X \rVert_{\psi_2}^{-2}$. Show that
$$ \sum_{k \ge 1} \frac{z^k}{k!\,(2k + 1)} = 1 , $$
and use the terms with $k \le 6$ to find $\lVert X \rVert_{\psi_2}$ with two correct decimals. Compare it with the bound for all variables with $|X| \le 1$.
:::

::: exercise exr:sgv-psi1-proof {level=2}
Prove the remaining parts of @prop:sgv-psi1: (3) gives (1), (1) gives (2), (2) gives (3), (1) gives (3), and (4) gives the mean 0 and (1), with the constants stated there.
:::

::: exercise exr:sgv-poisson-lower {level=2}
Let $X$ have the Poisson law with mean $\mu$. Show that $\mathbb{P}(X \le \mu - t) \le e^{-t^2/(2\mu)}$ for $0 \le t \le \mu$. The upper tail is heavier (@prop:sgv-poisson). Compare the bound with the exact value $1.1 \cdot 10^{-5}$ of $\mathbb{P}(X \le 60)$ for $\mu = 100$.
:::

::: exercise exr:sgv-nonnegative {level=2}
Let $X_1, \ldots, X_n$ be independent and nonnegative with $0 < \mathbb{E}[X_i^2] < \infty$. Show that for $t \ge 0$
$$ \mathbb{P}\Big(\sum_i X_i \le \sum_i \mathbb{E}[X_i] - t\Big) \le \exp\Big(-\frac{t^2}{2\sum_i \mathbb{E}[X_i^2]}\Big) . $$
Why can there be no such bound for the upper tail?
:::

::: exercise exr:sgv-median-of-means {level=2}
Let $X_1, \ldots, X_{km}$ be independent with the same law, the mean $\mu$ and the variance $\sigma^2$, where only the variance is known to be finite. Divide them into $k$ blocks of $m$ variables, take the mean of each block, and let $\hat\mu$ be a median of the $k$ means.

1. Show that $\mathbb{P}(|\hat\mu - \mu| > 2\sigma/\sqrt{m}) \le e^{-k/8}$.
2. Let $0 < \delta < 1$, $k = \lceil 8\log\frac{1}{\delta} \rceil$ and $n = km$. Show that $|\hat\mu - \mu| \le 2\sigma\sqrt{k/n}$ with a probability of at least $1 - \delta$. Compare this with the bound that Chebyshev's inequality gives for the ordinary mean of the $n$ variables.
:::

::: exercise exr:sgv-gaussian-max {level=3}
Prove @prop:sgv-gaussian-maximum. Use $\mathbb{P}(g \ge u) \ge \frac{1}{\sqrt{2\pi}}e^{-(u + 1)^2/2}$ for $u \ge 0$, and take care of the event that the maximum is negative.
:::

::: exercise exr:sgv-khinchin-l1 {level=3}
Let $S = \sum_i a_i\varepsilon_i$ with independent random signs.

1. Show that $\mathbb{E}[S^4] = 3|a|^4 - 2\sum_i a_i^4$, and deduce $\mathbb{E}|S| \ge |a|/\sqrt{3}$.
2. Let $c(K)$ be the largest constant for which $\mathbb{E}|S| \ge c(K)|a|$ holds in @thm:sgv-khinchin for $p = 1$. Show with @eq:sgv-three-points that $c(K)$ tends to 0 as $K \to \infty$.
:::

::: exercise exr:sgv-boosting {level=3}
A randomized program answers a question with yes or no. Its answer is right with probability $\frac{1}{2} + \delta$, where $0 < \delta < \frac{1}{2}$. Run it $N$ times independently, with $N$ odd, and take the majority of the answers.

1. Show that the majority is wrong with a probability of at most $e^{-2\delta^2N}$. How many runs are enough for an error of at most $\varepsilon$?
2. Show that the majority is right with a probability of at most $\frac{1}{2} + \delta\sqrt{N}$. So the order $\delta^{-2}$ in part 1 is necessary.
:::

::: exercise exr:sgv-sparse-degrees {level=3}
Let $\mu > 0$ be fixed, and consider $G(n, p)$ with $p = \mu/(n - 1)$ and $n \to \infty$.

1. Prove part 2 of @prop:sgv-degrees. Compute the variance of the number $Y$ of vertices with degree $k$, and split the event $D_1 = D_2 = k$ by the edge between the vertices 1 and 2.
2. Show that with a probability that tends to 1 no degree is larger than $2\log n/\log\log n$.
:::

::: exercise exr:sgv-kearns-saul {level=3}
Let $\xi$ be 1 with probability $p$ and 0 with probability $1 - p$, where $0 < p < 1$ and $p \ne \frac{1}{2}$. Show that
$$ \mathbb{E}[e^{\lambda(\xi - p)}] \le e^{c(p)\lambda^2} \quad \text{for all } \lambda \in \mathbb{R} , \qquad c(p) = \frac{1 - 2p}{4\log\frac{1 - p}{p}} , $$
and that no smaller constant will do. Hoeffding's inequality uses $c = \frac{1}{8}$ for every $p$. How does the exponent for the tail of a binomial variable improve for $p = 0.01$?
:::

::: exercise exr:sgv-best-constant {level=4 source=latalaoleszkiewicz1994}
Let $S = \sum_{i=1}^n a_i\varepsilon_i$ with independent random signs. Prove that $\mathbb{E}|S| \ge \frac{1}{\sqrt{2}}|a|$, and that the constant $\frac{1}{\sqrt{2}}$ is the best one. Write $f(\varepsilon) = |\sum_i a_i\varepsilon_i|$ as a combination of the products $w_A(\varepsilon) = \prod_{i \in A}\varepsilon_i$, and study the operator
$$ Lf(\varepsilon) = \frac{1}{2}\sum_{i=1}^n \big(f(\varepsilon) - f(\varepsilon^{(i)})\big) , $$
where $\varepsilon^{(i)}$ is $\varepsilon$ with the sign of the coordinate $i$ changed.
:::

::: exercise exr:sgv-ratio {level=2 compute=true}
Compute the ratio of the exact tail $\mathbb{P}(S \ge k)$ to Bennett's bound for $S$ with the law $\operatorname{Bin}(n, p)$. Take $p = 0.5, 0.1, 0.01$ and $n = 100, 1000, 10000$, and for $k$ the least integer that is at least $z$ standard deviations above the mean, for $z = 2$ and $z = 4$. Compare the ratios with $\frac{1}{z\sqrt{2\pi}}$, and explain what you see.
:::

::: exercise exr:sgv-lean-sign {level=2 lean=true}
Prove in Lean that a random sign has the moment generating function $\cosh\lambda$, and that this is at most $e^{\lambda^2/2}$. The law is a sum of two point masses. Mathlib has the second claim as `Real.cosh_le_exp_half_sq`.

```lean
open MeasureTheory

example (l : ℝ) :
    ∫ x, Real.exp (l * x)
        ∂((1 / 2 : ENNReal) • Measure.dirac 1 + (1 / 2 : ENNReal) • Measure.dirac (-1))
      = Real.cosh l ∧ Real.cosh l ≤ Real.exp (l ^ 2 / 2) := by
  sorry
```
:::
