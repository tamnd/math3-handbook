---
title: Solutions
---

## Check yourself

::: answer chk:ltis-opening
1. Here $x[n] = (-1)^n = e^{i\pi n}$, so $\omega = \pi$. The outputs are $-\frac13 (-1)^n$, then $0$, then $\frac{1}{19} (-1)^n$ for the recursion.
2. The factor $\frac13 (1 + 2 \cos \omega)$ is $0$ for $\cos \omega = -\frac12$, so $\omega = \frac{2\pi}{3}$. One period has $3$ samples. The average of a full period of this tone is $0$.
3. It is linear, since $n (a x[n] + b z[n]) = a\, n x[n] + b\, n z[n]$. It is not time-invariant. For the input $Sx$ it gives $n\, x[n-1]$, and the delayed output is $(n-1)\, x[n-1]$.
:::

::: answer chk:ltis-impulse
1. $h = \delta - S\delta$, that is, $h[0] = 1$ and $h[1] = -1$. The delay by three steps has $h = S^3 \delta$, with the one sample $h[3] = 1$.
2. The output is $2h + 5 S^2 h = (2, 2, 0, 0) + (0, 0, 5, 5) = (2, 2, 5, 5)$ at the times $0, 1, 2, 3$.
3. The sequence $x[1], x[2], \dots$ converges to $3$, and a Banach limit equals the limit of a convergent sequence. So $Tx$ is the constant signal $3$. With $h = 0$ the sum gives $0$.
:::

::: answer chk:ltis-convolution
1. The polynomials give $(1 + 2t^2)(1 + t + t^2) = 1 + t + 3t^2 + 2t^3 + 2t^4$, so the output is $(1, 1, 3, 2, 2)$. With the reversed response the sums are $1$, $0 + 1$, $2 + 0 + 1$, $2 + 0$ and $2$.
2. Only the recursion is causal. The other two use $x[n+1]$. These two are FIR, with three taps each. The recursion has the response $0.1 \cdot 0.9^n$, which is never $0$ for $n \ge 0$, so it is IIR.
:::

::: answer chk:ltis-stability
1. No, since $\sum \frac{1}{n+1}$ diverges. For the unit step as the input the output at $n \ge 0$ is $1 + \frac12 + \dots + \frac{1}{n+1}$, which grows without bound.
2. $\lVert h \rVert_1 = 1 + 1 = 2$. The input $(-1)^n$ gives $(-1)^n - (-1)^{n-1} = 2 (-1)^n$ and reaches it.
:::

::: answer chk:ltis-frequency
1. $\hat h(\omega) = 1 - e^{-i\omega}$, with $\hat h(0) = 0$ and $\hat h(\pi) = 2$.
2. The size is $2$ and the angle $-\frac{\pi}{2}$, so by @prop:ltis-eigenvectors[(c)] the output is $2 \cos\big( \frac{\pi n}{2} - \frac{\pi}{2} \big) = 2 \sin \frac{\pi n}{2}$.
3. On $\ell^2$ it is the maximum of $\frac13 \lvert 1 + 2 \cos \omega \rvert$, which is $1$, at $\omega = 0$. On $\ell^\infty$ it is $\lVert h \rVert_1 = 1$. For $h \ge 0$ both norms are $\hat h(0)$.
:::

::: answer chk:ltis-delay
1. $20 \log_{10} 0.5 = -6.02$ dB. The gain of $-40$ dB is $10^{-2} = 0.01$.
2. $\hat h(\omega) = e^{-3i\omega}$ has the phase $-3\omega$. Both delays are $3$ samples.
:::

::: answer chk:ltis-matched
1. $r[0] = 3$, $r[1] = 1 \cdot 1 + (-1) \cdot 1 = 0$ and $r[2] = (-1) \cdot 1 = -1$. By symmetry $r[-1] = 0$ and $r[-2] = -1$. This is the Barker code of length 3.
2. By @eq:ltis-noise-gain it is $4 \cdot (1 + 1 + 1 + 1) = 16$.
3. $h[n] = \overline{s[2-n]}$ gives $h = (-i, 2, 1)$. The output at the time $2$ is $s[0] h[2] + s[1] h[1] + s[2] h[0] = 1 + 4 + i(-i) = 6$, the energy of $s$.
:::

::: answer chk:ltis-continuous
1. The constant is the tone with $\xi = 0$, and $\hat h(0) = 1$. So the voltage is $5$ volts. No current flows.
2. $RC = 10^{-3}$ s, so the frequency is $\frac{1}{2\pi RC} = 159.155$ hertz again. Only the product $RC$ matters.
:::

## Exercises

::: solution exr:ltis-convolve
The copies are $1 \cdot (1, -1)$ from the time $0$, $2 \cdot (1, -1)$ from the time $1$ and $3 \cdot (1, -1)$ from the time $2$. Their sum is $(1, -1 + 2, -2 + 3, -3) = (1, 1, 1, -3)$. By the reversed response, the sums are $1 \cdot 1$, then $2 \cdot 1 - 1$, then $3 \cdot 1 - 2$, and then $-3$. The filter takes the difference of neighbors, so the sum of the output telescopes. In the language of polynomials, the sum of the samples is the value at $t = 1$, and $H(1) = 1 - 1 = 0$.
:::

::: solution exr:ltis-six-systems
1. Linear and time-invariant, with $h = S^2\delta - 3\delta$.
2. Linear, not time-invariant. For the input $Sx$ the output is $x[-n-1]$, and the delayed output is $x[-(n-1)] = x[-n+1]$.
3. Not linear, since the input $0$ gives the output $1$. It is time-invariant.
4. Not linear, since the inputs $x$ and $-x$ give the same output. It is time-invariant.
5. Linear, not time-invariant. The impulse at the time $0$ comes out with the size $1$ and the impulse at the time $2$ gives $0$.
6. Linear and time-invariant. With $j = k - 1$, $\sum_{k \le n} x[k-1] = \sum_{j \le n-1} x[j]$. The impulse response is the unit step.
:::

::: solution exr:ltis-average-response
$\hat h(\omega) = \frac13 (1 + e^{-i\omega} + e^{-2i\omega}) = \frac13 e^{-i\omega} (1 + 2 \cos \omega)$. The zeros are $\omega = \pm \frac{2\pi}{3}$. The filter removes every signal with the period $3$ and the mean $0$, since the average runs over a full period.

The average of twelve values has $\hat h(\omega) = \frac{1}{12} \sum_{k=0}^{11} e^{-ik\omega}$. By the geometric sum this is $0$ exactly when $e^{-12i\omega} = 1$ and $e^{-i\omega} \ne 1$, that is, at $\omega = \frac{2\pi j}{12}$ for $j = 1, \dots, 11$. These tones together give all patterns with the period of twelve months and the mean $0$. So the average removes the change with the seasons and leaves the slow trend.
:::

::: solution exr:ltis-chain
$\frac{1}{16}(1 + 4t + 6t^2 + 4t^3 + t^4) = \big( \frac{1+t}{2} \big)^4$. So the filter is the average of two neighbors, applied four times. The average of two has $\frac12(1 + e^{-i\omega}) = e^{-i\omega/2} \cos \frac{\omega}{2}$. The gain of the chain is $\cos^4 \frac{\omega}{2}$. At $\omega = \frac{\pi}{2}$ it is $\big( \frac{1}{\sqrt2} \big)^4 = \frac14$, and $20 \log_{10} \frac14 = -12.04$ dB.
:::

::: solution exr:ltis-eigenvectors
(b) The equation $Sx = \lambda x$ says $x[n-1] = \lambda\, x[n]$ for all $n$. If $\lambda = 0$, then $x = 0$, which we excluded. So $x[n] = \lambda^{-1} x[n-1]$, and by induction in both directions $x[n] = \lambda^{-n} x[0]$ for all $n \in \mathbb{Z}$. Since $x \ne 0$, $x[0] \ne 0$. If $\lvert \lambda \rvert < 1$, then $\lvert x[n] \rvert \to \infty$ as $n \to \infty$. If $\lvert \lambda \rvert > 1$, then $\lvert x[n] \rvert \to \infty$ as $n \to -\infty$. So a bounded $x$ has $\lvert \lambda \rvert = 1$. Write $\lambda = e^{-i\omega}$. Then $x = x[0]\, e_\omega$. Conversely $S e_\omega = e^{-i\omega} e_\omega$.

(c) If $h$ is real, then $\overline{\hat h(\omega)} = \sum_n h[n]\, e^{in\omega} = \hat h(-\omega)$. The convolution with a real $h$ maps the real part of the input to the real part of the output. The input $e_\omega$ has the real part $\cos \omega n$. By (a) its output is $\hat h(\omega)\, e^{i\omega n} = \lvert \hat h(\omega) \rvert\, e^{i(\omega n + \theta)}$, with the real part $\lvert \hat h(\omega) \rvert \cos(\omega n + \theta)$.
:::

::: solution exr:ltis-step-response
The response is $h[n] = (1-a)\, a^n$ for $n \ge 0$. For the input $u$ the output is $y[n] = \sum_{k=0}^n h[k] = 1 - a^{n+1}$ for $n \ge 0$ and $0$ before. For $a = 0.9$ we need $0.9^{n+1} \le 0.05$, that is, $n + 1 \ge \frac{\log 0.05}{\log 0.9} = 28.4$. So $y$ first reaches $0.95$ at $n = 28$, with the 29th sample of the step.

For a stable causal filter, $y[n] = \sum_{k=0}^n h[k]$ tends to $\sum_k h[k] = \hat h(0)$, because the series converges.
:::

::: solution exr:ltis-autocorrelation
(a) $r_x[0] = \sum_n x[n]\, \overline{x[n]} = \lVert x \rVert_2^2$. With $m = n - k$, $r_x[-k] = \sum_n x[n-k]\, \overline{x[n]} = \sum_m x[m]\, \overline{x[m+k]} = \overline{r_x[k]}$.

(b) $\langle S^k x, x \rangle = \sum_n \overline{x[n-k]}\, x[n] = r_x[k]$. The map $x \mapsto \hat x$ keeps inner products (@prop:ltwo-polarized, with the index $-n$ in place of $n$), and $S^k x$ has the transform $e^{-ik\omega} \hat x$. So
$$ r_x[k] = \frac{1}{2\pi} \int_{-\pi}^{\pi} \overline{e^{-ik\omega}\, \hat x(\omega)}\; \hat x(\omega)\, d\omega = \frac{1}{2\pi} \int_{-\pi}^{\pi} \lvert \hat x(\omega) \rvert^2\, e^{ik\omega}\, d\omega . $$
If $x \in \ell^1$, then $\tilde x \in \ell^1$ and $r_x = x * \tilde x \in \ell^1$ by @prop:ltis-convolution-rules. By @eq:ltis-product-rule its transform is $\hat x \cdot \overline{\hat x} = \lvert \hat x \rvert^2$.

(c) By the Cauchy-Schwarz inequality, $\lvert r_x[k] \rvert \le \lVert S^k x \rVert_2 \lVert x \rVert_2 = \lVert x \rVert_2^2$. Let $x \ne 0$ and suppose equality for some $k \ne 0$. Then $S^k x = c\, x$, and $\lvert c \rvert = 1$ because both sides have the same norm. So $\lvert x[n-k] \rvert = \lvert x[n] \rvert$ for all $n$, and $\lvert x \rvert$ has the period $\lvert k \rvert$. A periodic signal that is not $0$ has infinite energy, which contradicts $x \in \ell^2$.
:::

::: solution exr:ltis-remove-constant
(a) The conditions are $h[0] + h[1] = 0$ and $h[0] - h[1] = 1$. So $h = (\frac12, -\frac12)$. The response is $\frac12(1 - e^{-i\omega}) = i\, e^{-i\omega/2} \sin \frac{\omega}{2}$ with the gain $\lvert \sin \frac{\omega}{2} \rvert$.

(b) By @eq:ltis-rational the response is $\hat h(\omega) = \frac{1+a}{2} \cdot \frac{1 - e^{-i\omega}}{1 - a\, e^{-i\omega}}$. At $\omega = 0$ it is $0$. At $\omega = \pi$ it is $\frac{1+a}{2} \cdot \frac{2}{1+a} = 1$. The gain satisfies
$$ \lvert \hat h(\omega) \rvert^2 = \frac{(1+a)^2}{4} \cdot \frac{2 - 2 \cos \omega}{1 - 2a \cos \omega + a^2} . $$
For $a = 0.9$ and $\omega = 0.5$ the gain is $0.979$. The filter of (a) has $\sin 0.25 = 0.247$ there, so it also removes most of the slow tones. The recursion removes the constant and leaves almost every other tone. The price is a slow start: a constant that begins at some time dies out like $0.9^n$.
:::

::: solution exr:ltis-delay-at-zero
The response is $h[n] = a^n$ for $n \ge 0$, and $\sum_n n\, a^n e^{-in\omega} = \frac{a e^{-i\omega}}{(1 - a e^{-i\omega})^2}$. Divide by $\hat h$ to get $\tau(\omega) = \operatorname{Re} \frac{a e^{-i\omega}}{1 - a e^{-i\omega}}$. At $\omega = 0$ this is $\frac{a}{1-a}$. At $\omega = \pi$ it is $\frac{-a}{1+a}$, which is negative for $a > 0$. For $a < 0$ the two ends change places: the filter passes the fast tones, and it delays them.
:::

::: solution exr:ltis-noise-gain
(a) By @eq:ltis-noise-gain the variance is $\sigma^2 \sum_n \lvert h[n] \rvert^2$. By the Cauchy-Schwarz inequality with the constant $1$ on the $L$ taps, $1 = \lvert \sum_n h[n] \rvert^2 \le L \sum_n \lvert h[n] \rvert^2$. So the variance is at least $\sigma^2/L$. Equality holds only when all $L$ taps are equal, and then each is $\frac1L$.

(b) $\sum_{n \ge 0} (1-a)^2 a^{2n} = \frac{(1-a)^2}{1-a^2} = \frac{1-a}{1+a}$. This is $\frac1L$ for $L = \frac{1+a}{1-a}$, when this is an integer. By @eq:ltis-linear-phase the causal average of $L$ samples has the delay $\frac{L-1}{2} = \frac{a}{1-a}$, the same as the recursion at $\omega = 0$ (@exr:ltis-delay-at-zero). For $a = 0.9$ this gives $L = 19$ and the delay $9$. So the recursion with one stored value removes as much white noise as the average of the last 19 samples, with the same delay for slow signals.
:::

::: solution exr:ltis-banach-limit
Extend $L$ to complex sequences by $L(u + iv) = L(u) + iL(v)$ for real $u, v$. Then $L$ is linear over $\mathbb{C}$, and it still ignores the first term. So $T$ is linear.

*Bounded.* Let $x \in \ell^\infty$ and write $L(x)$ for $L(x[1], x[2], \dots)$. Choose $\alpha$ with $e^{i\alpha} L(x) = \lvert L(x) \rvert$. Then $\lvert L(x) \rvert = L(e^{i\alpha} x)$ is real, so it is $L(v)$ for the real sequence $v[n] = \operatorname{Re}(e^{i\alpha} x[n])$. Since $v[n] \le \lVert x \rVert_\infty$ and $L$ is nonnegative on nonnegative sequences, $L(v) \le \lVert x \rVert_\infty L(1) = \lVert x \rVert_\infty$. So $\lVert T \rVert \le 1$. The constant signal $1$ has $T1 = 1$, because $L(1, 1, \dots) = 1$. So $\lVert T \rVert = 1$.

*Time-invariant.* $T(Sx)$ is the constant $L(x[0], x[1], x[2], \dots)$. Removing the first term gives $L(x[1], x[2], \dots)$. So $T(Sx) = Tx$. The signal $Tx$ is constant, so $S(Tx) = Tx$ as well.

*Impulse response.* $\delta[1] = \delta[2] = \dots = 0$, so $T\delta$ is the constant $L(0, 0, \dots) = 0$.
:::

::: solution exr:ltis-hilbert
Let $m(\omega) = -i$ on $(0, \pi)$ and $m(\omega) = i$ on $(-\pi, 0)$. By @eq:ltis-inversion the signal with the transform $m$ is
$$ \frac{1}{2\pi} \Big( i \int_{-\pi}^0 e^{in\omega}\, d\omega - i \int_0^\pi e^{in\omega}\, d\omega \Big) = \frac{1}{2\pi} \int_0^\pi (-i) \big( e^{in\omega} - e^{-in\omega} \big)\, d\omega = \frac1\pi \int_0^\pi \sin n\omega\, d\omega . $$
For $n \ne 0$ this is $\frac{1 - \cos \pi n}{\pi n} = \frac{1 - (-1)^n}{\pi n}$, and for $n = 0$ it is $0$. So it is $\frac{2}{\pi n}$ for odd $n$ and $0$ for even $n$, which is $h$. Hence $h \in \ell^2$ and $\hat h = m$.

By @thm:ltis-multiplier, $T_m$ is a bounded LTI system on $\ell^2$ with the norm $\lVert m \rVert_\infty = 1$. Its impulse response is $h$, and by @thm:ltis-convolution with $p = 2$ it is $x \mapsto x * h$. Since $\lvert m \rvert = 1$ almost everywhere, $\lVert T_m x \rVert_2 = \lVert m \hat x \rVert_2 = \lVert x \rVert_2$. Since $m^2 = -1$ almost everywhere, $T_m T_m x = -x$.

The sum $\sum_n \lvert h[n] \rvert = \frac4\pi \big( 1 + \frac13 + \frac15 + \dots \big)$ diverges. By @thm:ltis-stability the filter is not stable.
:::

::: solution exr:ltis-unbounded
For $h, x \in \ell^2$ the Cauchy-Schwarz inequality gives $\sum_k \lvert x[k]\, h[n-k] \rvert \le \lVert x \rVert_2 \lVert h \rVert_2$. So $x * h$ exists and is bounded.

Take $h[n] = \frac1n$ for $n \ge 1$ and $h[n] = 0$ otherwise. For $N \ge 2$ let $x[k] = 1$ for $1 \le k \le 2N$ and $x[k] = 0$ otherwise, so $\lVert x \rVert_2^2 = 2N$. For $N < n \le 2N$ the output is $\sum_{j=1}^{n-1} \frac1j \ge \sum_{j=1}^{N} \frac1j \ge \log N$. So $\lVert x * h \rVert_2^2 \ge N (\log N)^2$, and $\lVert x * h \rVert_2 / \lVert x \rVert_2 \ge \frac{1}{\sqrt2} \log N$. No constant bounds this for all $N$.

In general, suppose that $x \mapsto x * h$ maps $\ell^2$ to $\ell^2$ boundedly. It is LTI, so by @thm:ltis-multiplier $\hat h$ is in $L^\infty$. So each $h \in \ell^2$ whose transform is not bounded outside a null set is an example, and these are all examples: for $\hat h \in L^\infty$ the system $T_{\hat h}$ is bounded and equals the convolution by @thm:ltis-convolution. For instance, the $h$ with $\hat h(\omega) = \lvert \omega \rvert^{-1/4}$ on $[-\pi, \pi]$ is in $\ell^2$, because $\lvert \omega \rvert^{-1/2}$ is integrable.
:::

::: solution exr:ltis-colored-noise
Since $g^* w = \sum_j \overline{g_j}\, w_j$, we have $\mathbb{E}\, \lvert g^* w \rvert^2 = \sum_{j,k} \overline{g_j}\, K_{jk}\, g_k = g^* K g$. This is positive for $g \ne 0$. The matrix $K$ is Hermitian and positive definite, so it has a Hermitian positive definite square root $K^{1/2}$ with the inverse $K^{-1/2}$. Put $f = K^{1/2} g$ and $z = K^{-1/2} s$. Then $g^* s = f^* z$ and $g^* K g = f^* f$. By the Cauchy-Schwarz inequality,
$$ \lvert g^* s \rvert^2 = \lvert f^* z \rvert^2 \le (f^* f)(z^* z) = (g^* K g)(s^* K^{-1} s) . $$
Equality holds exactly for $f = c\,z$, that is, $g = c\, K^{-1} s$ with $c \ne 0$. For $K = \sigma^2 I$ this is the matched filter, $g = c\, s$. For uncorrelated entries $K$ is diagonal and $g_j = c\, s_j / \sigma_j^2$: a sample with much noise gets a small weight.

The computation also shows a method. Multiply the record by $K^{-1/2}$. This makes the noise white and changes $s$ into $z$. Then use the matched filter for $z$.
:::

::: solution exr:ltis-barker-search
Write a sequence as the bits of a number. The function `LowSides` in `examples/C6/lti/` compares the number with its own shift by $k$ bits, which gives $r[k]$ from the count of the different signs. For 13 signs it finds 4 of the 8192 sequences: the code of Section 1.7, its negative, the code with every second sign changed, and the negative of that. Changing all signs keeps $r[k]$, and changing every second sign multiplies $r[k]$ by $(-1)^k$. The code read backward is the code with every second sign changed, so the reversal gives nothing new.

The counts for the other lengths are these.

| Length | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Count | 4 | 4 | 8 | 4 | 0 | 4 | 0 | 0 | 0 | 4 | 0 | 4 | 0 | 0 | 0 |
:::

::: solution exr:ltis-lean-energy
Rewrite each term as $(1/4)^n$, and then use the sum of the geometric series, $(1 - \frac14)^{-1} = \frac43$.

```lean
import Mathlib

theorem ltis_energy_half : ∑' n : ℕ, ((1 / 2 : ℝ) ^ n) ^ 2 = 4 / 3 := by
  have h : ∀ n : ℕ, ((1 / 2 : ℝ) ^ n) ^ 2 = (1 / 4 : ℝ) ^ n := by
    intro n
    rw [← pow_mul, mul_comm, pow_mul]
    norm_num
  rw [tsum_congr h, tsum_geometric_of_norm_lt_one (by norm_num)]
  norm_num
```
:::
