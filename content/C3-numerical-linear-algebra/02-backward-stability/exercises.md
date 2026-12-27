---
title: Exercises
---

::: exercise exr:bks-formats-by-hand {level=1}
Use the table of @sec:bks-model.

1. For half precision ($p = 11$, $e_{\min} = -14$, $e_{\max} = 15$), compute $u$, the largest finite number and the smallest positive normal number.
2. Do the same for bfloat16 ($p = 8$, $e_{\min} = -126$, $e_{\max} = 127$).
3. Find what each of the two formats stores for $70000$ and for $2047$.
:::

::: exercise exr:bks-tenth {level=1}
1. Write $0.1$ in binary, and find $\operatorname{fl}(0.1)$ in half precision and in bfloat16 as fractions.
2. Compute the relative errors of the two numbers, and compare them with $u$ of each format.
3. In half precision, does $\operatorname{fl}(0.1) + \operatorname{fl}(0.2) = \operatorname{fl}(0.3)$ hold after rounding the sum? Explain with the gaps between the numbers near $0.3$.
:::

::: exercise exr:bks-variance-decimal {level=1}
Work in decimal arithmetic with 4 significant digits, where every operation rounds its exact result to 4 digits. Let the data be $101$, $102$ and $103$, with the sample variance 1.

1. Compute the variance by the one-pass formula of @eq:bks-variance, with $n m^2$ computed as $n \cdot \operatorname{fl}(m^2)$.
2. Compute it by two passes and by Welford's update @eq:bks-welford.
3. Compute $\kappa$ of @eq:bks-variance-kappa, and compare the three errors with $\kappa u$ and $\kappa^2 u$ for $u = \frac12 10^{-3}$.
:::

::: exercise exr:bks-gamma-numbers {level=1}
1. Show that $\gamma_n \le 2nu$ when $nu \le \frac12$, and $\gamma_n \le 1.01\,nu$ when $nu \le 0.0099$.
2. Find the largest $n$ with $\gamma_n < 0.1$ in half precision and in bfloat16.
3. An inner product of length $n = 10^4$ runs in half precision. What does @prop:bks-dot-order promise? What does it promise for a sum by pairs?
:::

::: exercise exr:bks-gamma-sharp {level=2}
@lem:bks-gamma-rules bounds a product of $n$ factors $1 + \delta_i$ by $\gamma_n$. This exercise shows that the bound is close to the truth.

1. Show that $(1 + u)^n - 1 > nu$ for $n \ge 2$ and $u > 0$, so the bound $nu$ is false in general.
2. Show that $(1 - u)^{-n} - 1 \ge nu$, and that $(1 + u)^n - 1 \le (1 - u)^{-n} - 1 \le \gamma_n$ for $nu < 1$.
3. Show that $\gamma_n - \bigl( (1 - u)^{-n} - 1 \bigr) = O(n^2 u^2)$, so the bound is sharp to first order.
:::

::: exercise exr:bks-lean-gamma-two {level=2 lean=true}
Check the case $n = 2$ of @lem:bks-gamma-rules in Lean over $\mathbb{R}$. The first statement is the bound for the largest product $(1 + u)^2$. The second applies it to two roundings with $\lvert \delta_1 \rvert, \lvert \delta_2 \rvert \le u$.

```lean
import Mathlib

theorem gamma_two (u : ℝ) (h0 : 0 ≤ u) (h1 : 2 * u < 1) :
    (1 + u) ^ 2 - 1 ≤ 2 * u / (1 - 2 * u) := by
  sorry

theorem two_roundings (u d₁ d₂ : ℝ) (h0 : 0 ≤ u) (h1 : 2 * u < 1)
    (hd₁ : |d₁| ≤ u) (hd₂ : |d₂| ≤ u) :
    |(1 + d₁) * (1 + d₂) - 1| ≤ 2 * u / (1 - 2 * u) := by
  sorry
```
:::

::: lean exr:bks-lean-gamma-two
:::

::: exercise exr:bks-sum-order {level=2}
Let $\hat{s}$ be the sum of $x_1, \dots, x_n$ from left to right under the standard model.

1. Show that $\lvert \hat{s} - s \rvert \le \gamma_{n - 1} \lvert x_1 \rvert + \sum_{i = 2}^{n} \gamma_{n + 1 - i} \lvert x_i \rvert$.
2. Deduce that, for numbers of one sign, the order of increasing $\lvert x_i \rvert$ gives the smallest bound.
3. In decimal arithmetic with 3 digits, add $1$ and ten copies of $0.004$ in both orders. Compare the two results with the exact sum.
:::

::: exercise exr:bks-running-sum {level=2}
1. Adapt the proof of @prop:bks-running-dot to the sum of $n$ numbers of $F$ from left to right. Show that $\lvert \hat{s}_n - s \rvert \le u \sum_{i = 2}^{n} \lvert \hat{s}_i \rvert$.
2. Show that this running bound is never larger than about $\gamma_{n - 1} \sum_i \lvert x_i \rvert$, to first order in $u$.
3. Let $x_i = (-1)^i$ for $i = 1, \dots, n$ with $n$ even. Compare the running bound and the a priori bound.
:::

::: exercise exr:bks-mixed-example {level=2}
Let $f(x) = (x, x + 1)$ map $\mathbb{R}$ to $\mathbb{R}^2$, and let the algorithm return $\hat{y} = (x, \operatorname{fl}(x + 1))$.

1. Show that the algorithm is mixed forward-backward stable in the sense of @def:bks-mixed-stable, in the $\infty$-norm.
2. Show that it is not backward stable: for $x = 2^{-60}$ in double precision, no $\tilde{x}$ gives $f(\tilde{x}) = \hat{y}$.
3. Is the algorithm forward stable? Compute $\kappa_f(x)$ of @eq:bks-kappa-jacobian in the $\infty$-norm.
:::

::: exercise exr:bks-stochastic-mean {level=2}
Let $x$ lie between two neighbouring numbers $a < b$ of $F$, and let $\operatorname{sr}(x)$ be $b$ with probability $(x - a)/(b - a)$ and $a$ otherwise, as in @sec:bks-precision.

1. Show that $\operatorname{E}[\operatorname{sr}(x)] = x$, and that the variance of $\operatorname{sr}(x)$ is $(x - a)(b - x) \le (b - a)^2/4$.
2. Show that $\lvert \operatorname{sr}(x) - x \rvert \le 2u \lvert x \rvert$, so stochastic rounding satisfies the standard model with $2u$ in place of $u$.
3. A sum of ones has reached $s = 2048$ in half precision. Find the probability that $\operatorname{sr}(2049) = 2050$, and the expected number of steps after which the sum passes 2048 for the first time.
:::

::: exercise exr:bks-eta-by-hand {level=2}
Let $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$, $b = (3, 2)$ and $y = (1.01, 0.99)$, so that the solution is $x = (1, 1)$.

1. Compute $r = b - Ay$, $\eta(y)$ in the $\infty$-norm and $\omega(y)$.
2. Find $\Delta A$ and $\Delta b$ with $(A + \Delta A) y = b + \Delta b$ that reach $\omega(y)$, as in the proof of @thm:bks-oettli-prager.
3. Compute the forward error, and compare it with the bounds @eq:bks-eta-forward and @eq:bks-omega-forward.
:::

::: exercise exr:bks-triangular-two {level=2}
Let $T = \begin{bmatrix} t_{11} & 0 \\ t_{21} & t_{22} \end{bmatrix}$ and solve $Tx = b$ by forward substitution under the standard model.

1. Show that $(T + \Delta T) \hat{x} = b$ with $\lvert \Delta t_{11} \rvert \le \gamma_1 \lvert t_{11} \rvert$, $\lvert \Delta t_{21} \rvert \le \gamma_1 \lvert t_{21} \rvert$ and $\lvert \Delta t_{22} \rvert \le \gamma_2 \lvert t_{22} \rvert$.
2. Where does the factor of $t_{21}$ go if the computer uses an FMA for $b_2 - t_{21} \hat{x}_1$?
3. Deduce $\omega_{\lvert T \rvert, 0}(\hat{x}) \le \gamma_2$, and compare with @eq:bks-triangular-backward.
:::

::: exercise exr:bks-eigen-backward {level=3}
Let $A$ be $n \times n$, $y \ne 0$ a vector and $\lambda$ a number, and let $r = \lambda y - Ay$. Use the 2-norm.

1. Show that $\min \{ \lVert \Delta A \rVert_2 : (A + \Delta A) y = \lambda y \} = \lVert r \rVert_2 / \lVert y \rVert_2$, and find a $\Delta A$ of rank one that reaches it.
2. For a fixed $y$, show that the $\lambda$ that makes this backward error smallest is the Rayleigh quotient $y^* A y / y^* y$.
3. Relate part 1 to @thm:bks-rigal-gaches for the system $(A - \lambda I) y = 0$, with $f = 0$ and $\lVert E \rVert_2 = 1$.
:::

::: exercise exr:bks-blocked-dot {level=3}
Let $n = kb$ and compute $x^{\mathsf T} y$ in $k$ blocks of length $b$. Each block sum runs from left to right, and the $k$ block sums are added from left to right.

1. Show that $\lvert \hat{s} - s \rvert \le \gamma_{b + k - 1} \lvert x \rvert^{\mathsf T} \lvert y \rvert$.
2. Show that $b \approx \sqrt n$ makes $b + k - 1$ smallest, about $2\sqrt n$.
3. Compare the constants $n$, $2\sqrt n$ and $\lceil \log_2 n \rceil + 1$ for $n = 10^6$. Which one does @fig:bks-dot-error show for the error that occurs?
:::

::: exercise exr:bks-kahan-determinant {level=3}
Kahan's algorithm computes $x = ad - bc$ with an FMA: $w = \operatorname{fl}(bc)$, $e = \operatorname{fma}(-b, c, w)$, $f = \operatorname{fma}(a, d, -w)$ and $\hat{x} = \operatorname{fl}(f + e)$.

1. Assume that the error $w - bc$ of a product lies in $F$, which holds when no underflow occurs. Show that $e = w - bc$ exactly.
2. Show that $\lvert \hat{x} - x \rvert \le (2u + u^2) \lvert x \rvert + u^2 (1 + u) \lvert bc \rvert$.
3. In double precision let $a = 1 + 2^{-30}$, $d = 1 - 2^{-30}$ and $b = c = 1$. Compute the naive result $\operatorname{fl}(\operatorname{fl}(ad) - \operatorname{fl}(bc))$ and the result of Kahan's algorithm.
:::

::: exercise exr:bks-chebyshev-bound {level=3}
Let $\delta_1, \dots, \delta_n$ be independent with mean 0 and $\lvert \delta_i \rvert \le u$.

1. Show that $\operatorname{E}\bigl[ (\sum_i \delta_i)^2 \bigr] \le n u^2$.
2. Use Chebyshev's inequality to show that $\lvert \sum_i \delta_i \rvert \le \lambda \sqrt n \, u$ with probability at least $1 - 1/\lambda^2$.
3. Compare the probabilities of failure for $\lambda = 10$ here and in @prop:bks-probabilistic. Why does the second need more than the variance?
:::

::: exercise exr:bks-chan-variance {level=4 source=chan1983}
Let the first pass return the mean $\hat{m} = m (1 + \varepsilon)$. Show that the two-pass algorithm returns $\hat{S}$ with
$$ \frac{\lvert \hat{S} - S_n \rvert}{S_n} \le \gamma_{n + 2} + \frac{n m^2 \varepsilon^2}{S_n} (1 + \gamma_{n + 2}) . $$
For data of one sign, $\lvert \varepsilon \rvert \le \gamma_n$, and the last term is at most about $n^2 \kappa^2 u^2$ with $\kappa$ of @eq:bks-variance-kappa. Then read how Chan, Golub and LeVeque bound the one-pass formula by about $\kappa^2 u$ and Welford's update by about $\kappa u$, and how a correction term improves the two-pass algorithm.
:::

::: exercise exr:bks-strassen-error {level=4 source=higham2002}
Prove @prop:bks-strassen. Follow one level of Strassen's method and bound the error of the seven products and the eighteen additions in the max norm. Then solve the recurrence for the constant, as in Chapter 23 of Higham's book. Show that the classical method gives the constant $n^2$ in this norm, and explain why Strassen's method has no bound of the form $\lvert C - \hat{C} \rvert \le c_n u \lvert A \rvert \, \lvert B \rvert$.
:::

::: exercise exr:bks-harmonic-compute {level=2 compute=true}
Use `Round` and `RoundStochastic` of the package `examples/C3/fpa`.

1. Add $1/k$ for $k = 1, \dots, 10^4$ in half precision, rounding each term and each partial sum to nearest. Find the first $k$ at which the sum stops changing, and the final sum.
2. Do the same with stochastic rounding for five seeds. Compare the results with $H_{10^4} \approx 9.7876$.
3. Explain the place where the sum to nearest stops, with the gap between the numbers of half precision near the sum.
:::

## Talk about it

- A colleague says: "The residual of my solution is $10^{-15}$, so the solution is good to 15 digits." Discuss with @thm:bks-rigal-gaches, @eq:bks-eta-forward and the $\varepsilon$ family of @fig:bks-oettli-prager.
- Backward error analysis blames the data for the errors of the algorithm. When is that a fair view, and when do the data have no error to share the blame? Discuss with @fig:bks-backward-forward and @prop:bks-outer-product.
- The worst case bound $\gamma_n$ grows like $n$, but the errors of @fig:bks-dot-error grow like $\sqrt n$. Should a library report the worst case bound, a running bound or a probabilistic bound?
- Small project: write a Go program that solves $Ax = b$ by LU in single precision and refines the result in double precision, as Chapter 3 will do. Measure $\eta$ and $\omega$ of each iterate with the functions of `examples/C3/fpa`, and find the size of $\kappa_\infty(A)$ at which the refinement stops working.
