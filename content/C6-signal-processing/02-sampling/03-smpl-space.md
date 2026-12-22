---
title: The space of band-limited functions
---

A microphone does not know which rate you chose. Its voltage contains tones above $\frac F2$, and sampling would fold them into the band. We must give up those tones in any case. Is it better to remove them before the sampling, or to let them fold and hope? This section gives an exact answer, with the geometry of a [[hilbert-space|Hilbert space]].

## An orthonormal system

Let $\mathcal{B}_F$ be the set of all $f \in L^2(\mathbb{R})$ that are band-limited to $[-\frac F2, \frac F2]$. We always take their continuous forms. The [[plancherel-theorem|Plancherel theorem]] turns $\mathcal{B}_F$ into the space of all functions in $L^2(\mathbb{R})$ that are $0$ outside $J = [-\frac F2, \frac F2]$. That space is closed, so $\mathcal{B}_F$ is a closed subspace of $L^2(\mathbb{R})$.

::: theorem thm:smpl-orthonormal (Orthonormal system of moved sinc functions)
The functions $\varphi_n(t) = \sqrt F \operatorname{sinc}(Ft - n)$, $n \in \mathbb{Z}$, form a complete orthonormal system of $\mathcal{B}_F$. For $f \in \mathcal{B}_F$ the coefficients are samples:
$$ \langle \varphi_n, f \rangle = \frac{1}{\sqrt F}\, f\Big( \frac nF \Big) . $$ {#eq:smpl-coefficient}
:::

::: proof
The inverse transform of $F^{-1/2}\, e^{-2\pi i n\xi/F}\, \mathbf{1}_J(\xi)$ is
$$ \frac{1}{\sqrt F} \int_{-F/2}^{F/2} e^{2\pi i (t - n/F)\xi} \, d\xi = \sqrt F \operatorname{sinc}(Ft - n) = \varphi_n(t) . $$
So $\hat\varphi_n(\xi) = F^{-1/2}\, e^{-2\pi i n\xi/F}\, \mathbf{1}_J(\xi)$. With $\xi = \frac{F\omega}{2\pi}$ these functions become the functions $e^{-in\omega}$ on $[-\pi, \pi]$, and $\int_J \cdots \, d\xi$ becomes $\frac{F}{2\pi} \int_{-\pi}^{\pi} \cdots \, d\omega$. By @thm:hilb-trig-complete the functions $e^{-in\omega}$ form a complete orthonormal system for the inner product with the factor $\frac{1}{2\pi}$. So the $\hat\varphi_n$ are a complete orthonormal system of $L^2(J)$. By @thm:plch-plancherel the transform keeps inner products and maps $\mathcal{B}_F$ onto $L^2(J)$, so the $\varphi_n$ are one of $\mathcal{B}_F$. For the coefficients,
$$ \langle \varphi_n, f \rangle = \int_J \overline{\hat\varphi_n(\xi)}\, \hat f(\xi) \, d\xi = \frac{1}{\sqrt F} \int_J \hat f(\xi)\, e^{2\pi i n \xi/F} \, d\xi = \frac{1}{\sqrt F}\, f\Big( \frac nF \Big) $$
by @eq:psum-band-inverse.
:::

The sampling series is now an expansion in an orthonormal system. The number $\frac{1}{\sqrt F} f(\frac nF)$ is the coordinate of $f$ along $\varphi_n$. A value of a function at one point is an inner product here, which is impossible in all of $L^2(\mathbb{R})$. The samples of a function in $\mathcal{B}_F$ are also independent of each other. Every sequence with a finite sum of squares is the list of samples of exactly one function in $\mathcal{B}_F$.

## The ideal filter

::: definition def:smpl-prefilter (Ideal filter before sampling)
Let $P_F$ be the map that sends $f \in L^2(\mathbb{R})$ to the function with the transform $\hat f(\xi)\, \mathbf{1}_{[-F/2, F/2]}(\xi)$. A filter that is applied before the sampling at the rate $F$, to remove or weaken the frequencies above $\frac F2$, is an **anti-aliasing filter**, and $P_F$ is the ideal one.
:::

::: proposition prop:smpl-prefilter (Best approximation, and the cost of folding)
Let $f \in L^2(\mathbb{R})$.

1. For every $g \in \mathcal{B}_F$, $\lVert f - g \rVert^2 = \lVert f - P_F f \rVert^2 + \lVert P_F f - g \rVert^2$. So $P_F f$ is the only function of $\mathcal{B}_F$ that is nearest to $f$, and
$$ \lVert f - P_F f \rVert^2 = \int_{|\xi| > F/2} |\hat f(\xi)|^2 \, d\xi . $$ {#eq:smpl-best-error}
2. Let $f$ also be continuous with $\sum_n |f(\frac nF)|^2 < \infty$. Then the series $Sf(t) = \sum_n f(\frac nF) \operatorname{sinc}(Ft - n)$ converges in $L^2(\mathbb{R})$ to a function in $\mathcal{B}_F$ with the same samples as $f$, and
$$ \lVert f - Sf \rVert^2 = \lVert f - P_F f \rVert^2 + \frac1F \sum_{n \in \mathbb{Z}} \Big| f\Big( \frac nF \Big) - P_F f\Big( \frac nF \Big) \Big|^2 . $$ {#eq:smpl-alias-cost}
:::

::: proof
For part 1, the transform of $f - P_F f$ is $0$ on $J$, and the transform of $P_F f - g$ is $0$ outside $J$. So the two functions are orthogonal, and the theorem of Pythagoras gives the equation. The formula for the error is the Plancherel theorem.

For part 2, write $Sf = \sum_n \frac{1}{\sqrt F} f(\frac nF)\, \varphi_n$. The coefficients have a finite sum of squares, so by @thm:smpl-orthonormal the series converges to a function in $\mathcal{B}_F$, and @eq:smpl-coefficient shows that its samples are $f(\frac nF)$. Use part 1 with $g = Sf$. The function $P_F f - Sf$ is in $\mathcal{B}_F$, and its samples are $P_F f(\frac nF) - f(\frac nF)$. By @eq:psum-sampling-energy, $\lVert P_F f - Sf \rVert^2$ is $\frac1F$ times the sum of the squares of their sizes.
:::

So sampling without the ideal filter never does better in $L^2$. It does equally well only when $f$ and $P_F f$ agree at every sample point, that is, when the samples of the removed part $f - P_F f$ are all $0$. The first term in @eq:smpl-alias-cost is lost in any case. The second one is the cost of folding.

::: example ex:smpl-prefilter (A slow wave and a fast one)
Let $f = p + h$ with $p(t) = e^{-\pi t^2/9} \cos(0.6 \pi t)$ and $h(t) = \frac12 e^{-\pi t^2/9} \cos(3.2 \pi t)$. The first part has frequencies near $0.3$, and the second near $1.6$. At the rate $F = 2$ the band ends at $1$. The filter keeps $p$ and removes $h$, up to an error below $0.0001$, so the best error is $\lVert h \rVert$.

Without the filter, $h$ folds from $1.6$ to $2 - 1.6 = 0.4$. The folded part $Sh$ has as much energy as $h$, and its frequencies are in the band, so $h$ and $Sh$ are orthogonal. The error is $h - Sh$, and the square of its norm is $\lVert h \rVert^2 + \lVert Sh \rVert^2 = 2 \lVert h \rVert^2$, up to the small error named above. In @fig:smpl-prefilter the dashed function goes through all the samples of $f$, and it is the worse one.
:::

::: figure fig:smpl-prefilter {fig=c6-smpl-prefilter width=0.95}
(a) The function $f$ of @ex:smpl-prefilter (thin), the function $P_F f$ of the ideal filter (solid), and the function $Sf$ made from the samples of $f$ (dashed). The dots are the samples of $f$. (b) The errors $f - P_F f$ (solid) and $f - Sf$ (dashed). The energy of the dashed error is twice that of the solid one.
:::

Two samples of a signal per period of its highest tone are enough, but no real device cuts exactly at $\frac F2$. The ideal filter needs the future of the signal, and a filter that a circuit can compute goes from gain $1$ to a small gain over a band of some width. Audio CDs use $F = 44100$, so $\frac F2 = 22050$ Hz, for a band that people hear up to about $20000$ Hz. The $2050$ Hz between them are the room for this change. Chapter 4 studies how much work a narrow change needs.

::: pitfall pit:smpl-slow-test
Do not test a filter for sampling on slow signals only. The samples of a slow signal look fine without any filter. The damage shows when the input has energy above $\frac F2$, for example the noise of a fan or a switch, and then the folded part looks like a real slow signal.
:::

::: check chk:smpl-space
1. Compute $\int \operatorname{sinc}(t) \operatorname{sinc}(t - 3) \, dt$ and $\int \operatorname{sinc}(2t)^2 \, dt$.
2. Is there a function in $\mathcal{B}_1$ with $f(0) = 1$ and $f(n) = 0$ for all other integers $n$? How many are there?
3. Let $f \in L^2(\mathbb{R})$ be continuous, with $\hat f = 0$ on $[-\frac F2, \frac F2]$ and with samples that are all $0$. What are $P_F f$ and $Sf$?
:::
