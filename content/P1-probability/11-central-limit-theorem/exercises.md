---
title: Exercises
---

::: exercise exr:clt-normal-binomial {level=1}
Toss a fair coin 100 times, and let $S$ be the number of heads. Approximate $\mathbb{P}(S \ge 60)$ by the normal law, once without and once with the continuity correction. The exact value is $0.02844$. Which approximation is better, and by how much?
:::

::: exercise exr:clt-normal-poisson {level=1}
The number of calls to a help line in one day is Poisson with the mean 100. Approximate the probability of at most 90 calls, with and without the continuity correction. Explain why the normal approximation is allowed, with @ex:clt-poisson-normal or with @thm:clt.
:::

::: exercise exr:clt-standardize {level=1}
Let $U_1, \ldots, U_{50}$ be independent and uniform on $[0, 1]$, and let $\overline{U}$ be their mean.

1. Give the mean and the standard deviation of $\overline{U}$.
2. Write the standardized sum $Z_{50}$ in terms of $\overline{U}$.
3. Approximate $\mathbb{P}(\overline{U} > 0.55)$.
:::

::: exercise exr:clt-dice-sum {level=2}
Roll 100 fair dice. Approximate the probability that the sum is at most 330, with the continuity correction. The exact value is $0.12695$. Then find the number $c$ such that the sum exceeds $c$ with the probability about 1 percent.
:::

::: exercise exr:clt-uniform-twelve {level=2}
Let $U_1, \ldots, U_{12}$ be independent and uniform on $[0, 1]$, and let $W = U_1 + \cdots + U_{12} - 6$.

1. Show that $\mathbb{E}[W] = 0$ and $\operatorname{Var}(W) = 1$.
2. Compute $\mathbb{E}[W^4]$ and compare it with the value 3 for the standard normal law. Use $\mathbb{E}[Y^4] = \frac95$ for $Y = \sqrt{12}(U_1 - \frac12)$.
3. What is $\mathbb{P}(|W| > 6)$? Compare it with the normal value $2 \cdot 10^{-9}$. Is $W$ a good source of normal variables for the tails?
:::

::: exercise exr:clt-monte-carlo-samples {level=2}
Estimate $\int_0^1 e^x \, dx = e - 1$ by Monte Carlo with $n$ uniform points.

1. Compute the variance of $e^U$ for $U$ uniform on $[0, 1]$.
2. How many points give an error at most $0.001$ with the probability about 95 percent, by the central limit theorem?
3. How many points does Hoeffding's inequality (@thm:hoeffding) ask for, with $1 \le e^U \le e$?
:::

::: exercise exr:clt-poll-small-p {level=2}
A survey estimates the fraction $p$ of left-handed people. The fraction is known to be at most $0.1$. How many people must the survey ask for an error of at most 3 percentage points with the probability about 95 percent? Compare with @ex:clt-poll, which assumed nothing about $p$.
:::

::: exercise exr:clt-sample-sd {level=2}
Let $X_1, X_2, \ldots$ be i.i.d. with the mean $\mu$ and the variance $\sigma^2 < \infty$, and let $s_n$ be the sample standard deviation of @sec:clt-uses. Show that
$$ s_n^2 = \frac{n}{n - 1}\Big(\frac1n \sum_{i=1}^n X_i^2 - \overline{X}_n^2\Big) , $$
and use the strong law (@thm:strong-law) twice to prove that $s_n \to \sigma$ almost surely.
:::

::: exercise exr:clt-maximum-uniform {level=2}
Let $U_1, U_2, \ldots$ be independent and uniform on $[0, 1]$, and let $M_n = \max(U_1, \ldots, U_n)$. Show that $n(1 - M_n)$ converges in distribution to an exponential variable with the mean 1. What is the approximate probability that the largest of 1000 random numbers is below $0.999$?
:::

::: exercise exr:clt-galton {level=2 compute=true}
Use `Board` of `examples/P1/galton` to drop 100000 balls through 100 rows.

1. Compare the count of bin 50 with its mean $100000\binom{100}{50}2^{-100}$ and with the local form of @thm:de-moivre-laplace.
2. Compute the chi-squared statistic over the bins with an expected count of at least 5. How many bins are these?
3. Which bins have an expected count below 1? How many balls must one drop, on average, for one ball to land in bin 0?
:::

::: exercise exr:clt-sup-distance {level=2 compute=true}
Let $X_i$ be Bernoulli with $p = 0.1$. Use `StandardizedSums` and `SupDistance` of `examples/P1/galton` with 100000 copies to estimate $D_n$ for $n = 10, 100, 1000$. Compare $\sqrt n \, D_n$ with the Berry-Esseen constant $0.4748 \cdot 2.733 = 1.298$ and with the exact value $0.841$ of @fig:clt-berry-esseen at $n = 1000$. Why does the simulation overestimate the distance a little?
:::

::: exercise exr:clt-lean {level=2 lean=true}
In Mathlib, `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub` is the central limit theorem for real i.i.d. variables with a finite second moment. Its limit is a variable `Y` with the normal law of the mean 0 and the variance $\sigma^2$, on a second probability space. Complete the proof.

```lean
open MeasureTheory ProbabilityTheory Filter Topology

example {Ω Ω' : Type*} [MeasurableSpace Ω] [MeasurableSpace Ω']
    {P : Measure Ω} [IsProbabilityMeasure P] {P' : Measure Ω'} [IsProbabilityMeasure P']
    (X : ℕ → Ω → ℝ) (Y : Ω' → ℝ)
    (hY : HasLaw Y (gaussianReal 0 Var[X 0; P].toNNReal) P')
    (hX : MemLp (X 0) 2 P) (hindep : iIndepFun X P)
    (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    TendstoInDistribution (fun n ω ↦ (√n)⁻¹ * (∑ k ∈ Finset.range n, X k ω - n * P[X 0]))
      atTop Y (fun _ ↦ P) P' := by
  sorry
```

Then explain why the statement divides by $\sqrt n$ and not by $\sigma\sqrt n$, and how @prop:clt-affine connects it with @thm:clt.
:::

::: lean exr:clt-lean
:::

::: exercise exr:clt-berry-esseen-n {level=2}
How large must $n$ be for the Berry-Esseen bound @eq:clt-berry-esseen to be below $0.01$, for a fair die and for a Bernoulli law with $p = 0.1$? For the fair coin, the true distance is about $\frac{0.399}{\sqrt n}$. How large must $n$ be for it to be below $0.01$?
:::

::: exercise exr:clt-fixed-point {level=3}
Let $W$ have the mean 0, the variance 1 and an mgf $M$ that is finite near 0. Let $W'$ be an independent copy, and suppose that $\frac{W + W'}{\sqrt 2}$ has the same law as $W$.

1. Show that $M(t) = M(\frac{t}{\sqrt 2})^2$, and then $M(t) = M(2^{-k/2} t)^{2^k}$ for each $k \ge 1$.
2. Use the method of @thm:clt-mgf with $n = 2^k$ to prove that $M(t) = e^{t^2/2}$. Conclude that $W$ is standard normal.
:::

::: exercise exr:clt-de-moivre-full {level=3 source=demoivre1738}
De Moivre worked with $p = \frac12$ and an even $n = 2m$, and he compared each probability with the middle one.

1. Show that $\frac{\mathbb{P}(S_n = m + d)}{\mathbb{P}(S_n = m)} = \prod_{j=1}^{d} \frac{m - j + 1}{m + j}$.
2. Take logarithms and prove that the ratio tends to $e^{-2d^2/n}$ when $n \to \infty$ and $\frac{d}{\sqrt n}$ stays bounded.
3. With Stirling's formula, show that $\mathbb{P}(S_n = m) \sim \sqrt{\frac{2}{\pi n}}$. Conclude the local form of @thm:de-moivre-laplace for $p = \frac12$ with no use of the function $g$ of the proof.
:::

::: exercise exr:clt-gamma {level=3}
Let $S_n$ be a sum of $n$ independent exponential variables with the mean 1, with the gamma density $g_n(x) = \frac{x^{n-1}e^{-x}}{(n-1)!}$, and let $f_n(z) = \sqrt n \, g_n(n + \sqrt n z)$ be the density of $Z_n = \frac{S_n - n}{\sqrt n}$. Use Stirling's formula and the expansion of $\ln(1 + u)$ to prove that $f_n(z) \to \varphi(z)$ for each real $z$. This is a local limit theorem for densities. Then prove that the peak of $f_n$ is at $z = -\frac{1}{\sqrt n}$.
:::

::: exercise exr:clt-cauchy {level=3}
Let $X_1, X_2, \ldots$ be i.i.d. standard Cauchy. Accept the fact of @pit:clt-infinite-variance that $\overline{X}_n$ is standard Cauchy for each $n$.

1. Show that $\mathbb{P}(|\overline{X}_n| > 1) = \frac12$ for each $n$, so the weak law fails.
2. Show that $\frac{S_n}{\sqrt n} = \sqrt n \, \overline{X}_n$ does not converge in distribution to any random variable. Use that $\mathbb{P}(|\sqrt n \, \overline{X}_n| \le a) \to 0$ for each $a$.
3. Which scaling $a_n$ makes $\frac{S_n}{a_n}$ converge in distribution, and to which law?
:::

::: exercise exr:clt-lindeberg {level=4 source=lindeberg1922}
Let $X_1, X_2, \ldots$ be independent with the means $\mu_k$, the variances $\sigma_k^2$ and $s_n^2 = \sigma_1^2 + \cdots + \sigma_n^2$.

1. Prove that Lyapunov's condition implies Lindeberg's condition @eq:clt-lindeberg. On the event $|X_k - \mu_k| > \varepsilon s_n$, compare $(X_k - \mu_k)^2$ with $\frac{|X_k - \mu_k|^{2+\delta}}{(\varepsilon s_n)^\delta}$.
2. Prove that Lindeberg's condition implies $\max_{k \le n} \frac{\sigma_k^2}{s_n^2} \to 0$: no single term carries a fixed part of the variance.
3. Let $X_k$ be uniform on $[-k^a, k^a]$ with $a \ge 0$. Check Lindeberg's condition, and state the conclusion.
4. Let $X_k = \pm 2^k$ with the probabilities $\frac12$. Show that the condition of part 2 fails. Is $\frac{S_n}{s_n}$ approximately normal?
:::

## Talk about it

- Explain to a friend why the heights of adults are close to a normal law, but their incomes are not. Which conditions of the theorem hold for one and fail for the other?
- Discuss with a partner: a news report says that a poll of 1000 people has "a margin of error of 3 points". What does this mean, and what does it not mean? Who chose the probability 95 percent?
- Build a Galton board from a board, nails and small balls, or simulate one. Explain to someone who knows no probability why the pile has a bell shape, without formulas.
- The rule "30 observations are enough for the normal law" appears in many courses. Find a law for which it fails badly, and explain the failure with the skew.
- Compare the three error bars of a Monte Carlo estimate: Chebyshev, Hoeffding and the central limit theorem. Which one would you report, and why?
