---
title: Chebyshev coefficients by the FFT
---

Chapter 4 computed the coefficients $c_0, \dots, c_n$ of the Chebyshev interpolant with the sum @eq:bap-coeff-sum, at the cost of $O(n^{2})$ operations. For $n = 10^{4}$, a degree that occurs for functions with fine detail, that is $10^{8}$ cosines and products. The substitution $x = \cos \theta$ turns the problem into the trigonometric interpolation of this chapter, and the FFT then does the work in $O(n \log n)$.

## From the interval to the circle

Let $f$ be continuous on $[-1, 1]$ and put $F(\theta) = f(\cos \theta)$. Then $F$ is $2\pi$-periodic and even, $F(-\theta) = F(\theta)$. The Chebyshev points $x_j = \cos(j\pi/n)$ of @def:itp-chebyshev-points are the images of the equispaced angles $\theta_j = j\pi/n$, as @fig:tgi-chebyshev shows.

::: figure fig:tgi-chebyshev {fig=c1-tgi-chebyshev width=0.85}
The map $x = \cos \theta$. The 9 angles $\theta_j = j\pi/8$, equally spaced on the upper half of the unit circle, project down to the Chebyshev points $x_j = \cos \theta_j$ on $[-1, 1]$ (accent). The gap between the points is $1 - \cos \frac{\pi}{8} = 0.076$ at the ends and $0.38$ in the middle.
:::

Extend the angles to the whole circle: $\theta_j = j\pi/n$ for $j = 0, \dots, 2n - 1$, which are the $N = 2n$ equispaced points of @eq:tgi-points. The samples $g_j = F(\theta_j)$ satisfy $g_{2n - j} = g_j$, since $\cos(2\pi - \theta) = \cos \theta$. So the $n + 1$ values of $f$ at the Chebyshev points give the $2n$ samples of $F$ on the circle. The trigonometric interpolant of these samples has only cosines, and $\cos k\theta = T_k(\cos \theta)$. So it is a polynomial in $x = \cos \theta$ of degree $n$, and it takes the values $f(x_j)$. By the uniqueness in Chapter 3 it is the Chebyshev interpolant. In other words, Chebyshev interpolation on $[-1, 1]$ is trigonometric interpolation of $F$ on the circle, and Runge's phenomenon cannot occur for the same reason that equispaced points work for periodic functions.

## The cosine transform

The transform of an even sequence is a sum of cosines.

::: definition def:tgi-dct (Discrete cosine transform)
The **discrete cosine transform** of real numbers $y_0, \dots, y_n$ is the list
$$ Y_k = \sum_{j = 0}^{n}{}'' \, y_j \cos \frac{jk\pi}{n}, \qquad k = 0, \dots, n , $$
where the double prime halves the terms $j = 0$ and $j = n$.
:::

::: lean def:tgi-dct
:::

Other cosine transforms place the samples at the mid points $(j + \frac{1}{2})\pi/n$; the JPEG format for pictures uses one of those.

::: proposition prop:tgi-chebyshev-dct (Chebyshev coefficients by one FFT)
Let $g_j = f(\cos(j\pi/n))$ for $j = 0, \dots, n$, extended by $g_{2n - j} = g_j$ to $j = 0, \dots, 2n - 1$, and let $G$ be the unscaled transform of length $2n$ of $g$. Then $G_k = 2 Y_k$ is real, where $Y$ is the discrete cosine transform of $g_0, \dots, g_n$. The coefficients of @eq:bap-coeff-sum are $c_k = G_k/n$ for $0 < k < n$, and $c_0 = G_0/(2n)$, $c_n = G_n/(2n)$.
:::

::: proof
Here $\omega_{2n}^{-jk} = e^{-ijk\pi/n}$. In the sum $G_k = \sum_{j = 0}^{2n - 1} g_j e^{-ijk\pi/n}$ pair the term $j$ with the term $2n - j$ for $1 \le j \le n - 1$. Since $g_{2n - j} = g_j$ and $e^{-i(2n - j)k\pi/n} = e^{ijk\pi/n}$, the pair is $2 g_j \cos(jk\pi/n)$. The unpaired terms are $j = 0$, which gives $g_0$, and $j = n$, which gives $g_n \cos k\pi$. So $G_k = 2 \sum''_{j} g_j \cos(jk\pi/n) = 2 Y_k$. Comparing with @eq:bap-coeff-sum, which is $c_k = \frac{2}{n} Y_k$ with $c_0$ and $c_n$ halved, gives the claim.
:::

::: lean prop:tgi-chebyshev-dct
:::

The Go function builds the even sequence, calls the FFT and reads off the real parts:

```go file=examples/C1/fourier/fourier.go region=chebyshev-coeffs-fft
g := make([]complex128, 2*n) // g_j = f(cos(j pi/n)), an even sequence of period 2n
for j := 0; j <= n; j++ {
    g[j] = complex(f(math.Cos(float64(j)*math.Pi/float64(n))), 0)
}
for j := n + 1; j < 2*n; j++ {
    g[j] = g[2*n-j]
}
FFT(g)
a := make([]float64, n+1)
for k := 0; k <= n; k++ {
    a[k] = real(g[k]) / float64(n)
}
a[0] /= 2
a[n] /= 2
return a
```

The test of the package checks it in two ways. For a polynomial of degree $n$ it returns the exact coefficients. For $e^{x}$ with $n = 16$ the coefficients agree with $2 I_k(1)$ of @sec:bap-series to within $10^{-15}$.

## Cost

The FFT of length $2n$ costs $n \log_2 (2n)$ multiplications, against $(n + 1)^{2}$ for the direct sum: for $n = 2^{14}$, about $2.5 \cdot 10^{5}$ against $2.7 \cdot 10^{8}$. The complex FFT of a real even sequence wastes work, and special real and cosine transforms save a factor of about 4; @exr:tgi-dct-half-length builds one. The way back, from the $c_k$ to the values $f(x_j)$, is the same cosine sum with $j$ and $k$ exchanged.

A non-example: values at equispaced points $x_j = -1 + 2j/n$ give samples of $F$ at angles $\arccos x_j$ that are not equally spaced, and no FFT applies. The polynomial interpolant in these points is also the one that Chapter 3 showed to be unstable.

::: pitfall pit:tgi-chebyshev-kind
The Chebyshev points of Chapter 3 include the ends $\pm 1$. Some programs use instead the zeros of $T_{n + 1}$, $\cos((2j + 1)\pi/(2n + 2))$, which correspond to angles at the mid points. Their coefficients come from the other kind of cosine transform, with no halved terms. Mixing the points of one kind with the formula of the other gives wrong coefficients with no warning, so check a program on a polynomial of known coefficients.
:::

::: check chk:tgi-chebyshev
1. For $n = 2$, write the even sequence $g$ of length 4 for $f(x) = x^2$ and compute its transform.
2. Recover the coefficients of $x^2 = \frac{1}{2} T_0 + \frac{1}{2} T_2$ from your answer with @prop:tgi-chebyshev-dct.
3. Why is the transform $G$ of an even real sequence real?
:::
