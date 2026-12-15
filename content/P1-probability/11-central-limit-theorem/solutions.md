---
title: Solutions
---

## Check yourself

::: answer chk:clt-statement
1. Here $\mu = p$ and $\sigma^2 = p(1 - p)$, so $Z_n = \frac{S_n - np}{\sqrt{np(1 - p)}}$.
2. The total has the mean 200 and the standard deviation $2\sqrt{100} = 20$. The value 230 is $1.5$ standard deviations above the mean, so the probability is about $1 - \Phi(1.5) \approx 0.067$.
3. If $\sigma^2 = 0$, each $X_i$ equals $\mu$ with the probability 1, so $S_n - n\mu = 0$, and the division by $\sigma\sqrt n$ is not defined. There is no randomness to describe.
:::

::: answer chk:clt-distribution
1. For $0 \le x < 1$, $F_n(x) = \frac{\lfloor nx \rfloor}{n}$, and $|F_n(x) - x| \le \frac1n$. For $x < 0$ both functions are 0, and for $x \ge 1$ both are 1. So $F_n(x) \to x$ at each $x$, the distribution function of $U$.
2. Yes. The limit is continuous, so @prop:clt-polya applies. Directly, the bound $|F_n(x) - F(x)| \le \frac1n$ holds for all $x$ at once.
3. First, $-Z_n \xrightarrow{d} Z$. Indeed, $\Phi$ is continuous, so $\mathbb{P}(Z_n < x) \to \Phi(x)$ as well, and $\mathbb{P}(-Z_n \le y) = 1 - \mathbb{P}(Z_n < -y) \to 1 - \Phi(-y) = \Phi(y)$. Then @prop:clt-affine with $a = 2$ and $b = 3$ gives $3 - 2Z_n \xrightarrow{d} 3 + 2Z$, which is normal with the mean 3 and the variance 4.
:::

::: answer chk:clt-de-moivre
1. Here $np = 50$ and $\sqrt{npq} = 5$, so $\mathbb{P}(S = 50) \approx \frac15 \varphi(0) = \frac{1}{5\sqrt{2\pi}} \approx 0.0798$. The exact value is $\binom{100}{50}2^{-100} \approx 0.0796$.
2. For $p = \frac12$. The remainder is $\frac{x^3(q - p)}{6\sqrt{npq}}$ to this order, and $q - p = 0$. The binomial law with $p = \frac12$ is symmetric about its mean, like the normal law.
3. The bin is binomial with the mean 10 and the standard deviation $\sqrt5 \approx 2.24$. The interval $10 \pm 1.96 \cdot 2.24 = 10 \pm 4.4$ gives the bins 6 to 14. The exact probability of these bins is $0.959$.
:::

::: answer chk:clt-mgf-continuity
1. $M_{Z_n}(t) = \frac{n}{2}\int_{-1/n}^{1/n} e^{tx} \, dx = \frac{\sinh(t/n)}{t/n}$ for $t \ne 0$, and this tends to 1, the mgf of the constant 0. So $Z_n \xrightarrow{d} 0$.
2. The base is $1 + \frac{c_n}{n}$ with $c_n = -2 + \frac1n \to -2$, so the limit is $e^{-2}$.
3. $\mathbb{E}[X^2] = \int_1^\infty 3x^{-2} \, dx = 3$ is finite. For each $t > 0$, $e^{tx} x^{-4} \to \infty$ as $x \to \infty$, so $\mathbb{E}[e^{tX}] = \infty$. The mgf is finite only for $t \le 0$, and not on an interval around 0.
:::

::: answer chk:clt-mgf-proof
1. Independence is used in step 2: the mgf of the sum is the product of the mgfs. The same law is used to write the product as the power of one function $M_Y$.
2. $\cosh s = 1 + \frac{s^2}{2} + \frac{s^4}{24} + \cdots$. With $s = \frac{t}{\sqrt n}$, $\cosh\frac{t}{\sqrt n} = 1 + \frac{c_n}{n}$ with $c_n = \frac{t^2}{2} + \frac{t^4}{24n} + \cdots \to \frac{t^2}{2}$. @lem:clt-exp-limit gives the limit $e^{t^2/2}$.
3. @lem:clt-exp-limit needs $c_n \to \frac{t^2}{2}$. If $\rho$ is only bounded, $c_n$ can tend to another number or have no limit, and the limit of the power can be different from $e^{t^2/2}$.
:::

::: answer chk:clt-general
1. @thm:clt applies, since the variance is $3 - \frac94 = \frac34$, which is finite. @thm:clt-mgf does not, since the law has no mgf near 0.
2. $s_n^2 = \sum_{k=1}^n k^2 \approx \frac{n^3}{3}$, and $\sum_{k=1}^n \mathbb{E}|X_k|^3 = \sum k^3 \approx \frac{n^4}{4}$. The ratio in Lyapunov's condition with $\delta = 1$ is about $\frac{n^4/4}{(n^3/3)^{3/2}} = \frac{3^{3/2}}{4\sqrt n} \to 0$, so the condition holds.
3. Here $s_n = 1$, and the sum in @eq:clt-lindeberg is $\mathbb{E}[X_1^2 \, \mathbf{1}\{|X_1| > \varepsilon\}]$, a fixed positive number. The condition fails. But $\frac{S_n}{s_n} = X_1$ is exactly normal. Lindeberg's condition is sufficient for the theorem; it is not necessary.
:::

::: answer chk:clt-uses
1. The mean is 50 and the standard deviation is 5. Without the correction, $\Phi(\frac{40 - 50}{5}) = \Phi(-2) \approx 0.0228$. With it, $\Phi(\frac{40.5 - 50}{5}) = \Phi(-1.9) \approx 0.0287$. The exact value is $0.0284$.
2. $12.3 \pm 1.96 \cdot \frac{2.0}{\sqrt{400}} = 12.3 \pm 0.196$, so the interval is $[12.10, 12.50]$.
3. $1.96 \cdot \frac{1}{2\sqrt n} \le 0.01$ gives $n \ge 98^2 = 9604$.
:::

::: answer chk:clt-berry-esseen
1. $\rho = \mathbb{E}|U - \frac12|^3 = 2\int_0^{1/2} x^3 \, dx = \frac{1}{32}$, and $\sigma^3 = 12^{-3/2}$. So $\frac{\rho}{\sigma^3} = \frac{12^{3/2}}{32} \approx 1.299$.
2. The bound is $\frac{0.4748}{\sqrt n} < 0.01$ when $n > 47.48^2 \approx 2254.4$, so $n \ge 2255$.
3. Let the distribution function of $Z_n$ jump by $J$ at a point $x_0$. At points a little to the left of $x_0$ it is near $F_n(x_0-)$, and at $x_0$ it is $F_n(x_0-) + J$. The function $\Phi$ is continuous, so near $x_0$ it is close to one number $\Phi(x_0)$. This number differs from $F_n(x_0-)$ or from $F_n(x_0-) + J$ by at least $\frac J2$.
:::

## Exercises

::: solution exr:clt-normal-binomial
The mean is 50 and the standard deviation is 5. Without the correction, $\mathbb{P}(S \ge 60) \approx 1 - \Phi(2) = 0.02275$. With it, $1 - \Phi\big(\frac{59.5 - 50}{5}\big) = 1 - \Phi(1.9) = 0.02872$. The errors are $0.0057$ and $0.0003$, so the correction makes the error 20 times smaller.
:::

::: solution exr:clt-normal-poisson
The mean is 100 and the standard deviation is 10. With the correction, $\mathbb{P}(X \le 90) \approx \Phi\big(\frac{90.5 - 100}{10}\big) = \Phi(-0.95) = 0.1711$. Without it, $\Phi(-1) = 0.1587$. The exact value is $0.1714$. A Poisson variable with the mean 100 has the law of a sum of 100 independent Poisson variables with the mean 1, which have a finite variance, so @thm:clt applies. @ex:clt-poisson-normal gives the same result through the mgf.
:::

::: solution exr:clt-standardize
1. $\mathbb{E}[\overline{U}] = \frac12$ and $\operatorname{Var}(\overline{U}) = \frac{1}{12 \cdot 50} = \frac{1}{600}$, so the standard deviation is $\frac{1}{\sqrt{600}} \approx 0.0408$.
2. $Z_{50} = \sqrt{600}\,(\overline{U} - \frac12)$.
3. $\mathbb{P}(\overline{U} > 0.55) = \mathbb{P}(Z_{50} > 0.05\sqrt{600}) \approx 1 - \Phi(1.225) \approx 0.110$.
:::

::: solution exr:clt-dice-sum
The sum has the mean 350 and the standard deviation $\sqrt{100 \cdot 35/12} \approx 17.08$. With the correction, $\mathbb{P}(S \le 330) \approx \Phi\big(\frac{330.5 - 350}{17.08}\big) = \Phi(-1.142) \approx 0.1268$, against the exact $0.12695$. For the upper 1 percent, $1 - \Phi(z) = 0.01$ gives $z = 2.326$. Then $\mathbb{P}(S \ge c + 1) \approx 1 - \Phi\big(\frac{c + 0.5 - 350}{17.08}\big) = 0.01$ gives $c + 0.5 \approx 389.7$, so $c \approx 389$.
:::

::: solution exr:clt-uniform-twelve
1. $\mathbb{E}[W] = 12 \cdot \frac12 - 6 = 0$, and $\operatorname{Var}(W) = 12 \cdot \frac{1}{12} = 1$ by @thm:variance-of-sum.
2. $W = \frac{1}{\sqrt{12}}(Y_1 + \cdots + Y_{12})$ with the $Y_i$ independent, with the mean 0 and the variance 1. In $\mathbb{E}[(Y_1 + \cdots + Y_{12})^4]$ only the terms $Y_i^4$ and $Y_i^2 Y_j^2$ have a mean that is not 0. There are 12 of the first kind and $3 \cdot 12 \cdot 11$ of the second. So $\mathbb{E}[W^4] = \frac{12 \cdot \frac95 + 396}{144} = 2.9$, a little less than 3. The tails of $W$ are lighter than the normal tails.
3. $|W| \le 6$ always, so $\mathbb{P}(|W| > 6) = 0$. The normal law gives $2 \cdot 10^{-9}$. For the centre $W$ is good, but it has no far tails. A simulation of rare events with $W$ would never see them. Chapter 13 gives exact methods.
:::

::: solution exr:clt-monte-carlo-samples
1. $\mathbb{E}[e^U] = e - 1$ and $\mathbb{E}[e^{2U}] = \frac{e^2 - 1}{2}$, so $\operatorname{Var}(e^U) = \frac{e^2 - 1}{2} - (e - 1)^2 \approx 0.2420$, and $\sigma \approx 0.492$.
2. $1.96 \cdot \frac{0.492}{\sqrt n} \le 0.001$ gives $n \ge 930{,}000$ approximately.
3. Hoeffding asks for $2e^{-2n\varepsilon^2/(e - 1)^2} \le 0.05$, so $n \ge \frac{(e - 1)^2 \ln 40}{2 \cdot 10^{-6}} \approx 5.45$ million, almost 6 times as many.
:::

::: solution exr:clt-poll-small-p
The function $p(1 - p)$ increases on $[0, \frac12]$, so $p(1 - p) \le 0.09$ for $p \le 0.1$. The condition $1.96\sqrt{0.09/n} \le 0.03$ gives $n \ge \frac{1.96^2 \cdot 0.09}{0.0009} = 384.2$, so 385 people are enough. Without the knowledge $p \le 0.1$, the poll of @ex:clt-poll needed 1068. Some knowledge of $p$ saves almost two thirds of the sample.
:::

::: solution exr:clt-sample-sd
Expand the square: $\sum_i (X_i - \overline{X}_n)^2 = \sum_i X_i^2 - 2\overline{X}_n \sum_i X_i + n\overline{X}_n^2 = \sum_i X_i^2 - n\overline{X}_n^2$. Divide by $n - 1$ to get the formula. The variables $X_i^2$ are i.i.d. with the finite mean $\sigma^2 + \mu^2$, so $\frac1n\sum X_i^2 \to \sigma^2 + \mu^2$ almost surely by the strong law. Also $\overline{X}_n \to \mu$ almost surely. Both hold outside an event with the probability 0, since the union of two such events has the probability 0. There, $s_n^2 \to 1 \cdot (\sigma^2 + \mu^2 - \mu^2) = \sigma^2$, and $s_n \to \sigma$ because the square root is continuous.
:::

::: solution exr:clt-maximum-uniform
For $x \ge 0$ and $n > x$, $\mathbb{P}(n(1 - M_n) > x) = \mathbb{P}(M_n < 1 - \frac xn) = (1 - \frac xn)^n \to e^{-x}$ by @prop:elem-exp-limit. So $\mathbb{P}(n(1 - M_n) \le x) \to 1 - e^{-x}$ for $x \ge 0$, and both sides are 0 for $x < 0$. This is the exponential law with the mean 1. For $n = 1000$, $\mathbb{P}(M_{1000} < 0.999) = \mathbb{P}(1000(1 - M_{1000}) > 1) \approx e^{-1} \approx 0.368$. The exact value is $0.999^{1000} \approx 0.3677$.
:::

::: solution exr:clt-galton
The test `TestBoardHundredRows` of the package does this with the seed $(2026, 2)$.

1. Bin 50 holds 7975 balls. Its mean is $7958.9$, and the local form gives $100000 \cdot \frac{\varphi(0)}{5} = 7978.8$. The standard deviation of the count is about $\sqrt{7958.9 \cdot 0.92} \approx 86$, so the count is well within the noise.
2. The bins 31 to 69 have an expected count of at least 5; there are 39 of them. The statistic is $32.23$. Its mean for a correct board is about 38, so the value is normal.
3. The bins $k \le 29$ and $k \ge 71$, 60 bins in all, have an expected count below 1. Bin 0 has the probability $2^{-100} \approx 7.9 \cdot 10^{-31}$, so one waits on average for $2^{100} \approx 1.3 \cdot 10^{30}$ balls.
:::

::: solution exr:clt-sup-distance
The test `TestBernoulliTenth` of the package does this, with the seeds $(2026, 300)$, $(2026, 301)$ and $(2026, 302)$. It found $D_n = 0.2353$, $0.0822$ and $0.0284$, so $\sqrt n \, D_n = 0.744$, $0.822$ and $0.897$. All three are below the Berry-Esseen value $1.298$. The exact distance at $n = 1000$ is $\frac{0.841}{\sqrt{1000}} = 0.0266$. The empirical distribution function of 100000 copies differs from the true one by up to about $0.003$, and the supremum picks up this noise at its worst point. So the estimate is a little too large.
:::

::: solution exr:clt-lean
The conditions of the exercise are those of the Mathlib theorem, so the proof is one line:

```lean
open MeasureTheory ProbabilityTheory Filter Topology

example {Ω Ω' : Type*} [MeasurableSpace Ω] [MeasurableSpace Ω']
    {P : Measure Ω} [IsProbabilityMeasure P] {P' : Measure Ω'} [IsProbabilityMeasure P']
    (X : ℕ → Ω → ℝ) (Y : Ω' → ℝ)
    (hY : HasLaw Y (gaussianReal 0 Var[X 0; P].toNNReal) P')
    (hX : MemLp (X 0) 2 P) (hindep : iIndepFun X P)
    (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    TendstoInDistribution (fun n ω ↦ (√n)⁻¹ * (∑ k ∈ Finset.range n, X k ω - n * P[X 0]))
      atTop Y (fun _ ↦ P) P' :=
  tendstoInDistribution_inv_sqrt_mul_sum_sub hY hX hindep hident
```

The limit `Y` has the variance $\sigma^2$, not 1, so there is no division by $\sigma$. The standardized sum of @thm:clt is $\frac1\sigma$ times the sequence of the statement. By @prop:clt-affine with $a_n = \frac1\sigma$ and $b_n = 0$, it converges in distribution to $\frac{Y}{\sigma}$, which is standard normal. The condition `MemLp (X 0) 2 P` says that $\mathbb{E}[X_0^2] < \infty$, the finite variance.
:::

::: solution exr:clt-berry-esseen-n
For a die, $\frac{\rho}{\sigma^3} = 1.280$, and $\frac{0.4748 \cdot 1.280}{\sqrt n} < 0.01$ gives $n \ge 3693$. For the Bernoulli law with $p = 0.1$, the ratio is $2.733$ and $n \ge 16{,}843$. For the fair coin, $\frac{0.399}{\sqrt n} < 0.01$ gives $n \ge 1592$, while the bound asks for $n \ge 2255$. For the coin the bound is wasteful only by a factor of $1.4$ in $n$.
:::

::: hint exr:clt-fixed-point
1. The mgf of $\frac{W + W'}{\sqrt2}$ is $M(\frac{t}{\sqrt2})^2$ by @thm:mgf-sum-independent. Apply the identity $k$ times.
2. As in @eq:clt-mgf-taylor, $M(s) = 1 + \frac{s^2}{2} + o(s^2)$. With $n = 2^k$, $M(\frac{t}{\sqrt n})^n \to e^{t^2/2}$ by @lem:clt-exp-limit, but the left side is $M(t)$ for each $k$. Finish with @thm:mgf-uniqueness and @prop:mgf-normal.
:::

::: hint exr:clt-de-moivre-full
1. Write $\binom{2m}{m + d} / \binom{2m}{m}$ as a quotient of factorials, and cancel.
2. $\ln\frac{m - j + 1}{m + j} = \ln\big(1 - \frac{2j - 1}{m + j}\big)$, which is $-\frac{2j - 1}{m} + O\big(\frac{d^2}{m^2}\big)$ for $j \le d$. The sum of $2j - 1$ over $j = 1, \ldots, d$ is $d^2$, and $\frac{d^2}{m} = \frac{2d^2}{n}$. The errors add up to $O(\frac{d^3}{m^2})$, which tends to 0.
3. $\binom{2m}{m} 4^{-m} \sim \frac{1}{\sqrt{\pi m}}$ by @thm:stirling. Put the two parts together and compare with $\frac{2}{\sqrt n}\varphi\big(\frac{2d}{\sqrt n}\big)$.
:::

::: hint exr:clt-gamma
Write $(n - 1)! = \frac{n!}{n}$ and use Stirling's formula for $n!$. With $x = n + \sqrt n z$, $\ln(x^{n-1}e^{-x}) = (n - 1)\ln n + (n - 1)\ln(1 + \frac{z}{\sqrt n}) - n - \sqrt n z$. Expand $\ln(1 + u) = u - \frac{u^2}{2} + O(u^3)$; the terms of the order $\sqrt n$ cancel, and $-\frac{z^2}{2}$ remains. For the peak, set the derivative of $(n - 1)\ln x - x$ to 0.
:::

::: hint exr:clt-cauchy
1. The standard Cauchy law has $\mathbb{P}(|X| \le 1) = \frac{2}{\pi}\arctan 1 = \frac12$.
2. $\mathbb{P}(|\sqrt n \, \overline{X}_n| \le a) = \frac2\pi \arctan\frac{a}{\sqrt n} \to 0$. If the limit $W$ existed, then $\mathbb{P}(-a < W \le a) = 0$ at the points of continuity $\pm a$, for each such $a$, which is impossible.
3. $a_n = n$: $\frac{S_n}{n} = \overline{X}_n$ is standard Cauchy for each $n$.
:::

::: hint exr:clt-lindeberg
1. On the event, $\frac{|X_k - \mu_k|}{\varepsilon s_n} > 1$, so $(X_k - \mu_k)^2 \le \frac{|X_k - \mu_k|^{2+\delta}}{(\varepsilon s_n)^{\delta}}$. Sum over $k$ and divide by $s_n^2$.
2. Split $\sigma_k^2 = \mathbb{E}[(X_k - \mu_k)^2]$ on the events $|X_k - \mu_k| \le \varepsilon s_n$ and $|X_k - \mu_k| > \varepsilon s_n$. The first part is at most $\varepsilon^2 s_n^2$.
3. $|X_k| \le n^a$ for $k \le n$, and $s_n^2 = \frac13 \sum_{k \le n} k^{2a} \ge c \, n^{2a+1}$. So $\frac{n^a}{s_n} \to 0$, and the indicators vanish for large $n$.
4. $\frac{\sigma_n^2}{s_n^2} \to \frac34$. The sum $S_n$ takes the $2^n$ values $\pm 2 \pm 4 \pm \cdots \pm 2^n$ with equal probabilities, and these are evenly spaced. The limit of $\frac{S_n}{s_n}$ is uniform on $[-\sqrt3, \sqrt3]$, not normal.
:::
