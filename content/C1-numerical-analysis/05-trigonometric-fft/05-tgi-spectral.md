---
title: Spectral differentiation
---

A satellite reports its position at $N$ equally spaced times of one orbit, and we want its velocity at the same times. The central difference $(f_{j + 1} - f_{j - 1})/(2h)$ with $h = 2\pi/N$ has an error of order $h^{2}$. With 64 samples of $e^{\sin x}$ it is still wrong in the third digit. The trigonometric interpolant suggests another way: differentiate the interpolant and evaluate the derivative at the points.

## The derivative of the interpolant

Let $N = 2n$ be even. Differentiating @eq:tgi-interpolant term by term gives
$$ p'(x) = \sum_{k = -n + 1}^{n - 1} ik \, \tilde{c}_k \, e^{ikx} - n \tilde{c}_n \sin nx . $$
At the points $\sin nx_j = \sin \pi j = 0$, so the top term drops out. Computing the values $p'(x_j)$ from the samples in this way is **spectral differentiation**, and the result is the spectral derivative of the samples.

::: proposition prop:tgi-spectral-derivative (Spectral derivative)
Let $N = 2n$ and $h = 2\pi/N$. The values $w_j = p'(x_j)$ of the derivative of the trigonometric interpolant are
$$ w_j = \sum_{k = 0}^{N - 1} d_k \, \tilde{c}_k \, \omega^{jk}, \qquad d_k = \begin{cases} ik & 0 \le k < n , \\ 0 & k = n , \\ i(k - N) & n < k < N . \end{cases} $$ {#eq:tgi-spectral-transform}
As a matrix, $w = D f$ with
$$ D_{jl} = \frac{1}{2} (-1)^{j - l} \cot \frac{(j - l) h}{2} \quad (j \ne l), \qquad D_{jj} = 0 . $$ {#eq:tgi-spectral-matrix}
:::

::: proof
The first formula is the derivative above, with the index $k < 0$ stored at $k + N$ as in @prop:tgi-inverse. For the matrix, take the samples of the unit vector $e_l$. By linearity $p = \sum_l f_l S(x - x_l)$, where $S$ is the interpolant of $(1, 0, \dots, 0)$. Its coefficients are all $\tilde{c}_k = 1/N$, so
$$ S(x) = \frac{1}{N} \Bigl( \sum_{k = -n + 1}^{n - 1} e^{ikx} + \cos nx \Bigr) = \frac{1}{N} \Bigl( \frac{\sin (n - \frac{1}{2}) x}{\sin \frac{x}{2}} + \cos nx \Bigr) = \frac{1}{N} \sin nx \cot \frac{x}{2} , $$
where the middle step sums a geometric series and the last uses $\sin (n - \frac{1}{2}) x = \sin nx \cos \frac{x}{2} - \cos nx \sin \frac{x}{2}$. Then $D_{jl} = S'(x_j - x_l)$. At $x = mh$ with $m \ne 0$, $\sin nx = \sin \pi m = 0$ and $\cos nx = (-1)^{m}$, so only the term with $\frac{d}{dx} \sin nx$ survives: $S'(mh) = \frac{1}{N} n (-1)^{m} \cot \frac{mh}{2} = \frac{1}{2} (-1)^{m} \cot \frac{mh}{2}$. At $m = 0$, $S$ is even, so $S'(0) = 0$.
:::

::: lean prop:tgi-spectral-derivative
:::

For $N = 4$, $h = \pi/2$, and @eq:tgi-spectral-matrix gives the rows $D_{0,\cdot} = (0, \frac{1}{2}, 0, -\frac{1}{2})$ and their cyclic shifts. So the spectral derivative is $(f_{j + 1} - f_{j - 1})/2$, while the central difference divides by $2h = \pi$. For $\sin x$, with samples $(0, 1, 0, -1)$, the spectral formula gives $(1, 0, -1, 0)$, the exact values of $\cos x$. The central difference gives $2/\pi$ times these.

The matrix is dense, and each row uses all samples. It costs $N^{2}$ operations to apply, while @eq:tgi-spectral-transform costs two FFTs and $N$ products. The Go function uses the transform:

```go file=examples/C1/fourier/fourier.go region=spectral-derivative
n := len(v)
F := make([]complex128, n)
for j := range v {
    F[j] = complex(v[j], 0)
}
FFT(F)
for k := 0; k < n; k++ {
    switch {
    case k < n/2:
        F[k] *= complex(0, float64(k)) // multiply c_k by ik
    case k == n/2:
        F[k] = 0 // the halved top term cos(Nx/2) has derivative 0 at the points
    default:
        F[k] *= complex(0, float64(k-n)) // index k stands for k - N
    }
}
IFFT(F)
d := make([]float64, n)
for j := range d {
    d[j] = real(F[j])
}
return d
```

## Accuracy

The same argument that gave @eq:tgi-alias-bound bounds the error of the derivative by $2 \sum_{\lvert k \rvert \ge N/2} \lvert k \rvert \lvert c_k \rvert$. If $f$ is analytic in a strip, the extra factor $\lvert k \rvert$ does not change the geometric rate. The Go example of the package prints the largest error of both methods for $f(x) = e^{\sin x}$:

```text
N    spectral  central
8    4.3e-03   3.4e-01
16   1.8e-07   9.4e-02
32   4.7e-15   2.6e-02
64   1.2e-14   6.5e-03
```

Doubling $N$ divides the error of the central difference by 4, as $h^{2}$ predicts. The spectral error squares, roughly, at each doubling, until it reaches the rounding level at $N = 32$. @fig:tgi-spectral shows the whole range and adds the difference of order 4, $(-f_{j + 2} + 8 f_{j + 1} - 8 f_{j - 1} + f_{j - 2})/(12h)$.

::: figure fig:tgi-spectral {fig=c1-tgi-spectral width=0.95}
The largest error of the derivative of $e^{\sin x}$ on $N$ points, $N = 4, 6, \dots, 64$, on scales of powers of ten. The curves are the central difference of order 2 (black), the difference of order 4 (dashed, hollow) and the spectral derivative (accent). The differences fall along lines of slope $-2$ and $-4$. The spectral error falls faster and reaches $10^{-14}$ at $N = 32$.
:::

## Noise and smoothing

The factor $ik$ in @eq:tgi-spectral-transform makes high frequencies larger. If the samples carry noise of size $\varepsilon$, the noise in the derivative grows like $\varepsilon N$. A non-example: add random noise of size $10^{-6}$ to the samples of $e^{\sin x}$. With $N = 256$ the spectral derivative then has the error $2.3 \cdot 10^{-4}$, worse than for $N = 64$, where it is $4.1 \cdot 10^{-5}$. More data gave a worse result.

The cure is to cut the high frequencies before differentiating: set $\tilde{c}_k = 0$ for $\lvert k \rvert > K$. The coefficients of $e^{\sin x}$ pass $10^{-15}$ near $k = 16$, and with $K = 16$ the error for $N = 256$ falls to $9.8 \cdot 10^{-6}$. The choice of $K$ trades the error of the cut against the amplified noise.

::: pitfall pit:tgi-second-derivative
For the first derivative the coefficient $\tilde{c}_{N/2}$ is multiplied by 0. For the second derivative it must not be: $\frac{d^2}{dx^2} \cos nx = -n^{2} \cos nx$, and $\cos nx_j = (-1)^{j} \ne 0$. So the second derivative multiplies $\tilde{c}_k$ by $-k^{2}$ for all $k$, with $-n^{2}$ at $k = n$. Applying the first derivative twice gives a different matrix, $D^{2}$, which loses the top frequency.
:::

::: check chk:tgi-spectral
1. Use @eq:tgi-spectral-transform to find the spectral derivative of the samples of $\cos 2x$ on $N = 8$ points.
2. Write the second row of $D$ for $N = 4$.
3. With noise of size $10^{-8}$ and $N = 1024$, about how large is the noise in the spectral derivative?
:::
