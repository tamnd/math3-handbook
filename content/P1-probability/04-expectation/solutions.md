---
title: Solutions
---

## Check yourself

::: answer chk:exp-discrete
1. $\mathbb{E}[X] = -1 \cdot 0.3 + 0 \cdot 0.5 + 2 \cdot 0.2 = 0.1$.
2. The gain is $998$ with the probability $0.001$ and $-2$ otherwise, so the expected gain is $1000 \cdot 0.001 - 2 = -1$ euro.
3. No. $\sum_n n \cdot \frac{6}{\pi^2 n^2} = \frac{6}{\pi^2} \sum_n \frac1n = \infty$ by @prop:harmonic-diverges. So $\mathbb{E}[X] = \infty$.
:::

::: answer chk:exp-densities
1. The density is bounded on a bounded interval, so the mean exists. The integrand $\frac32 x^3$ is odd, so $\mathbb{E}[X] = 0$.
2. $\int_1^\infty x (a - 1) x^{-a} \, dx = (a - 1) \int_1^\infty x^{1 - a} \, dx$ is finite exactly when $a > 2$, and then the mean is $\frac{a - 1}{a - 2}$.
3. The integral of $|x| f(x)$ diverges, since $x f(x)$ decays like $\frac{1}{\pi x}$; symmetry cannot help when both halves are infinite.
:::

::: answer chk:exp-general
1. $\psi_1(1.7) = \min(1, 1.5) = 1$, $\psi_2(1.7) = \min(2, \frac64) = 1.5$ and $\psi_3(1.7) = \min(3, \frac{13}{8}) = 1.625$.
2. No: $\mathbb{E}[|X|] = 3 + \infty = \infty$. By @def:expectation-general it has no expectation, although one could call the value $-\infty$.
3. $\mathbb{E}[W] = \frac13 \cdot 0 + \frac23 \cdot 1 = \frac23$, by the argument of @ex:exp-general-bus.
:::

::: answer chk:exp-linearity
1. From the outcomes: the sums $2, \ldots, 12$ with the counts $1, 2, \ldots, 6, \ldots, 1$ give $\frac{252}{36} = 7$. By linearity: $3.5 + 3.5 = 7$.
2. Let $I_k$ be the indicator of a six on die $k$. Then the mean is $10 \cdot \frac16 = \frac53$.
3. $\mathbb{E}[1/X] = \frac13 (1 + \frac12 + \frac13) = \frac{11}{18} \approx 0.61$, and $1 / \mathbb{E}[X] = \frac12$. The first is larger.
:::

::: answer chk:exp-variance
1. The mean is 5, and $(X - 5)^2 = 25$ always, so $\operatorname{Var}(X) = 25$ and $\sigma = 5$.
2. The mean is $\frac95 \cdot 20 + 32 = 68$ degrees Fahrenheit, and the standard deviation is $\frac95 \cdot 5 = 9$ degrees Fahrenheit.
3. $\mathbb{E}[X(X - 1)] + \mathbb{E}[X] = \mathbb{E}[X^2]$ by linearity. Subtract $\mathbb{E}[X]^2$ and use @prop:variance-formula.
:::

::: answer chk:exp-inequalities
1. $\mathbb{P}(T \ge 120) \le \frac{60}{120} = \frac12$.
2. $\mathbb{P}(|X - 50| \ge 10) \le \frac{25}{100} = \frac14$, so $\mathbb{P}(40 < X < 60) \ge \frac34$.
3. The proof uses $a \mathbf{1}_A \le X$, which fails where $X < 0$. For $X = \pm 1$ with equal probabilities, $\mathbb{P}(X \ge 1) = \frac12$, but $\mathbb{E}[X] / 1 = 0$.
:::

::: answer chk:exp-jensen
1. The square root is concave on $(0, \infty)$, so $\mathbb{E}[\sqrt X] \le \sqrt{\mathbb{E}[X]}$ (for $X > 0$; the case with the value 0 follows from $[0, \infty)$ in the same way).
2. $\varphi(\mathbb{E}[X]) = 2.5^2 = 6.25$ and $\mathbb{E}[X^2] = \frac{1 + 4 + 9 + 16}{4} = 7.5$.
3. At $m = 2$, $c = 1$; at $m = -1$, $c = -1$. At $m = 0$, each $c \in [-1, 1]$ works.
:::

::: answer chk:exp-tail
1. $\mathbb{P}(X \ge n) = \frac{7 - n}{6}$ for $n = 1, \ldots, 6$, so $\mathbb{E}[X] = \frac{6 + 5 + 4 + 3 + 2 + 1}{6} = 3.5$.
2. $\mathbb{E}[X] = \int_0^\infty (1 + x)^{-2} \, dx = 1$. With the exponent 1, $\int_0^\infty (1 + x)^{-1} \, dx = \infty$, so the mean is infinite.
3. $\sum_{n=1}^{20} 1 + 2^{20} \cdot \mathbb{P}(N > 20) = 20 + 1 = 21$ euros.
:::

## Exercises

::: solution exr:exp-means-variances
1. $\mathbb{E}[X] = \frac1n \cdot \frac{n(n + 1)}{2} = \frac{n + 1}{2}$ and $\mathbb{E}[X^2] = \frac{(n + 1)(2n + 1)}{6}$. So
$$ \operatorname{Var}(X) = \frac{(n + 1)(2n + 1)}{6} - \frac{(n + 1)^2}{4} = \frac{(n + 1)\big(2(2n + 1) - 3(n + 1)\big)}{12} = \frac{n^2 - 1}{12} . $$
For $n = 6$ this is $\frac{35}{12}$, as in @ex:exp-variance-examples.
2. $\mathbb{E}[X] = \int_0^1 3x^3 \, dx = \frac34$ and $\mathbb{E}[X^2] = \int_0^1 3x^4 \, dx = \frac35$, so $\operatorname{Var}(X) = \frac35 - \frac{9}{16} = \frac{3}{80}$.
3. $\mathbb{E}[X] = -\frac14 + \frac14 = 0$ and $\operatorname{Var}(X) = \mathbb{E}[X^2] = \frac14 + \frac14 = \frac12$.
:::

::: solution exr:exp-lotus-compute
The density is $\frac12$ on $[0, 2]$.

- $\mathbb{E}[X^3] = \frac12 \int_0^2 x^3 \, dx = \frac12 \cdot 4 = 2$, against $1^3 = 1$.
- $\mathbb{E}[e^X] = \frac12 \int_0^2 e^x \, dx = \frac{e^2 - 1}{2} \approx 3.19$, against $e \approx 2.72$.
- $\mathbb{E}\big[\frac{1}{1 + X}\big] = \frac12 \int_0^2 \frac{dx}{1 + x} = \frac{\ln 3}{2} \approx 0.55$, against $\frac12$.

In each case the mean of the function is larger. All three functions are convex on $[0, 2]$, and @thm:jensen explains this.
:::

::: solution exr:exp-indicators
1. $\mathbf{1}_A$ takes only the values 0 and 1, and $0^k = 0$ and $1^k = 1$. So $\mathbf{1}_A^k = \mathbf{1}_A$, and its mean is $\mathbb{P}(A)$.
2. $\operatorname{Var}(\mathbf{1}_A) = p(1 - p)$ with $p = \mathbb{P}(A)$. This is a parabola with the maximum $\frac14$ at $p = \frac12$.
3. Both sides of each identity are 0 or 1; check the four cases of an outcome in or out of $A$ and $B$. Linearity gives $\mathbb{E}[\mathbf{1}_A \mathbf{1}_B] = \mathbb{P}(A \cap B)$ and $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B) - \mathbb{P}(A \cap B)$, the rule of @thm:probability-properties.
:::

::: solution exr:exp-markov-chebyshev
1. $\mathbb{P}(X \ge 20) \le \frac{5}{20} = \frac14$.
2. $X \ge 20$ implies $|X - 5| \ge 15$, so $\mathbb{P}(X \ge 20) \le \frac{4}{225} \approx 0.018$.
3. $\mathbb{P}(|X - 5| \ge 4) \le \frac{4}{16} = \frac14$, and $\{1 < X < 9\}$ is the complement of $\{|X - 5| \ge 4\}$. So $\mathbb{P}(1 < X < 9) \ge \frac34$.
:::

::: solution exr:exp-geometric-tail
1. $N \ge n$ means that the first $n - 1$ tosses are tails, so $\mathbb{P}(N \ge n) = (1 - q)^{n - 1}$. By @prop:tail-formula, $\mathbb{E}[N] = \sum_{n \ge 1} (1 - q)^{n - 1} = \frac{1}{1 - (1 - q)} = \frac1q$.
2. $\min(N, m) \ge n$ holds exactly when $N \ge n$ and $n \le m$. So
$$ \mathbb{E}[\min(N, m)] = \sum_{n=1}^{m} (1 - q)^{n - 1} = \frac{1 - (1 - q)^m}{q} . $$
3. For $q = \frac12$ the mean is $2(1 - 2^{-m})$, and $\mathbb{E}[N] = 2$. We need $1 - 2^{-m} \ge 0.99$, that is, $2^m \ge 100$, so $m \ge 7$.
:::

::: solution exr:exp-affine-variance
1. Let $\mu = \mathbb{E}[X]$. By linearity, $\mathbb{E}[aX + b] = a\mu + b$, so $(aX + b) - (a\mu + b) = a(X - \mu)$. Then $\operatorname{Var}(aX + b) = \mathbb{E}[a^2 (X - \mu)^2] = a^2 \operatorname{Var}(X)$, again by linearity.
2. The standard deviation of $aX + b$ is $10a$, so $a = 1.5$. The mean is $1.5 \cdot 50 + b = 100$, so $b = 25$.
3. $\mathbb{E}[Z] = (\mu - \mu)/\sigma_X = 0$, and $\operatorname{Var}(Z) = \operatorname{Var}(X)/\sigma_X^2 = 1$ by part 1 with $a = 1/\sigma_X$ and $b = -\mu/\sigma_X$.
:::

::: solution exr:exp-empty-boxes
1. Let $I_k$ be the indicator of the event "box $k$ is empty". Each ball misses box $k$ with the probability $1 - \frac1n$, and the balls are independent, so $\mathbb{P}(I_k = 1) = (1 - \frac1n)^n$. By linearity the expected number of empty boxes is $n (1 - \frac1n)^n$.
2. $\ln\big((1 - \frac1n)^n\big) = n \ln(1 - \frac1n) = -\frac{\ln(1 - 1/n)}{-1/n} \to -1$, since the derivative of $\ln$ at 1 is 1. By the continuity of $\exp$, $(1 - \frac1n)^n \to e^{-1}$. So about $37\%$ of the boxes stay empty.
3. Box $k$ has exactly one ball when one of the $n$ balls goes there and the other $n - 1$ miss it: the probability is $n \cdot \frac1n (1 - \frac1n)^{n-1} = (1 - \frac1n)^{n-1}$. The expected number is $n(1 - \frac1n)^{n-1}$, also about $\frac{n}{e}$.
:::

::: solution exr:exp-best-constant
1. Write $X - c = (X - \mu) + (\mu - c)$ and expand:
$$ \mathbb{E}[(X - c)^2] = \mathbb{E}[(X - \mu)^2] + 2(\mu - c) \, \mathbb{E}[X - \mu] + (\mu - c)^2 = \operatorname{Var}(X) + (\mu - c)^2 , $$
since $\mathbb{E}[X - \mu] = 0$.
2. The term $(\mu - c)^2$ is at least 0, and it is 0 only for $c = \mu$. So $c = \mu$ gives the smallest mean squared error, and that error is $\operatorname{Var}(X)$.
3. $\mu = 2$ and $\operatorname{Var}(X) = \frac{4 + 1 + 9}{3} = \frac{14}{3}$. The guess 1 gives $\frac{14}{3} + 1 = \frac{17}{3}$, which is larger.
:::

::: solution exr:exp-exponential-moments
For $k = 0$ both sides are 1. Let $k \ge 1$. Integration by parts gives
$$ \int_0^b x^k \lambda e^{-\lambda x} \, dx = \Big[-x^k e^{-\lambda x}\Big]_0^b + k \int_0^b x^{k-1} e^{-\lambda x} \, dx . $$
The boundary term $-b^k e^{-\lambda b}$ tends to 0 as $b \to \infty$. So $\mathbb{E}[X^k] = \frac{k}{\lambda} \mathbb{E}[X^{k-1}]$, and by induction $\mathbb{E}[X^k] = \frac{k}{\lambda} \cdot \frac{(k-1)!}{\lambda^{k-1}} = \frac{k!}{\lambda^k}$.

With $m = \frac1\lambda$ and linearity,
$$ \mathbb{E}[(X - m)^3] = \mathbb{E}[X^3] - 3m \, \mathbb{E}[X^2] + 3m^2 \, \mathbb{E}[X] - m^3 = \frac{6 - 6 + 3 - 1}{\lambda^3} = \frac{2}{\lambda^3} . $$
It is positive: the exponential law has a long tail to the right.
:::

::: solution exr:exp-running-means
1. For each $x$, $\tan(\pi(u - \frac12)) \le x$ holds exactly when $u \le \frac12 + \frac1\pi \arctan x$, since $\tan$ is increasing on $(-\frac\pi2, \frac\pi2)$. So the distribution function is $\frac12 + \frac1\pi \arctan x$. Its derivative is $\frac{1}{\pi(1 + x^2)}$, the Cauchy density.
2. The function `Means` of the package computes the running means. The test `TestTable` prints them for the seed $(2026, 4)$, and it gives the table of @sec:exp-densities. The normal column tends to 0. The Cauchy column does not settle.
3. The function `FarFraction` runs the runs. With the seed $(2026, 4)$, 197 of 400 Cauchy runs and none of 400 normal runs end outside $[-1, 1]$. The mean of 1000 standard Cauchy samples has the standard Cauchy law, so it lies outside $[-1, 1]$ with the probability $1 - \frac2\pi \arctan 1 = \frac12$, and 197 is close to 200. The mean of 1000 normal samples has the standard deviation $\frac{1}{\sqrt{1000}} \approx 0.03$. By Chebyshev's inequality, the probability that it lies outside $[-1, 1]$ is at most $0.001$, so we expect at most $0.4$ such runs among 400.
:::

::: solution exr:exp-lean-chebyshev
The theorem of Mathlib has this statement:

```lean
theorem ProbabilityTheory.meas_ge_le_variance_div_sq {Ω : Type*} {mΩ : MeasurableSpace Ω}
    {μ : Measure Ω} [IsFiniteMeasure μ] {X : Ω → ℝ} (hX : MemLp X 2 μ) {c : ℝ} (hc : 0 < c) :
    μ {ω | c ≤ |X ω - μ[X]|} ≤ ENNReal.ofReal (variance X μ / c ^ 2)
```

A probability measure is a finite measure, so the instance `IsFiniteMeasure P` comes from `IsProbabilityMeasure P`, and the proof is one line:

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (X : Ω → ℝ) (hX : MemLp X 2 P) (t : ℝ) (ht : 0 < t) :
    P {ω | t ≤ |X ω - P[X]|} ≤ ENNReal.ofReal (variance X P / t ^ 2) :=
  meas_ge_le_variance_div_sq hX ht
```

The measure of a set is a value in $[0, \infty]$, so the bound is wrapped in `ENNReal.ofReal`. The theorem does not ask that the set be measurable, for the reason given in the notes on Lean of Chapter 1.
:::

::: hint exr:exp-jensen-cases
1. Take the supporting line $\varphi(m) + c(x - m)$ of @lem:exp-supporting-line at $m = \mathbb{E}[X]$, which lies in $I$ as in the proof of @thm:jensen. Multiply $\varphi(x) \ge \varphi(m) + c(x - m)$ by $p_X(x)$ and add over $x$; the series converge absolutely.
2. The same with $f_X(x) \, dx$ in place of $p_X(x)$, and improper integrals.
3. For a strictly convex $\varphi$, the inequality $\varphi(x) \ge \varphi(m) + c(x - m)$ is strict for $x \ne m$. If $\mathbb{P}(X \ne m) > 0$, the gap $\varphi(X) - \varphi(m) - c(X - m) \ge 0$ is positive with a positive probability, so its mean is positive (use the continuity of probability on the events where the gap is at least $\frac1n$).
:::

::: hint exr:exp-cauchy-no-mean
1. The integrand is odd.
2. $\int_{-b}^{2b} = \int_{b}^{2b}$ by part 1, and $\int_b^{2b} \frac{x \, dx}{\pi(1 + x^2)} = \frac{1}{2\pi} \ln \frac{1 + 4b^2}{1 + b^2}$.
3. Use the ends $-b$ and $kb$ for a constant $k > 0$, which give $\frac{\ln k}{\pi}$; choose $k = e^{\pi L}$.
4. $|x|^r f(x)$ is bounded near 0 and decays like $|x|^{r - 2}$, and $r - 2 < -1$.
:::

::: hint exr:exp-lyapunov
Put $Y = |X|^r \ge 0$ and $p = s/r > 1$; the function $y^p$ is convex on $[0, \infty)$. Jensen gives $\mathbb{E}[Y]^p \le \mathbb{E}[Y^p] = \mathbb{E}[|X|^s]$. The supporting line argument works on $[0, \infty)$ as well, or apply Jensen to $Y + \varepsilon$ and let $\varepsilon \to 0$. Take the power $1/s$ of both sides.
:::

::: hint exr:exp-tail-moments
1. $k^2 = \sum_{n=1}^{k} (2n - 1)$. Write $\mathbb{E}[N^2] = \sum_k k^2 p(k)$ and change the order of the nonnegative double sum, as in the proof of @prop:tail-formula.
2. Integrate by parts as in the proof of part 2 of @prop:tail-formula, with $-x^k (1 - F(x))$ in place of $-x(1 - F(x))$.
3. $\mathbb{E}[N^2] = \sum_n (2n - 1)(1 - q)^{n-1} = \frac{2 - q}{q^2}$, so $\operatorname{Var}(N) = \frac{1 - q}{q^2}$.
:::

::: hint exr:exp-st-petersburg
1. $\mathbb{P}(Y > b) \le \frac2b$ from @sec:exp-tail, and the union bound gives at most $\frac{2n}{b_n} = \frac{2}{\log_2 n}$.
2. The cut payoff keeps the tosses with $2^k \le b_n$, each adding 1 to the mean and $2^k$ to $\mathbb{E}[Y'^2]$. A geometric sum gives $\mathbb{E}[Y'^2] \le 2 b_n$.
3. $\operatorname{Var}(S_n') \le 2 n b_n$, so $\mathbb{P}(|S_n' - n \mathbb{E}[Y']| > \varepsilon b_n) \le \frac{2}{\varepsilon^2 \log_2 n}$. Also $n \mathbb{E}[Y'] / b_n \to 1$, and $S_n = S_n'$ outside the event of part 1. This is the method of Feller [@feller1945].
4. A price of $\log_2 n$ euros for each of $n$ games is fair in the sense that the ratio of the total payoff to the total price tends to 1 in probability. The fair price grows with the number of games.
:::
