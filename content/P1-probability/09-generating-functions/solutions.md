---
title: Solutions
---

## Check yourself

::: answer chk:gf-pgf
1. $(1 + s)^3 / 8 = (\frac12 + \frac12 s)^3$, the pgf of $\operatorname{Bin}(3, \frac12)$. The coefficient of $s^2$ is $\mathbb{P}(X = 2) = \frac38$, and $G'(1) = 3 \cdot 2^2 / 8 = \frac32$.
2. $G(s) = \frac{1}{n + 1} (1 + s + \cdots + s^n) = \dfrac{1 - s^{n+1}}{(n + 1)(1 - s)}$.
3. (a) Yes: $X = 2$ with the probability 1. (b) No: the coefficient of $s^2$ is $-\frac12 < 0$, and by @prop:gf-pgf-properties the coefficients of a pgf are probabilities. (c) Yes: $s \, e^{s-1}$ is $s$ times the pgf of $\operatorname{Poisson}(1)$, so it is the pgf of $1 + Y$ with $Y \sim \operatorname{Poisson}(1)$.
:::

::: answer chk:gf-sums
1. $(\frac12 + \frac12 s)^3 (\frac12 + \frac12 s)^5 = (\frac12 + \frac12 s)^8$, so $X + Y \sim \operatorname{Bin}(8, \frac12)$.
2. $X + Y \sim \operatorname{Poisson}(3)$, so $\mathbb{P}(X + Y = 1) = 3 e^{-3} \approx 0.149$.
3. By @prop:gf-random-sum, the pgf is $G_N(\frac23 + \frac13 s) = \big( \frac12 + \frac12 (\frac23 + \frac13 s) \big)^{10} = (\frac56 + \frac16 s)^{10}$. The number of kept letters has the law $\operatorname{Bin}(10, \frac16)$.
:::

::: answer chk:gf-branching
1. $G(s) = \frac12 + \frac12 s^2$, so $\mu = 1$. Here $p_1 = 0 < 1$, and @thm:extinction-probability gives $q = 1$.
2. $G(s) = (\frac14 + \frac34 s)^2$. The equation $G(s) = s$ is $9s^2 - 10 s + 1 = 0$, with the roots $\frac19$ and 1. So $q = \frac19$.
3. The process dies out exactly when each of the three families dies out. The three families are independent, and each dies out with the probability $q$.
:::

::: answer chk:gf-mgf
1. $M_X(t) = \frac12 (e^t + e^{-t}) = \cosh t = \sum_k t^{2k} / (2k)!$. The coefficient of $t^4$ is $\frac{1}{4!}$, so $\mathbb{E}[X^4] = 1$. This is also clear from $X^4 = 1$.
2. $M_X(t) = e^{2t^2}$ by @prop:mgf-normal. Then $M_X''(t) = (4 + 16 t^2) e^{2t^2}$, so $\mathbb{E}[X^2] = 4$.
3. $M_X'(t) = 6 (1 - 2t)^{-4}$, so $\mathbb{E}[X] = 6$. This is the mgf of $\operatorname{Gamma}(3, \frac12)$, with the mean $3 / \frac12 = 6$.
:::

::: answer chk:gf-uniqueness
1. By @thm:mgf-sum-independent, $M_Y(t) = e^{5(e^t - 1)} / e^{2(e^t - 1)} = e^{3(e^t - 1)}$, the mgf of $\operatorname{Poisson}(3)$. By @thm:mgf-uniqueness, $Y \sim \operatorname{Poisson}(3)$.
2. $e^{2t + 8t^2} = e^{\mu t + \sigma^2 t^2/2}$ with $\mu = 2$ and $\sigma^2 = 16$, so $X \sim \mathcal{N}(2, 16)$ by @prop:mgf-normal and @thm:mgf-uniqueness.
3. The theorem needs an mgf that is finite on an interval $(-h, h)$. The lognormal mgf is infinite for each $t > 0$, so the theorem does not apply.
:::

::: answer chk:gf-forward
1. $M_X(t) = e^{e^t - 1}$. With $e^t = 4$, the bound is $4^{-4} e^{3} = e^3 / 256 \approx 0.078$. The exact value is $1 - e^{-1} (1 + 1 + \frac12 + \frac16) \approx 0.019$.
2. For the Cauchy law $M_X(t) = \infty$ for each $t > 0$, so the bound says only $\mathbb{P}(X \ge a) \le \infty$.
:::

## Exercises

::: solution exr:gf-classic-pgfs
1. $G(s) = \mathbb{E}[s^{X+1}] = s (q + ps)^n$. Then $G'(s) = (q + ps)^n + nps (q + ps)^{n-1}$, and $G'(1) = 1 + np$.
2. $G(s) = \mathbb{E}[(s^2)^Y] = e^{\lambda (s^2 - 1)}$. Then $G'(1) = 2\lambda$.
3. The number $X$ of failures has $\mathbb{P}(X = k) = q^k p$ for $k \ge 0$. So $G(s) = \sum_k p (qs)^k = \dfrac{p}{1 - qs}$ for $|s| < 1/q$, and $G'(1) = pq/(1 - q)^2 = q/p$.
:::

::: solution exr:gf-read-pmf
1. $\frac14 (s + s^2)^2 = \frac14 s^2 + \frac12 s^3 + \frac14 s^4$. So $\mathbb{P}(X = 2) = \frac14$, $\mathbb{P}(X = 3) = \frac12$ and $\mathbb{P}(X = 4) = \frac14$, and the mean is 3. $X$ is the sum of two independent variables that are 1 or 2 with the probability $\frac12$ each.
2. $\frac{1}{2 - s} = \frac12 \sum_{k \ge 0} (s/2)^k$. So $\mathbb{P}(X = k) = 2^{-(k+1)}$ for $k \ge 0$: $X + 1 \sim \operatorname{Geom}(\frac12)$. The mean is $G'(1) = 1/(2 - 1)^2 = 1$.
:::

::: solution exr:gf-classic-mgfs
1. $M(t) = G(e^t) = (q + p e^t)^n$, finite for all $t$.
2. $M(t) = \sum_{k \ge 1} q^{k-1} p e^{tk} = \dfrac{p e^t}{1 - q e^t}$, finite for $q e^t < 1$, that is $t < \log(1/q)$.
3. For $|t| < 1$, $M(t) = \frac12 \int_0^\infty e^{(t - 1) x} \, dx + \frac12 \int_0^\infty e^{-(t + 1) x} \, dx = \frac12 \big( \frac{1}{1 - t} + \frac{1}{1 + t} \big) = \frac{1}{1 - t^2}$. For $|t| \ge 1$ one of the integrals is infinite. The series $1 + t^2 + t^4 + \cdots$ gives $\mathbb{E}[X] = 0$ and $\mathbb{E}[X^2] = 2! \cdot 1 = 2$, so $\operatorname{Var}(X) = 2$.
:::

::: solution exr:gf-dice-three
As in @ex:gf-three-dice, the coefficient of $s^9$ in $G(s)^3$ is the coefficient of $s^6$ in $(1 - 3s^6 + \cdots)(1 - s)^{-3}$, which is $\binom82 - 3 \binom22 = 28 - 3 = 25$. So $\mathbb{P}(\text{sum} = 9) = \frac{25}{216}$, against $\frac{27}{216}$ for the sum 10. The six partitions are not equally likely. The 216 ordered outcomes are, and a partition with three different faces, as $6 + 2 + 1$, comes from 6 ordered outcomes, while $3 + 3 + 3$ comes from one. The partitions of 9 have the counts $6, 6, 3, 3, 6, 1$, and those of 10 have $6, 6, 3, 3, 6, 3$.
:::

::: solution exr:gf-normal-sum
1. By @thm:mgf-sum-independent and @prop:mgf-normal, $M_{X+Y}(t) = e^{(\mu_1 + \mu_2) t + (\sigma_1^2 + \sigma_2^2) t^2 / 2}$, the mgf of $\mathcal{N}(\mu_1 + \mu_2, \sigma_1^2 + \sigma_2^2)$. This mgf is finite for all $t$, so @thm:mgf-uniqueness gives the law.
2. $-Y \sim \mathcal{N}(-\mu_2, \sigma_2^2)$ by @thm:normal-affine, and it is independent of $X$. So $X - Y \sim \mathcal{N}(\mu_1 - \mu_2, \sigma_1^2 + \sigma_2^2)$. The variances add also for a difference.
3. Let $W$ and $H$ be the heights. Then $W - H \sim \mathcal{N}(-13, 113)$, and $\mathbb{P}(W > H) = \mathbb{P}(W - H > 0) = 1 - \Phi(13 / \sqrt{113}) \approx 1 - \Phi(1.22) \approx 0.11$.
:::

::: solution exr:gf-exponential-moments
1. For $|t| < \lambda$, $M(t) = \frac{1}{1 - t/\lambda} = \sum_n t^n / \lambda^n$. By @thm:mgf-moments the coefficient of $t^n$ is $\mathbb{E}[X^n] / n!$, so $\mathbb{E}[X^n] = n! / \lambda^n$.
2. Let $m_n = \mathbb{E}[X^n] = \int_0^\infty x^n \lambda e^{-\lambda x} \, dx$. Integration by parts with $u = x^n$ and $dv = \lambda e^{-\lambda x} dx$ gives $m_n = [-x^n e^{-\lambda x}]_0^\infty + n \int_0^\infty x^{n-1} e^{-\lambda x} \, dx = \frac{n}{\lambda} m_{n-1}$ for $n \ge 1$. With $m_0 = 1$, induction gives $m_n = n! / \lambda^n$.
3. With $m = 1/\lambda$, $\mathbb{E}[(X - m)^3] = \mathbb{E}[X^3] - 3m \mathbb{E}[X^2] + 3m^2 \mathbb{E}[X] - m^3 = \frac{6}{\lambda^3} - \frac{6}{\lambda^3} + \frac{3}{\lambda^3} - \frac{1}{\lambda^3} = \frac{2}{\lambda^3}$. The positive value shows the long right tail.
:::

::: solution exr:gf-pgf-variance
1. $G(s) = ps/(1 - qs)$, $G'(s) = p/(1 - qs)^2$ and $G''(s) = 2pq/(1 - qs)^3$. So $G'(1) = 1/p$ and $G''(1) = 2q/p^2$, and $\operatorname{Var}(X) = \frac{2q}{p^2} + \frac1p - \frac{1}{p^2} = \frac{2q + p - 1}{p^2} = \frac{q}{p^2}$.
2. Let $H = G^r$. Then $H' = r G^{r-1} G'$ and $H'' = r(r-1) G^{r-2} (G')^2 + r G^{r-1} G''$. At $s = 1$, with $G(1) = 1$: $H'(1) = r/p$ and $H''(1) = r(r-1)/p^2 + 2rq/p^2$. So the mean is $r/p$, and the variance is $\frac{r(r-1) + 2rq}{p^2} + \frac{r}{p} - \frac{r^2}{p^2} = \frac{r(2q + p - 1)}{p^2} = \frac{rq}{p^2}$.
:::

::: solution exr:gf-branching-compute
1. `Law{0.25, 0.25, 0.5}.Extinction(1e-12, 1000)` returns 0.5, and `Frequency` with the seed of the test, $n = 100$, $M = 1000$ and 10000 runs returns 0.5026.
2. Build the law with $p_k = e^{-1.5} 1.5^k / k!$ for $k < 20$ and the rest on 20. The iteration reaches $q = 0.41719$ after 55 steps with the tolerance $10^{-12}$. The simulation with the same settings gives 0.4130. The standard deviation of a fraction of 10000 runs is about $\sqrt{0.42 \cdot 0.58 / 10000} \approx 0.005$, so the difference is within one standard deviation.
3. `Extinction(0, n)` makes $n$ steps and returns $q_n$. The values $1 - q_n$ are 0.158, 0.0194 and 0.00199, against $2/n = 0.2$, 0.02 and 0.002. In the critical case $1 - q_n$ falls to 0 slowly, like $2/(\sigma^2 n)$, and here $\sigma^2 = 1$. With the seed of the test and 10000 runs, the fraction alive after 100 generations is 0.0181, close to $1 - q_{100} = 0.0194$.
:::

::: solution exr:gf-lean-mgf-normal
The theorem takes the hypothesis on the law and the point $t$:

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} {X : Ω → ℝ}
    (μ : ℝ) (v : NNReal) (hX : HasLaw X (gaussianReal μ v) P) (t : ℝ) :
    mgf X P t = Real.exp (μ * t + v * t ^ 2 / 2) :=
  mgf_gaussianReal hX t
```

The variance $v$ is in `NNReal`, the type of real numbers $\ge 0$, and Lean casts it to $\mathbb{R}$ in the formula. With $v = 0$ the law `gaussianReal μ 0` is the point mass at $\mu$, and the formula gives $e^{\mu t}$, the mgf of the constant $\mu$. The book requires $\sigma > 0$ in @def:normal-law, so Mathlib's statement is a little more general.
:::

::: solution exr:gf-binary-branching
1. $G(s) = q + ps^2$ and $\mu = 2p$. The equation $ps^2 - s + q = 0$ has the roots $s = 1$ and $s = q/p$, because their sum is $1/p$ and their product is $q/p$.
2. By @thm:extinction-probability, $q_{\text{ext}}$ is the smallest fixed point in $[0, 1]$. If $p \le \frac12$, then $q/p \ge 1$, and the smallest fixed point in $[0, 1]$ is 1. If $p > \frac12$, it is $q/p < 1$. In both cases it is $\min(1, q/p)$.
3. For $p = 0.6$ the extinction probability is $0.4 / 0.6 = \frac23$. By the second generation it is $q_2 = G(G(0)) = G(0.4) = 0.4 + 0.6 \cdot 0.16 = 0.496$.
:::

::: solution exr:gf-random-sum-mean
1. $G_S = G_N \circ G_X$, so $G_S'(s) = G_N'(G_X(s)) \, G_X'(s)$. Let $s$ increase to 1. Then $G_X(s) \to 1$, and by @prop:gf-pgf-moments $\mathbb{E}[S] = \mathbb{E}[N] \, \mathbb{E}[X_1]$.
2. $G_S'' = G_N''(G_X) (G_X')^2 + G_N'(G_X) \, G_X''$. With $m = \mathbb{E}[X_1]$, at $s = 1$ this gives $\mathbb{E}[S(S - 1)] = \mathbb{E}[N(N - 1)] m^2 + \mathbb{E}[N] \, \mathbb{E}[X_1 (X_1 - 1)]$. By @prop:gf-pgf-moments,
$$ \operatorname{Var}(S) = \mathbb{E}[N(N-1)] m^2 + \mathbb{E}[N] \, \mathbb{E}[X_1(X_1 - 1)] + \mathbb{E}[N] m - \mathbb{E}[N]^2 m^2 . $$
Put $\mathbb{E}[N(N-1)] = \operatorname{Var}(N) + \mathbb{E}[N]^2 - \mathbb{E}[N]$ and $\mathbb{E}[X_1(X_1 - 1)] = \operatorname{Var}(X_1) + m^2 - m$. The terms with $\mathbb{E}[N]^2 m^2$, $\mathbb{E}[N] m^2$ and $\mathbb{E}[N] m$ cancel, and $\operatorname{Var}(S) = \mathbb{E}[N] \operatorname{Var}(X_1) + \operatorname{Var}(N) m^2$.
3. With $N \sim \operatorname{Poisson}(\lambda)$ and $X_i \sim \operatorname{Ber}(p)$: $\lambda p (1 - p) + \lambda p^2 = \lambda p$, the variance of $\operatorname{Poisson}(\lambda p)$.
:::

::: hint exr:gf-extinction-markov
1. $\mathbb{P}(Z_n \ge 1) \le \mathbb{E}[Z_n] = \mu^n \to 0$, and $\{Z_n \ge 1\}$ decreases to the event of no extinction. For the time $T$ of extinction, $\mathbb{E}[T] = \sum_{n \ge 0} \mathbb{P}(T > n) \le \sum_n \mu^n$ by @prop:tail-formula.
2. $H(s) = G(s) - s$ has $H(1) = 0$ and $H'(s) = G'(s) - 1 < G'(1) - 1 = 0$ on $[0, 1)$, because $G'$ is strictly increasing when $p_k > 0$ for some $k \ge 2$. If all $p_k = 0$ for $k \ge 2$, then $\mu = p_1 < 1$. So $H$ is strictly decreasing, and $H(s) > 0$ for $s < 1$. The limit $q$ of $q_n$ is a fixed point, so $q = 1$.
3. $H(1) = 0$ and $H'(1) = \mu - 1 > 0$, so $H(s) < 0$ for $s < 1$ near 1. Since $H(0) = p_0 \ge 0$, @thm:intermediate-value gives a fixed point $s_0 < 1$, and $q_n \le s_0$ for all $n$ by induction, since $G$ is increasing.
:::

::: hint exr:gf-mgf-sum
1. By @thm:mgf-sum-independent, $M_{\bar X}(t) = \mathbb{E}[e^{(t/n)(X_1 + \cdots + X_n)}] = M(t/n)^n$.
2. $\big( e^{\mu t/n + \sigma^2 t^2 / (2n^2)} \big)^n = e^{\mu t + (\sigma^2/n) t^2/2}$, so $\bar X \sim \mathcal{N}(\mu, \sigma^2/n)$. For the exponential law, $(1 - t/(n\lambda))^{-n}$ is the mgf of $\operatorname{Gamma}(n, n\lambda)$.
3. $n \log M(t/n) = n \big( mt/n + O(1/n^2) \big) \to mt$, by @thm:mgf-moments and $\log(1 + x) = x + O(x^2)$. The limit $e^{mt}$ is the mgf of the constant $m$: the mean $\bar X$ approaches $m$. Chapter 10 proves this law of large numbers, and Chapter 11 uses the next term of the series.
:::

::: hint exr:gf-generation-variance
1. $G_{n+1}'(s) = G_n'(G(s)) \, G'(s)$ and $G_{n+1}''(s) = G_n''(G(s)) \, G'(s)^2 + G_n'(G(s)) \, G''(s)$. At $s = 1$ use $G_n''(1) = v_n + \mu^{2n} - \mu^n$ and $G''(1) = \sigma^2 + \mu^2 - \mu$.
2. Check that the formula satisfies the recursion and $v_1 = \sigma^2$.
3. $Z_n$ is 0 with a probability close to 1, and large on a small event. The mean $1 = \mathbb{E}[Z_n]$ comes from the rare large values.
:::

::: hint exr:gf-loaded-dice-impossible
The sum would have the pgf $s^2 a(s) \, b(s) = \frac{1}{11} s^2 (1 + s + \cdots + s^{10})$. For $s \ne 1$, $1 + s + \cdots + s^{10} = (1 - s^{11})/(1 - s)$, which is not 0, and at $s = 1$ the value is 11. So $a(s) \, b(s)$ has no real root. The coefficient of $s^{10}$ is $a_5 b_5 = \frac{1}{11} > 0$, so $a$ and $b$ both have the degree 5. A real polynomial of odd degree has a real root (@thm:intermediate-value), a contradiction.
:::

::: hint exr:gf-sicherman-dice
1. The pgf of the first die is $\frac16 (s + 2s^2 + 2s^3 + s^4) = \frac16 s (1 + s)(1 + s + s^2)$, and of the second $\frac16 s (1 + s)(1 + s + s^2)(1 - s + s^2)^2$. The product is $\big( \frac16 s (1 + s)(1 + s + s^2)(1 - s + s^2) \big)^2$.
2. Each pgf, times 6, is a product of the four factors with integer exponents. The value 6 at $s = 1$ forces one factor $1 + s$ and one factor $1 + s + s^2$, and positive faces force one factor $s$. Only the exponent of $1 - s + s^2$ is free, with the values 0, 1 or 2.
:::

::: hint exr:gf-family-names
1. $\sum_{k \ge 1} \frac15 (\frac35)^{k-1} = \frac15 \cdot \frac52 = \frac12$. Then $G(s) = \frac12 + \frac{s}{5 - 3s}$, and $\mu = G'(1) = \frac{5}{(5 - 3)^2} = \frac54$.
2. $G(s) = s$ gives $(5 - 3s)(s - \frac12) = s$, that is $6s^2 - 11s + 5 = 0$, with the roots $\frac56$ and 1. So $q = \frac56$.
3. $q^m = (\frac56)^m$. For $m = 10$ this is about 0.16.
4. Watson showed that $q$ is a fixed point of $G$, and he took the fixed point 1. @thm:extinction-probability shows that $q$ is the smallest fixed point, and it is less than 1 when $\mu > 1$.
:::
