---
title: The integral test and the harmonic sums
---

A series $\sum f(k)$ and an integral $\int f$ are two ways to add up the values of a function. Chapter 4 compared the harmonic series with the area under $1/x$ (@fig:ser-harmonic-integral). For a decreasing function the comparison works in general. @fig:tech-integral-test shows the idea: rectangles of width 1 lie above and below the graph.

::: figure fig:tech-integral-test {fig=n1-integral-test width=1}
The decreasing function $f(x) = 1/x^{1.5}$ on $[1, 7]$. (a) The rectangles with the heights $f(1), \dots, f(6)$ over $[k, k + 1]$ lie above the graph, so $\int_1^7 f \le f(1) + \dots + f(6)$. (b) The rectangles with the heights $f(2), \dots, f(7)$ over $[k - 1, k]$ lie below the graph, so $f(2) + \dots + f(7) \le \int_1^7 f$.
:::

::: theorem thm:integral-test (Integral test)
Let $f : [1, \infty) \to \mathbb{R}$ be decreasing, with $f(x) \ge 0$ for all $x$. Then for each $n \ge 1$,
$$ \int_1^{n+1} f \le \sum_{k=1}^{n} f(k) \le f(1) + \int_1^n f . $$ {#eq:tech-integral-test}
The series $\sum_{k=1}^\infty f(k)$ converges if and only if the improper integral $\int_1^\infty f$ converges. Moreover, the numbers
$$ d_n = \sum_{k=1}^{n} f(k) - \int_1^n f $$
decrease, and they converge to a limit in $[0, f(1)]$.
:::

::: proof
The function $f$ is monotone, so it is integrable on each $[1, b]$ (@thm:monotone-integrable). For $x \in [k, k + 1]$ we have $f(k + 1) \le f(x) \le f(k)$, so the order property of @thm:integral-properties gives
$$ f(k + 1) \le \int_k^{k+1} f \le f(k) . $$ {#eq:tech-strip}
We add the right inequality for $k = 1, \dots, n$ and get $\int_1^{n+1} f \le \sum_{k=1}^n f(k)$. We add the left inequality for $k = 1, \dots, n - 1$ and get $\sum_{k=2}^n f(k) \le \int_1^n f$. This is @eq:tech-integral-test.

If $\int_1^\infty f$ converges, the partial sums are at most $f(1) + \int_1^\infty f$, since $\int_1^n f \le \int_1^\infty f$ as in the proof of @prop:improper-comparison. A series with nonnegative terms and bounded partial sums converges (@prop:ser-nonneg-bounded). If the series converges with the sum $s$, then $\int_1^{n+1} f \le s$ for each $n$. For each $b \ge 1$ take $n \ge b$; then $\int_1^b f \le \int_1^{n+1} f \le s$. So the integrals are bounded, and $\int_1^\infty f$ converges by the remark after @prop:improper-comparison.

For the last claim, $d_n - d_{n+1} = \int_n^{n+1} f - f(n + 1) \ge 0$ by @eq:tech-strip, so $(d_n)$ decreases, and $d_1 = f(1)$. Also
$$ d_n = f(n) + \sum_{k=1}^{n-1} \Big( f(k) - \int_k^{k+1} f \Big) \ge f(n) \ge 0 . $$
A decreasing sequence that is bounded below converges (@thm:monotone-convergence), and its limit lies in $[0, f(1)]$.
:::

::: lean thm:integral-test
:::

The theorem holds with the same proof for $f$ on $[m, \infty)$ and the series $\sum_{k \ge m} f(k)$, for each integer $m$. It extends the $p$-series of Chapter 4 to real exponents.

::: example ex:tech-p-series-real (Series of powers and of logarithms)
1. For a real $p > 0$, the function $x^{-p}$ decreases on $[1, \infty)$. By @ex:tech-power-integrals and the theorem, $\sum_{k=1}^\infty k^{-p}$ converges exactly when $p > 1$. For $p \le 0$ the terms do not tend to 0. This is @prop:p-series for all real $p$.
2. The function $f(x) = \frac{1}{x \ln x}$ decreases on $[2, \infty)$. The substitution $u = \ln x$ gives $\int_2^b \frac{dx}{x \ln x} = \ln \ln b - \ln \ln 2$, which tends to $\infty$. So $\sum_{k \ge 2} \frac{1}{k \ln k}$ diverges, although its terms are smaller than those of the harmonic series by the growing factor $\ln k$.
3. For $f(x) = \frac{1}{x (\ln x)^2}$ the same substitution gives $\int_2^b f = \frac{1}{\ln 2} - \frac{1}{\ln b} \to \frac{1}{\ln 2}$. So $\sum_{k \ge 2} \frac{1}{k (\ln k)^2}$ converges.
:::

The inequalities also bound the tail of a convergent series. If $\int_1^\infty f$ converges, then @eq:tech-strip summed over $k \ge n + 1$ and over $k \ge n$ gives
$$ \int_{n+1}^\infty f \le \sum_{k=n+1}^\infty f(k) \le \int_n^\infty f . $$ {#eq:tech-tail-bounds}
For $f(x) = 1/x^2$ this says that the tail after $n$ terms lies between $\frac{1}{n + 1}$ and $\frac1n$. With $n = 10$, the partial sum $\sum_{k=1}^{10} 1/k^2 \approx 1.54977$ gives
$$ 1.64067 < \sum_{k=1}^\infty \frac{1}{k^2} < 1.64977 . $$
The sum is $\pi^2/6 \approx 1.64493$, as Euler found in the 1730s and as a later volume proves. The partial sum by itself is wrong in the first decimal, and the integral corrects it to two decimals.

## The harmonic sums and Euler's constant

Let $H_n = 1 + \frac12 + \dots + \frac1n$ be the $n$-th harmonic sum. The function $1/x$ decreases on $[1, \infty)$ and $\int_1^n dx/x = \ln n$. @thm:integral-test gives the following at once.

::: corollary cor:euler-constant (Euler's constant)
For each $n \ge 1$, $\ln(n + 1) \le H_n \le 1 + \ln n$. The numbers $H_n - \ln n$ decrease, and they converge to a limit $\gamma \in [0, 1]$.
:::

The limit $\gamma$ is **Euler's constant**. Its value is $\gamma = 0.5772156649\dots$. So $H_n = \ln n + \gamma + \varepsilon_n$ with $\varepsilon_n \to 0$, and @fig:tech-harmonic-log shows how fast the error $\varepsilon_n$ goes to zero. Nobody knows whether $\gamma$ is rational.

::: figure fig:tech-harmonic-log {fig=n1-harmonic-log width=1}
(a) The harmonic sums $H_n$ for $n = 1, \dots, 20$ (dots), the curve $\ln x$ (light) and the curve $\ln x + \gamma$ (dark). The dots approach the dark curve. (b) The differences $H_n - \ln n$ decrease from $1$ at $n = 1$ toward the line at height $\gamma \approx 0.5772$. At $n = 20$ the difference is about $0.6020$, and the gap to $\gamma$ is about $0.0248 \approx \frac{1}{2 \cdot 20}$.
:::

A program shows the error. It adds the terms from the small ones to the large ones, which keeps the rounding errors of floating point small.

```go file=examples/N1/harmonic/harmonic.go region=gap
h := 0.0
for k := n; k >= 1; k-- {
    h += 1 / float64(k)
}
return h - math.Log(float64(n))
```

| $n$ | $H_n - \ln n$ | $\varepsilon_n = H_n - \ln n - \gamma$ | $n \, \varepsilon_n$ |
| --- | --- | --- | --- |
| 10 | 0.6263831610 | $4.917 \times 10^{-2}$ | 0.49167 |
| 100 | 0.5822073317 | $4.992 \times 10^{-3}$ | 0.49917 |
| 1000 | 0.5777155816 | $4.999 \times 10^{-4}$ | 0.49992 |
| 10000 | 0.5772656641 | $5.000 \times 10^{-5}$ | 0.49999 |

The last column tends to $\tfrac12$, so $\varepsilon_n \approx \frac{1}{2n}$. @exr:tech-euler-constant proves $\frac{1}{2n} - \frac{1}{8n^2} \le \varepsilon_n \le \frac{1}{2n}$ with convexity. The estimate answers questions that a direct sum cannot. For example, $H_n \ge 10$ needs $\ln n + \gamma \approx 10$, that is $n \approx e^{10 - \gamma} \approx 12367$. The program confirms that 12367 is the least such $n$. For $H_n \ge 100$ you need about $e^{99.42} \approx 1.5 \times 10^{43}$ terms, which no computer can add.

::: check chk:tech-integral-test
1. Use @thm:integral-test to decide whether $\sum_{k=1}^\infty \frac{k}{k^2 + 1}$ converges.
2. Bound $\sum_{k=1}^\infty \frac{1}{k^3}$ between two numbers, with the partial sum of 5 terms and @eq:tech-tail-bounds.
3. Estimate $H_{1000}$ to three decimals with $\ln 1000 \approx 6.9078$.
:::
