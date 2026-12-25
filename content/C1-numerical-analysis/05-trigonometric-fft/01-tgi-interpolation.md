---
title: Interpolation of periodic data
---

A weather station records the temperature every 3 hours, so it has $N = 8$ values a day. The data repeat, more or less, from one day to the next. To estimate the temperature at 10:00, or the time of the daily maximum, we want a smooth periodic function through the 8 values. Scale the day to $[0, 2\pi)$, and put
$$ x_j = \frac{2\pi j}{N}, \qquad f_j = f(x_j), \qquad j = 0, \dots, N - 1 . $$ {#eq:tgi-points}
We look for the interpolant among combinations of the waves $e^{ikx} = \cos kx + i \sin kx$.

## Which waves

Let $\omega = \omega_N = e^{2\pi i/N}$, as in A2. At the points, $e^{ikx_j} = \omega^{jk}$. Since $\omega^{N} = 1$, the waves $e^{ikx}$ and $e^{i(k + N)x}$ have the same values at all $N$ points. So the points see only $N$ different waves, and $N$ coefficients are the right number. We take the $N$ waves of lowest frequency, those with $\lvert k \rvert \le N/2$. For odd $N$ these are exactly $N$ waves. For even $N$ there is one wave too many: $e^{iNx/2}$ and $e^{-iNx/2}$ agree at the points, since both equal $(-1)^{j}$ there. We keep their mean, $\cos(Nx/2)$.

The coefficients come from the samples. The exact Fourier coefficient @eq:cip-fourier-coefficient is $c_k = \frac{1}{2\pi} \int_0^{2\pi} f(x) e^{-ikx} \, dx$. The trapezoidal rule with the $N$ points, which for a periodic function gives the same weight $2\pi/N$ to each point, replaces it by
$$ \tilde{c}_k = \frac{1}{N} \sum_{j = 0}^{N - 1} f_j \, \omega^{-jk} = \frac{F_k}{N}, \qquad F_k = \sum_{j = 0}^{N - 1} f_j \, \omega^{-jk} . $$ {#eq:tgi-coefficients}
The vector $(F_0, \dots, F_{N - 1})$ is the [[discrete-fourier-transform|discrete Fourier transform]] of $f$ without the factor $1/\sqrt{N}$ of @def:cip-dft: $F_k = \sqrt{N} X_k$. Most programs, our Go package among them, use this unscaled form. We call $\tilde{c}_k$ the discrete Fourier coefficients. They are periodic in $k$, $\tilde{c}_{k + N} = \tilde{c}_k$, so $\tilde{c}_{-k} = \tilde{c}_{N - k}$.

::: proposition prop:tgi-inverse (The inverse transform)
For each vector $f \in \mathbb{C}^{N}$,
$$ f_j = \sum_{k = 0}^{N - 1} \tilde{c}_k \, \omega^{jk} = \frac{1}{N} \sum_{k = 0}^{N - 1} F_k \, \omega^{jk}, \qquad j = 0, \dots, N - 1 . $$ {#eq:tgi-inverse}
The inverse is also a forward transform: $f = \frac{1}{N} \overline{G}$, where $G$ is the transform of the vector $\overline{F}$.
:::

::: proof
By @prop:cip-dft-unitary the matrix $U$ with the entries $\omega^{jk}/\sqrt{N}$ is unitary, and $F = \sqrt{N} \, U^{*} f$. So $f = U U^{*} f = \frac{1}{\sqrt{N}} U F$, which is @eq:tgi-inverse. For the second claim, $G_j = \sum_k \overline{F_k} \, \omega^{-jk}$, so $\overline{G_j} = \sum_k F_k \, \omega^{jk} = N f_j$.
:::

::: lean prop:tgi-inverse
:::

So a program for the forward transform also computes the inverse, with two conjugations and a division by $N$.

## The interpolant

::: definition def:tgi-interpolant (Trigonometric interpolant)
Let $f_0, \dots, f_{N - 1}$ be samples at the points @eq:tgi-points. For odd $N = 2n + 1$ the **trigonometric interpolant** is
$$ p(x) = \sum_{k = -n}^{n} \tilde{c}_k \, e^{ikx} . $$
For even $N = 2n$ it is
$$ p(x) = \sum_{k = -n + 1}^{n - 1} \tilde{c}_k \, e^{ikx} + \tilde{c}_n \cos nx . $$ {#eq:tgi-interpolant}
In both cases $\tilde{c}_k$ is given by @eq:tgi-coefficients.
:::

::: lean def:tgi-interpolant
:::

We write $\mathcal{T}_N$ for the space spanned by the waves of the definition: $e^{ikx}$ with $\lvert k \rvert \le n$ for odd $N$, and $e^{ikx}$ with $\lvert k \rvert < n$ together with $\cos nx$ for even $N$. In both cases it has dimension $N$.

::: theorem thm:tgi-interpolant (Trigonometric interpolation)
The trigonometric interpolant $p$ satisfies $p(x_j) = f_j$ for $j = 0, \dots, N - 1$, and it is the only function in $\mathcal{T}_N$ with these values. If all $f_j$ are real, then $p(x)$ is real for every real $x$.
:::

::: proof
At $x_j$ we have $e^{ikx_j} = \omega^{jk}$, and for even $N$ also $\cos nx_j = (-1)^{j} = \omega^{jn}$. Each index $k$ in the sum of the definition is congruent mod $N$ to exactly one index in $\{0, \dots, N - 1\}$, and both $\omega^{jk}$ and $\tilde{c}_k$ depend only on $k$ mod $N$. So $p(x_j) = \sum_{k = 0}^{N - 1} \tilde{c}_k \, \omega^{jk} = f_j$ by @prop:tgi-inverse.

The map that sends a function of $\mathcal{T}_N$ to its $N$ values at the points is linear from a space of dimension $N$ to $\mathbb{C}^{N}$. We have shown that it is onto, so it is also one-to-one, and the interpolant in $\mathcal{T}_N$ is unique.

For real $f_j$, $\overline{\tilde{c}_k} = \frac{1}{N} \sum_j f_j \, \omega^{jk} = \tilde{c}_{-k}$. So the terms for $k$ and $-k$ are conjugate and their sum is real, the term $k = 0$ is real, and for even $N$ the coefficient $\tilde{c}_n = \frac{1}{N} \sum_j (-1)^{j} f_j$ is real.
:::

::: lean thm:tgi-interpolant
:::

For real data the pair of terms $k$ and $-k$ is $2 \operatorname{Re}(\tilde{c}_k e^{ikx}) = a_k \cos kx + b_k \sin kx$ with $a_k = 2 \operatorname{Re} \tilde{c}_k$ and $b_k = -2 \operatorname{Im} \tilde{c}_k$. So $p$ is a sum of cosines and sines, with the top cosine halved in the sense that its coefficient is $\tilde{c}_n$ and not $2\tilde{c}_n$.

::: example ex:tgi-four (Four samples)
Take $N = 4$ and $f = (1, 2, 3, 4)$. Here $\omega = i$, and @eq:tgi-coefficients gives $F = (10, -2 + 2i, -2, -2 - 2i)$, so $\tilde{c}_0 = \frac{5}{2}$, $\tilde{c}_1 = -\frac{1}{2} + \frac{1}{2} i$, $\tilde{c}_2 = -\frac{1}{2}$ and $\tilde{c}_{-1} = \tilde{c}_3 = -\frac{1}{2} - \frac{1}{2} i$. Then
$$ p(x) = \frac{5}{2} - \cos x - \sin x - \frac{1}{2} \cos 2x . $$
At $x = 0, \frac{\pi}{2}, \pi, \frac{3\pi}{2}$ it takes the values $1, 2, 3, 4$.
:::

The Go function `DFT` computes @eq:tgi-coefficients by the direct sum, with a table of the $N$ powers $\omega^{-m}$:

```go file=examples/C1/fourier/fourier.go region=dft
n := len(f)
w := make([]complex128, n) // w[m] = exp(-2 pi i m/N)
for m := range w {
    w[m] = cmplx.Rect(1, -2*math.Pi*float64(m)/float64(n))
}
F := make([]complex128, n)
for k := 0; k < n; k++ {
    var s complex128
    for j := 0; j < n; j++ {
        s += f[j] * w[j*k%n]
    }
    F[k] = s
}
return F
```

In @fig:tgi-opening the samples of $e^{\sin 2x}$ are transformed in this way, and $p$ is then evaluated on a fine grid. The interpolant differs from the polynomial interpolant of Chapter 3 in the same points: it is periodic, and its error falls fast as $N$ grows. @sec:tgi-aliasing explains why.

A non-example shows why the top term must be a cosine. For even $N = 2n$, replace $\cos nx$ by $\sin nx$. At the points $\sin nx_j = \sin \pi j = 0$, so the new space has a function that vanishes at all points, and interpolation is no longer unique. If we replace $\cos nx$ by $e^{inx}$, interpolation is unique again, but the interpolant of real data is not real: for $f = (1, -1, 1, -1)$ it is $e^{2ix}$ and not $\cos 2x$.

::: pitfall pit:tgi-index-order
An FFT program returns $F_0, \dots, F_{N - 1}$, and the entry with index $k > N/2$ belongs to the frequency $k - N$. If you sum $\sum_{k = 0}^{N - 1} \tilde{c}_k e^{ikx}$ with the indices as stored, the result still takes the values $f_j$ at the points, but between them it swings wildly with frequencies up to $N - 1$. Map the index $k$ to $k - N$ for $k > N/2$, and halve the cosine at $k = N/2$.
:::

::: check chk:tgi-interpolation
1. Find the interpolant of the samples $(3, 0, 0)$ for $N = 3$.
2. For even $N$, show that $\tilde{c}_{N/2}$ is the alternating mean $\frac{1}{N} \sum_j (-1)^{j} f_j$.
3. What is the dimension of $\mathcal{T}_6$, and which waves span it?
:::
