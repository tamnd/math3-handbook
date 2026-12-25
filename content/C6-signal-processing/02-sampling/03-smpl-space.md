---
title: The space of band-limited functions
---

The voltage of a microphone contains tones above $\frac F2$, and sampling folds them into the band. Is it better to remove them before the sampling, or to let them fold and hope? The geometry of a [[hilbert-space|Hilbert space]] gives an exact answer.

## An orthonormal system

Let $\mathcal{B}_F$ be the set of all $f \in L^2(\mathbb{R})$ that are band-limited to $[-\frac F2, \frac F2]$. We always take their continuous forms. The [[plancherel-theorem|Plancherel theorem]] turns $\mathcal{B}_F$ into the space of all functions in $L^2(\mathbb{R})$ that are $0$ outside $J = [-\frac F2, \frac F2]$. That space is closed, so $\mathcal{B}_F$ is a closed subspace of $L^2(\mathbb{R})$.

::: theorem thm:smpl-orthonormal (Orthonormal system of moved sinc functions) {lean="none: Mathlib has no Paley-Wiener space B_F of band-limited functions, so the complete orthonormal system of moved sinc functions has no statement there"}
The functions $\varphi_n(t) = \sqrt F \operatorname{sinc}(Ft - n)$, $n \in \mathbb{Z}$, form a complete orthonormal system of $\mathcal{B}_F$. For $f \in \mathcal{B}_F$ the coefficients are samples:
$$ \langle \varphi_n, f \rangle = \frac{1}{\sqrt F}\, f(n/F) . $$ {#eq:smpl-coefficient}
:::

::: proof
The inverse transform of $F^{-1/2}\, e^{-2\pi i n\xi/F}\, \mathbf{1}_J(\xi)$ is $\varphi_n$, by the integral of an exponential function over $J$. So this function is $\hat\varphi_n$. With $\xi = \frac{F\omega}{2\pi}$ the functions $\hat\varphi_n$ become the system $e^{-in\omega}$ on $[-\pi, \pi]$, up to the factor $F^{-1/2}$, and $d\xi$ becomes $\frac{F}{2\pi} d\omega$. That system is complete and orthonormal for the measure $\frac{1}{2\pi} d\omega$ (@thm:hilb-trig-complete). So the $\hat\varphi_n$ are a complete orthonormal system of $L^2(J)$. By @thm:plch-plancherel the transform keeps inner products and maps $\mathcal{B}_F$ onto $L^2(J)$, so the $\varphi_n$ are one of $\mathcal{B}_F$. The coefficient $\langle \varphi_n, f \rangle$ is $F^{-1/2} \int_J \hat f(\xi)\, e^{2\pi i n \xi/F} \, d\xi$, and by @eq:psum-band-inverse this is $F^{-1/2} f(\frac nF)$.
:::

So the samples are the coordinates of $f$ in an orthonormal system. They are independent of each other: every sequence with a finite sum of squares is the list of samples of exactly one function in $\mathcal{B}_F$.

## The ideal filter

::: definition def:smpl-prefilter (Ideal filter before sampling) {lean="none: Mathlib has the Fourier transform on L^2 as an isometry, but the band projection P_F needs a cut off by an indicator inside L^2 between two transforms, which the Lean files do not define"}
Let $P_F$ be the map that sends $f \in L^2(\mathbb{R})$ to the function with the transform $\hat f(\xi)\, \mathbf{1}_{[-F/2, F/2]}(\xi)$. A filter that is applied before the sampling at the rate $F$, to remove or weaken the frequencies above $\frac F2$, is an **anti-aliasing filter**, and $P_F$ is the ideal one.
:::

::: proposition prop:smpl-prefilter (Best approximation, and the cost of folding) {lean="none: the best approximation and the folding error need the band projection P_F of def:smpl-prefilter with the Plancherel theorem on L^2, which the Lean files do not state"}
Let $f \in L^2(\mathbb{R})$.

1. For every $g \in \mathcal{B}_F$, $\lVert f - g \rVert^2 = \lVert f - P_F f \rVert^2 + \lVert P_F f - g \rVert^2$. So $P_F f$ is the only function of $\mathcal{B}_F$ that is nearest to $f$. The square of its error is $\int_{|\xi| > F/2} |\hat f(\xi)|^2 \, d\xi$, the energy outside the band.
2. Let $f$ also be continuous with $\sum_n |f(\frac nF)|^2 < \infty$. Then the series $Sf(t) = \sum_n f(\frac nF) \operatorname{sinc}(Ft - n)$ converges in $L^2(\mathbb{R})$ to a function in $\mathcal{B}_F$ with the same samples as $f$, and
$$ \lVert f - Sf \rVert^2 = \lVert f - P_F f \rVert^2 + \frac1F \sum_n \Big| f(n/F) - P_F f(n/F) \Big|^2 . $$ {#eq:smpl-alias-cost}
:::

::: proof
For part 1, the transform of $f - P_F f$ is $0$ on $J$, and the transform of $P_F f - g$ is $0$ outside $J$. So the two functions are orthogonal, and the theorem of Pythagoras gives the equation. The formula for the error is the Plancherel theorem.

For part 2, $Sf = \sum_n F^{-1/2} f(\frac nF)\, \varphi_n$. By @thm:smpl-orthonormal this series converges to a function in $\mathcal{B}_F$, and @eq:smpl-coefficient shows that its samples are $f(\frac nF)$. Use part 1 with $g = Sf$. The function $P_F f - Sf$ is in $\mathcal{B}_F$, and its samples are $P_F f(\frac nF) - f(\frac nF)$. By @eq:psum-sampling-energy, $\lVert P_F f - Sf \rVert^2$ is $\frac1F$ times the sum of the squares of their sizes.
:::

So sampling without the ideal filter never does better in $L^2$. It does equally well only when the samples of the removed part $f - P_F f$ are all $0$. The second term in @eq:smpl-alias-cost is the cost of folding.

::: example ex:smpl-prefilter (A slow wave and a fast one)
Let $f = p + h$ with $p(t) = e^{-\pi t^2/9} \cos(0.6 \pi t)$ and $h(t) = \frac12 e^{-\pi t^2/9} \cos(3.2 \pi t)$. The first part has frequencies near $0.3$, and the second near $1.6$. At the rate $F = 2$ the filter keeps $p$ and removes $h$, up to an error below $0.0001$, so the best error is $\lVert h \rVert$.

Without the filter, $h$ folds from $1.6$ to $2 - 1.6 = 0.4$. The folded part has as much energy as $h$ and is orthogonal to it. So the square of the error is $2 \lVert h \rVert^2$, up to the small error named above. In @fig:smpl-prefilter the dashed function goes through all the samples of $f$, and it is the worse one.
:::

::: figure fig:smpl-prefilter {fig=c6-smpl-prefilter width=0.95}
(a) The function $f$ of @ex:smpl-prefilter (thin), the function $P_F f$ of the ideal filter (solid), and the function $Sf$ made from the samples of $f$ (dashed). (b) The errors $f - P_F f$ (solid) and $f - Sf$ (dashed).
:::

No real device cuts exactly at $\frac F2$. A real filter goes from gain $1$ to a small gain over a band of some width. Audio CDs have $\frac F2 = 22050$ Hz, and people hear up to about $20000$ Hz. The $2050$ Hz between them are the room for this change.

::: check chk:smpl-space
1. Compute $\int \operatorname{sinc}(t) \operatorname{sinc}(t - 3) \, dt$ and $\int \operatorname{sinc}(2t)^2 \, dt$.
2. Let $f \in L^2(\mathbb{R})$ be continuous, with $\hat f = 0$ on $[-\frac F2, \frac F2]$ and with samples that are all $0$. What are $P_F f$ and $Sf$?
:::
