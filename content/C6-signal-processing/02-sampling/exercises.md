---
title: Exercises
---

::: exercise exr:smpl-five-thousand {level=1}
A tone $\sin(2\pi \cdot 5000\, t)$ is sampled at $8000$ samples per second. Which tone do you hear, and with which sign? Check your answer with the samples for $n = 0, 1, 2$.
:::

::: exercise exr:smpl-eighty-decibels {level=1}
How many bits does a uniform quantizer need for a ratio of signal to noise of at least $80$ dB, for a full sine? What does the ratio become with this number of bits?
:::

::: exercise exr:smpl-every-second {level=1}
Let $w = (\dots, 1, 0, 1, 0, \dots)$ with $w[n] = 1$ for even $n$, and let $x \in \ell^1$.

1. Write $w[n]$ with $(-1)^n$, and show that the signal $w[n]\, x[n]$ has the transform $\frac12 \big( \hat x(\omega) + \hat x(\omega + \pi) \big)$.
2. Let $\hat x(\omega) = 0$ for $\frac\pi2 \le |\omega| \le \pi$. Which filter gives $x$ back from $w[n]\, x[n]$?
:::

::: exercise exr:smpl-radio-band {level=1}
The radio stations with frequency modulation use the band from $88$ to $108$ MHz. Find the rate for the whole band as in @sec:smpl-irregular. To which frequency does a station at $100$ MHz fold?
:::

::: exercise exr:smpl-folding {level=2}
Prove @prop:smpl-folding. In part 2 treat the edge $\nu_0 = \frac F2$ with care.
:::

::: exercise exr:smpl-folded-phase {level=2}
Let $\nu_0$ and $s$ belong to $\nu$ and $F$ as in @prop:smpl-folding.

1. Show that the samples of $\cos(2\pi\nu t + \varphi)$ at the rate $F$ are those of $\cos(2\pi\nu_0 t + s\varphi)$. Deduce the rule for the sign of a sine.
2. Sample $\sin(2\pi \cdot 3000\, t) + \sin(2\pi \cdot 5000\, t)$ at the rate $8000$. What do you get?
3. What do the samples of $\cos(2\pi\nu t + \varphi)$ tell you about $\varphi$ when $\nu = \frac F2$?
:::

::: exercise exr:smpl-hold {level=2}
Prove @prop:smpl-hold.

1. Find the transform of the function that is $1$ on $[\frac nF, \frac{n+1}{F})$ and $0$ elsewhere, and add up.
2. Show that $Lx(t) = \sum_n x[n]\, \Lambda(Ft - n)$ with the triangle $\Lambda = \mathbf{1}_{[-1/2, 1/2]} * \mathbf{1}_{[-1/2, 1/2]}$, and find its transform.
3. For a time $t$ between two samples $a = \frac nF$ and $b = \frac{n+1}{F}$, choose $c$ such that $\varphi(s) = f(s) - Lx(s) - c(s - a)(s - b)$ is $0$ at $s = t$. Use Rolle's theorem twice, and deduce the bound.
:::

::: exercise exr:smpl-lost-sample-three {level=2}
A function $f$ is band-limited to $[-\frac16, \frac16]$ and is sampled at the integers, so $\lambda = 3$. The sample $f(0)$ is lost.

1. Write the formula for $f(0)$.
2. Test the formula on $f(t) = \operatorname{sinc}(\frac t6)^2$ with the terms $|n| \le 2$ and with the terms $|n| \le 5$.
:::

::: exercise exr:smpl-downsampling {level=2}
Prove part 2 of @prop:smpl-resampling. Then check the formula for $M = 2$ on the signal with $x[n] = a^n$ for $n \ge 0$ and $x[n] = 0$ for $n < 0$, where $|a| < 1$.
:::

::: exercise exr:smpl-exchange-rates {level=2}
Let $L, M \ge 1$. Show that $\downarrow_M \uparrow_L x = \uparrow_L \downarrow_M x$ for all signals $x$ if and only if $L$ and $M$ have no common divisor greater than $1$.
:::

::: exercise exr:smpl-sigma-delta-state {level=3}
Prove @lem:smpl-sigma-delta-state.

1. Show that $|u[n-1]| \le 1$ implies $|u[n]| \le 1$.
2. Let $u[n]$ be given with $|u[n]| \le 1$. Choose $q[n]$ from the sign of $u[n] - x[n]$, and find $u[n-1]$. Conclude.
3. Does the backward construction satisfy the rule for $q[n]$ in @eq:smpl-sigma-delta too? Find the exception.
:::

::: exercise exr:smpl-nyquist-loss {level=3}
Let $f$ be band-limited to $[-\frac F2, \frac F2]$ and sampled at the rate $F$, so $\lambda = 1$.

1. Let $E \ne \emptyset$ be a finite set of integers. Show that the samples with $n \notin E$ say nothing about those with $n \in E$.
2. Now let $f$ also be integrable, with $\sum_n |f(\frac nF)| < \infty$. Show that $\sum_n (-1)^n f(\frac nF) = 0$.
3. Show with $\operatorname{sinc}(t) + \operatorname{sinc}(t - 1)$ that two lost samples cannot be found, even for integrable $f$.
:::

::: exercise exr:smpl-constant-input {level=3}
Let $x = (m + \theta)\Delta$ with an integer $m$ and $0 \le \theta < 1$. A sensor sends $x$ to a uniform quantizer, always the same $x$.

1. Without dither, what is the mean of $N$ outputs? For which $x$ is it equal to $x$?
2. Let $D$ be uniform on $[-\frac\Delta2, \frac\Delta2)$. Show that $Q(x + D)$ has the mean $x$ and the variance $\theta(1 - \theta)\Delta^2$, although the dither is not subtracted.
3. How many outputs with independent dither do you need so that the standard deviation of their mean is at most $\frac{\Delta}{100}$ for every $x$? What is the answer if the dither is subtracted?
:::

::: exercise exr:smpl-bad-folding {level=3}
Let $\psi$ be a smooth function that is $0$ outside $[-\frac12, \frac12]$ and not $0$ everywhere. For $M \ge 1$ let $f_M$ be the function with the transform $\sum_{k=1}^{M} \psi(\xi - k)$. Take the rate $F = 1$.

1. Find $P_1 f_M$ and $\lVert f_M - P_1 f_M \rVert$.
2. Find the samples of $f_M$ and the norm of $Sf_M$, in the notation of @prop:smpl-prefilter.
3. Show that $\lVert f_M - Sf_M \rVert = \sqrt{1 + M}\, \lVert f_M - P_1 f_M \rVert$.
:::

::: exercise exr:smpl-second-order {level=4 source=daubechiesdevore2003}
A second-order sigma-delta converter has two states:
$$ u[n] = u[n-1] + x[n] - q[n] , \qquad v[n] = v[n-1] + u[n] . $$

1. Show that $x[n] - q[n] = v[n] - 2v[n-1] + v[n-2]$.
2. Let $|v[n]| \le K$ for all $n \in \mathbb{Z}$. Let $g_1$ be as in @thm:smpl-sigma-delta, twice continuously differentiable and with $g_1''$ integrable. Show that the filtered bits give $f$ with an error of at most $\frac{K}{\lambda^2} \int |g_1''|$.
3. The rule for the bits must now keep $v$ bounded. Read in the source how the bits are chosen for $|x[n]| \le a < 1$, and explain the proof. Test the rule with a program.
:::

::: exercise exr:smpl-landau {level=4 source=landau1967}
Write a report on Landau's theorem in @sec:smpl-irregular. Explain the statement for one interval and for the two bands $\pm[a, b]$. Then explain the idea of the proof, which counts the functions with the spectrum in $T$ that have almost all their energy in a long time interval.
:::

::: exercise exr:smpl-sigma-delta-run {level=2 compute=true}
Write a program for @alg:smpl-sigma-delta. Take $f(t) = 0.8 \operatorname{sinc}(t) - 0.5 \operatorname{sinc}(t - 2)$, the kernel $g_1(s) = 2 \operatorname{sinc}(2s) \operatorname{sinc}(s)$, the samples on $[-30, 30]$ and the start state $0$. Find the largest error on $[-4, 4]$ for $\lambda = 8, 16, 32, 64, 128$ and compare it with $\frac C\lambda$. What happens if $q[n]$ is the sign of $x[n]$?
:::

::: exercise exr:smpl-lean {level=2 lean=true}
Mathlib's `Real.sinc x` is $\frac{\sin x}{x}$ with the value $1$ at $0$. State and prove in Lean that $|\operatorname{sinc} x| \le 1$ for all $x$, that the value at $0$ is $1$, and that `Real.sinc (π * n)` is $0$ for each integer $n \ne 0$.
:::

## Talk about it

- A friend says: "I record at $8000$ samples per second and clean up the high tones later with a program." Explain what goes wrong.
- Rounding is an error, noise is an error, and yet noise before the rounding makes the result better. Explain this with a constant input of $0.4$ steps.
- Project: film a turning wheel or a fan with a phone at a known number of pictures per second. List the true speeds that fit, and find the right one with a second film at another rate.
