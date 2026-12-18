---
title: Solutions
---

## Check yourself

::: answer chk:bks-opening
1. $m_1 = 4$ and $S_1 = 0$. For $x_2 = 7$: $d_2 = 3$, $m_2 = 5.5$ and $S_2 = 3 \cdot 1.5 = 4.5$. For $x_3 = 13$: $d_3 = 7.5$, $m_3 = 8$ and $S_3 = 4.5 + 7.5 \cdot 5 = 42$. For $x_4 = 16$: $d_4 = 8$, $m_4 = 10$ and $S_4 = 42 + 8 \cdot 6 = 90$.
2. $S_4 = 90$ and $n m^2 = 4 (10^8 + 10)^2$, so $\kappa = \sqrt{1 + 4 (10^8 + 10)^2 / 90} \approx 2.108 \cdot 10^7$.
3. The variance depends only on the deviations $x_i - m$, and a shift does not change them. The condition number depends on the mean through $n m^2 / S_n$, and a shift changes the mean.
:::

::: answer chk:bks-model
1. $u = 2^{-4} = 0.0625$. The largest number is $(2 - 2^{-3}) \cdot 2^3 = 15$, and the smallest positive normal number is $2^{-2} = 0.25$.
2. Between $2^{11}$ and $2^{12}$ the gap is 2. So $2049$ is a tie between $2048$ and $2050$, and it rounds to $2048$, whose last bit is 0. $2050$ lies in the format. $2051$ is a tie between $2050$ and $2052$, and it rounds to $2052$. The ties are $2049$ and $2051$.
3. Part 2 of @lem:bks-gamma-rules gives $(1 + \theta_2)(1 + \theta_3) = 1 + \theta_5$, and then $(1 + \theta_5)/(1 + \theta_1) = 1 + \theta_6$. So $\lvert \theta_6 \rvert \le \gamma_6 = 6/(2048 - 6) \approx 2.94 \cdot 10^{-3}$.
:::

::: answer chk:bks-products
1. The first two terms pass through all 7 additions, and term $i \ge 2$ passes through $9 - i$, so the counts are $7, 7, 6, 5, 4, 3, 2, 1$. In an inner product the last term gets the constant $\gamma_2$, one factor for its product and one for its addition. In a plain sum it gets $\gamma_1$.
2. $\lvert A \rvert \, \lvert B \rvert = 2 - 10^{-8}$ and $AB = 10^{-8}$. So @eq:bks-matmul allows the relative error $\gamma_2 (2 - 10^{-8})/10^{-8} \approx 4 \cdot 10^8 u \approx 4.4 \cdot 10^{-8}$.
3. $(256/32)^{\log_2 12} = 12^3 = 1728$ and $32^2 + 5 \cdot 32 = 1184$, so the bracket is $1728 \cdot 1184 - 5 \cdot 256 = 2\,044\,672$. The classical method has the constant $256^2 = 65\,536$.
:::

::: answer chk:bks-stability
1. $J = \begin{bmatrix} 1 & -1 \end{bmatrix}$ has the operator norm 2 from the $\infty$-norm to $\mathbb{R}$. With $\lVert x \rVert_\infty = 1$ and $f(x) = 10^{-6}$ we get $\kappa = 2 \cdot 10^6$.
2. $\operatorname{fl}(x_1 + x_2) = x_1 (1 + \delta) + x_2 (1 + \delta) = f(x + \Delta x)$ with $\Delta x = \delta x$, so $\varepsilon = u$ and $\Delta y = 0$. Since $f$ is linear, the constant $C$ is 0, and the theorem gives the relative error $\kappa u$ with $\kappa = 2 \lVert x \rVert_\infty / \lvert x_1 + x_2 \rvert$. The true relative error is $\lvert \delta \rvert \le u$. So the bound is pessimistic when $x_1$ and $x_2$ have opposite signs.
3. Yes: $\det \hat{A} = -2^{-104} \ne 0$. The distance from $\hat{A}$ to the matrices of rank at most one is $\sigma_2(\hat{A}) = \lvert \det \hat{A} \rvert / \sigma_1(\hat{A}) \approx 2^{-105}$, since $\sigma_1(\hat{A}) \approx 2$. So a rank-one matrix lies within about $2^{-105}$ of $\hat{A}$, but backward stability asks for an exact equality, and no rank-one matrix equals $\hat{A}$.
:::

::: answer chk:bks-backward-error
1. $r = (0.01, 0.01)$, $E \lvert y \rvert + f = (5.99, 13.99)$ and $D_2 = I$. So $D_1 = \operatorname{diag}(0.01/5.99, 0.01/13.99)$, $\Delta A$ has the rows $(1, 2) \cdot 0.01/5.99$ and $(3, 4) \cdot 0.01/13.99$, and $\Delta b = -(3 \cdot 0.01/5.99, 7 \cdot 0.01/13.99)$. In row 1, $(b + \Delta b)_1 - ((A + \Delta A) y)_1 = 0.01 - 0.01 (3 + 2.99)/5.99 = 0$. Row 2 is the same with $13.99 = 7 + 6.99$.
2. The denominators satisfy $\lVert A \rVert \, \lVert y \rVert \le \lVert A \rVert \, \lVert y \rVert + \lVert b \rVert$, which gives the first inequality. For the second, $(\lvert A \rvert \, \lvert y \rvert + \lvert b \rvert)_i \le \lVert A \rVert_\infty \lVert y \rVert_\infty + \lVert b \rVert_\infty$ for each $i$. Take the row $i$ with $\lvert r_i \rvert = \lVert r \rVert_\infty$. Then $\omega(y) \ge \lvert r_i \rvert / (\lvert A \rvert \, \lvert y \rvert + \lvert b \rvert)_i \ge \eta(y)$. $\omega(y) = \infty$ when $r_i \ne 0$ for a row with $b_i = 0$ and $a_{ij} y_j = 0$ for all $j$.
3. $\operatorname{cond}(A) \le \kappa_\infty(A) = 10^{12}$, so $\omega(y) \operatorname{cond}(A) \le 2.2 \cdot 10^{-4}$. Then @eq:bks-omega-forward gives the relative error at most $400 u / (1 - 2.2 \cdot 10^{-4}) \approx 4.4 \cdot 10^{-14}$. A normwise backward error $2u$ would only give about $4 \cdot 10^{12} u \approx 4.4 \cdot 10^{-4}$.
:::

::: answer chk:bks-triangular
1. $T^{-1}$ has the rows $(1, 0)$ and $(-10^6, 1)$, so $\kappa_\infty(T) = (10^6 + 1)^2 \approx 10^{12}$. $\lvert T^{-1} \rvert \, \lvert T \rvert$ has the rows $(1, 0)$ and $(2 \cdot 10^6, 1)$, so $\operatorname{cond}(T) = 2 \cdot 10^6 + 1$. For $x = (1, -10^6)$, $\lvert T \rvert \, \lvert x \rvert = (1, 2 \cdot 10^6)$ and $\lvert T^{-1} \rvert (1, 2 \cdot 10^6) = (1, 3 \cdot 10^6)$, so $\operatorname{cond}(T, x) = 3$.
2. In @eq:bks-triangular-backward the right side does not change. The factor 2 in @eq:cond-componentwise-bound comes from the two perturbations of $A$ and of $b$, and here only $T$ changes.
3. The bound needs $\gamma_n \operatorname{cond}(T) < 1$. This holds for $n = 10$, $20$ and $40$, and the errors $2.46u$, $2.86u$ and $24.9u$ lie below $\gamma_n \operatorname{cond}(T, x)$. For $n = 60$, $\gamma_{60} \operatorname{cond}(T) \approx 1.7 \cdot 10^4$, so the proposition gives no bound.
:::

::: answer chk:bks-precision
1. The products are $\hat{z} = (1, 2, 3)$ and the partial sums are $\hat{s} = (1, 3, 6)$. The running bound is $u (1 + 3 + 6 + 1 + 2 + 3) = 16 u$. The true error is 0, since all the operations are exact.
2. $2049 = 2^{11} + 1$ needs 12 bits, so it is the first integer that half precision lacks. In a format with $p$ bits, $2^p + 1$ is a tie between $2^p$ and $2^p + 2$, and it rounds to $2^p$. So a sum of ones stops at $2^p$.
3. The neighbours are $2048$ and $2050$, and $2049$ lies in the middle. So each has the probability $\frac12$, and the mean is $\frac12 (2048 + 2050) = 2049$.
:::

## Exercises

::: solution exr:bks-formats-by-hand
1. $u = 2^{-11} \approx 4.88 \cdot 10^{-4}$. The largest number is $(2 - 2^{-10}) \cdot 2^{15} = 65504$, and the smallest positive normal number is $2^{-14} \approx 6.10 \cdot 10^{-5}$.
2. $u = 2^{-8} \approx 3.91 \cdot 10^{-3}$. The largest number is $(2 - 2^{-7}) \cdot 2^{127} \approx 3.39 \cdot 10^{38}$, and the smallest positive normal number is $2^{-126} \approx 1.18 \cdot 10^{-38}$.
3. In half precision, $70000$ lies above $65504 + 16$, half a gap above the largest number, so it overflows to $\infty$. $2047 < 2^{11}$ is an integer with 11 bits, so half precision stores it exactly. In bfloat16 the gap between $2^{16}$ and $2^{17}$ is $2^9 = 512$, and $70000/512 \approx 136.7$, so bfloat16 stores $137 \cdot 512 = 70144$. The gap between $2^{10}$ and $2^{11}$ is 8, so $2047$ becomes $2048$. The test `TestExerciseNumbers` checks the ranges.
:::

::: solution exr:bks-tenth
1. $0.1 = 1.100110011001100\ldots_2 \cdot 2^{-4}$, with the period $1100$. Half precision keeps 10 bits after the point, $1.1001100110$, and the next bit is 0, so it rounds down to $819/8192$. Bfloat16 keeps 7 bits, $1.1001100$, and the next bits are $11\ldots$, so it rounds up to $1.1001101_2 \cdot 2^{-4} = 205/2048$.
2. In half precision $(819/8192 - 1/10)/(1/10) = -1/4096 = -u/2$. In bfloat16 the relative error is $1/1024 = u/4$.
3. $\operatorname{fl}(0.2) = 819/4096$, so the exact sum is $2457/8192$. Between $\frac14$ and $\frac12$ the gap is $2^{-12} = 2/8192$, so the sum is a tie between $2456/8192$ and $2458/8192$. Ties go to the even significand, $1228 \cdot 2^{-12} = 307/1024$. But $\operatorname{fl}(0.3) = 1229/4096$, so the equality fails by one unit in the last place.
:::

::: solution exr:bks-variance-decimal
1. The squares $10201$, $10404$ and $10609$ round to $1.020 \cdot 10^4$, $1.040 \cdot 10^4$ and $1.061 \cdot 10^4$. Their sum is $3.121 \cdot 10^4$. The mean is $306/3 = 102$, and $3 \cdot \operatorname{fl}(102^2) = 3.120 \cdot 10^4$. So the one-pass formula gives $10/2 = 5$.
2. Two passes: the deviations $-1$, $0$ and $1$ are exact, and $(1 + 0 + 1)/2 = 1$. Welford: $m_1 = 101$, $S_1 = 0$; then $d_2 = 1$, $m_2 = 101.5$, $S_2 = 0.5$; then $d_3 = 1.5$, $m_3 = 102.0$, $S_3 = 0.5 + 1.5 \cdot 1 = 2.0$. So $s^2 = 1$.
3. $\kappa = \sqrt{1 + 3 \cdot 102^2/2} = \sqrt{15607} \approx 124.9$, so $\kappa u \approx 0.062$ and $\kappa^2 u \approx 7.8$. The one-pass error 4 is of the size $\kappa^2 u$. The other two algorithms are exact here, well within their bounds.
:::

::: solution exr:bks-gamma-numbers
1. $\gamma_n = nu/(1 - nu) \le 2nu$ holds when $1 - nu \ge \frac12$. $\gamma_n \le 1.01\,nu$ holds when $1/(1 - nu) \le 1.01$, that is $nu \le 1/101 \approx 0.0099$.
2. In half precision $\gamma_{186} = 186/(2048 - 186) \approx 0.0999$ and $\gamma_{187} \approx 0.1005$, so $n = 186$. In bfloat16 $\gamma_{23} = 23/233 \approx 0.0987$ and $\gamma_{24} = 24/232 \approx 0.1034$, so $n = 23$. The test `TestExerciseNumbers` checks both.
3. $nu = 10^4/2048 \approx 4.9 > 1$, so $\gamma_n$ is not defined and @prop:bks-dot-order promises nothing. A sum by pairs has the constant $\gamma_{15} \approx 7.4 \cdot 10^{-3}$, since $\lceil \log_2 10^4 \rceil + 1 = 15$.
:::

::: solution exr:bks-gamma-sharp
1. By the binomial theorem $(1 + u)^n = 1 + nu + \binom{n}{2} u^2 + \ldots > 1 + nu$ for $n \ge 2$.
2. $(1 - u)^{-1} \ge 1 + u$, so $(1 - u)^{-n} \ge (1 + u)^n \ge 1 + nu$. Bernoulli's inequality $(1 - u)^n \ge 1 - nu$ gives $(1 - u)^{-n} \le 1/(1 - nu) = 1 + \gamma_n$.
3. For $nu \le \frac12$, $(1 - u)^{-n} = 1 + nu + \frac{n(n + 1)}{2} u^2 + O(n^3 u^3)$ and $\gamma_n = nu + n^2 u^2 + O(n^3 u^3)$. The difference is $\frac{n(n - 1)}{2} u^2 + O(n^3 u^3) = O(n^2 u^2)$.
:::

::: solution exr:bks-lean-gamma-two
```lean
import Mathlib

theorem gamma_two (u : ℝ) (h0 : 0 ≤ u) (h1 : 2 * u < 1) :
    (1 + u) ^ 2 - 1 ≤ 2 * u / (1 - 2 * u) := by
  rw [le_div_iff₀ (by linarith)]
  nlinarith [sq_nonneg u, mul_nonneg h0 (sq_nonneg u)]

theorem two_roundings (u d₁ d₂ : ℝ) (h0 : 0 ≤ u) (h1 : 2 * u < 1)
    (hd₁ : |d₁| ≤ u) (hd₂ : |d₂| ≤ u) :
    |(1 + d₁) * (1 + d₂) - 1| ≤ 2 * u / (1 - 2 * u) := by
  have e : (1 + d₁) * (1 + d₂) - 1 = d₁ + d₂ + d₁ * d₂ := by ring
  have h : |d₁ + d₂ + d₁ * d₂| ≤ (1 + u) ^ 2 - 1 := by
    calc |d₁ + d₂ + d₁ * d₂| ≤ |d₁| + |d₂| + |d₁ * d₂| := abs_add_three _ _ _
      _ = |d₁| + |d₂| + |d₁| * |d₂| := by rw [abs_mul]
      _ ≤ u + u + u * u := add_le_add (add_le_add hd₁ hd₂) (mul_le_mul hd₁ hd₂ (abs_nonneg _) h0)
      _ = (1 + u) ^ 2 - 1 := by ring
  rw [e]
  exact h.trans (gamma_two u h0 h1)
```
The first proof multiplies by $1 - 2u > 0$ with `le_div_iff₀`. The inequality is then $(2u + u^2)(1 - 2u) \le 2u$, that is $-3u^2 - 2u^3 \le 0$, and `nlinarith` proves it from $u^2 \ge 0$ and $u \cdot u^2 \ge 0$. The second proof expands the product, bounds the three terms by the triangle inequality, and so reduces to the largest product $(1 + u)^2$, which the first theorem bounds.
:::

::: solution exr:bks-sum-order
1. The partial sum $\hat{s}_k$ is multiplied by a factor $1 + \delta_k$ for $k = 2, \dots, n$. The terms $x_1$ and $x_2$ pass through all $n - 1$ additions, and $x_i$ for $i \ge 2$ passes through $n + 1 - i$. By @lem:bks-gamma-rules, $\hat{s} = \sum_i x_i (1 + \theta^{(i)})$ with $\lvert \theta^{(i)} \rvert \le \gamma_{n - 1}$ for $i = 1$ and $\gamma_{n + 1 - i}$ for $i \ge 2$. The triangle inequality gives the bound.
2. The weights $\gamma_{n - 1}, \gamma_{n - 1}, \gamma_{n - 2}, \dots, \gamma_1$ decrease. By the rearrangement inequality, the sum of the products of the weights with the $\lvert x_i \rvert$ is smallest when the largest weights meet the smallest $\lvert x_i \rvert$, that is, in the order of increasing $\lvert x_i \rvert$.
3. From the small end: $0.004 + 0.004 = 0.008$, and so on to $0.040$, all exact. Then $1 + 0.04 = 1.04$, the exact sum. From the large end: $1 + 0.004 = 1.004$ rounds to $1.00$, and this happens ten times, so the result is $1.00$, with the error $0.04$.
:::

::: solution exr:bks-running-sum
1. By the second form of the model, $\hat{s}_i (1 + \eta_i) = \hat{s}_{i - 1} + x_i$, so $\hat{s}_i = \hat{s}_{i - 1} + x_i - \eta_i \hat{s}_i$ for $i \ge 2$, and $\hat{s}_1 = x_1$. Adding these gives $\hat{s}_n = s - \sum_{i = 2}^{n} \eta_i \hat{s}_i$, and $\lvert \eta_i \rvert \le u$ gives the bound.
2. $\lvert \hat{s}_i \rvert \le (1 + \gamma_{i - 1}) \sum_{j \le i} \lvert x_j \rvert$, and $\sum_{i = 2}^{n} \sum_{j \le i} \lvert x_j \rvert \le (n - 1) \sum_j \lvert x_j \rvert$. So the running bound is at most $(n - 1) u (1 + \gamma_{n - 1}) \sum_j \lvert x_j \rvert = \gamma_{n - 1} \sum_j \lvert x_j \rvert$, since $(n - 1) u (1 + \gamma_{n - 1}) = \gamma_{n - 1}$.
3. The partial sums are $-1, 0, -1, 0, \dots$, all exact. The running bound is $u (n/2 - 1)$, from the odd $i$ from 3 to $n - 1$. The a priori bound is $\gamma_{n - 1} n \approx n^2 u$. Both lie above the true error 0, but the running bound is smaller by a factor of about $2n$.
:::

::: solution exr:bks-mixed-example
1. Take $\Delta x = 0$ and $\Delta y = (0, (x + 1) - \operatorname{fl}(x + 1))$. Then $\hat{y} + \Delta y = f(x)$. By the model, $\lvert (x + 1) - \operatorname{fl}(x + 1) \rvert \le u \lvert x + 1 \rvert \le u \lVert y \rVert_\infty$. This is @eq:bks-mixed with $c = 1$.
2. $\hat{y} = (2^{-60}, 1)$, since $1 + 2^{-60}$ rounds to 1. The first entry forces $\tilde{x} = 2^{-60}$, and then the second entry of $f(\tilde{x})$ is $1 + 2^{-60} \ne 1$.
3. $J = (1, 1)^{\mathsf T}$ has the norm 1, so $\kappa_f(x) = \lvert x \rvert / \max(\lvert x \rvert, \lvert x + 1 \rvert)$. At $x = 2^{-60}$, $\kappa_f(x) \approx 2^{-60}$, but the relative error is about $2^{-60}$. Then @def:bks-mixed-stable needs $c \ge 1/u$, so the algorithm is not forward stable. The error of a mixed stable algorithm includes the term $\varepsilon'$ of @eq:bks-forward-from-backward, which $\kappa$ does not multiply.
:::

::: solution exr:bks-stochastic-mean
1. $\operatorname{E}[\operatorname{sr}(x)] = \bigl( b (x - a) + a (b - x) \bigr)/(b - a) = x$. Then $\operatorname{E}[\operatorname{sr}(x)^2] - x^2 = \bigl( b^2 (x - a) + a^2 (b - x) \bigr)/(b - a) - x^2 = (x - a)(b - x)$. The product of two numbers with the sum $b - a$ is largest when both are $(b - a)/2$.
2. For $x$ in the normal range with $2^e \le \lvert x \rvert < 2^{e + 1}$, the gap is $b - a = 2^{e - p + 1} = 2u \cdot 2^e \le 2u \lvert x \rvert$. The error is $x - a$ or $b - x$, and both are at most $b - a$.
3. $2049$ lies in the middle of $2048$ and $2050$, so the probability is $\frac12$. Each step passes 2048 with the probability $\frac12$, independently, so the number of steps is geometric with the mean 2.
:::

::: solution exr:bks-eta-by-hand
1. $Ay = (3.01, 2)$, so $r = (-0.01, 0)$. With $\lVert A \rVert_\infty = 3$, $\eta(y) = 0.01/(3 \cdot 1.01 + 3) = 1/603 \approx 1.658 \cdot 10^{-3}$. The vector $\lvert A \rvert \, \lvert y \rvert + \lvert b \rvert$ is $(6.01, 4)$, so $\omega(y) = 0.01/6.01 = 1/601 \approx 1.664 \cdot 10^{-3}$. The test `TestExerciseNumbers` checks both.
2. $D_1 = \operatorname{diag}(-1/601, 0)$ and $D_2 = I$, so $\Delta A$ has the rows $-(2, 1)/601$ and $(0, 0)$, and $\Delta b = (3/601, 0)$. In row 1, $(A + \Delta A) y = 3.01 - 3.01/601$ and $b + \Delta b = 3 + 3/601$, which agree since $6.01/601 = 0.01$.
3. The forward error is $0.01$. $A^{-1}$ has the rows $(1, -1)$ and $(-1, 2)$, so $\kappa_\infty(A) = 9$, and @eq:bks-eta-forward gives $(18/603)/(1 - 9/603) = 18/594 \approx 0.030$. Also $\lvert A^{-1} \rvert \, \lvert A \rvert$ has the rows $(3, 2)$ and $(4, 3)$, so $\operatorname{cond}(A) = 7$ and $\operatorname{cond}(A, x) = 7$. Then @eq:bks-omega-forward gives $14/594 \approx 0.024$, a little sharper.
:::

::: solution exr:bks-triangular-two
1. $\hat{x}_1 = (b_1/t_{11})(1 + \delta_1)$, so $t_{11} (1 + \delta_1)^{-1} \hat{x}_1 = b_1$, and $(1 + \delta_1)^{-1} = 1 + \theta_1$. Next $\hat{x}_2 = \bigl( b_2 - t_{21} \hat{x}_1 (1 + \delta_2) \bigr)(1 + \delta_3)(1 + \delta_4)/t_{22}$, so $t_{22} (1 + \delta_3)^{-1} (1 + \delta_4)^{-1} \hat{x}_2 + t_{21} (1 + \delta_2) \hat{x}_1 = b_2$. This gives $\Delta t_{21} = \delta_2 t_{21}$ and $\Delta t_{22} = \theta_2 t_{22}$.
2. With an FMA, $\operatorname{fl}(b_2 - t_{21} \hat{x}_1) = (b_2 - t_{21} \hat{x}_1)(1 + \delta_3)$ has one rounding. So $\Delta t_{21} = 0$, and $t_{22}$ still gets the factor $\theta_2$.
3. All three bounds are at most $\gamma_2 \lvert t_{ij} \rvert$, so $\lvert \Delta T \rvert \le \gamma_2 \lvert T \rvert$ with $\Delta b = 0$. By @eq:bks-omega-def this is $\omega_{\lvert T \rvert, 0}(\hat{x}) \le \gamma_2$, the case $n = 2$ of @eq:bks-triangular-backward.
:::

::: solution exr:bks-eigen-backward
1. The condition is $\Delta A \, y = \lambda y - Ay = r$. Then $\lVert r \rVert_2 \le \lVert \Delta A \rVert_2 \lVert y \rVert_2$, so $\lVert \Delta A \rVert_2 \ge \lVert r \rVert_2 / \lVert y \rVert_2$. The matrix $\Delta A = r y^* / (y^* y)$ gives $\Delta A \, y = r$, and by @lem:cond-rank-one its norm is $\lVert r \rVert_2 \lVert y \rVert_2 / \lVert y \rVert_2^2 = \lVert r \rVert_2 / \lVert y \rVert_2$.
2. $\lVert \lambda y - Ay \rVert_2$ is smallest when $\lambda y$ is the orthogonal projection of $Ay$ on the line through $y$, that is when $y^* (\lambda y - Ay) = 0$. So $\lambda = y^* A y / y^* y$.
3. The pair solves $(A - \lambda I) y = 0$ when $(A - \lambda I + \Delta A) y = 0$. This is @thm:bks-rigal-gaches with the matrix $A - \lambda I$, $b = 0$, $f = 0$ and $\lVert E \rVert_2 = 1$. Its residual is $0 - (A - \lambda I) y = r$, and the theorem gives $\lVert r \rVert_2 / \lVert y \rVert_2$.
:::

::: solution exr:bks-blocked-dot
1. The term $x_i y_i$ gets one factor from its product, at most $b - 1$ from the additions in its block and at most $k - 1$ from the additions of the block sums. So it carries at most $b + k - 1$ factors, and @lem:bks-gamma-rules gives $\lvert \theta^{(i)} \rvert \le \gamma_{b + k - 1}$. The triangle inequality gives the bound.
2. $b + n/b - 1$ is smallest when $b = n/b$ by the inequality of the arithmetic and geometric means. Then $b = \sqrt n$ and the constant is $2\sqrt n - 1$.
3. For $n = 10^6$ the constants are $10^6$, $1999$ and $21$. None of them describes @fig:bks-dot-error. The sum from left to right has the error $3\sqrt n \, u \approx 3000u$ at $n = 10^6$, and the sum by pairs stays below $2u$. These are other random data than those of `TestDotError`, so the constant differs from the $2.44$ of @sec:bks-products. The bounds cover the worst case, and the errors that occur behave like $\sqrt n \, u$, as @prop:bks-probabilistic explains.
:::

::: solution exr:bks-kahan-determinant
1. The FMA computes $\operatorname{fl}(-bc + w)$ with one rounding of the exact value $w - bc$. That value lies in $F$, so the rounding does not change it.
2. $f = (ad - w)(1 + \varepsilon_1)$. Since $ad - w + e = ad - bc = x$, we have $f + e = x + (ad - w) \varepsilon_1$, and $\hat{x} = (f + e)(1 + \varepsilon_2)$. So $\hat{x} - x = x \varepsilon_2 + (ad - w) \varepsilon_1 (1 + \varepsilon_2)$. Here $ad - w = x - e$ and $\lvert e \rvert \le u \lvert bc \rvert$, so $\lvert \hat{x} - x \rvert \le u \lvert x \rvert + u (1 + u)(\lvert x \rvert + u \lvert bc \rvert)$. This is the bound.
3. $ad = 1 - 2^{-60}$ rounds to 1, since the gap below 1 is $2^{-53}$. So the naive result is $1 - 1 = 0$, with the relative error 1. Kahan's algorithm gives $w = 1$, $e = 0$ and $f = \operatorname{fl}(ad - 1) = -2^{-60}$, which is exact, so $\hat{x} = -2^{-60} = x$. The test `TestExerciseNumbers` checks both results with `math.FMA`.
:::

::: solution exr:bks-chebyshev-bound
1. $\operatorname{E}\bigl[ (\sum_i \delta_i)^2 \bigr] = \sum_i \operatorname{E}[\delta_i^2] + \sum_{i \ne j} \operatorname{E}[\delta_i] \operatorname{E}[\delta_j] = \sum_i \operatorname{E}[\delta_i^2] \le n u^2$, by independence and mean 0.
2. Chebyshev's inequality gives $\operatorname{P}\bigl( \lvert \sum_i \delta_i \rvert > \lambda \sqrt n \, u \bigr) \le n u^2 / (\lambda^2 n u^2) = 1/\lambda^2$.
3. For $\lambda = 10$ the failure probability is $10^{-2}$ here and about $2 e^{-50} \approx 3.9 \cdot 10^{-22}$ in @prop:bks-probabilistic. A bound on the variance allows heavy tails. Hoeffding's inequality uses that each $\delta_i$ is bounded, and that gives tails that fall like $e^{-\lambda^2/2}$.
:::

::: solution exr:bks-chan-variance
Let $d_i = \operatorname{fl}(x_i - \hat{m}) = (x_i - \hat{m})(1 + \alpha_i)$. Each term $\operatorname{fl}(d_i^2)$ carries three factors, and the sum adds at most $n - 1$ more. So $\hat{S} = \sum_i (x_i - \hat{m})^2 (1 + \theta^{(i)})$ with $\lvert \theta^{(i)} \rvert \le \gamma_{n + 2}$. The cross term vanishes as in the proof of @prop:bks-welford, so $\sum_i (x_i - \hat{m})^2 = S_n + n (m - \hat{m})^2 = S_n + n m^2 \varepsilon^2$. Hence $\lvert \hat{S} - S_n \rvert \le \gamma_{n + 2} (S_n + n m^2 \varepsilon^2) + n m^2 \varepsilon^2$, and division by $S_n$ gives the bound. For data of one sign, $\operatorname{fl}(\sum x_i)/n$ has the relative error at most $\gamma_n$. Since $n m^2 / S_n \le \kappa^2$, the last term is at most $\gamma_n^2 \kappa^2 (1 + \gamma_{n + 2}) \approx n^2 \kappa^2 u^2$. Chan, Golub and LeVeque add the correction $-\bigl( \sum_i d_i \bigr)^2 / n$, which removes most of the error of $\hat{m}$, and they give the bounds for the one-pass formula and for the updates [@chan1983].
:::

::: solution exr:bks-strassen-error
Let $e(m)$ be the constant of the bound for order $m$, so that $\lVert C - \hat{C} \rVert_{\max} \le e(m) u \lVert A \rVert_{\max} \lVert B \rVert_{\max} + O(u^2)$. For $m = n_0$ the classical method gives $\lvert C - \hat{C} \rvert \le \gamma_{n_0} \lvert A \rvert \, \lvert B \rvert$ by @thm:bks-matmul, and each entry of $\lvert A \rvert \, \lvert B \rvert$ is at most $n_0 \lVert A \rVert_{\max} \lVert B \rVert_{\max}$, so $e(n_0) = n_0^2$. At one level of order $2m$, each block of $C$ is a sum of two or four of the seven products, and each product has factors that are sums of at most two blocks. In $C_{11} = M_1 + M_4 - M_5 + M_7$ the four products carry the factors $4$, $2$, $2$ and $4$ from the sizes of their factors, which gives $12 e(m)$. The additions add errors of the size $c \, m u \lVert A \rVert_{\max} \lVert B \rVert_{\max}$. So $e(2m) \le 12 e(m) + c m$. Substitution shows that the bracket of @eq:bks-strassen solves this recurrence with $c = 50$ and $e(n_0) = n_0^2$, and Higham's book does the count of the additions in detail [@higham2002].

For the last part take $1 \times 1$ blocks, $a_{11} = 1$, $a_{12} = 2^{-60}$, $b_{12} = 0$ and $b_{22} = 1$ in double precision. Then $c_{12} = a_{12} b_{22} = 2^{-60}$ and $(\lvert A \rvert \, \lvert B \rvert)_{12} = 2^{-60}$. Strassen's method forms $c_{12} = M_3 + M_5$ with $M_3 = a_{11} (b_{12} - b_{22}) = -1$ and $M_5 = \operatorname{fl}(a_{11} + a_{12}) b_{22} = 1$, so $\hat{c}_{12} = 0$. The error $2^{-60}$ equals $(\lvert A \rvert \, \lvert B \rvert)_{12}$, so no bound $c_n u \lvert A \rvert \, \lvert B \rvert$ with $c_n u < 1$ holds.
:::

::: solution exr:bks-harmonic-compute
The function `harmonic` of the test `TestExerciseNumbers` does both parts.

1. The sum to nearest stops changing at $k = 513$, at the value $7.0859375$. All the later terms are lost, and the error is $9.7876 - 7.0859 \approx 2.70$.
2. With stochastic rounding the five seeds give $9.680$, $9.719$, $9.844$, $9.797$ and $9.695$, with errors between $0.009$ and $0.108$ in size.
3. Between 4 and 8 the gap of half precision is $2^{2 - 10} = 2^{-8}$. A term below half the gap, $2^{-9} = 1/512$, is lost when it is added to the sum with rounding to nearest. So the sum stops at $k = 513$. Stochastic rounding still adds $1/k$ on average, so the sum keeps growing.
:::
