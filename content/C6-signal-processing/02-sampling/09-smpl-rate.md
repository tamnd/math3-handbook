---
title: Changing the rate
---

Audio CDs have $44100$ samples per second, and the sound of films has $48000$. To put a song from a CD into a film, a program must compute new samples from the old ones. One filter does this.

## Fewer samples, more samples

Take the signal with the values $3, 5, 4, 8, 13, 11, 7, 5$ at $n = 0, \dots, 7$. Keep each second value, and you have $3, 4, 13, 7$. Put a zero after each of these, and you have $3, 0, 4, 0, 13, 0, 7, 0$.

::: definition def:smpl-resampling (Downsampling and upsampling)
Let $M \ge 1$ be an integer and $x$ a signal. **Downsampling** by $M$ gives the signal $(\downarrow_M x)[n] = x[Mn]$. **Upsampling** by $M$ gives the signal $\uparrow_M x$ with $(\uparrow_M x)[Mn] = x[n]$, and with the value $0$ at all times that $M$ does not divide.
:::

::: lean def:smpl-resampling
:::

Both maps are linear, but they are not time-invariant for $M \ge 2$ (@def:ltis-lti). If you move $x$ by one step, $\downarrow_2 x$ gets the other half of the values. The convolution $h * x$ in the next statement is that of @def:ltis-convolution.

::: proposition prop:smpl-resampling (Rules for a change of rate) {lean="none: the rules need the discrete time Fourier transform of l^1 signals as a function on the circle with its sums over the M branches, which the Lean files do not develop"}
Let $M \ge 1$, and let $x \in \ell^1$. For every real $\omega$:

1. $\widehat{\uparrow_M x}(\omega) = \hat x(M\omega)$.
2. $\widehat{\downarrow_M x}(\omega) = \frac1M \sum_{j=0}^{M-1} \hat x\big( \frac{\omega + 2\pi j}{M} \big)$.

Let $h \in \ell^1$, and let $x$ be bounded. Then:

3. $h * (\downarrow_M x) = \downarrow_M \big( (\uparrow_M h) * x \big)$ and $\uparrow_M (h * x) = (\uparrow_M h) * (\uparrow_M x)$.
:::

::: proof
*Part 1.* Only the times $k = Mn$ count, so $\sum_k (\uparrow_M x)[k]\, e^{-ik\omega} = \sum_n x[n]\, e^{-inM\omega}$.

*Part 2* is @exr:smpl-downsampling. The mean of the numbers $e^{2\pi i jn/M}$ over $j = 0, \dots, M - 1$ is $1$ if $M$ divides $n$ and $0$ otherwise, and this picks out the right samples.

*Part 3.* All sums converge absolutely. At the time $n$ the signal $\downarrow_M ((\uparrow_M h) * x)$ is $\sum_k h[k]\, x[Mn - Mk]$, and this is $\sum_k h[k]\, (\downarrow_M x)[n - k]$.

For the second rule, $((\uparrow_M h) * (\uparrow_M x))[r] = \sum_k h[k]\, (\uparrow_M x)[r - Mk]$. If $M$ does not divide $r$, all terms are $0$. If $r = Mn$, the sum is $\sum_k h[k]\, x[n - k]$.
:::

Upsampling squeezes the graph of the spectrum, so $M$ copies of the old band lie in one period. Part 2 is @thm:smpl-spectrum again, now for a signal in place of a function. Downsampling adds $M$ stretched copies, and they can overlap unless $\hat x$ is $0$ for $\frac\pi M \le |\omega| \le \pi$. So before you downsample, apply a lowpass filter that ends at $\frac\pi M$.

::: pitfall pit:smpl-down-first
Downsampling without a filter folds. The signal $x[n] = (-1)^n$ is the fastest tone there is. Keep each second value, and you get the constant $1$, the slowest one.
:::

## A change of rate by a fraction

To go from the rate $F$ to $\frac LM F$ with integers $L$ and $M$, use three steps: upsample by $L$, filter, and downsample by $M$. The filter works at the middle rate $LF$. It has two tasks. It removes the $L - 1$ extra copies above $\frac\pi L$, and it removes everything above $\frac\pi M$ that would fold. So its band ends at the smaller of $\frac\pi L$ and $\frac\pi M$. Its gain is $L$, because the zeros make the mean of the signal $L$ times smaller.

::: example ex:smpl-three-halves (From 8000 to 12000)
Let $x[n] = \cos(\frac{\pi n}{4})$, a tone of $1000$ Hz at $F = 8000$. We want the rate $12000$, so $L = 3$ and $M = 2$.

After $\uparrow_3$ the rate is $24000$. By part 1 the spectrum at $\omega$ is that of $x$ at $3\omega$. So there is a tone wherever $3\omega = \pm\frac\pi4 + 2\pi k$, that is, in $[0, \pi]$ at $\frac{\pi}{12}$, $\frac{7\pi}{12}$ and $\frac{3\pi}{4}$. In hertz these are $1000$, $7000$ and $9000$, each with the amplitude $\frac13$.

The filter ends at the smaller of $\frac\pi3$ and $\frac\pi2$, which is $\frac\pi3$ or $4000$ Hz, and has the gain $3$. It leaves $\cos(\frac{\pi n}{12})$. Now $\downarrow_2$ gives $\cos(\frac{\pi n}{6})$, which is a tone of $1000$ Hz at the rate $12000$.
:::

The three steps waste work, because most inputs of the filter are zeros and most outputs are thrown away. If $h$ is the filter at the middle rate, the result is
$$ y[n] = \big( h * (\uparrow_L x) \big)[Mn] = \sum_k x[k]\, h[Mn - Lk] . $$ {#eq:smpl-resample}
The program `Resample` computes this sum. For the ideal filter and $L \ge M$ we have $h[r] = \operatorname{sinc}(\frac rL)$, so $y[n] = \sum_k x[k] \operatorname{sinc}(\frac{Mn}{L} - k)$. This is the sampling series at the new time $\frac{Mn}{LF}$.

::: example ex:smpl-cd-film (From 44100 to 48000)
Since $44100 = 300 \cdot 147$ and $48000 = 300 \cdot 160$, we need $\frac LM = \frac{160}{147}$. The middle rate is $160 \cdot 44100 = 7056000$ Hz. The filter ends at $22050$ Hz, the smaller of the two folding frequencies, and has the gain $160$.

Suppose that the kernel reaches over $64$ old samples. Then $h$ has $64 \cdot 160 = 10240$ coefficients. The three steps need $10240 \cdot 7056000$ products per second, about $7 \cdot 10^{10}$. In @eq:smpl-resample each output uses only $64$ of the coefficients, so the work is $64 \cdot 48000 = 3072000$ products per second. This is less by the factor $160 \cdot 147 = 23520$.
:::

The rules in part 3 of @prop:smpl-resampling save work too: a filter $\uparrow_M h$ before $\downarrow_M$ becomes the filter $h$ behind it, at the low rate. Filter banks and fast wavelet programs are built from these two rules.

::: check chk:smpl-rate
1. Let $x[n] = \cos(\frac{3\pi n}{4})$. Which tone is $\downarrow_2 x$?
2. Which $L$ and $M$ change $48000$ to $32000$ samples per second? Where does the band of the filter end, in hertz?
:::
