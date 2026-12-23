---
title: Aliasing and accuracy
---

In old films the wheels of a coach sometimes seem to turn slowly backwards, because between two pictures a wheel turns almost one spoke further. Samples show the same effect. @fig:tgi-aliasing shows $\cos x$ and $\cos 9x$ through the same 8 points.

::: figure fig:tgi-aliasing {fig=c1-tgi-aliasing width=0.95}
The waves $\cos x$ (black) and $\cos 9x$ (accent) on $[0, 2\pi]$. At the 8 points $x_j = 2\pi j/8$ (dots) they have the same values, since $e^{9ix_j} = e^{ix_j}$. The samples cannot tell the two waves apart.
:::

Since $9 = 1 + 8$, we have $e^{9ix_j} = e^{ix_j} \omega^{8j} = e^{ix_j}$. In general the wave of frequency $k + mN$ takes the same values at the $N$ points as the wave of frequency $k$. So the interpolant of $\cos 9x$ on 8 points is $\cos x$: the high frequency has taken the name of a low one. This is **aliasing**, and it makes $\tilde{c}_k$ collect all exact coefficients whose frequencies are congruent to $k$ mod $N$.

## The aliasing formula

::: theorem thm:tgi-aliasing (Aliasing formula) {lean="none: Mathlib has Fourier series, but not their link with the discrete coefficients of the samples"}
Let $f(x) = \sum_{k \in \mathbb{Z}} c_k e^{ikx}$ with $\sum_k \lvert c_k \rvert < \infty$, and let $\tilde{c}_k$ be the discrete coefficients @eq:tgi-coefficients of the samples on $N$ points. Then
$$ \tilde{c}_k = \sum_{m \in \mathbb{Z}} c_{k + mN} . $$ {#eq:tgi-aliasing}
The trigonometric interpolant $p$ of $f$ satisfies
$$ \lVert f - p \rVert_\infty \le 2 \sum_{\lvert k \rvert \ge N/2} \lvert c_k \rvert . $$ {#eq:tgi-alias-bound}
:::

::: proof
The series converges absolutely, so we may change the order of summation:
$$ \tilde{c}_k = \frac{1}{N} \sum_{j = 0}^{N - 1} \sum_{l \in \mathbb{Z}} c_l \, \omega^{jl} \omega^{-jk} = \sum_{l \in \mathbb{Z}} c_l \, \frac{1}{N} \sum_{j = 0}^{N - 1} \omega^{j(l - k)} . $$
The inner sum is a geometric sum. It is $N$ if $l \equiv k \pmod N$, and otherwise $(\omega^{N(l - k)} - 1)/(\omega^{l - k} - 1) = 0$. This gives @eq:tgi-aliasing.

For the bound, write $f - p$ as a series in the waves $e^{ilx}$ and follow each exact coefficient $c_l$. Take odd $N = 2n + 1$ first. If $\lvert l \rvert \le n$, then $c_l$ appears in $f$ with the wave $e^{ilx}$ and in $\tilde{c}_l$ with the same wave, and the two cancel. If $\lvert l \rvert > n$, then $c_l$ appears once in $f$ and once in $p$, inside the $\tilde{c}_k$ with $k \equiv l$. Each wave has modulus 1, so these terms add at most $2 \lvert c_l \rvert$ to $\lvert f(x) - p(x) \rvert$. For even $N = 2n$ the argument is the same for $\lvert l \rvert < n$ and $\lvert l \rvert > n$. A coefficient with $l \equiv n \pmod N$ appears in $\tilde{c}_n$, and $p$ contains $\tilde{c}_n \cos nx = \tilde{c}_n \cdot \frac{1}{2}(e^{inx} + e^{-inx})$, of modulus at most $\lvert \tilde{c}_n \rvert$. So again $c_l$ adds at most $2 \lvert c_l \rvert$. All the indices that add something have $\lvert l \rvert \ge N/2$.
:::

So the interpolant is as good as the tail of the Fourier series, although it needs only samples and no integrals.

@fig:tgi-coefficients shows the discrete coefficients for three functions with $N = 64$. The smoother the function, the faster they fall.

::: figure fig:tgi-coefficients {fig=c1-tgi-coefficients width=0.95}
The discrete coefficients $\lvert \tilde{c}_k \rvert$ for $N = 64$ against $k = 0, \dots, 32$, on a scale of powers of ten: $e^{\sin x}$ (black), $1/(2 - \cos x)$ (accent) and $\lvert \sin x \rvert$ (hollow, even $k$ only). The coefficients of $e^{\sin x}$ reach the rounding level near $10^{-16}$ (dashed) by $k = 14$, those of $1/(2 - \cos x)$ fall by the factor $2 - \sqrt{3} = 0.268$ per step, and those of $\lvert \sin x \rvert$ fall like $k^{-2}$.
:::

For $1/(2 - \cos x)$ the exact coefficients are $c_k = (2 - \sqrt{3})^{\lvert k \rvert}/\sqrt{3}$, and for $\lvert \sin x \rvert$ they are $2/(\pi (1 - k^2))$ for even $k$. The discrete ones differ from them by the folded tail of @eq:tgi-aliasing.

## Geometric convergence

The rate in @fig:tgi-coefficients depends on how far from the real axis the function stays analytic. The function $1/(2 - \cos z)$ has its nearest poles where $\cos z = 2$, that is, at $z = \pm i a$ with $a = \log(2 + \sqrt{3}) = 1.317$. Its coefficients fall like $e^{-a \lvert k \rvert} = (2 - \sqrt{3})^{\lvert k \rvert}$.

::: theorem thm:tgi-geometric (Geometric convergence) {lean="none: the proof moves the path of the Fourier integral into the strip of analyticity, which Mathlib does not have for Fourier coefficients"}
Let $f$ be $2\pi$-periodic on $\mathbb{R}$, and let it extend to a function analytic in the strip $\lvert \operatorname{Im} z \rvert < a$ with $\lvert f(z) \rvert \le M$ there. Then
$$ \lvert c_k \rvert \le M e^{-a \lvert k \rvert} \qquad (k \in \mathbb{Z}) , $$
and the trigonometric interpolant on $N$ points satisfies
$$ \lVert f - p \rVert_\infty \le \frac{4M \, e^{-aN/2}}{1 - e^{-a}} . $$ {#eq:tgi-geometric}
:::

::: proof
The bound on $c_k$ comes from moving the path of integration in @eq:cip-fourier-coefficient from the real interval $[0, 2\pi]$ to a parallel line in the strip, by Cauchy's theorem; @exr:tgi-strip carries this out. Given the bound, @eq:tgi-alias-bound applies, and the two tails $k \ge N/2$ and $k \le -N/2$ give $\lVert f - p \rVert_\infty \le 4M \sum_{l \ge 0} e^{-a(N/2 + l)}$, which is @eq:tgi-geometric.
:::

So for a periodic analytic function the error falls like $e^{-aN/2}$, by a fixed factor for each added pair of points. @fig:tgi-convergence compares this with a function that has kinks.

::: figure fig:tgi-convergence {fig=c1-tgi-convergence width=0.95}
The largest error of the trigonometric interpolant on $N$ points, $N = 4, 6, \dots, 64$, on a scale of powers of ten. For $1/(2 - \cos x)$ (accent) it follows the dashed line $(2 - \sqrt{3})^{N/2} = e^{-aN/2}$ down to the rounding level near $10^{-15}$, reached near $N = 52$. For $\lvert \sin x \rvert$ (black), with kinks at $0$ and $\pi$, it falls only like $1/N$.
:::

The kink of $\lvert \sin x \rvert$ makes $c_k$ fall like $k^{-2}$, so the tail in @eq:tgi-alias-bound is of size $1/N$.

## The trapezoidal rule for periodic functions

The zeroth discrete coefficient is the mean of the samples, and $2\pi \tilde{c}_0$ is the [[trapezoidal-rule|trapezoidal rule]] for $\int_0^{2\pi} f \, dx = 2\pi c_0$. For a periodic function the two end points are the same point, and every point gets the weight $h = 2\pi/N$. The aliasing formula with $k = 0$ gives its error at once.

::: proposition prop:tgi-trapezoid-periodic (The trapezoidal rule for periodic functions) {lean="none: the proof needs the aliasing formula, which this library has not stated yet"}
Let $T_N = \frac{2\pi}{N} \sum_{j = 0}^{N - 1} f(x_j)$. Under the assumption of @thm:tgi-aliasing,
$$ T_N - \int_0^{2\pi} f(x) \, dx = 2\pi \sum_{m \ne 0} c_{mN} . $$
Under the assumption of @thm:tgi-geometric, $\bigl\lvert T_N - \int_0^{2\pi} f \, dx \bigr\rvert \le 4\pi M/(e^{aN} - 1)$.
:::

::: proof
$T_N = 2\pi \tilde{c}_0 = 2\pi \sum_m c_{mN}$ by @eq:tgi-aliasing, and the term $m = 0$ is the integral. With $\lvert c_{mN} \rvert \le M e^{-a \lvert m \rvert N}$ the error is at most $4\pi M \sum_{m \ge 1} e^{-amN} = 4\pi M/(e^{aN} - 1)$.
:::

Compare this with @thm:trapezoidal-error, which gives $O(h^2)$ on an interval. For $\int_0^{2\pi} dx/(2 - \cos x) = 2\pi/\sqrt{3}$ the errors with $N = 4, 8, 16$ are $3.8 \cdot 10^{-2}$, $1.9 \cdot 10^{-4}$ and $5.1 \cdot 10^{-9}$, and at $N = 32$ only rounding is left. The $h^2$ term on an interval comes from the end derivatives, and for a periodic function it cancels. Trefethen and Weideman [@trefethen2014] survey this and its many uses, and Chapter 6 returns to it with the Euler-Maclaurin formula.

::: pitfall pit:tgi-not-periodic
The geometric rate needs a function that is periodic together with its derivatives. If $f$ is smooth on $[0, 2\pi]$ but $f(0) \ne f(2\pi)$, its periodic extension jumps, the coefficients fall only like $1/k$, and the interpolant overshoots near the jump for every $N$. Then use Chebyshev points as in @sec:tgi-chebyshev.
:::

::: check chk:tgi-aliasing
1. On $N = 8$ points, which frequencies in $\{-20, \dots, 20\}$ are aliases of $k = 3$?
2. Use @eq:tgi-aliasing to find the discrete coefficients of $\cos 9x$ on 8 points.
3. For $e^{\sin x}$ the trapezoidal rule with $N = 8$ has the error $1.3 \cdot 10^{-6}$. About how large is it for $N = 12$, if the coefficients fall like $1/(2^{k} k!)$?
:::
