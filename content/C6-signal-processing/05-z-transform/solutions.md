---
title: Solutions
---

## Check yourself

::: answer chk:ztrf-opening
1. The recursion is $x[n] = y[n] + \frac12 x[n-1]$. It gives $4, 2, 4, 2, 1$.
2. $x[n] = y[n] - a\, x[n-D] - b\, x[n-E]$. The impulse response is $\sum_k (-a S^D - b S^E)^k \delta$. The $k$-th term has a norm of at most $(|a| + |b|)^k$ in $\ell^1$, so $\lVert g \rVert_1 \le \frac{1}{1 - |a| - |b|}$.
3. It has a stable inverse for $|a| \ne 1$. The inverse is causal for $|a| < 1$.
:::

::: answer chk:ztrf-transform
1. The two halves give $\frac{1}{1 - 0.5/z} + \frac{0.5z}{1 - 0.5z} = \frac{0.75}{(1 - 0.5/z)(1 - 0.5z)}$ on the annulus $0.5 < |z| < 2$. The poles are $0.5$ and $2$.
2. The regions are $|z| > 3$, $0.5 < |z| < 3$ and $0 < |z| < 0.5$. The second contains the unit circle, and its signal is in $\ell^1$.
3. $-z \frac{d}{dz} \frac{1}{1 - a/z} = \frac{a/z}{(1 - a/z)^2}$ for $|z| > |a|$.
:::

::: answer chk:ztrf-difference
1. $H(z) = \frac{2 - 1/z}{1 - 0.9/z}$, with the pole $0.9$ and the zero $0.5$.
2. The partial fractions $\frac{2}{1 - 1/z} - \frac{1}{1 - 0.5/z}$ give $h[n] = 2 - 0.5^n$. The first samples are $1, 1.5, 1.75, 1.875$. The recursion $y[n] = x[n] + 1.5\, y[n-1] - 0.5\, y[n-2]$ gives the same.
3. The poles are $\pm 0.9i$. The samples are $1, 0, -0.81, 0, 0.6561, \dots$, and the pattern of signs has the period $4$.
:::

::: answer chk:ztrf-stability
1. The poles are the roots of $z^2 + 0.5$, that is, $\pm i\sqrt{0.5}$ with the modulus $0.7071$. The test numbers are $\gamma_2 = 0.5$ and $\gamma_1 = 0$. The recursion is stable.
2. The test numbers are $0.2$, $0.70833$ and $-0.60976$. So all roots lie in the open unit disc.
3. $P(1) = 1 - \sum_j a_j \le 0$, and $P(z) \to \infty$ as $z \to \infty$ on the real axis. So $P$ has a real root $\ge 1$.
:::

::: answer chk:ztrf-geometry
1. $1 + w + w^2 + w^3 = \frac{1 - w^4}{1 - w}$ with $w = \frac1z$. The zeros are $-1$, $i$ and $-i$, so the filter removes the frequencies $\pi$ and $\frac\pi2$.
2. $y[n] = x[n] - x[n-2] - 0.81\, y[n-2]$, up to a factor. The gain is largest at $\frac\pi2$, where it is $\frac{2}{0.19} = 10.53$.
3. With $p = \frac13$ the filter $H_p$ has the zero $3$ and the pole $\frac13$. Multiply by $\frac{1}{H_p(z)} = \frac{1 - \frac13 z^{-1}}{z^{-1} - \frac13}$. It has the gain $1$. Its pole $3$ cancels the zero of $H$, and the new zero is $\frac13$.
:::

::: answer chk:ztrf-factorization
1. $R(\omega) = |1 + e^{-i\omega}|^2$. The zero $-1$ lies on the circle, and $G$ has it twice. So there is one factor up to the sign, with the taps $(1, 1)$.
2. No and no. The first is $-3$ at $\pi$. The second is $c + 2c^2$ with $c = \cos\omega$, and at $c = -\frac14$ it is $-\frac18$.
3. The zeros are $2$ and $\frac12$. Replace $2$ by $\frac12$: $2 \big( 1 - \frac{1}{2z} \big)^2$ has the taps $(2, -2, \frac12)$. The energy is $8.25$ in both cases.
:::

::: answer chk:ztrf-bilinear
1. $p$ and $q$ do not appear for order 1. The formula of step 4 with $\Omega_c = 1$ gives $H(z) = \frac12 (1 + z^{-1})$, so $y[n] = \frac12(x[n] + x[n-1])$. The gain at $\pi$ is $0$.
2. To $0$, $-1$ and $\frac{i-1}{i+1} = i$.
3. $1 + 4^N \ge 10^4$ needs $N \ge 6.64$, so $N = 7$.
:::

::: answer chk:ztrf-realization
1. Here $N = 2$ and $k = 2$, so the shift is $\frac{0.001}{p - \bar p} = \frac{0.001}{0.18 i} = -0.0056 i$. The pole moves toward the real axis.
2. The roots are $\pm\sqrt e$. The motion is $\sqrt e$, which is not bounded by a constant times $e$. For a double root the product of the distances is $0$.
3. Ten sections need $50$. The direct form of order $20$ needs $21 + 20 = 41$.
:::

## Exercises

::: solution exr:ztrf-taps
$H(z) = 1 + 2z^{-1} + z^{-2} = (1 + z^{-1})^2$. It has a double zero at $-1$ and removes the frequency $\pi$.
:::

::: solution exr:ztrf-growing
$X(z) = \frac{1}{1 - 2/z}$ for $|z| > 2$. The unit circle is not in the region. The sum $\sum_n 2^n e^{-in\omega}$ diverges for every $\omega$, so there is no $\hat x$.
:::

::: solution exr:ztrf-is-it-stable
No. The poles are the roots of $z^2 - 1.5z + 0.5 = (z - 1)(z - 0.5)$, and $1$ is not inside the circle. The impulse response is $h[n] = 2 - 0.5^n$, which does not tend to $0$. The input $x[n] = 1$ for $n \ge 0$ has the output $\sum_{k=0}^{n} (2 - 0.5^k) \ge n + 1$.
:::

::: solution exr:ztrf-shift
Put $m = n - k$. Then
$$ \sum_n x[n-k]\, z^{-n} = \sum_m x[m]\, z^{-m-k} = z^{-k} \sum_m x[m]\, z^{-m} . $$
For $z \ne 0$ the factor $z^{-k}$ is finite and not $0$. So one side converges absolutely exactly when the other does, and the region is the same.
:::

::: solution exr:ztrf-polynomial-factor
Let $w = \frac1z$ and $a = \frac12$. The operator $-z \frac{d}{dz}$ is $w \frac{d}{dw}$. Twice applied to $\frac{1}{1 - aw}$ it gives first $\frac{aw}{(1 - aw)^2}$ and then
$$ H = \frac{aw\, (1 + aw)}{(1 - aw)^3} = \frac{\frac12 w + \frac14 w^2}{1 - \frac32 w + \frac34 w^2 - \frac18 w^3} . $$
So the recursion is $y[n] = \frac12 x[n-1] + \frac14 x[n-2] + \frac32 y[n-1] - \frac34 y[n-2] + \frac18 y[n-3]$. Its first samples are $0, \frac12, 1, \frac98$, as they should be.
:::

::: solution exr:ztrf-triangle
The quotient $H = \frac{1}{A}$ is in lowest terms, so @thm:ztrf-stability asks for all roots of $P(z) = z^2 - a_1 z - a_2$ in the open disc. (If $a_2 = 0$ or $a_1 = a_2 = 0$, then $P$ has extra roots at $0$, which do not matter.) The first test number is $\gamma_2 = -a_2$, and the first condition is $|a_2| < 1$. The new coefficient is
$$ \frac{-a_1 - (-a_2)(-a_1)}{1 - a_2^2} = \frac{-a_1 (1 + a_2)}{1 - a_2^2} = \frac{-a_1}{1 - a_2} . $$
Since $1 - a_2 > 0$, the second condition is $|a_1| < 1 - a_2$.
:::

::: solution exr:ztrf-all-pass
(a) The recursion is $y[n] = -\bar p\, x[n] + x[n-1] + p\, y[n-1]$. For $p = 0$ it is the delay. For $p \ne 0$ the zero in $w = \frac1z$ is $\bar p$ and the zero of the denominator is $\frac1p$. They differ since $|p|^2 \ne 1$, so $H_p$ is in lowest terms with the pole $p$, and it is stable by @thm:ztrf-stability. On the circle $z^{-1} = \bar z$, so $|z^{-1} - \bar p| = |z - p| = |z|\, |1 - p z^{-1}| = |1 - p z^{-1}|$. A product of stable filters is stable, and the gains multiply.

(b) Let $w = \frac1z$. The mixed terms are $-2\operatorname{Re}(wp)$ in both squares, so
$$ |w - \bar p|^2 - |1 - pw|^2 = |w|^2 + |p|^2 - 1 - |p|^2 |w|^2 = (|w|^2 - 1)(1 - |p|^2) . $$
This is negative for $|z| > 1$ and positive for $|z| < 1$.

(c) With $q = p e^{-i\omega}$ and $u = 1 - q$ we have $e^{-i\omega} - \bar p = e^{-i\omega}(1 - \bar q) = e^{-i\omega}\, \bar u$, so $H_p(e^{i\omega}) = e^{-i\omega}\, \bar u / u$. Its phase is $\theta(\omega) = -\omega - 2 \arg u$. Since $u' = iq$, the derivative of $\arg u$ is $\operatorname{Im} \frac{u'}{u} = \operatorname{Re} \frac{q}{1 - q}$. Hence
$$ \tau = -\theta' = 1 + 2\operatorname{Re} \frac{q}{1 - q} = \operatorname{Re} \frac{1 + q}{1 - q} = \frac{1 - |q|^2}{|1 - q|^2} = \frac{1 - |p|^2}{|e^{i\omega} - p|^2} . $$
:::

::: solution exr:ztrf-notch-60
Here $\omega_0 = 2\pi \cdot \frac{60}{8000} = 0.047124$, and $2\cos\omega_0 = 1.997780$. The recursion is
$$ y[n] = x[n] - 1.997780\, x[n-1] + x[n-2] + 1.977802\, y[n-1] - 0.9801\, y[n-2] . $$
The gain at 50 Hz is $0.6178$, almost the same as that of the 50 Hz notch at 60 Hz. The power $r^n$ is below $0.01$ from $n = 459$ on for $r = 0.99$, and from $n = 919$ on for $r = 0.995$. The notch with half the width needs twice the time.
:::

::: solution exr:ztrf-causal-or-stable
Partial fractions give
$$ \frac{1}{(1 - 0.5/z)(1 - 2/z)} = \frac43 \cdot \frac{1}{1 - 2/z} - \frac13 \cdot \frac{1}{1 - 0.5/z} . $$
On $|z| > 2$ both terms are causal: $x[n] = \frac43 2^n - \frac13 0.5^n$ for $n \ge 0$, with the first samples $1, 2.5, 5.25$. On $0.5 < |z| < 2$ the first term belongs to $-\frac43 2^n$ for $n < 0$, by @ex:ztrf-two-sequences. So $x[n] = -\frac43 2^n$ for $n < 0$ and $x[n] = -\frac13 0.5^n$ for $n \ge 0$, and this signal is in $\ell^1$. The third annulus $|z| < 0.5$ gives a signal that grows toward the past. The three signals are different, and no one of them has both properties.
:::

::: solution exr:ztrf-three-factors
$33 + 40\cos\omega + 8\cos 2\omega = (5 + 4\cos\omega)^2$. So $G(z) = (2z^2 + 5z + 2)^2$ has the double zeros $-\frac12$ and $-2$. A factor takes two of these four zeros, one from each pair: $-\frac12$ twice, each point once, or $-2$ twice. With the right constants the factors are
$$ (2 + z^{-1})^2 , \qquad (2 + z^{-1})(1 + 2z^{-1}) , \qquad (1 + 2z^{-1})^2 , $$
with the taps $(4, 4, 1)$, $(2, 5, 2)$ and $(1, 4, 4)$, each up to the sign. The first has minimum phase.
:::

::: solution exr:ztrf-energy
The taps are $h_n = f_n - \zeta f_{n-1}$ and $\tilde h_n = f_{n-1} - \bar\zeta f_n$, with $f_{-1} = 0$. The mixed terms of $|h_n|^2$ and $|\tilde h_n|^2$ are $-2\operatorname{Re}(\zeta f_{n-1} \bar f_n)$ in both cases. So
$$ |h_n|^2 - |\tilde h_n|^2 = |f_n|^2 + |\zeta|^2 |f_{n-1}|^2 - |f_{n-1}|^2 - |\zeta|^2 |f_n|^2 = (1 - |\zeta|^2) \big( |f_n|^2 - |f_{n-1}|^2 \big) . $$
The sum over $0, \dots, n$ telescopes to $(1 - |\zeta|^2)\, |f_n|^2$. For $n = M$ it is $0$, since $F$ has only the taps $f_0, \dots, f_{M-1}$.
:::

::: solution exr:ztrf-bilinear
(a) The equation $s(z + 1) = z - 1$ is $z(1 - s) = 1 + s$. For $s \ne 1$ it has the one solution $z = \frac{1+s}{1-s}$, and this is not $-1$, since $1 + s \ne -(1 - s)$. For $s = 1$ it has none. So $\beta$ is a bijection as stated. Further
$$ \operatorname{Re} \beta(z) = \operatorname{Re} \frac{(z - 1)(\bar z + 1)}{|z + 1|^2} = \frac{|z|^2 - 1}{|z + 1|^2} , $$
because $z - \bar z$ is imaginary. The sign of $\operatorname{Re}\beta(z)$ is that of $|z| - 1$, and this gives the three images. The value $1$ is left out on the right side. For $z \to -1$ the numerator tends to $-2$ and the denominator to $0$.

(b) $\frac{e^{i\omega} - 1}{e^{i\omega} + 1} = \frac{e^{i\omega/2} - e^{-i\omega/2}}{e^{i\omega/2} + e^{-i\omega/2}} = i\tan\frac\omega2$, and $\cos\frac\omega2 \ne 0$ for $|\omega| < \pi$.

(c) Let $w = \frac1z$, so $\beta = \frac{1-w}{1+w}$. Write $P(s) = \sum_{k \le N} u_k s^k$ and $Q(s) = \sum_{k \le N} v_k s^k$ with $v_N \ne 0$, without a common root. Multiply the numerator and the denominator of $G(\beta)$ by $(1 + w)^N$:
$$ H = \frac{\tilde P(w)}{\tilde Q(w)} , \qquad \tilde P(w) = \sum_{k=0}^{N} u_k (1 - w)^k (1 + w)^{N-k} , \qquad \tilde Q(w) = \sum_{k=0}^{N} v_k (1 - w)^k (1 + w)^{N-k} . $$
Both are polynomials in $w$ of degree at most $N$. We have $\tilde Q(0) = Q(1) \ne 0$, because all roots of $Q$ have a negative real part. After division by $Q(1)$ the denominator has the constant term $1$, so $H$ is the transfer function of a recursion with at most $N + 1$ taps and at most $N$ old outputs.

Let $\tilde Q(w) = 0$. Then $w \ne 0$, and $w \ne -1$ since $\tilde Q(-1) = v_N 2^N \ne 0$. So $\tilde Q(w) = (1 + w)^N Q(\beta(z))$ with $z = \frac1w$, and $\beta(z)$ is a root of $Q$. Its real part is negative, so $|z| < 1$ by (a). All poles lie in the open disc, and the recursion is stable by @thm:ztrf-stability. The frequency response is $H(e^{i\omega}) = G(\beta(e^{i\omega}))$, and (b) gives the formula.
:::

::: solution exr:ztrf-butterworth
(a) Let $Q$ be as in @def:ztrf-butterworth. It is real, so $\overline{Q(i\Omega)} = Q(-i\Omega)$, and $Q(s) Q(-s) = 1 + \big( \frac{s}{i\Omega_c} \big)^{2N}$ holds for all $s = i\Omega$. Two polynomials that agree at infinitely many points are equal, so this holds for all $s$. The roots of the right side are given by $\big( \frac{s}{i\Omega_c} \big)^{2N} = -1$, that is,
$$ s_k = i\Omega_c\, e^{i\theta_k} = \Omega_c (-\sin\theta_k + i\cos\theta_k) , \qquad \theta_k = \frac{(2k-1)\pi}{2N} , \qquad k = 1, \dots, 2N . $$
They are $2N$ different points. No $\theta_k$ is a multiple of $\pi$, since $2k - 1$ is odd and $2N$ is even. So $\operatorname{Re} s_k < 0$ exactly for $0 < \theta_k < \pi$, that is, for $k \le N$. The roots of $Q(s)$ have a negative real part and those of $Q(-s)$ a positive one. Hence $Q$ has the roots $s_1, \dots, s_N$, and $Q(0) = 1$ gives $Q(s) = \prod_{k=1}^{N} (1 - s/s_k)$. So there is at most one such $G$.

Define $Q$ by this product. Since $\theta_{N+1-k} = \pi - \theta_k$, we have $s_{N+1-k} = \bar s_k$, and $Q$ is real. The polynomials $Q(s) Q(-s)$ and $1 + \big( \frac{s}{i\Omega_c} \big)^{2N}$ have the same $2N$ simple roots, the degree $2N$ and the value $1$ at $0$. So they are equal, and $s = i\Omega$ gives @eq:ztrf-butterworth.

(b) $(\Omega/\Omega_c)^{2N}$ increases from $0$ through $1$ at $\Omega_c$ to $\infty$. For $|\Omega| < \Omega_c$ the geometric series gives $\frac{1}{1 + (\Omega/\Omega_c)^{2N}} = 1 - (\Omega/\Omega_c)^{2N} + \cdots$. This power series has no terms with $\Omega, \dots, \Omega^{2N-1}$, so these derivatives vanish at $0$.
:::

::: solution exr:ztrf-sensitivity
Let $E(z) = \sum_{k=1}^{N} e_k z^{N-k}$, so the new polynomial is $P + E$. Choose $\rho \le 1$ smaller than half the distance from $p$ to each other root. Let $D$ be the disc $|z - p| \le \rho$. On $D$ we have $|E(z)| \le K\varepsilon$ with $K = \sum_{k} (|p| + 1)^{N-k}$. Let $m > 0$ be the minimum of $|P|$ on the circle $|z - p| = \rho$, and let $\varepsilon_0 = \frac{m}{2K}$. For $\varepsilon \le \varepsilon_0$ we have $|E| < |P|$ on the circle. By Rouché's theorem (@thm:argp-rouche) $P + E$ has as many roots in $|z - p| < \rho$ as $P$, that is, exactly one, $\tilde p$.

Write $P(z) = (z - p)\, S(z)$ with $S(z) = \prod_{j \ge 2} (z - p_j)$. On $D$ we have $|S| \ge \sigma$ for a $\sigma > 0$. From $P(\tilde p) = -E(\tilde p)$ we get
$$ \tilde p - p = -\frac{E(\tilde p)}{S(\tilde p)} , \qquad |\tilde p - p| \le \frac{K\varepsilon}{\sigma} . $$
The function $\frac ES$ is linear in the numbers $e_k$. So its derivative $\frac{E'S - ES'}{S^2}$ is at most $K_1 \varepsilon$ on $D$, with a constant $K_1$ that depends only on $P$ and $\rho$. The segment from $p$ to $\tilde p$ lies in $D$. Hence
$$ \Big| \tilde p - p + \frac{E(p)}{S(p)} \Big| = \Big| \frac{E(p)}{S(p)} - \frac{E(\tilde p)}{S(\tilde p)} \Big| \le K_1 \varepsilon\, |\tilde p - p| \le \frac{K_1 K}{\sigma}\, \varepsilon^2 . $$
Here $E(p) = \sum_k e_k p^{N-k}$ and $S(p) = \prod_{j \ge 2} (p - p_j)$, so this is @eq:ztrf-sensitivity.
:::

::: hint exr:ztrf-schur-algorithm
1. The map $u \mapsto \frac{u - \gamma_0}{1 - \bar\gamma_0 u}$ takes the closed unit disc to itself. So $g = \frac{f - \gamma_0}{1 - \bar\gamma_0 f}$ has $|g| \le 1$ and $g(0) = 0$. Apply the maximum modulus theorem to $\frac{g(z)}{z}$ on the discs $|z| \le \rho$ and let $\rho \to 1$.
2. Multiply by $P^*$: $f_1 = \frac{P - \gamma P^*}{z\, (P^* - \bar\gamma P)}$ with $\gamma = P(0)$. The numerator is $(1 - |\gamma|^2)\, z\, Q$. The denominator bracket is the numerator reversed with the degree $N$, and this is $(1 - |\gamma|^2)\, Q^*$.
3. The process can only end at a number of modulus $1$. Look for the functions $f$ with this property, and compare with part 2.
:::

::: hint exr:ztrf-fejer-bound
1. $1 + \lambda \cos t \ge 0$ for all $t$ means $|\lambda| \le 1 = 2\cos\frac\pi3$.
2. Let $h_0, \dots, h_n$ be real taps of a factor. The coefficient of $\cos t$ is $\lambda_1 = 2\sum_k h_k h_{k+1}$, and $\sum_k h_k^2 = 1$. Let $s_k = \sin\frac{(k+1)\pi}{n+2}$, so that $s_{k-1} + s_{k+1} = 2\cos\frac{\pi}{n+2}\, s_k$ with $s_{-1} = s_{n+1} = 0$. Use $2|h_k h_{k+1}| \le \frac{s_{k+1}}{s_k} h_k^2 + \frac{s_k}{s_{k+1}} h_{k+1}^2$ and add. Equality holds for $h_k$ proportional to $s_k$. For $n = 2$ take $h = \frac12 (1, \sqrt2, 1)$, which gives $1 + \sqrt2 \cos t + \frac12 \cos 2t$.
:::

::: solution exr:ztrf-rounding-run
The program `PoleRadii` in `examples/C6/ztransform/sections.go` does both. The exact filter has the largest modulus $0.9932$.

| Decimals | direct form | sections |
| --- | --- | --- |
| 3 | 1.4818 | 0.9930 |
| 4 | 1.1839 | 0.9932 |
| 5 | 1.1676 | 0.9932 |
| 6 | 1.0419 | 0.9932 |

The direct form is unstable in all four cases. The sections are stable in all four.
:::

::: solution exr:ztrf-lean
The square of the modulus is $(\operatorname{Re})^2 + (\operatorname{Im})^2 = (2 + \cos x)^2 + \sin^2 x = 5 + 4\cos x$.

```lean
import Mathlib

theorem ztrf_factor (x : ℝ) :
    5 + 4 * Real.cos x = ‖(2 : ℂ) + Complex.exp (x * Complex.I)‖ ^ 2 := by
  rw [Complex.sq_norm, Complex.normSq_apply]
  simp only [Complex.add_re, Complex.add_im, Complex.exp_ofReal_mul_I_re,
    Complex.exp_ofReal_mul_I_im, Complex.re_ofNat, Complex.im_ofNat]
  nlinarith [Real.sin_sq_add_cos_sq x]
```
:::
