---
title: Rounding the samples
---

So far a sample is a real number. A computer stores it with finitely many bits. With $16$ bits there are $2^{16} = 65536$ different values, and each sample is rounded to one of them. The rounding is an error that no later filter can remove completely. This section measures it and then changes its character.

## The staircase

::: definition def:smpl-quantizer (Uniform quantizer)
Let $\Delta > 0$. The **uniform quantizer** with the step $\Delta$ is the function $Q(x) = \Delta \lfloor \frac x\Delta + \frac12 \rfloor$, which sends $x$ to the nearest multiple of $\Delta$. The **quantization error** of $x$ is $Q(x) - x$. A quantizer with $B$ bits has $2^B$ values, so it covers a range of the length $2^B \Delta$.
:::

By the definition of the floor, $-\frac\Delta2 < Q(x) - x \le \frac\Delta2$. A value half way between two multiples goes up. Outside the range of its $2^B$ values a real converter gives its largest or smallest value, and then the error can be large. We always assume that the input stays inside the range. @fig:smpl-quantizer shows the staircase and the error.

::: figure fig:smpl-quantizer {fig=c6-smpl-quantizer width=0.9}
(a) The uniform quantizer. The thin line is $y = x$. (b) Its error $Q(x) - x$, a saw between $-\frac\Delta2$ and $\frac\Delta2$.
:::

How loud is the error? When the input moves through many steps, the error runs up and down the teeth of the saw. It is then natural to treat it as a random number that is uniform on an interval of length $\Delta$. This is a model and not a theorem. The [[variance]] of the model is $\frac{\Delta^2}{12}$.

::: proposition prop:smpl-quantization-snr (Six decibels for each bit)
Let the input be a sine with the amplitude $2^{B-1} \Delta$, half of the range of a quantizer with $B$ bits. Suppose that the error has the mean square of a uniform random number on $(-\frac\Delta2, \frac\Delta2]$. Then the ratio of the mean square of the sine to that of the error is $\frac32 \cdot 4^B$. In decibels it is
$$ 10 \log_{10}\Big( \frac32 \cdot 4^B \Big) = 6.02\, B + 1.76 , $$ {#eq:smpl-snr}
with both numbers rounded to two decimals.
:::

::: proof
The mean square of a sine with the amplitude $A$ is $\frac{A^2}{2}$, here $\frac{4^{B-1} \Delta^2}{2} = \frac{4^B \Delta^2}{8}$. The mean square of the error is $\frac1\Delta \int_{-\Delta/2}^{\Delta/2} e^2 \, de = \frac{\Delta^2}{12}$. The quotient is $\frac{12}{8} \cdot 4^B$. Finally $10 \log_{10} 4 = 6.0206$ and $10 \log_{10} \frac32 = 1.7609$.
:::

The ratio in @eq:smpl-snr is the signal-to-noise ratio. One more bit halves the step and adds $6.02$ dB. With $16$ bits the ratio is $98.09$ dB. With $8$ bits the formula gives $49.93$ dB, and our program measured $50.02$ dB on $200000$ samples of a full sine. For this input the model is good.

::: example ex:smpl-quiet-tone (A quiet tone)
Let $\Delta = 1$, and let the input be $0.4 \sin(2\pi \nu t)$. Every sample is between $-0.4$ and $0.4$, so every rounded value is $0$. The tone is gone. The error is the tone itself with a minus sign, which is far from random. A louder tone, $0.75 \sin(2\pi \nu t)$, becomes a list of the values $-1$, $0$ and $1$. @fig:smpl-dither (a) shows its spectrum. There are new tones at $3\nu$, $5\nu$ and at many folded frequencies. The strongest is only about $10$ dB below the tone.
:::

A listener notices this. New tones that follow the music are more disturbing than a soft hiss.

## Noise that helps

The repair is a surprise. Add noise before the rounding.

::: definition def:smpl-dither (Dither)
Let $D$ be a random number that is uniform on $[-\frac\Delta2, \frac\Delta2)$ and independent of the input $X$. The quantizer with subtracted **dither** has the output $Y = Q(X + D) - D$.
:::

The dither is added before the rounding and subtracted after it. In practice $D$ comes from a random number generator, and the place where $D$ is subtracted runs the same generator with the same seed.

::: theorem thm:smpl-dither (Dither makes the error independent)
Let $X$ be any real random variable, and let $D$ and $Y$ be as in @def:smpl-dither. Then the error $Y - X$ is uniform on $(-\frac\Delta2, \frac\Delta2]$ and independent of $X$.

The same holds for a list of inputs $X_1, \dots, X_m$ with any joint law, if $D_1, \dots, D_m$ are uniform on $[-\frac\Delta2, \frac\Delta2)$, independent of each other and of the whole list. Then the errors are independent of each other and of the whole list, and each is uniform.
:::

::: proof
Let $\psi(u) = Q(u) - u$. Then $Y - X = Q(X + D) - (X + D) = \psi(X + D)$. The function $\psi$ has the period $\Delta$, and $\psi(u) = -u$ for $-\frac\Delta2 \le u < \frac\Delta2$.

Fix a number $x$ and a bounded Borel function $h$. When $D$ runs over its interval, $u = x + D$ runs over an interval of length $\Delta$, which is one period of $\psi$. So
$$ \mathbb{E}[h(\psi(x + D))] = \frac1\Delta \int_{x - \Delta/2}^{x + \Delta/2} h(\psi(u)) \, du = \frac1\Delta \int_{-\Delta/2}^{\Delta/2} h(-u) \, du . $$ {#eq:smpl-dither-mean}
The right side is the mean of $h$ under the uniform law on $(-\frac\Delta2, \frac\Delta2]$. We call it $c(h)$. It does not contain $x$.

Now let $k$ be another bounded Borel function. Since $X$ and $D$ are independent, we may first take the mean over $D$ with $X = x$ fixed (@thm:fub-fubini). This gives $\mathbb{E}[k(X)\, h(\psi(X + D))] = \mathbb{E}[k(X)]\, c(h)$. With $k = 1$ it says that the error is uniform. With indicator functions $k$ and $h$ it says that the error is [[independent-random-variables|independent]] of $X$.

For a list fix all inputs. The errors $\psi(x_j + D_j)$ are then functions of different independent numbers, so the mean of a product $h_1 \cdots h_m$ of functions of them is $c(h_1) \cdots c(h_m)$, whatever the $x_j$ are. The rest is the same.
:::

The theorem has no condition on $X$. It holds for silence, for a constant and for a quiet tone. The errors of all samples together are [[white-noise|white noise]] with the variance $\frac{\Delta^2}{12}$ (@def:ltis-white-noise), and this is no longer a model.

::: figure fig:smpl-dither {fig=c6-smpl-dither width=0.95}
The spectrum of $0.75 \sin(2\pi \nu t)$ after rounding with the step $1$, for $1000$ samples and $\nu = 0.051 F$. The levels are in decibels against the tone. (a) Without dither the error is a set of new tones (black lines). (b) With subtracted dither the error is a flat floor. The squares are averaged over $200$ runs.
:::

::: example ex:smpl-dithered-tone (The quiet tone again)
Take the input $0.4 \sin(2\pi \nu t)$ of @ex:smpl-quiet-tone, with dither. One rounded value $Q(X + D)$ is still $-1$, $0$ or $1$, but now $1$ is more frequent near the top of the wave. For the input $0.4$ the sum $0.4 + D$ is at least $\frac12$ when $D \ge 0.1$, and this has the probability $0.4$. So the mean of the rounded values is $0.4$. The tone is there, under a noise. In our test with $16$ points of the wave and $40000$ runs for each, the means were within $0.015$ of the tone, and the mean square of the error was $0.0833 = \frac{1}{12}$.
:::

::: pitfall pit:smpl-no-subtract
If the dither is not subtracted, the output is $Q(X + D)$, and @thm:smpl-dither does not describe it. The mean is still right, but the variance of $Q(X + D)$ depends on the input. For $X = 0$ the output is always $0$, and for $X = \frac\Delta2$ it is $0$ or $\Delta$ with probability $\frac12$ each. @exr:smpl-constant-input computes the mean.
:::

::: check chk:smpl-quantization
1. A converter has the range from $-1$ to $1$ volt and $12$ bits. How large are the step and the largest rounding error?
2. A sine has half of the full amplitude. How many decibels does the ratio @eq:smpl-snr lose?
3. The input is always $0.3\, \Delta$. What are the error without dither and the law of the error with subtracted dither?
:::
