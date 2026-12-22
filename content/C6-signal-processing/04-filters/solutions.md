---
title: Solutions
---

## Check yourself

::: answer chk:fltr-opening
1. $\omega = \frac{2\pi \cdot 1000}{44100} = 0.1425 = 0.0454\pi$.
2. Nothing. The gain at 200 Hz may be any number.
3. The gain is squared. So the stopband error is at most $0.0001$, which is 80 dB. In the passband the gain is between $(1 - \delta_p)^2$ and $(1 + \delta_p)^2$, so the error is at most $2\delta_p + \delta_p^2$.
:::

::: answer chk:fltr-ideal
1. $h[0] = \frac13$, $h[1] = \frac{\sqrt3}{2\pi} = 0.2757$, $h[2] = \frac{\sqrt3}{4\pi} = 0.1378$ and $h[3] = 0$.
2. It returns its impulse response, with the taps $\frac12$ at $0$ and $\frac{\sin(\pi n/2)}{\pi n}$ elsewhere. The energy is $\frac{1}{2\pi} \int \lvert m \rvert^2 = \frac12$, one half of the energy of $\delta$.
3. The ideal filter is not causal. A stable filter with a gap that is not causal is the one with the response $\max(0, 1 - \frac{2\lvert \omega \rvert}{\pi})$. Its graph consists of straight pieces without a jump. So its Fourier coefficients are at most a constant times $\frac{1}{n^2}$, and they are in $\ell^1$.
:::

::: answer chk:fltr-linear-phase
1. It is antisymmetric with $M = 1$, so type IV. The zero at $\omega = 0$ is forced.
2. $M = 90$, so 45 samples or $5.6$ milliseconds.
3. $(h * g)[M + N - n] = \sum_k h[M - k]\, g[N - (n - k)] = (h * g)[n]$. For type IV both factors change the sign, so $h * h$ is symmetric. It has $2M + 1$ taps, and so type I.
:::

::: answer chk:fltr-window
1. The window is $1$ for $\lvert n \rvert \le K$ and $0$ elsewhere. Its transform is the Dirichlet kernel, and the formula says that a partial Fourier sum is the convolution with this kernel.
2. The transition band becomes about half as wide. The attenuation stays about the same, since it depends on $\beta$.
3. $\beta = 0.5842 \cdot 9^{0.4} + 0.07886 \cdot 9 = 2.117$. With $\frac{22}{0.71785} = 30.6$ we get $M = 31$, so 32 taps.
:::

::: answer chk:fltr-least-squares
1. The mean of the box, $a_0 = \frac{\omega_c}{\pi}$.
2. $Q_{00} = \frac{2\pi}{3}$ and $b_0 = \frac\pi3$, so $a_0 = \frac12$. $Q_{11} = \frac\pi3 + \frac{\sqrt3}{4} = 1.4802$ and $b_1 = \sin \frac\pi3 = 0.8660$, so $a_1 = 0.5851$.
3. $W = 100$ on the stopband and $W = 1$ on the passband. With this weight an error of $0.001$ in the stopband counts as much as an error of $0.01$ in the passband.
:::

::: answer chk:fltr-equiripple
1. The best constant is $\frac32$, the mean of the smallest and the largest value. The error $x - \frac32$ is $-\frac32$ at $0$ and $\frac32$ at $3$, and with $r = 1$ two points are enough.
2. Here $r = K + 1 = 4$, and there are $r + 1 = 5$ points with alternating signs. By @prop:fltr-lower-bound $E \ge 0.1$. For an upper bound we need the largest error on all of $X$, which is at least $0.3$.
3. With fewer points there cannot be $r + 1$ alternation points. With exactly $r$ points a polynomial goes through all values and the error is $0$. With fewer than $r$ points there are infinitely many such polynomials, and the uniqueness fails.
:::

::: answer chk:fltr-wiener
1. The mean is $0$, and $c_x[k] = \frac12 \cos \omega_0 k$. This is not in $\ell^1$, so the sequence has no density in our sense. All its power sits at the frequencies $\pm\omega_0$.
2. The squared gain is $\cos^2 \frac\omega2$. So the density is $1$ at $0$ and $0$ at $\pi$.
3. $\hat h = \frac14$ at every frequency. The filter multiplies by $\frac14$, because no frequency is better than another one.
:::

::: answer chk:fltr-lms
1. $h_{n+1} = h_n + \mu(3 - h_n)$, so $h_n = 3 - 3(1 - \mu)^n$. It tends to $3$ for $0 < \mu < 2$, and $\mu = 1$ is there after one step.
2. All entries of $R$ are 4 times as large. Divide $\mu$ by $4$ to get the same behavior.
3. The taps never move. The matrix $R$ is $0$, so it is not positive definite, and $h^*$ is not determined.
:::

## Exercises

::: solution exr:fltr-read
1. $\omega_p = 0.3\pi$ and $\omega_s = 0.5\pi$. The errors are about $\delta_p = 0.10$ and $\delta_s = 0.05$. The computed values are $0.1014$ and $0.0507$, so the attenuation is $25.9$ dB.
2. There are 7 extreme points: 3 in the passband and 4 in the stopband, and the signs of the error alternate. For 11 taps $K = 5$ and $r + 1 = 7$. So by @thm:fltr-alternation this is the best filter for the weight $1$ on the passband and $2$ on the stopband.
:::

::: solution exr:fltr-one-two-one
$A(\omega) = 2 + 2 \cos \omega = 4 \cos^2 \frac\omega2$. The filter has type I with $M = 2$. The gain is $4$, $2$ and $0$. The type does not force the zero at $\pi$: the taps $(1, 4, 1)$ have the gain $2$ there.
:::

::: solution exr:fltr-sixty-decibels
The size is divided by $10^{60/20} = 1000$ and the energy by $10^6$. For the factor $50$ we need $20 \log_{10} 50 = 34.0$ dB.
:::

::: solution exr:fltr-high-pass
1. $\hat g(\omega) = \sum_n h[n]\, e^{i\pi n} e^{-in\omega} = \hat h(\omega - \pi)$.
2. For real $h$ the gain of $g$ at $\omega$ is the gain of $h$ at $\pi - \omega$. So the passband is $[\pi - \omega_p, \pi]$ with the error $\delta_p$, and the stopband is $[0, \pi - \omega_s]$ with $\delta_s$. The transition band keeps its width.
3. We have $g[M - n] = (-1)^{M-n} h[M - n] = (-1)^M (-1)^n h[n] = (-1)^M g[n]$. So type I gives type I, and type II gives type IV. The forced zero of type II at $\pi$ moves to $0$, as it must for type IV.
:::

::: solution exr:fltr-type-two
Let $M = 2K + 1$. The terms $n$ and $M - n$ of @eq:fltr-symmetric are equal, and $\frac M2 - n = k + \frac12$ for $n = K - k$. So $A(\omega) = \sum_{k=0}^{K} 2h[K - k] \cos (k + \frac12)\omega$. From
$$ \cos (k + \tfrac12)\omega + \cos (k - \tfrac12)\omega = 2 \cos k\omega \cos \tfrac\omega2 $$
each $\cos (k + \frac12)\omega$ is $\cos \frac\omega2$ times a polynomial in $\cos \omega$: for $k = 0$ the polynomial is $1$, and the formula gives the case $k$ from the case $k - 1$. The sum has the same form. At $\omega = \pi$ the factor $\cos \frac\pi2$ is $0$.
:::

::: solution exr:fltr-window
The transform of the finite signal $w$ is a finite sum, so we may exchange it with the integral:
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} \hat h(\nu) \sum_n w[n]\, e^{-in(\omega - \nu)}\, d\nu = \sum_n w[n]\, e^{-in\omega} \cdot \frac{1}{2\pi} \int_{-\pi}^{\pi} \hat h(\nu)\, e^{in\nu}\, d\nu . $$
The last factor is $h[n]$ by the inversion formula in $\ell^2$, and the sum is $\hat g(\omega)$. We used that $w$ is finite for the exchange. The integrals exist because $\hat h \in L^2(-\pi, \pi)$ is integrable on a bounded interval.
:::

::: solution exr:fltr-kaiser-eighty
$\beta = 0.1102 \cdot 71.3 = 7.857$ and $\frac{72}{2.285 \cdot 0.05\pi} = 200.6$, so $M = 201$ and the filter has 202 taps. Type I needs an even $M$, so $M = 202$ and 203 taps. The delay is 101 samples, which is $12.6$ milliseconds.
:::

::: solution exr:fltr-two-taps
The equations are $2h[0] + 0.9\, h[1] = 1$ and $0.9\, h[0] + 2h[1] = 0.9$. The determinant is $4 - 0.81 = 3.19$, so $h[0] = \frac{2 - 0.81}{3.19} = 0.3730$ and $h[1] = \frac{1.8 - 0.9}{3.19} = 0.2821$. By @eq:fltr-error-tap the error is $h[0] = 0.3730$. One tap has $2h[0] = 1$ and the error $\frac12$.
:::

::: solution exr:fltr-predict
1. $g[k] = c_x[k + 2] = 0.81\, c_x[k]$ for $k \ge 0$. So $h = (0.81, 0, \dots, 0)$ solves the equations. The matrix $(0.9^{\lvert j - k \rvert})$ is positive definite, because each $x[n]$ contains the new number $\sqrt{0.19}\, w[n]$, which is uncorrelated with all earlier values. So a combination with nonzero coefficients never has the mean square $0$. The error is $1 - 0.81^2 = 0.3439$.
2. For $d[n] = x[n+1]$ we have $g[k] = c_x[k+1] = 0.9\, c_x[k]$ for $0 \le k < L$. For $d[n] = x[n]$ the right side is $c_x[k]$. The matrix is the same, so all taps are multiplied by $0.9$.
3. Let $h$ be the taps for $x[n]$, so $e = 1 - \sum_k h[k]\, c_x[k]$. The error of the prediction is $1 - \sum_k 0.9\, h[k] \cdot 0.9\, c_x[k] = 1 - 0.81(1 - e) = 0.19 + 0.81\, e$. For $L = 2$ this is $0.19 + 0.81 \cdot 0.37304 = 0.4922$.
:::

::: solution exr:fltr-two-intervals
Put $c = \cos \frac\pi4 = \frac{\sqrt2}{2}$. In $x = \cos \omega$ the bands are $[c, 1]$, where we want $1$, and $[-1, -c]$, where we want $0$. Try $p(x) = \frac12 + ax$. The errors at $c$ and $1$ are $\frac12 - ac$ and $\frac12 - a$. They are opposite for $a = \frac{1}{1 + c} = 2 - \sqrt2 = 0.5858$, with the size $\frac32 - \sqrt2 = 0.0858$. The error is linear on each interval. It has the values $+, -, +, -$ of this size at $-1, -c, c, 1$, so it alternates at 4 points. For degree $1$ three points are enough, and @thm:fltr-alternation says that $p$ is best. The taps are $(\frac a2, \frac12, \frac a2)$ with $\frac a2 = 0.2929$.

The cut ideal filter has $p(x) = \frac12 + \frac2\pi x$ with the error $\frac2\pi - \frac12 = 0.137$ at $x = 1$.
:::

::: solution exr:fltr-least-squares
1. Multiply out $W(A - D)^2 = WA^2 - 2WDA + WD^2$ with $A = \sum_k a_k \cos k\omega$, and integrate. All integrals exist, because $W$ and $D$ are bounded.
2. $a^{\mathsf T} Q a = \int_0^\pi W A^2\, d\omega \ge 0$. If it is $0$, then $WA^2 = 0$ almost everywhere, so $A = 0$ at almost every point of the set where $W > 0$. This set has positive measure, so $A$ has infinitely many zeros in $[0, \pi]$. But $A(\omega) = p(\cos \omega)$ with a polynomial $p$, and $\cos$ is one-to-one on $[0, \pi]$. So $p = 0$. The polynomials $T_0, \dots, T_K$ are linearly independent, and hence $a = 0$. If $W \ne 0$ at one point only, all integrals are $0$ and $Q = 0$.
3. $Q$ is symmetric and positive definite, so it is invertible. Let $Qa^* = b$. Then
$$ J(a) = (a - a^*)^{\mathsf T} Q (a - a^*) - b^{\mathsf T} a^* + \int_0^\pi W D^2\, d\omega . $$
The first term is positive for $a \ne a^*$ and $0$ for $a = a^*$.
:::

::: solution exr:fltr-lower-bound
Let $m = \min_i \lvert e(x_i) \rvert > 0$, and suppose that $E < m$. Take the best polynomial $q$, with the error $e_q = W(f - q)$ and $\lVert e_q \rVert = E < m$. Then $e - e_q = W(q - p)$. At $x_i$ we have $\lvert e_q(x_i) \rvert < \lvert e(x_i) \rvert$, so $e(x_i) - e_q(x_i)$ has the sign of $e(x_i)$ and is not $0$. Since $W > 0$, the polynomial $q - p$ has alternating signs at $x_0 < \dots < x_r$. By the intermediate value theorem it has a zero in each of the $r$ intervals $(x_{i-1}, x_i)$. The zero may lie in a gap of $X$, but this does not matter, because $q - p$ is defined on all of $\mathbb{R}$. A polynomial of degree at most $r - 1$ with $r$ zeros is $0$. This contradicts its nonzero values at the $x_i$. So $m \le E$.
:::

::: solution exr:fltr-wiener-infinite
1. The numbers $u[n]$ and $v[n]$ are limits in the mean square of finite combinations of the $x[k]$ and of the $w[k]$. So $\mathbb{E}\, [u[n]\, \overline{v[n]}] = 0$, and the mean square of the difference is $\mathbb{E}\, \lvert u[n] \rvert^2 + \mathbb{E}\, \lvert v[n] \rvert^2 = c_u[0] + c_v[0]$. By @eq:fltr-filtered-density $S_u = \lvert 1 - \hat h \rvert^2 S_x$ and $S_v = \lvert \hat h \rvert^2 S_w$. The number $c[0]$ is the mean of the density, so the error is
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} \big( \lvert 1 - \hat h \rvert^2 S_x + \lvert \hat h \rvert^2 S_w \big)\, d\omega . $$
2. Put $S = S_x + S_w > 0$ and $q = \frac{S_x}{S}$, which is real. The left side is $S \lvert \hat h \rvert^2 - 2 S_x \operatorname{Re} \hat h + S_x$. The right side is $S \lvert \hat h \rvert^2 - 2 S q \operatorname{Re} \hat h + S q^2 + S_x (1 - q)$. Here $Sq = S_x$ and $Sq^2 = S_x q$, so the two sides are equal.
3. The function $S$ has the Fourier coefficients $c_x[-n] + c_w[-n]$, whose sum of sizes is finite, and it is never $0$. By @thm:gelf-wiener $\frac1S$ has a series of the same kind. The product $S_x \cdot \frac1S$ is the transform of a convolution of two sequences in $\ell^1$, so it is $\hat h_0$ with $h_0 \in \ell^1$. For $h = h_0$ the first term of @eq:fltr-complete-square is $0$ and the error is the second integral of @eq:fltr-wiener-response. For any other $h \in \ell^1$ the continuous function $S \lvert \hat h - \hat h_0 \rvert^2$ is not $0$ everywhere, so its integral is positive.
:::

::: solution exr:fltr-step-bound
1. $R = \begin{pmatrix} 1 & 0.9 \\ 0.9 & 1 \end{pmatrix}$ has the eigenvalue $1.9$ with the eigenvector $(1, 1)$ and the eigenvalue $0.1$ with $(1, -1)$. The bound is $\mu < \frac{2}{1.9} = 1.053$.
2. The larger of $\lvert 1 - 1.9\mu \rvert$ and $\lvert 1 - 0.1\mu \rvert$ is smallest when $1.9\mu - 1 = 1 - 0.1\mu$, so for $\mu = 1$. The factor is $0.9$ in each step. From $0.9^n \le \frac{1}{1000}$ we get $n \ge 65.6$, so 66 steps.
3. Then $R = I$, and the mean error is $0$ after one step with $\mu = 1$. By @eq:fltr-lms-square this step is not usable: for $L = 2$ the mean square needs $\mu < \frac12$. The same warning holds for part 2.
:::

::: hint exr:fltr-parks-mcclellan
For type II write $A(\omega) = \cos \frac\omega2 \cdot p(\cos \omega)$. The weighted error is $W(D - A) = W \cos \frac\omega2 \cdot \big( \frac{D}{\cos(\omega/2)} - p \big)$. On the stopband $D = 0$, and the frequency $\pi$, where the new weight is $0$, has to be left out of the grid. For 74 taps the polynomial $p$ has the degree $36$. Compare the attenuation with the $59.26$ dB of the window.
:::

::: hint exr:fltr-lms-square
1. $e[n] = v[n] - u_n^{\mathsf T} x_n$, and $u_n$ is independent of $x_n$ and $v[n]$. With @eq:fltr-lms-floor the limit is $\sigma^2 \big( 1 + \frac{\mu L}{2 - (L+2)\mu} \big)$. For small $\mu$ the added fraction is about $\frac{\mu L}{2}$.
2. Write $u_{n+1} u_{n+1}^{\mathsf T}$, take the mean, and drop the term with $\mu^2$ and four factors $x$. The equation has the solution $C = \frac{\mu\sigma^2}{2} I$, so the added error is $\frac{\mu\sigma^2}{2} \operatorname{tr} R$. Since $R$ is positive definite, the solution is unique.
3. Choose $\mu \operatorname{tr} R$ near $0.1$ and take the mean over many steps after the start.
:::

::: solution exr:fltr-exchange-run
The program is `examples/C6/filters/exchange.go`. The attenuations are $33.44$, $58.01$ and $60.99$ dB, with 18, 34 and 36 alternating extrema. This is one more than @thm:fltr-alternation asks for with 63 and 67 taps. The number of steps depends on the grid and on the first reference, and it is about ten or less. Except for the tap in the middle, every second tap counted from the middle is $0$ up to rounding. For 33 taps this makes the two end taps $0$. Example @ex:fltr-equiripple explains this by the symmetry of the bands.
:::

::: solution exr:fltr-lean
```lean
import Mathlib

theorem fltr_geometric (x : ℝ) (h : |x| < 1) :
    HasSum (fun n : ℕ => x ^ n) (1 / (1 - x)) := by
  have s : Summable (fun n : ℕ => x ^ n) :=
    summable_geometric_of_abs_lt_one h
  have t : ∑' n : ℕ, x ^ n = 1 / (1 - x) := by
    rw [tsum_geometric_of_abs_lt_one h, one_div]
  exact t ▸ s.hasSum
```

The statement `HasSum f s` says that the series converges and that its sum is $s$. Mathlib writes the sum as $(1 - x)^{-1}$, and `one_div` changes the form.
:::
