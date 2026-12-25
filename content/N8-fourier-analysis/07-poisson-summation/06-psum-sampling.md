---
title: The sampling theorem
---

A microphone produces a function of time, and a computer stores a list of numbers. When does the list determine the function? A person hears no frequencies above about $20000$ hertz. That is enough: a function whose frequencies are bounded is determined by its values at points that are close enough together.

## Band-limited functions

In this section $f \in L^2(\mathbb{R})$, and $\hat f$ is its transform $\mathcal{F} f$ (@def:plch-transform-l2). By @thm:plch-plancherel $\lVert \hat f \rVert_2 = \lVert f \rVert_2$, and $\hat f$ agrees with the integral when $f \in L^1 \cap L^2$.

::: definition def:psum-band-limited (Band-limited function)
Let $W > 0$. A function $f \in L^2(\mathbb{R})$ is **band-limited** to $[-\frac W2, \frac W2]$ if $\hat f(\xi) = 0$ for almost every $\xi$ with $|\xi| > \frac W2$. The **Nyquist rate** of $f$ is the smallest $W \ge 0$ with this property.
:::

::: lean def:psum-band-limited
:::

The Nyquist rate is twice the highest frequency in $f$, and it counts samples per unit of time. We use the same word for a finite sum of waves $\cos 2\pi\nu x$ and $\sin 2\pi\nu x$. Such a sum is not in $L^2(\mathbb{R})$, but its frequencies can be read off, and its Nyquist rate is twice the largest one.

A band-limited function is smooth, up to a change on a null set. By the Cauchy-Schwarz inequality $\int |\hat f| \le \sqrt W \, \lVert \hat f \rVert_2$, so $\hat f$ is integrable. By @thm:plch-plancherel the inverse transform is then given by the integral, and
$$ f(x) = \int_{-W/2}^{W/2} \hat f(\xi) \, e^{2\pi i x\xi} \, d\xi $$ {#eq:psum-band-inverse}
for almost every $x$. The right side is continuous in $x$, and we always take $f$ to be this continuous function. Then its values at single points have a meaning, and
$$ |f(x)| \le \sqrt W \, \lVert f \rVert_2 \qquad (x \in \mathbb{R}) . $$ {#eq:psum-band-sup}
No function other than $0$ is both band-limited and zero outside a bounded interval. The integral @eq:psum-band-inverse defines an entire function of $x \in \mathbb{C}$, which cannot vanish on an interval (@thm:cif-identity).

## The theorem

Write
$$ \operatorname{sinc}(u) = \frac{\sin \pi u}{\pi u}, \qquad \operatorname{sinc}(0) = 1 . $$
It is $1$ at $0$ and $0$ at every other integer. By @ex:ftr-four and @thm:plch-plancherel, $\operatorname{sinc}$ has the transform $\mathbf{1}_{[-1/2, 1/2]}$ in $L^2(\mathbb{R})$.

::: theorem thm:psum-sampling (Sampling theorem) {lean="none: Mathlib has no band-limited functions and no sampling theorem"}
Let $f \in L^2(\mathbb{R})$ be band-limited to $[-\frac W2, \frac W2]$ and continuous. Then
$$ f(x) = \sum_{n \in \mathbb{Z}} f\Big( \frac nW \Big) \operatorname{sinc}(Wx - n) \qquad (x \in \mathbb{R}) . $$ {#eq:psum-sampling}
The series converges absolutely at every $x$, and its partial sums over $|n| \le N$ converge to $f$ uniformly on $\mathbb{R}$ and in $L^2(\mathbb{R})$. Moreover
$$ \sum_{n \in \mathbb{Z}} \Big| f\Big( \frac nW \Big) \Big|^2 = W \int_{-\infty}^{\infty} |f(x)|^2 \, dx . $$ {#eq:psum-sampling-energy}
:::

::: proof
Let $B = [-\frac W2, \frac W2]$ and $e_n(\xi) = e^{-2\pi i n\xi/W}$ for $n \in \mathbb{Z}$. By @thm:hilb-trig-complete and a change of scale, the functions $W^{-1/2} e_n$ form a complete orthonormal system in $L^2(B)$. By @eq:psum-band-inverse,
$$ \int_B \hat f(\xi) \, \overline{e_n(\xi)} \, d\xi = \int_B \hat f(\xi) e^{2\pi i n\xi/W} \, d\xi = f\Big( \frac nW \Big) . $$
So the Fourier series of $\hat f$ on $B$ is
$$ \hat f = \frac1W \sum_{n \in \mathbb{Z}} f\Big( \frac nW \Big) e_n \quad \text{in } L^2(B) , $$ {#eq:psum-band-series}
and Parseval's identity (@thm:hilb-parseval) gives $\lVert \hat f \rVert_2^2 = \frac1W \sum_n |f(\frac nW)|^2$. With $\lVert \hat f \rVert_2 = \lVert f \rVert_2$ this is @eq:psum-sampling-energy.

The inverse transform of $\frac1W e_n \mathbf{1}_B$ is $\frac1W \int_B e^{2\pi i (x - n/W) \xi} \, d\xi = \operatorname{sinc}(Wx - n)$. Let $f_N$ be the partial sum of @eq:psum-sampling over $|n| \le N$. Then $\hat f_N$ is the partial sum of @eq:psum-band-series on $B$, and $0$ outside $B$. So $f - f_N$ is band-limited to $B$ and continuous, and $\lVert f - f_N \rVert_2 = \lVert \hat f - \hat f_N \rVert_2 \to 0$. By @eq:psum-band-sup, $\sup_x |f(x) - f_N(x)| \le \sqrt W \, \lVert f - f_N \rVert_2 \to 0$.

For the absolute convergence, fix $x$. The number $\operatorname{sinc}(Wx - n)$ is $\frac{1}{W}\int_B e^{2\pi i x\xi} e_n(\xi) \, d\xi$, a coefficient of a function of modulus $1$ on $B$. Parseval's identity gives
$$ \sum_{n \in \mathbb{Z}} \operatorname{sinc}(Wx - n)^2 = 1 . $$ {#eq:psum-sinc-squares}
With @eq:psum-sampling-energy and the Cauchy-Schwarz inequality, $\sum_n |f(\frac nW) \operatorname{sinc}(Wx - n)| < \infty$.
:::

The identity @eq:psum-sampling is the **sampling theorem**. It says that $W$ samples per unit of time are enough. In @fig:psum-sampling each term is a copy of $\operatorname{sinc}$, scaled to fit one sample, and it is $0$ at all the other sample points.

::: figure fig:psum-sampling {fig=n8-psum-sampling width=0.9}
A function $f$ (solid) that is band-limited to $[-\frac12, \frac12]$, so $W = 1$, with its samples at the integers. Its only samples that are not zero are $f(-1) = 0.5$, $f(0) = 1$, $f(1) = -0.6$ and $f(2) = 0.8$. Dashed: the terms $f(n) \operatorname{sinc}(x - n)$ for $n = 0, 1, 2$.
:::

## Computing with finitely many samples

In practice the sum stops at $|n| \le N$. By @eq:psum-sinc-squares and the Cauchy-Schwarz inequality, the error at every $x$ satisfies
$$ |f(x) - f_N(x)| \le \Big( \sum_{|n| > N} \Big| f\Big( \frac nW \Big) \Big|^2 \Big)^{1/2} . $$ {#eq:psum-truncation}

::: algorithm alg:psum-sampling (Reconstruction from samples)
1. input: $W$, the samples $a_n = f(\frac nW)$ for $|n| \le N$, and a point $x$.
2. Compute $u = Wx$. If $u$ is an integer with $|u| \le N$, return $a_u$.
3. Add the numbers $a_n \operatorname{sinc}(u - n)$ for $|n| \le N$.
4. output: the sum, with an error of at most @eq:psum-truncation.
:::

```go file=examples/N8/poisson/poisson.go region=sampling
N := len(a) / 2
u := W * x
if u == math.Trunc(u) && math.Abs(u) <= float64(N) {
    return a[int(u)+N]
}
s := 0.0
for n := -N; n <= N; n++ {
    s += a[n+N] * Sinc(u-float64(n))
}
return s
```

::: example ex:psum-sampling
Let $f(x) = \frac12 \operatorname{sinc}(\frac x2)^2$. The triangle $\Lambda$ and $\operatorname{sinc}^2$ are transforms of each other, so $\hat f(\xi) = \Lambda(2\xi)$. This is $0$ for $|\xi| > \frac12$, and $W = 1$. The samples are $f(0) = \frac12$, $f(n) = \frac{2}{\pi^2 n^2}$ for odd $n$, and $0$ for the other even $n$. At $x = \frac12$ the terms $n = 0, 1, -1$ give $0.318310 + 0.129006 - 0.043002 = 0.404314$, while $f(\frac12) = \frac{4}{\pi^2} = 0.405285$. The error is $0.00097$, and the bound @eq:psum-truncation is $0.0347$. For $N = 9$ the error is $1.1 \cdot 10^{-5}$.
:::

@fig:psum-truncation shows that the error falls slowly when the samples do. If $W$ is larger than the Nyquist rate, the gap in the spectrum allows a kernel that decays faster than $\operatorname{sinc}$ (@exr:psum-oversampling).

::: figure fig:psum-truncation {fig=n8-psum-truncation width=0.85}
The largest error $|f(x) - f_N(x)|$ on a grid of step $0.05$ (dots) and the bound @eq:psum-truncation (lines) against $N$, on logarithmic scales, with $W = 1$. Upper pair: $f(x) = \operatorname{sinc}(x - \frac12)$, whose samples fall like $\frac1n$. Lower pair: $f(x) = \frac12 \operatorname{sinc}(\frac x2)^2$, whose samples fall like $\frac{1}{n^2}$. The bounds fall like $N^{-1/2}$ and $N^{-3/2}$.
:::

## Sampling too slowly

When $f$ is not band-limited, or $W$ is too small, the Poisson summation formula tells what the samples contain.

::: corollary cor:psum-aliasing (Folding of frequencies) {lean="none: Mathlib has Poisson summation for Schwartz functions but not under the decay hypotheses of the book"}
Let $f$ satisfy the hypotheses of @thm:psum-poisson, and let $W > 0$. Then for every real $\xi$
$$ \sum_{k \in \mathbb{Z}} \hat f(\xi + kW) = \frac1W \sum_{n \in \mathbb{Z}} f\Big( \frac nW \Big) e^{-2\pi i n\xi/W} . $$ {#eq:psum-folding}
The sampling series $Sf(x) = \sum_n f(\frac nW) \operatorname{sinc}(Wx - n)$ satisfies
$$ |f(x) - Sf(x)| \le 2 \int_{|\xi| > W/2} |\hat f(\xi)| \, d\xi \qquad (x \in \mathbb{R}) . $$ {#eq:psum-aliasing-bound}
:::

::: proof
Fix $\xi$ and let $g(x) = \frac1W f(\frac xW) e^{-2\pi i \xi x/W}$. By @prop:ftr-rules, $\hat g(\eta) = \hat f(W\eta + \xi)$. Both functions satisfy bounds of the form @eq:psum-decay, so @eq:psum-poisson-zero holds for $g$. This is @eq:psum-folding.

Both series in @eq:psum-folding converge uniformly for $\xi \in B = [-\frac W2, \frac W2]$. Multiply by $e^{2\pi i x\xi}$ and integrate over $B$. The right side gives $Sf(x)$, by the integral for $\operatorname{sinc}$ in the last proof. The left side gives
$$ Sf(x) = \sum_{k \in \mathbb{Z}} \int_B \hat f(\xi + kW) e^{2\pi i x\xi} \, d\xi . $$
By @thm:ftr-inversion, $f(x) = \int \hat f(\eta) e^{2\pi i x\eta} \, d\eta$. Cut the line into the intervals $B + kW$ and put $\eta = \xi + kW$:
$$ f(x) - Sf(x) = \sum_{k \ne 0} \int_B \hat f(\xi + kW) \big( e^{2\pi i k W x} - 1 \big) e^{2\pi i x\xi} \, d\xi . $$
The term $k = 0$ is gone, and the factor in brackets is at most $2$ in modulus.
:::

Samples at the rate $W$ cannot tell the frequency $\xi$ from $\xi + kW$. They determine only the sum of $\hat f$ over all these frequencies, and the series $Sf$ puts the whole sum at the one in $[-\frac W2, \frac W2]$. High frequencies are folded back into the band and appear as low ones. @fig:psum-aliasing shows two sines.

::: figure fig:psum-aliasing {fig=n8-psum-aliasing width=0.9}
The waves $\sin 2\pi x$ (solid) and $\sin 10\pi x$ (dashed), with frequencies $1$ and $5$, sampled $W = 4$ times per unit. Since $5 = 1 + W$, the two waves agree at every sample point $\frac n4$.
:::

The Nyquist rate cannot be lowered. If $W' < W$, choose $\varepsilon > 0$ with $W' + 2\varepsilon < W$ and a function $g \ne 0$ that is band-limited to $[-\varepsilon, \varepsilon]$. Then $f(x) = g(x) \sin(\pi W' x)$ is band-limited to $[-\frac W2, \frac W2]$. All its samples $f(\frac{n}{W'})$ are $0$, and $f \ne 0$.

The edge of the band needs care. The wave $\sin(\pi W x)$ has the frequency $\frac W2$, and all its samples at the points $\frac nW$ are $0$. This does not contradict @thm:psum-sampling, because a sine is not in $L^2(\mathbb{R})$. For sums of waves the rate must be strictly larger than twice the highest frequency (@exr:psum-sine-own).

::: check chk:psum-sampling
1. A signal has no frequency above $3400$ hertz. How many samples per second does @thm:psum-sampling ask for?
2. A wave of frequency $7$ is sampled $10$ times per second. Which frequency in $[-5, 5]$ has the same samples?
3. Let $f(x) = \operatorname{sinc}(x)^2$. Find its Nyquist rate, and use @eq:psum-sampling-energy to compute $\int \operatorname{sinc}(x)^4 \, dx$.
:::
