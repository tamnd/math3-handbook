---
title: Solutions
---

## Check yourself

::: answer chk:cl-uniform
1. The event $\lvert E \rvert > 0.4$ is the union of two intervals of length 0.1. By @prop:cl-uniform-facts its probability is $0.2$. The standard deviation is $1/\sqrt{12} \approx 0.289$ cents.
2. The wait $W$ is $\operatorname{Unif}(0, 15)$. So $\mathbb{P}(W > 10) = \frac{5}{15} = \frac13$, and the mean wait is 7.5 minutes.
3. $\mathbb{E}[X^3] = \int_0^2 \frac{x^3}{2} \, dx = 2$. The map $x \mapsto 1 - x/2$ is affine and decreasing, and it maps $(0, 2)$ onto $(0, 1)$. By @thm:density-transform, $1 - X/2$ has the density $2 \cdot \frac12 = 1$ on $(0, 1)$, so it is $\operatorname{Unif}(0, 1)$.
:::

::: answer chk:cl-exponential
1. $\mathbb{P}(X > 1) = e^{-2} \approx 0.135$, $\mathbb{P}(1 < X \le 2) = e^{-2} - e^{-4} \approx 0.117$, and the median is $\ln 2 / 2 \approx 0.347$.
2. The rate is $\frac14$ per year. By @thm:exponential-memoryless, the probability is $\mathbb{P}(X > 2) = e^{-1/2} \approx 0.607$. The 3 years of work do not matter.
3. The rates are $0.1$, $0.05$ and $0.05$ per day. By @prop:cl-exponential-minimum the first failure is $\operatorname{Exp}(0.2)$, with the mean 5 days.
:::

::: answer chk:cl-normal
1. Here $\sigma = 2$. So $\mathbb{P}(X \le 13) = \Phi(1.5) \approx 0.9332$, $\mathbb{P}(8 < X \le 12) = 2\Phi(1) - 1 \approx 0.6826$, and $\mathbb{P}(X > 6) = 1 - \Phi(-2) = \Phi(2) \approx 0.9772$.
2. By @thm:normal-affine, $3 - 2Z \sim \mathcal{N}(3, 4)$. The equation $2\Phi(c) - 1 = 0.95$ gives $\Phi(c) = 0.975$, so $c \approx 1.96$.
3. From $n = 16$ to $n = 128$ the number of panels doubles three times. Each doubling divides the error by about $2^4 = 16$, since the error is about a constant times $h^4$. So the error is about $5.5 \cdot 10^{-7} / 4096 \approx 1.3 \cdot 10^{-10}$.
:::

::: answer chk:cl-gamma-beta
1. $\mathbb{E}[X] = \frac42 = 2$ and $\operatorname{Var}(X) = \frac44 = 1$. By @thm:gamma-mean-variance with $s = -1$, $\mathbb{E}[1/X] = \frac{\Gamma(3)}{\Gamma(4)} \cdot 2 = \frac{2 \cdot 2}{6} = \frac23$.
2. By @prop:cl-beta-function, $\mathrm{B}(2, 3) = \frac{1! \, 2!}{4!} = \frac{1}{12}$. So the density is $12 x (1 - x)^2$ on $(0, 1)$. The mean is $\frac25$. The derivative $12(1 - x)(1 - 3x)$ vanishes at $x = \frac13$, so the largest value is $f(\frac13) = 12 \cdot \frac13 \cdot \frac49 = \frac{16}{9} \approx 1.78$.
3. The maximum $M$ has the distribution function $x^{10}$ on $[0, 1]$, so $M \sim \operatorname{Beta}(10, 1)$. Then $\mathbb{P}(M < 0.8) = 0.8^{10} \approx 0.107$.
:::

::: answer chk:cl-normal-functions
1. $\mathbb{E}[V] = 4$ and $\operatorname{Var}(V) = 8$. The law $\chi^2(4)$ is $\operatorname{Gamma}(2, \frac12)$, with the density $\frac14 x e^{-x/2}$. Integration by parts gives $\mathbb{P}(V > 4) = e^{-2}(1 + 2) = 3e^{-2} \approx 0.406$. This is the formula of @sec:cl-gamma-beta for $Q(t)$, with $r = 2$, $\lambda = \frac12$ and $t = 4$.
2. By @prop:cl-cauchy-tangent, $F(x) = \frac14$ means $\arctan\big( (x - 1)/2 \big) = -\frac\pi4$, so $x = -1$. In the same way the upper quartile is $3$. So $\mathbb{P}(X > 3) = \frac14$.
3. $Y = e^X$ with $X \sim \mathcal{N}(0, 1)$. So $\mathbb{P}(Y \le 1) = \mathbb{P}(X \le 0) = \frac12$, and $\mathbb{P}(Y > e^2) = \mathbb{P}(X > 2) = 1 - \Phi(2) \approx 0.0228$.
:::

::: answer chk:cl-sampling
1. $-1 + 4U$ is $\operatorname{Unif}(-1, 3)$, by @prop:cl-uniform-facts. The formula $-2 \ln(1 - U)$ gives $\operatorname{Exp}(\frac12)$, and so does $-2 \ln U$.
2. The distribution function is $F(x) = x^2$ on $[0, 1]$, so $F^{-1}(u) = \sqrt u$. For $U = 0.25$ the sample is $0.5$.
3. The variance 9 gives $\sigma = 3$. So take $10 + 3 Z$, where $Z$ is the result of `Normal`. By @thm:normal-affine this is $\mathcal{N}(10, 9)$.
:::

## Exercises

::: solution exr:cl-normal-table
1. $\mathbb{P}(X > 130) = 1 - \Phi(2) \approx 0.0228$.
2. $\mathbb{P}(85 < X \le 115) = 2\Phi(1) - 1 \approx 0.6826$.
3. $\mathbb{P}(X \le 92.5) = \Phi(-0.5) = 1 - 0.6915 = 0.3085$.
4. $\Phi(1.645) = 0.95$, so the score is $100 + 15 \cdot 1.645 \approx 124.7$.
:::

::: solution exr:cl-exponential-waits
1. $\lambda = \frac15 = 0.2$ per minute.
2. $\mathbb{P}(W > 10) = e^{-2} \approx 0.135$ and $\mathbb{P}(W \le 1) = 1 - e^{-0.2} \approx 0.181$.
3. By @thm:exponential-memoryless, the probability is $\mathbb{P}(W \ge 5) = e^{-1} \approx 0.368$. The 8 minutes of waiting do not change it.
:::

::: solution exr:cl-uniform-basics
1. $f(x) = \frac16$ for $2 \le x \le 8$ and $f(x) = 0$ otherwise. $F(x) = 0$ for $x < 2$, $F(x) = (x - 2)/6$ for $2 \le x \le 8$, and $F(x) = 1$ for $x > 8$.
2. $\mathbb{P}(3 < X \le 5) = \frac26 = \frac13$. The mean is 5, and the variance is $\frac{36}{12} = 3$.
3. $\mathbb{P}(X > 5 \mid X > 3) = \frac{3/6}{5/6} = \frac35$, while $\mathbb{P}(X > 4) = \frac46 = \frac23$. They differ. After 1 unit of the possible range has passed, a further wait of 2 units is less likely than at the start, because the end at 8 comes nearer. The uniform law has memory.
:::

::: solution exr:cl-gamma-beta-values
1. $\Gamma(5) = 4! = 24$, and $\Gamma(\frac52) = \frac32 \cdot \frac12 \cdot \Gamma(\frac12) = \frac{3\sqrt\pi}{4} \approx 1.329$.
2. $\mathrm{B}(3, 3) = \frac{2! \, 2!}{5!} = \frac{4}{120} = \frac{1}{30}$. Also $\Gamma(3)\Gamma(3)/\Gamma(6) = 4/120$.
3. For the gamma law the mean is $3 / \frac12 = 6$ and the variance is $3 / \frac14 = 12$. For the beta law the mean is $\frac12$ and the variance is $\frac{9}{36 \cdot 7} = \frac{1}{28}$.
:::

::: solution exr:cl-normal-moments
1. All the moments exist, since $\lvert t \rvert^k \varphi(t) \le C_k e^{-t^2/4}$ for a constant $C_k$. Write $t^{n+2} \varphi(t) = t^{n+1} \cdot \big( -\varphi'(t) \big)$ and integrate by parts on $[-b, b]$. The boundary terms $\mp b^{n+1} \varphi(b)$ tend to 0 as $b \to \infty$, and the remaining integral is $(n + 1) \int_{-b}^{b} t^n \varphi(t) \, dt$. So $\mathbb{E}[Z^{n+2}] = (n + 1) \, \mathbb{E}[Z^n]$.
2. $\mathbb{E}[Z^3] = 2 \, \mathbb{E}[Z] = 0$ and $\mathbb{E}[Z^4] = 3 \, \mathbb{E}[Z^2] = 3$. By induction, $\mathbb{E}[Z^{2m}] = (2m - 1)(2m - 3) \cdots 3 \cdot 1 = \frac{(2m)!}{2^m \, m!}$.
3. $\mathbb{E}[\lvert Z \rvert] = 2 \int_0^\infty t \varphi(t) \, dt = 2 \big[ -\varphi(t) \big]_0^\infty = 2\varphi(0) = \sqrt{2/\pi} \approx 0.798$.
:::

::: solution exr:cl-exponential-min-max
1. $\min(X, Y) \sim \operatorname{Exp}(2\lambda)$, by @prop:cl-exponential-minimum.
2. $M \le t$ exactly when $X \le t$ and $Y \le t$. By independence, $F_M(t) = (1 - e^{-\lambda t})^2$ for $t \ge 0$, and $F_M(t) = 0$ for $t < 0$.
3. $\mathbb{E}[M] = \int_0^\infty \big( 1 - (1 - e^{-\lambda t})^2 \big) \, dt = \int_0^\infty (2 e^{-\lambda t} - e^{-2\lambda t}) \, dt = \frac2\lambda - \frac{1}{2\lambda} = \frac{3}{2\lambda}$.
4. With $\lambda = \frac{1}{1000}$, the mean is 1500 hours. The probability that both work after 1000 hours is $e^{-1} \cdot e^{-1} = e^{-2} \approx 0.135$.
:::

::: solution exr:cl-geometric-rounding
1. For an integer $n \ge 0$, $\lceil T \rceil > n$ exactly when $T > n$. So $\mathbb{P}(N > n) = e^{-\lambda n} = q^n$ with $q = e^{-\lambda}$. Also $N \ge 1$ with probability 1, since $\mathbb{P}(T = 0) = 0$. Then $\mathbb{P}(N = n) = q^{n-1} - q^n = q^{n-1}(1 - q)$ for $n \ge 1$, which is $\operatorname{Geom}(1 - e^{-\lambda})$.
2. $\mathbb{E}[N] = \frac{1}{1 - e^{-\lambda}}$. Then
$$ \mathbb{E}[N] - \mathbb{E}[T] = \frac{\lambda - 1 + e^{-\lambda}}{\lambda (1 - e^{-\lambda})} = \frac{\lambda^2/2 - \lambda^3/6 + \cdots}{\lambda^2 - \lambda^3/2 + \cdots} \to \frac12 . $$
Rounding up adds about half a unit on average, when the unit is small compared with the mean.
3. $\lambda = 0.1$, so $\mathbb{P}(N = 1) = 1 - e^{-0.1} \approx 0.0952$.
:::

::: solution exr:cl-lognormal
1. $\exp$ is strictly increasing, so $\mathbb{P}(Y \le e^\mu) = \mathbb{P}(X \le \mu) = \frac12$. The distribution function of $Y$ is continuous and strictly increasing on $(0, \infty)$, so $e^\mu$ is the only median.
2. By @thm:lotus, $\mathbb{E}[e^{sX}] = \int e^{sx} \frac{1}{\sigma\sqrt{2\pi}} e^{-(x - \mu)^2/(2\sigma^2)} \, dx$. The exponent is
$$ sx - \frac{(x - \mu)^2}{2\sigma^2} = -\frac{(x - \mu - s\sigma^2)^2}{2\sigma^2} + s\mu + \frac{s^2 \sigma^2}{2} . $$
What remains under the integral is the density of $\mathcal{N}(\mu + s\sigma^2, \sigma^2)$, whose integral is 1 by @thm:normal-density-integrates.
3. With $s = 1$ and $s = 2$: $\mathbb{E}[Y] = e^{\mu + \sigma^2/2}$ and $\mathbb{E}[Y^2] = e^{2\mu + 2\sigma^2}$. So $\operatorname{Var}(Y) = e^{2\mu + \sigma^2} (e^{\sigma^2} - 1)$.
4. The median is 1, and the mean is $e^{0.02} \approx 1.020$. Half of the outcomes lose money, but the mean gain is 2%.
:::

::: solution exr:cl-normalcdf-compute
1. The test `TestErrorTable` of the package prints the table of @sec:cl-normal with `go test -v`. It also checks that from $n = 8$ on each doubling of $n$ divides the error by a factor between 12 and 20.
2. The smallest even $n$ with the error below $10^{-10}$ is 138. The bound is below $10^{-10}$ only from $n = 358$ on. The ratio $(358/138)^4 \approx 45$ is the factor by which the bound overestimates the error, as in the comparison $9.6 \cdot 10^{-8}$ against $2.1 \cdot 10^{-9}$ for $n = 64$.
3. For $x = 5$, `1 - Phi(5, 64)` gives $2.86685 \cdot 10^{-7}$, while `PhiErf(-5)` gives $2.86652 \cdot 10^{-7}$. The small error of Simpson's rule is large compared with the tail. For $x = 10$, `1 - Phi(10, 64)` gives $2.2 \cdot 10^{-16}$, while the true value is $7.62 \cdot 10^{-24}$. Near 1, a `float64` has the spacing about $10^{-16}$, so the difference of two numbers close to 1 loses all digits of the tail. The function `math.Erfc` computes $1 - \operatorname{erf}$ directly for large arguments, so `PhiErf(-10)` keeps the full relative precision. With `math.Erf` it would compute $1 - \operatorname{erf}$ as a difference, with the same loss.
:::

::: solution exr:cl-lean-normal-integrates
The theorem `ProbabilityTheory.integral_gaussianPDFReal_eq_one` has this statement in Mathlib:

```lean
lemma integral_gaussianPDFReal_eq_one (μ : ℝ) {v : ℝ≥0} (hv : v ≠ 0) :
    ∫ x, gaussianPDFReal μ v x = 1
```

So the proof is one line:

```lean
open MeasureTheory ProbabilityTheory NNReal

example (μ : ℝ) (v : ℝ≥0) (hv : v ≠ 0) :
    ∫ x, gaussianPDFReal μ v x = 1 := by
  exact integral_gaussianPDFReal_eq_one μ hv
```

The hypothesis `hv` excludes the variance 0. In Lean $0^{-1} = 0$, so for $v = 0$ the function is 0 everywhere, and its integral is 0. The book excludes this case with $\sigma > 0$ in @def:normal-law.
:::

::: hint exr:cl-memoryless-characterization
1. Write the conditional probability as a quotient, and use $\{T > s + t\} \subseteq \{T > s\}$. With $s = t = 0$, $G(0) = G(0)^2$ and $G(0) > 0$.
2. By induction, $G(mt) = G(t)^m$. With $t = 1/n$ and $m = n$, $G(1/n)$ is the positive $n$-th root of $q$.
3. For rationals $r < t < r'$, $q^{r'} \le G(t) \le q^r$. Let $r$ and $r'$ tend to $t$.
4. $q > 0$ by the hypothesis. If $q = 1$, then $G = 1$ everywhere, but $G(t) \to 0$ as $t \to \infty$ by @thm:cdf-properties. Then $1 - G$ is the distribution function of $\operatorname{Exp}(\lambda)$, and @thm:cdf-determines-distribution gives the law.
:::

::: hint exr:cl-normal-square
1. $\{Z^2 \le y\} = \{-\sqrt y \le Z \le \sqrt y\}$, and $\Phi(-\sqrt y) = 1 - \Phi(\sqrt y)$.
2. The chain rule gives $2 \varphi(\sqrt y) \cdot \frac{1}{2\sqrt y}$. Compare with @def:cl-chi-squared for $k = 1$, with $\Gamma(\frac12) = \sqrt\pi$.
3. $\mathbb{P}(R \le r) = 1 - e^{-r^2/2}$, so $f_R(r) = r e^{-r^2/2}$ for $r > 0$. The mean is $\int_0^\infty r^2 e^{-r^2/2} \, dr = \frac12 \sqrt{2\pi} \, \mathbb{E}[Z^2] = \sqrt{\pi/2} \approx 1.25$.
:::

::: hint exr:cl-mills-ratio
1. Use the product rule and $\varphi'(t) = -t\varphi(t)$.
2. Integrate the three functions $(1 - 3t^{-4})\varphi(t) < \varphi(t) < (1 + t^{-2})\varphi(t)$ over $[x, \infty)$. The boundary terms at infinity tend to 0.
3. For $x = 2$: $0.0203 < 0.0228 < 0.0270$. For $x = 3$: $0.00131 < 0.00135 < 0.00148$. For $x = 4$: $3.14 \cdot 10^{-5} < 3.17 \cdot 10^{-5} < 3.35 \cdot 10^{-5}$.
4. Multiply the bounds by $x/\varphi(x)$: the ratio lies between $1 - x^{-2}$ and 1.
:::

::: hint exr:cl-beta-order-statistics
1. $U_{(k)} \le x$ exactly when at least $k$ of the $U_i$ are at most $x$. The number of such $U_i$ is $\operatorname{Bin}(n, x)$.
2. Use $j \binom{n}{j} = n \binom{n-1}{j-1}$ and $(n - j) \binom{n}{j} = n \binom{n-1}{j}$. Then $n \binom{n-1}{k-1} = 1/\mathrm{B}(k, n + 1 - k)$ by @prop:cl-beta-function.
3. $\mathbb{E}[U_{(k)}] = \frac{k}{n + 1}$, by @prop:cl-beta-moments. The $n$ points cut $[0, 1]$ into $n + 1$ pieces, which have the same mean length by symmetry. The $k$-th point lies at the end of the first $k$ pieces.
:::

::: hint exr:cl-maxwell
1. With $y = z = 0$, $H(s) = h(\sqrt s) + 2h(0)$, so $H$ is differentiable for $s > 0$. The derivative in $x$ gives $h'(x) = 2x H'(x^2 + y^2 + z^2)$. For two values $x$ and $x'$, choose $y$ and $z$ so that the two sums of squares are equal.
2. $h'(x) = -2ax$ gives $h(x) = h(0) - ax^2$. The density $g$ must have the integral 1, so $a > 0$, and $\sigma^2 = 1/(2a)$.
3. $S^2/\sigma^2 \sim \chi^2(3)$. Apply @thm:density-transform with $g(w) = \sigma\sqrt w$. The density is $f_S(s) = \sqrt{2/\pi} \, s^2 e^{-s^2/(2\sigma^2)} / \sigma^3$ for $s > 0$, and $\mathbb{E}[S] = 2\sigma\sqrt{2/\pi} \approx 1.60\,\sigma$.
4. This part is open. One approach studies the collisions between molecules, and asks which law of the velocities does not change under collisions.
:::
