---
title: Exercises
---

::: exercise exr:cl-normal-table {level=1}
The scores of a test are $\mathcal{N}(100, 225)$, with the mean 100 and the standard deviation 15. Use the table of @sec:cl-normal.

1. Find the probability of a score above 130.
2. Find the probability of a score between 85 and 115.
3. Find the probability of a score of at most 92.5.
4. Find the score that only 5% of the people exceed.
:::

::: exercise exr:cl-exponential-waits {level=1}
At a taxi stand, the wait for the next taxi is exponential with the mean 5 minutes.

1. Find the rate $\lambda$ per minute.
2. Find the probability that the wait is longer than 10 minutes, and the probability that it is at most 1 minute.
3. You have waited 8 minutes. Find the probability that you wait at least 5 more minutes.
:::

::: exercise exr:cl-uniform-basics {level=1}
Let $X \sim \operatorname{Unif}(2, 8)$.

1. Write the density and the distribution function of $X$.
2. Find $\mathbb{P}(3 < X \le 5)$, the mean and the variance of $X$.
3. Find $\mathbb{P}(X > 5 \mid X > 3)$. Is it equal to $\mathbb{P}(X > 4)$? What does the answer say about memory?
:::

::: exercise exr:cl-gamma-beta-values {level=1}
1. Compute $\Gamma(5)$ and $\Gamma(\frac52)$. Use $\Gamma(\frac12) = \sqrt\pi$.
2. Compute $\mathrm{B}(3, 3)$ with @prop:cl-beta-function, and check it with @eq:cl-beta-gamma.
3. Find the mean and the variance of $\operatorname{Gamma}(3, \frac12)$ and of $\operatorname{Beta}(3, 3)$.
:::

::: exercise exr:cl-normal-moments {level=2}
Let $Z \sim \mathcal{N}(0, 1)$.

1. Integrate by parts with $\varphi'(t) = -t \varphi(t)$, and show that $\mathbb{E}[Z^{n + 2}] = (n + 1) \, \mathbb{E}[Z^n]$ for each integer $n \ge 0$.
2. Find $\mathbb{E}[Z^3]$ and $\mathbb{E}[Z^4]$, and a formula for $\mathbb{E}[Z^{2m}]$.
3. Find $\mathbb{E}[\lvert Z \rvert]$.
:::

::: exercise exr:cl-exponential-min-max {level=2}
Two lamps have independent lives $X$ and $Y$, both $\operatorname{Exp}(\lambda)$.

1. Find the law of $\min(X, Y)$.
2. Find the distribution function of $M = \max(X, Y)$.
3. Use @prop:tail-formula to find $\mathbb{E}[M]$.
4. Each lamp has the mean life 1000 hours. Find the mean time until both lamps have failed, and the probability that both still work after 1000 hours.
:::

::: exercise exr:cl-geometric-rounding {level=2}
Let $T \sim \operatorname{Exp}(\lambda)$, and let $N = \lceil T \rceil$ be $T$ rounded up to an integer. This is the converse of @prop:exponential-geometric-limit.

1. Show that $\mathbb{P}(N > n) = e^{-\lambda n}$ for integers $n \ge 0$, and conclude that $N \sim \operatorname{Geom}(1 - e^{-\lambda})$.
2. Find $\mathbb{E}[N]$, and show that $\mathbb{E}[N] - \mathbb{E}[T] \to \frac12$ as $\lambda \to 0$.
3. A machine records the life of a part in whole days, rounded up. The life is exponential with the mean 10 days. Find the probability that the record is 1 day.
:::

::: exercise exr:cl-lognormal {level=2}
Let $X \sim \mathcal{N}(\mu, \sigma^2)$ and $Y = e^X$.

1. Show that the median of $Y$ is $e^\mu$.
2. Complete the square in the exponent to show that $\mathbb{E}[e^{sX}] = e^{s\mu + s^2 \sigma^2 / 2}$ for each real $s$.
3. Find $\mathbb{E}[Y]$ and $\operatorname{Var}(Y)$.
4. The price of a share after one year is $Y$ times the price today, with $\mu = 0$ and $\sigma = 0.2$. Find the median and the mean of $Y$.
:::

::: exercise exr:cl-normalcdf-compute {level=2 compute=true}
This exercise uses the package `examples/P1/normalcdf`.

1. Run `ErrorTable` for $x = 1$, 2 and 3 and $n = 2, 4, \ldots, 64$, and check the table of @sec:cl-normal.
2. Find the smallest even $n$ for which the distance between `Phi(3, n)` and `PhiErf(3)` is below $10^{-10}$. Find the smallest even $n$ for which `Bound(3, n)` is below $10^{-10}$, and compare.
3. Compute $1 - \Phi(5)$ and $1 - \Phi(10)$ in two ways: as `1 - Phi(x, 64)`, and as `PhiErf(-x)`. Explain the difference. Why does `PhiErf` use `math.Erfc` and not `math.Erf`?
:::

::: exercise exr:cl-lean-normal-integrates {level=2 lean=true}
Mathlib defines the normal density as `ProbabilityTheory.gaussianPDFReal μ v`, where `v` is the variance, of type `ℝ≥0`. Complete the proof of @thm:normal-density-integrates in this form, with a theorem of Mathlib. Why does the statement need the hypothesis `hv`?

```lean
open MeasureTheory ProbabilityTheory NNReal

example (μ : ℝ) (v : ℝ≥0) (hv : v ≠ 0) :
    ∫ x, gaussianPDFReal μ v x = 1 := by
  sorry
```
:::

::: exercise exr:cl-memoryless-characterization {level=3}
Let $T$ be a random variable with values in $[0, \infty)$, with $G(t) = \mathbb{P}(T > t) > 0$ for all $t \ge 0$. Suppose that $T$ has no memory: $\mathbb{P}(T > s + t \mid T > s) = \mathbb{P}(T > t)$ for all $s, t \ge 0$.

1. Show that $G(s + t) = G(s) \, G(t)$ for all $s, t \ge 0$, and that $G(0) = 1$.
2. Let $q = G(1)$. Show that $G(m/n) = q^{m/n}$ for all integers $m \ge 0$ and $n \ge 1$.
3. Use that $G$ is nonincreasing to show that $G(t) = q^t$ for all real $t \ge 0$.
4. Show that $0 < q < 1$, and conclude that $T \sim \operatorname{Exp}(\lambda)$ with $\lambda = -\ln q$.
:::

::: exercise exr:cl-normal-square {level=3}
Let $Z \sim \mathcal{N}(0, 1)$.

1. Show that $\mathbb{P}(Z^2 \le y) = 2\Phi(\sqrt y) - 1$ for $y > 0$.
2. Differentiate, and show that $Z^2$ has the density $\frac{1}{\sqrt{2\pi y}} e^{-y/2}$ for $y > 0$. Conclude that $Z^2 \sim \chi^2(1)$.
3. In @ex:cl-dart, $R^2 \sim \operatorname{Exp}(\frac12)$. Find the density of $R$, and its mean.
:::

::: exercise exr:cl-mills-ratio {level=3 source=feller1968}
This exercise gives bounds for the normal tail [@feller1968]. Let $x > 0$.

1. Show that the derivative of $-\varphi(t)/t$ is $(1 + t^{-2}) \varphi(t)$, and that the derivative of $-(t^{-1} - t^{-3}) \varphi(t)$ is $(1 - 3t^{-4}) \varphi(t)$.
2. Prove that
$$ \Big( \frac1x - \frac{1}{x^3} \Big) \varphi(x) < 1 - \Phi(x) < \frac{\varphi(x)}{x} . $$
3. Compute the two bounds for $x = 2$, 3 and 4, and compare them with the table of @sec:cl-normal.
4. Show that $x \big( 1 - \Phi(x) \big) / \varphi(x) \to 1$ as $x \to \infty$.
:::

::: exercise exr:cl-beta-order-statistics {level=3}
Let $U_1, \ldots, U_n$ be independent and $\operatorname{Unif}(0, 1)$, and let $U_{(k)}$ be the $k$-th smallest of them, for $1 \le k \le n$.

1. Show that $\mathbb{P}(U_{(k)} \le x) = \sum_{j=k}^{n} \binom{n}{j} x^j (1 - x)^{n - j}$ for $0 \le x \le 1$.
2. Differentiate the sum, and show that the terms telescope to the density $n \binom{n-1}{k-1} x^{k-1} (1 - x)^{n-k}$. Conclude that $U_{(k)} \sim \operatorname{Beta}(k, n + 1 - k)$.
3. Find $\mathbb{E}[U_{(k)}]$. Explain the answer with the picture of $n$ points that cut $[0, 1]$ into $n + 1$ pieces.
:::

::: exercise exr:cl-maxwell {level=4 source=maxwell1860}
In 1860 Maxwell found the law of the velocities of the molecules of a gas from two assumptions [@maxwell1860]. The three components $V_1$, $V_2$ and $V_3$ of the velocity are independent with the same density $g$. The joint density $g(x) g(y) g(z)$ depends only on $x^2 + y^2 + z^2$.

1. Suppose that $g$ is positive and differentiable. Let $h = \ln g$, so that $h(x) + h(y) + h(z) = H(x^2 + y^2 + z^2)$ for some function $H$. Differentiate in $x$, and show that $h'(x) / x$ is constant for $x \ne 0$.
2. Conclude that $g(x) = C e^{-a x^2}$ with $a > 0$, so that each component is $\mathcal{N}(0, \sigma^2)$ for some $\sigma > 0$.
3. Let $S$ be the speed $\sqrt{V_1^2 + V_2^2 + V_3^2}$. Use the fact about $\chi^2(3)$ in @sec:cl-normal-functions to find the density of $S$, and find $\mathbb{E}[S]$.
4. Discuss the assumptions. Is independence of the components natural for a gas? Look for another argument that gives the same law, and compare it with this one.
:::

## Talk about it

- Explain to a friend why a waiting time with no memory must be exponential. Find a waiting time in your life that has memory, and one that seems to have none.
- Discuss with a partner: heights of adults are often called normal. But a normal law gives a positive probability to negative heights. Is the model wrong? How large is that probability for heights with the mean 170 cm and the standard deviation 10 cm?
- Explain to someone who knows no probability what the rule of 68, 95 and 99.7 says, and why it holds only for laws close to normal.
- Small project: measure 50 times the time between two cars that pass a point on a quiet road, or between two messages in a group chat. Draw a histogram, fit an exponential law with the mean of the data, and show the fit to others.
