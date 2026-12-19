---
title: Exercises
---

::: exercise exr:ldev-coin-rate {level=1}
Let $S_{100}$ be the number of successes in $100$ trials with the success probability $p = 0.1$.

1. Compute $I(0.05)$ for the Bernoulli law with $p = 0.1$.
2. Use part 2 of @thm:ldev-upper to bound $\mathbb{P}(S_{100} \le 5)$, and compare the bound with the exact value $0.057577$.
:::

::: exercise exr:ldev-chernoff-100 {level=1}
Let $S_{100}$ be the number of heads in $100$ tosses of a fair coin.

1. Bound $\mathbb{P}(S_{100} \ge 60)$ with Chebyshev's inequality (@thm:chebyshev-inequality), with the Chernoff bound and with Hoeffding's inequality, and compare the three bounds with the exact value $0.028444$.
2. Show that for a fair coin the Chernoff bound is never larger than Hoeffding's bound.
:::

::: exercise exr:ldev-poisson-cgf {level=1}
A sum of $n$ independent Poisson variables with the mean $1$ is Poisson with the mean $n$.

1. Use the rate of the Poisson law with the mean $1$ to bound $\mathbb{P}(N \le 10)$ for $N$ Poisson with the mean $20$.
2. Compare the bound with the exact value $0.010812$. By which factor is the bound too large?
:::

::: exercise exr:ldev-exponential-rate {level=2}
Let $X_1, X_2, \ldots$ be i.i.d. with the law $\operatorname{Exp}(1)$.

1. Compute $\Lambda$ and its domain, and show that $I(x) = x - 1 - \log x$ for $x > 0$.
2. Show that $\mathbb{P}(S_n \ge 2n) \le e^{-n(1 - \log 2)}$.
3. $S_n$ is the time of the arrival $n$ of a Poisson process with the rate $1$. Use this to write $\mathbb{P}(S_n \ge 2n)$ as a Poisson probability, and compare it with the bound for $n = 10$ and $n = 100$. For $n = 10$, compare the bound with the bound of @exr:ldev-poisson-cgf, and explain why the two bounds agree.
:::

::: exercise exr:ldev-poisson-tilt {level=2}
1. Show that the tilted law of the Poisson law with the mean $\lambda$ is the Poisson law with the mean $\lambda e^\theta$.
2. Use part 1 of @prop:ldev-tilted-mean to find $\Lambda'(\theta)$, and derive the Poisson rate $I(x) = x \log(x/\lambda) - x + \lambda$ from the equation $\Lambda'(\theta) = x$.
3. Show that the tilted law of the Bernoulli law with the parameter $p$ is the Bernoulli law with the parameter $pe^\theta/(1 - p + pe^\theta)$.
:::

::: exercise exr:ldev-rate-zero {level=2}
Let $\mathbb{P}(X = k) = c/k^3$ for $k = 1, 2, \ldots$, with $c = 1/\sum_k k^{-3}$.

1. Show that $X$ has a finite mean $m$, and that $\Lambda(\theta) = \infty$ for each $\theta > 0$.
2. Show that $I(x) = 0$ for each $x \ge m$.
3. Show that $\mathbb{P}(S_n \ge nx) \ge c/\lceil nx \rceil^3$. Explain why no exponential bound for $\mathbb{P}(S_n \ge nx)$ is possible, and which hypothesis of @thm:ldev-upper fails.
:::

::: exercise exr:ldev-type-count {level=2}
1. Check that there are $3003$ types of length $10$ on $6$ letters.
2. For the fair coin and $n = 10$, compute $\mathbb{P}(L_{10} = \nu)$ for $\nu = (0.4, 0.6)$, and check the bounds of @eq:ldev-types.
3. Show that there are at most $(n + 1)^{k - 1}$ types of length $n$ on $k$ letters, and improve the lower bound of @eq:ldev-types to $(n + 1)^{-(k - 1)} e^{-nH(\nu \mid \mu)}$.
:::

::: exercise exr:ldev-sixes {level=2}
Roll a fair die $n$ times, and let $\Gamma = \{\nu \in \Delta : \nu_6 \ge \frac13\}$.

1. Let $s = \nu_6$, and let $\nu'$ be the law $\nu_a/(1 - s)$, $a \le 5$, when $s < 1$. Show that $H(\nu \mid \mu) = s \log(6s) + (1 - s) \log\frac{6(1 - s)}{5} + (1 - s) H(\nu' \mid \mu')$, where $\mu'$ is uniform on $\{1, \ldots, 5\}$.
2. Use @thm:ldev-sanov to show that $\frac1n \log \mathbb{P}(\text{at least } n/3 \text{ sixes}) \to -0.082287$.
3. Explain why this is $-I(\frac13)$ for the Bernoulli law with $p = \frac16$.
:::

::: exercise exr:ldev-hoeffding-weak {level=2}
Let $p = 0.1$ and $x = 0.2$.

1. Compute the Bernoulli rate $I(x)$ and Hoeffding's rate $2(x - p)^2$ of @eq:ldev-hoeffding-rate.
2. Compare the two bounds on $\mathbb{P}(S_{100} \ge 20)$ with the exact value $0.0019786$.
3. Show that $I(x)/(2(x - p)^2) \to 1/(4p(1 - p))$ as $x \to p$. Why is Hoeffding's rate close to the true rate only for $p$ near $\frac12$?
:::

::: exercise exr:ldev-geometric {level=2}
Toss a fair coin until the head number $n$ appears, and let $T_n$ be the number of tosses.

1. $T_n$ is a sum of $n$ independent geometric variables with $\mathbb{P}(X = k) = 2^{-k}$, $k \ge 1$. Compute $\Lambda$ and its domain.
2. Show that $I(4) = 4 \log \frac32 - \log 3 = 0.523248$, attained at $\theta = \log \frac32$.
3. Show that $\{T_n > 4n\} = \{\text{at most } n - 1 \text{ heads in } 4n \text{ tosses}\}$, and check that $I(4)$ equals $4 I_{\mathrm{coin}}(\frac14)$, with the fair coin rate of @eq:ldev-coin-rate. Explain why the two numbers must agree.
:::

::: exercise exr:ldev-cycles {level=3}
Let $K_n$ be the number of cycles of a uniform random permutation of $[n]$, and let $H_n = \sum_{j \le n} 1/j$. By @prop:lind-cycles, $K_n$ is a sum of independent Bernoulli variables with the parameters $1/j$.

1. Show that $\mathbb{E}[e^{\theta K_n}] \le \exp\big((e^\theta - 1) H_n\big)$.
2. Deduce that $\mathbb{P}(K_n \ge a H_n) \le \exp\big(-H_n (a \log a - a + 1)\big)$ for $a \ge 1$.
3. For $n = 1000$ and $a = 2$, compute the bound, and compare it with the exact value $\mathbb{P}(K_{1000} \ge 15) = 0.0046183$.
:::

::: exercise exr:ldev-window {level=3}
Let $\Lambda$ be finite on $\mathbb{R}$, let $\Lambda'(\theta) = x$, and let $\delta > 0$.

1. Use the tilt of Step 4 of the proof of @thm:ldev-cramer and Chebyshev's inequality to show
$$ \mathbb{P}(\lvert S_n - nx \rvert < n\delta) \ge e^{-n(I(x) + \lvert\theta\rvert\delta)} \Big( 1 - \frac{\Lambda''(\theta)}{n\delta^2} \Big) . $$
2. Evaluate the bound for the fair coin with $x = 0.6$, $\delta = 0.05$ and $n = 100$, and compare it with the exact value $0.13387$.
3. The bound is much too small. Which values of $S_n$ in the window carry most of its probability?
:::

::: exercise exr:ldev-gibbs-die {level=3}
The entropy of a law $\nu$ on a finite set is $h(\nu) = -\sum_a \nu_a \log \nu_a$.

1. Show that $h(\nu) = \log 6 - H(\nu \mid \mu)$ for a law $\nu$ on $\{1, \ldots, 6\}$, with $\mu$ uniform.
2. Deduce from @thm:ldev-contraction that among the laws on $\{1, \ldots, 6\}$ with the mean $4$, the tilted law of @fig:ldev-tilting has the largest entropy, and compute it.
3. Let $f : A \to \mathbb{R}$ and let $\min f < c < \max f$. Show that among the laws $\nu$ on $A$ with $\sum_a \nu_a f(a) = c$, the largest entropy is attained only at a law with the masses proportional to $e^{\beta f(a)}$.
:::

::: exercise exr:ldev-sanov-empty-interior {level=3}
Toss a fair coin, and write a law on $\{\text{tails}, \text{heads}\}$ as $(1 - y, y)$.

1. Let $\Gamma_1 = \{(1 - y, y) : y = 1/\sqrt2\}$. Show that $\mathbb{P}(L_n \in \Gamma_1) = 0$ for each $n$, while $\inf_{\Gamma_1} H$ is finite. Which bound of @thm:ldev-sanov is sharp here?
2. Let $\Gamma_2 = \{(\frac12, \frac12)\}$. Show that $\frac1{2m} \log \mathbb{P}(L_{2m} \in \Gamma_2) \to 0 = -\inf_{\Gamma_2} H$.
3. What do the two examples say about sets with an empty interior?
:::

::: exercise exr:ldev-cramer1938 {level=4 source=cramer1938}
Read Cramér's paper of 1938, in the English translation of 2018. Find his conditions on the law of $X_1$, and his name for the tilted law. State his result on $\mathbb{P}(S_n > m n + x \sigma \sqrt{n})$ for $x$ that grows with $n$, and explain how it gives the exponent $I$ of @thm:ldev-cramer.
:::

::: exercise exr:ldev-sanov1957 {level=4 source=sanov1957}
Read Sanov's paper of 1957. Find the space of laws and the topology he uses, and his form of the rate $H(\nu \mid \mu)$. Compare his method with the counting of types in the proof of @thm:ldev-sanov.
:::

::: exercise exr:ldev-tilted-sim {level=2 compute=true}
The function `TiltedCoinTailWith` of the Go package estimates $\mathbb{P}(S_n \ge 0.6n)$ for the fair coin by tossing a coin with the head probability $q$, which need not be $0.6$.

1. With $10^4$ runs and the seed equal to $n$, compute the estimates and their relative errors for $q = 0.55$, $0.6$, $0.65$ and $0.7$ and for $n = 500$ and $1000$. Compare them with the exact values $4.47 \times 10^{-6}$ and $1.3642 \times 10^{-10}$.
2. Which $q$ is best? Explain it with the discussion after @prop:ldev-importance.
3. For $q = 0.7$ and $n = 500$, the estimate is far too small, but its reported relative error is less than $1$. Explain why.
:::

::: exercise exr:ldev-lean {level=2 lean=true}
Mathlib has the moment generating function `ProbabilityTheory.mgf`, the Chernoff bound `measure_ge_le_exp_mul_mgf`, the product rule `iIndepFun.mgf_sum` for independent variables, and `mgf_congr_of_identDistrib` for variables with the same law. Prove the Chernoff bound for a sum of $n$ i.i.d. variables, as in part 1 of @thm:ldev-upper.

```lean
open MeasureTheory ProbabilityTheory Real Finset

example {Ω : Type*} {mΩ : MeasurableSpace Ω} {μ : Measure Ω} [IsProbabilityMeasure μ]
    {X : ℕ → Ω → ℝ} (hmeas : ∀ i, Measurable (X i)) (hindep : iIndepFun X μ)
    (hident : ∀ i, IdentDistrib (X i) (X 0) μ μ) (n : ℕ) (x t : ℝ) (ht : 0 ≤ t)
    (hint : Integrable (fun ω ↦ exp (t * ∑ i ∈ range n, X i ω)) μ) :
    μ.real {ω | n * x ≤ ∑ i ∈ range n, X i ω} ≤ exp (-t * (n * x)) * mgf (X 0) μ t ^ n := by
  sorry
```
:::
