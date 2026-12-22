---
title: The spectrum of the samples
---

A single tone folds to a single tone. A sound is a mixture of many tones, described by its [[fourier-transform|Fourier transform]] $\hat f(\xi) = \int f(t)\, e^{-2\pi i t \xi} \, dt$, with $t$ in seconds and $\xi$ in hertz. What do the samples keep of $\hat f$?

Start with a sum that you can check on a calculator. Let $f(t) = e^{-\pi t^2}$, which is its own transform. Take two samples per second, so $x[n] = e^{-\pi n^2/4}$. The sum of all samples is $1 + 2(e^{-\pi/4} + e^{-\pi} + e^{-9\pi/4} + \cdots) = 2.0000139$. This is close to $2 \hat f(0) = 2$, but not equal to it. The rest is $2(\hat f(2) + \hat f(-2)) = 4 e^{-4\pi} = 0.0000139$. So the samples mix $\hat f(0)$ with the values of $\hat f$ at the other multiples of the rate.

## Copies of a spectrum

For a signal $x$ we write $\hat x(\omega) = \sum_n x[n]\, e^{-in\omega}$, a function of period $2\pi$. The numbers $x[n]$ belong to the times $\frac nF$, so the wave $e^{2\pi i \xi t}$ has the samples $e^{in\omega}$ with
$$ \omega = \frac{2\pi \xi}{F} . $$ {#eq:smpl-omega}
The folding frequency $\xi = \frac F2$ belongs to $\omega = \pi$.

::: theorem thm:smpl-spectrum (Spectrum of the samples)
Let $F > 0$ and $x[n] = f(\frac nF)$.

1. Let $f$ be continuous, and let $|f(t)|$ and $|\hat f(t)|$ both be at most $C(1 + |t|)^{-1-\eta}$ for some $C, \eta > 0$ and all real $t$. Then for every real $\omega$
$$ \hat x(\omega) = F \sum_{k \in \mathbb{Z}} \hat f\Big( \frac{F\omega}{2\pi} + kF \Big) , $$ {#eq:smpl-spectrum}
and both sums converge absolutely.
2. Let $f$ be band-limited to $[-\frac W2, \frac W2]$ with $W \le F$, and take $f$ continuous. Then $\sum_n |x[n]|^2$ is finite, the series $\hat x$ converges in $L^2$ of one period, and @eq:smpl-spectrum holds for almost every $\omega$. For almost every $\omega \in [-\pi, \pi]$ it reads $\hat x(\omega) = F \hat f(\frac{F\omega}{2\pi})$.
:::

::: proof
The decay in part 1 is the hypothesis of @thm:psum-poisson. So @cor:psum-aliasing applies with the rate $F$ in place of $W$. Its equation @eq:psum-folding says that $\sum_k \hat f(\xi + kF) = \frac1F \sum_n f(\frac nF)\, e^{-2\pi i n\xi/F}$ for every real $\xi$. Put $\xi = \frac{F\omega}{2\pi}$ and multiply by $F$.

For part 2, $f$ is also band-limited to $[-\frac F2, \frac F2]$. The equations @eq:psum-sampling-energy and @eq:psum-band-series, with $F$ in place of $W$, say that $\sum_n |x[n]|^2 = F \int |f|^2$ and that $\hat f(\xi) = \frac1F \sum_n x[n]\, e^{-2\pi i n\xi/F}$ in $L^2[-\frac F2, \frac F2]$. This is the last claim. For almost every $\xi$ in this interval, every $\hat f(\xi + kF)$ with $k \ne 0$ is $0$. So @eq:smpl-spectrum holds for almost every $\omega \in [-\pi, \pi]$, and both of its sides have the period $2\pi$.
:::

Read the right side of @eq:smpl-spectrum as a picture. Take the graph of $\hat f$, move copies of it by all multiples of $F$, and add them. The factor $F$ is there because more samples give a larger sum. @fig:smpl-copies shows two rates for one spectrum.

::: figure fig:smpl-copies {fig=c6-smpl-copies width=0.95}
The copies of a spectrum that is $0$ for $|\xi| \ge 1$, so its Nyquist rate is $2$. (a) At the rate $2.6$ the copies are separate, and the band between the dashed lines at $\pm\frac F2$ holds the shaded one and nothing else. (b) At the rate $1.5$ the copies overlap. The samples know only the sum, drawn dashed, and near $\pm\frac F2$ it is not the spectrum of the function.
:::

Panel (a) shows the idea behind the [[shannon-sampling-theorem|sampling theorem]]. If $f$ is [[band-limited-function|band-limited]] to $[-\frac W2, \frac W2]$ and $F \ge W$, the copies do not overlap. Cut out the middle one with the box that is $\frac1F$ on $[-\frac F2, \frac F2]$ and $0$ outside. The box is the transform of $\operatorname{sinc}(Ft)$ with $\operatorname{sinc}(u) = \frac{\sin \pi u}{\pi u}$. So the cut gives the series $f(t) = \sum_n x[n] \operatorname{sinc}(Ft - n)$ of @thm:psum-sampling. The smallest possible $W$ is the [[nyquist-rate|Nyquist rate]] of $f$.

In panel (b) the box cuts out a wrong spectrum. The series still converges, and it gives another function with the same samples. For $f$ as in part 1, @cor:psum-aliasing bounds its distance to $f$ by $2 \int_{|\xi| > F/2} |\hat f(\xi)| \, d\xi$ at every $t$.

::: example ex:smpl-gauss-rate (How fast to sample a Gaussian)
The function $f(t) = e^{-\pi t^2}$ is not band-limited, because $\hat f(\xi) = e^{-\pi \xi^2}$ is never $0$. So every rate leaves an error. The bound is $4 \int_{F/2}^\infty e^{-\pi \xi^2} \, d\xi$. For $F = 1, 2, 3, 4$ it has the values $0.42$, $0.024$, $0.00034$ and $0.0000011$. The largest errors that we measured are $0.21$, $0.013$, $0.00017$ and $0.00000054$, about half of the bound. A rate of $4$ samples per unit of time is enough for six digits.
:::

::: remark rem:smpl-l2
Part 1 needs its hypotheses. A function in $L^2(\mathbb{R})$ is known only up to a null set, and the sample points are a null set, so its samples have no meaning. If $f$ is continuous and in $L^2(\mathbb{R})$, the samples exist, but they can still be too large. Put a triangle of height $1$ and width $2^{-|n|}$ at each integer $n$. This sum of triangles is continuous and in $L^2(\mathbb{R})$, and all its samples at the rate $1$ are $1$. Their series $\sum_n e^{-in\omega}$ converges for no $\omega$. Part 2 avoids this, because a band-limited $f$ has a continuous form whose samples have a finite sum of squares.
:::

::: check chk:smpl-spectrum
1. A spectrum is $0$ outside $[-3000, 3000]$ Hz. The rate is $5000$ Hz. In which part of the band $[-2500, 2500]$ is the sum of the copies possibly wrong?
2. A function has the Nyquist rate $W$ and is sampled at the rate $2W$. How wide are the gaps between the copies?
3. Use @thm:smpl-spectrum with $\omega = \pi$ and $F = 1$ for $f(t) = e^{-\pi t^2}$. Which identity do you get, and what is the common value to four decimals?
:::
