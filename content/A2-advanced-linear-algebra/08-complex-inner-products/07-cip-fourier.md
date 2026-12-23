---
title: Fourier sums and the discrete Fourier transform
---

The functions $e_k(x) = e^{ikx}$ are orthonormal for @eq:cip-integral, by @ex:cip-functions. The coordinates of a function along them are its Fourier coefficients. When we sample at $N$ points, the $e_k$ turn into the Fourier basis of $\mathbb{C}^N$ in @fig:cip-opening, and the coordinates become the discrete Fourier transform.

## Fourier coefficients and Fourier sums

Let $f$ be a function on $[0, 2\pi]$ for which the integral @eq:cip-integral makes sense. Its [[fourier-coefficient|Fourier coefficients]] are the inner products
$$ c_k = \langle e_k, f \rangle = \frac{1}{2\pi}\int_0^{2\pi} e^{-ikx}f(x)\,dx \qquad (k \in \mathbb{Z}) . $$ {#eq:cip-fourier-coefficient}
The conjugate of $e_k$ is $e^{-ikx}$, so the minus sign in the exponent comes from the first slot. The [Fourier sum]{.idx} of order $N$ is
$$ S_Nf = \sum_{k=-N}^{N} c_k\,e_k . $$
By @eq:cip-projection, $S_Nf$ is the orthogonal projection of $f$ on the span of $e_{-N}, \dots, e_N$. So of all the trigonometric polynomials of degree at most $N$, $S_Nf$ is the nearest to $f$ in the length of @eq:cip-integral.

::: example ex:cip-sawtooth (The sawtooth)
Let $f(x) = (\pi - x)/2$ for $0 < x < 2\pi$. Read as a periodic function, $f$ is a sawtooth that jumps by $\pi$ at each multiple of $2\pi$. Then $c_0 = 0$, and for $k \neq 0$ an integration by parts gives
$$ c_k = -\frac{1}{4\pi}\int_0^{2\pi} x\,e^{-ikx}\,dx = -\frac{i}{2k} . $$
The terms for $k$ and $-k$ combine into a sine: $c_ke^{ikx} + c_{-k}e^{-ikx} = -\frac{i}{2k}(e^{ikx} - e^{-ikx}) = \frac{\sin kx}{k}$. So
$$ S_Nf(x) = \sin x + \frac{\sin 2x}{2} + \dots + \frac{\sin Nx}{N} . $$
:::

@fig:cip-fourier-sums draws $S_1f$, $S_3f$ and $S_{10}f$. The sums come closer to $f$ as $N$ grows, and between the jumps they converge to $f$. Near each jump the sums overshoot by about 9 percent of the jump, for each $N$. This is the [Gibbs phenomenon]{.idx}. The region of the overshoot gets narrower, so its share of the integral of $|f - S_Nf|^2$ goes to 0.

::: figure fig:cip-fourier-sums {fig=a2-cip-fourier-sums width=0.95}
The Fourier sums $S_1f$, $S_3f$ and $S_{10}f$ (coloured) of the sawtooth $f(x) = (\pi - x)/2$ (grey) on $[0, 2\pi]$. Each sum is the orthogonal projection of $f$ on the trigonometric polynomials of its degree. Near the jumps at $0$ and $2\pi$ the sums overshoot.
:::

The sawtooth is not continuous, but @eq:cip-integral still makes sense for it. The proofs of @eq:cip-projection and @prop:cip-bessel do not use rule 3, so they apply.

## Bessel's inequality for Fourier coefficients

For each $N$ the list $e_{-N}, \dots, e_N$ is orthonormal, so @prop:cip-bessel gives
$$ \sum_{k=-N}^{N} |c_k|^2 \le \lVert f \rVert^2 = \frac{1}{2\pi}\int_0^{2\pi} |f(x)|^2\,dx . $$
The bound does not depend on $N$, so the series $\sum_k |c_k|^2$ converges, and $c_k \to 0$ as $|k| \to \infty$.

For the sawtooth, $|c_k|^2 = 1/(4k^2)$ and $\lVert f \rVert^2 = \frac{1}{2\pi}\int_0^{2\pi} \frac{(\pi - x)^2}{4}\,dx = \frac{\pi^2}{12}$. In @fig:cip-bessel-bars the sums of the $|c_k|^2$ stay below $\pi^2/12$ and approach it. For every such $f$ the sums converge to $\lVert f \rVert^2$. This is [Parseval's theorem]{.idx}, and its proof belongs to analysis. For the sawtooth it gives $2\sum_{k=1}^{\infty} \frac{1}{4k^2} = \frac{\pi^2}{12}$, that is,
$$ \sum_{k=1}^{\infty} \frac{1}{k^2} = \frac{\pi^2}{6} . $$

::: figure fig:cip-bessel-bars {fig=a2-cip-bessel-bars width=0.95}
Bessel's inequality for the sawtooth. Left: the bars $|c_k|^2 = 1/(4k^2)$ for $-8 \le k \le 8$, drawn 10 times taller. Right: the sums of the bars over $|k| \le N$ for $N = 1, \dots, 20$ (coloured dots, on the same scale) stay below the dashed line at $\lVert f \rVert^2 = \pi^2/12$, and they approach it.
:::

## The Fourier basis of $\mathbb{C}^N$

A computer stores a signal as $N$ samples $x = (x_0, \dots, x_{N-1})$ in $\mathbb{C}^N$, numbered from 0. Let $\omega = e^{2\pi i/N}$, a primitive $N$-th root of unity. Sample $e_k$ at the $N$ points $2\pi j/N$ and divide by $\sqrt N$. This gives the vector $f_k$ with the entries
$$ f_k(j) = \frac{\omega^{jk}}{\sqrt N} = \frac{e^{2\pi ijk/N}}{\sqrt N}, \qquad j = 0, \dots, N - 1 . $$
Since $\omega^N = 1$, the vectors $f_k$ and $f_{k+N}$ are equal, so there are $N$ different vectors $f_0, \dots, f_{N-1}$. @fig:cip-opening draws them for $N = 8$.

::: proposition prop:cip-dft-unitary (The Fourier basis is orthonormal) {lean="none: Mathlib has the discrete Fourier transform on ZMod N, but not the unitary matrix of the Fourier basis of C to the N"}
For each $N \ge 1$, the vectors $f_0, \dots, f_{N-1}$ form an orthonormal basis of $\mathbb{C}^N$. So the $N \times N$ matrix $U$ with the entries $U_{jk} = \omega^{jk}/\sqrt N$, whose columns are the $f_k$, is unitary.
:::

::: proof
By @eq:cip-standard,
$$ \langle f_j, f_k \rangle = \frac1N\sum_{m=0}^{N-1} \overline{\omega^{mj}}\,\omega^{mk} = \frac1N\sum_{m=0}^{N-1} q^m, \qquad q = \omega^{k - j} , $$
since $\overline{\omega} = \omega^{-1}$. If $j = k$, then $q = 1$ and the sum is $N$, so $\langle f_k, f_k \rangle = 1$. If $j \neq k$, then $0 < |k - j| < N$, so $q \neq 1$, while $q^N = 1$. The geometric sum is $(q^N - 1)/(q - 1) = 0$. So the list is orthonormal. An orthonormal list of $N$ vectors in $\mathbb{C}^N$ is a basis, and the matrix of its columns is unitary by test 6 of @thm:cip-unitary-equivalent.
:::

## The discrete Fourier transform

::: definition def:cip-dft (Discrete Fourier transform)
The **discrete Fourier transform** of $x$ in $\mathbb{C}^N$ is the vector $X = U^*x$ of its coordinates in the Fourier basis:
$$ X_k = \langle f_k, x \rangle = \frac{1}{\sqrt N}\sum_{j=0}^{N-1} e^{-2\pi ijk/N}\,x_j, \qquad k = 0, \dots, N - 1 . $$
:::

::: lean def:cip-dft
:::

The coordinate $X_k$ measures how much of the wave $f_k$ the signal holds. Since $U$ is unitary, the inverse transform is $x = UX = \sum_k X_kf_k$, with the plus sign in the exponent. By @eq:cip-parseval the transform keeps lengths and inner products: $\lVert X \rVert = \lVert x \rVert$ and $\langle X, Y \rangle = \langle x, y \rangle$.

::: example ex:cip-dft-four (A transform of order 4)
For $N = 4$, $\omega = i$ and $\sqrt N = 2$. Take $x = (1, 2, 3, 4)$. The powers $e^{-2\pi ijk/4} = (-i)^{jk}$ give
$$ X_0 = \tfrac12(1 + 2 + 3 + 4) = 5, \qquad X_1 = \tfrac12(1 - 2i - 3 + 4i) = -1 + i , $$
$$ X_2 = \tfrac12(1 - 2 + 3 - 4) = -1, \qquad X_3 = \tfrac12(1 + 2i - 3 - 4i) = -1 - i . $$
As a check, $\lVert X \rVert^2 = 25 + 2 + 1 + 2 = 30 = 1 + 4 + 9 + 16 = \lVert x \rVert^2$.
:::

::: check chk:cip-dft-constant
Find the discrete Fourier transform of the constant vector $x = (1, 1, \dots, 1)$ of $\mathbb{C}^N$.
:::

Many programs, numpy among them, put no factor in the transform and $1/N$ in the inverse. Their transform is $\sqrt N\,X$, and its matrix is not unitary. Our form, with $1/\sqrt N$ on both sides, is the only scaling that makes the transform unitary.

## Computing the transform

The formula of @def:cip-dft computes each $X_k$ as an inner product of length $N$.

::: algorithm alg:cip-dft (Discrete Fourier transform)
1. input: a vector $x = (x_0, \dots, x_{N-1})$ of $\mathbb{C}^N$
2. for $m = 0, \dots, N - 1$:
3. | $w_m \leftarrow e^{-2\pi im/N}/\sqrt N$
4. for $k = 0, \dots, N - 1$:
5. | $X_k \leftarrow \sum_{j=0}^{N-1} w_{jk \bmod N}\,x_j$
6. return $X$
:::

Step 5 uses $\omega^{-jk} = \omega^{-(jk \bmod N)}$, so the $N$ roots of step 3 are all the powers that the sum needs. The Go function `DFT` follows the steps.

```go file=examples/A2/fourier/fourier.go region=dft
n := len(x)
w := make([]complex128, n) // w[m] = exp(-2 pi i m/N)/sqrt N
for m := range w {
    w[m] = cmplx.Rect(1/math.Sqrt(float64(n)), -2*math.Pi*float64(m)/float64(n))
}
X := make([]complex128, n)
for k := 0; k < n; k++ {
    var sum complex128
    for j := 0; j < n; j++ {
        sum += w[j*k%n] * x[j] // conj(f_k(j)) x_j
    }
    X[k] = sum
}
return X
```

The test checks $U^*U = I$ for $N \le 32$ and @ex:cip-dft-four. The function costs $N^2$ complex multiplications, about $2 \times 10^9$ for one second of sound at 44100 samples per second. The fast Fourier transform of Cooley and Tukey [@cooley1965] needs about $N\log_2 N$ products when $N$ is a power of 2. @exr:cip-fft derives it.

