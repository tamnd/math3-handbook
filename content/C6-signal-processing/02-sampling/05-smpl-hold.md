---
title: Holding and joining
---

A loudspeaker needs a voltage at every moment, not a list. The sampling series would give it, but each value of the series needs all samples, past and future. A converter in a phone does something simpler. It sets the voltage to the sample and keeps it there until the next sample comes. The result is a staircase. How far is it from the right function?

## Stairs and lines

Take the samples $3$, $5$, $4$ at the times $0$, $1$, $2$. The staircase is $3$ on $[0, 1)$, $5$ on $[1, 2)$ and $4$ on $[2, 3)$. Joining the points by lines gives $4$ at the time $\frac12$ and $4.5$ at the time $\frac32$.

::: definition def:smpl-hold (Zero-order hold)
Let $x$ be a signal at the rate $F$. The **zero-order hold** of $x$ is the function $Hx$ with $Hx(t) = x[n]$ for $\frac nF \le t < \frac{n + 1}{F}$. The function $Lx$ is continuous, has the values $x[n]$ at the times $\frac nF$, and is linear between them.
:::

::: proposition prop:smpl-hold (The factors of hold and lines)
Let $F > 0$, and let $x$ be a signal with $\sum_n |x[n]| < \infty$. For every real $\xi$
$$ \widehat{Hx}(\xi) = \frac1F\, e^{-\pi i \xi/F} \operatorname{sinc}\Big( \frac \xi F \Big)\, \hat x\Big( \frac{2\pi \xi}{F} \Big) \quad \text{and} \quad \widehat{Lx}(\xi) = \frac1F \operatorname{sinc}\Big( \frac \xi F \Big)^2 \hat x\Big( \frac{2\pi \xi}{F} \Big) . $$ {#eq:smpl-hold}
If $x[n] = f(\frac nF)$ for a real function $f$ with a continuous second derivative and $|f''| \le M$, then $|f(t) - Lx(t)| \le \frac{M}{8F^2}$ for every $t$.
:::

The idea of the proof is that $Hx$ is a sum of boxes, one for each sample, and $Lx$ is a sum of triangles. The transform of one box is known, and a triangle is the convolution of two boxes. @exr:smpl-hold asks for the details and for the bound.

If $f$ satisfies the hypotheses of @thm:smpl-spectrum and its samples have a finite sum of sizes, we can put @eq:smpl-spectrum into @eq:smpl-hold:
$$ \widehat{Hx}(\xi) = e^{-\pi i \xi/F} \operatorname{sinc}\Big( \frac \xi F \Big) \sum_{k \in \mathbb{Z}} \hat f(\xi + kF) . $$ {#eq:smpl-hold-copies}
This shows three effects of the staircase. The factor $e^{-\pi i \xi/F}$ is a delay by half a step, $\frac{1}{2F}$, and it does no harm to the shape. The factor $\operatorname{sinc}(\frac \xi F)$ weakens the high tones of the band. And the copies with $k \ne 0$ are still there, much smaller but not $0$.

::: figure fig:smpl-hold {fig=c6-smpl-hold width=0.95}
(a) A function (thin), its samples, their zero-order hold (solid) and the lines between the samples (dashed), with $F = 1$. (b) The factors $|\operatorname{sinc}(\frac \xi F)|$ of the hold (solid) and $\operatorname{sinc}(\frac \xi F)^2$ of the lines (dashed). At the edge $\frac F2$ of the band the hold has the factor $\frac2\pi = 0.64$.
:::

In [[decibel|decibels]] a gain $g$ is $20 \log_{10} g$. At $\xi = \frac F2$ the hold has the gain $\operatorname{sinc}(\frac12) = \frac2\pi$, which is $-3.92$ dB. The lines have the square of it, $-7.84$ dB. So neither of them is a good end of the chain by itself, as @fig:smpl-hold shows.

::: example ex:smpl-hold (One tone after the hold)
The tone $\cos(2\pi \cdot 1000\, t)$ is sampled at $8000$ samples per second and held. The band has the tone at $1000$ Hz with the gain $\operatorname{sinc}(\frac18) = 0.974$, a loss of $0.22$ dB. The copies of the tone are at $8000 - 1000 = 7000$ Hz with the gain $|\operatorname{sinc}(\frac78)| = 0.139$ and at $9000$ Hz with $|\operatorname{sinc}(\frac98)| = 0.108$, and then at $15000$ and $17000$ Hz and so on. They are the sharp corners of the staircase. The strongest one is $17$ dB below the full level.

For a tone of $440$ Hz at the same rate, $|f''| \le (2\pi \cdot 440)^2$. The lines miss the function by at most $\frac{(2\pi \cdot 440)^2}{8 \cdot 8000^2} = 0.015$.
:::

There are two repairs. A filter after the converter removes the copies, and it may also have the gain $\frac{1}{\operatorname{sinc}(\xi/F)}$ in the band to correct the loss. The second repair is a higher rate. If $F$ is four times larger, the band of the music ends at $\frac{F}{8}$, where the hold loses only $0.22$ dB, and the first copy is far away. So converters first compute new samples between the old ones (@sec:smpl-rate) and then hold.

::: check chk:smpl-hold
1. At which frequencies is the factor of the hold $0$? What does the hold do to a constant signal?
2. How large is the loss of the lines, in decibels, for the tone in @ex:smpl-hold at $1000$ Hz?
3. How does the bound for the error of the lines change when the rate is doubled?
:::
