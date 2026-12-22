---
title: Computing
---

## Pieces of a sampled function

Let a program know a function $f$ of period $1$ at the points $\frac in$, $0 \le i < n$, with $n = 2^m$. The discrete Fourier transform gives numbers $c_k$ for $|k| \le \frac n2$, and we multiply them by the symbols of @eq:hlp-circle-pieces.

::: algorithm alg:hlp-pieces (Pieces by the fast Fourier transform)
Input: the values $f(\frac in)$ for $0 \le i < n = 2^m$.

1. Compute the discrete Fourier transform $c_k$ of the values, divided by $n$. The mean is $c_0$.
2. For $0 \le j < m$ multiply $c_k$ by $\hat\psi(2^{-j} k)$. The other coefficients become $0$.
3. The inverse transform gives $\Delta_j f(\frac in)$.
:::

```go file=examples/N13/pieces/pieces.go region=pieces
FFT(c, false)
mean = real(c[0])
for scale := 1; scale < n; scale *= 2 { // scale = 2^j
    d := make([]complex128, n)
    for k := 1; k < 2*scale && k <= n/2; k++ {
        s := complex(Symbol(float64(k)/float64(scale)), 0)
        d[k], d[n-k] = s*c[k], s*c[n-k]
    }
    FFT(d, true)
    p = append(p, realParts(d))
}
```

By @eq:hlp-telescope the $m$ symbols have the sum $\hat\Phi(2^{1-m} k) - \hat\Phi(2k)$. For $1 \le |k| \le \frac n2 = 2^{m-1}$ this is $1$. So the mean and the pieces add up to the samples exactly, except for rounding. The test finds an error of at most $10^{-12}$ for $n = 2^{14}$. The program needs $m + 1$ transforms of length $n$, so its cost is $O(n \log^2 n)$.

The samples do not know all of $f$. If the Fourier coefficients of $f$ are absolutely summable, then $c_k$ is the sum of the true coefficients at $k, k \pm n, k \pm 2n, \dots$. For a function with a singular point like $|x|^\gamma$ the coefficients have the size $|k|^{-1-\gamma}$. So in each $c_k$ the error is about $n^{-1-\gamma}$, and in $\Delta_j f$ it is at most about $2^j n^{-1-\gamma}$. Compared with the size $2^{-j\gamma}$ of the piece this is
$$ \frac{2^j \, n^{-1-\gamma}}{2^{-j\gamma}} = \Big( \frac{2^j}{n} \Big)^{1+\gamma} . $$ {#eq:hlp-aliasing}
The error is large in the last few octaves, and small in the others.

## The exponent from the slope

By @thm:hlp-holder a function is in $C^{0,\gamma}$ if the points $(j, \log_2 \lVert \Delta_j f \rVert_\infty)$ stay below a line with the slope $-\gamma$. So we fit a line.

::: algorithm alg:hlp-exponent (Hölder exponent)
Input: the numbers $y_j = \max_i |\Delta_j f(\frac in)|$, and a range $a \le j \le b$.

1. Fit a line to the points $(j, \log_2 y_j)$, $a \le j \le b$, by least squares.
2. The exponent is minus the slope. The residuals give the standard error of the slope.
:::

```go file=examples/N13/pieces/pieces.go region=exponent
n, mj, ml := float64(b-a+1), float64(a+b)/2, 0.0
for j := a; j <= b; j++ {
    ml += math.Log2(y[j]) / n
}
sjj, sjl, sll := 0.0, 0.0, 0.0
for j := a; j <= b; j++ {
    u, v := float64(j)-mj, math.Log2(y[j])-ml
    sjj, sjl, sll = sjj+u*u, sjl+u*v, sll+v*v
}
slope := sjl / sjj
rest := math.Max(sll-slope*sjl, 0) // sum of the squared residuals
return -slope, math.Sqrt(rest / (n - 2) / sjj)
```

The range leaves out the first pieces, which see the whole period, and the last ones because of @eq:hlp-aliasing.

::: example ex:hlp-exponents (Four exponents)
With $n = 2^{16}$ points and the range $3 \le j \le 10$ the program finds

| Function | Exponent | Standard error | Exact |
|---|---|---|---|
| $\lvert \sin \pi x \rvert^{1/2}$ | $0.4984$ | $0.0006$ | $\frac12$ |
| $\lvert \sin \pi x \rvert$ | $1.0005$ | $0.0003$ | $1$ |
| $\operatorname{sgn} \sin 2\pi x$ | $-0.0001$ | $0.0002$ | $0$ |
| $\sum_{j=1}^{15} 2^{-j/2} \cos(2\pi 2^j x)$ | $0.5000$ | $0.0000$ | $\frac12$ |

In the last row each piece is one term of the sum, and the fit is exact. The first and the last function have the same exponent but not the same shape. The first is smooth except at the integers, and for the last one the pieces are equally large near every point.
:::

The standard error measures only how straight the points are. The residuals are not random, and in the first row the true error is larger than two standard errors. For $j \le 14$ the same fit gives $0.4537$ in the first row, because @eq:hlp-aliasing is not small for the last pieces. We must also be careful with the meaning of the result. Finitely many samples never prove that a function is in $C^{0,\gamma}$. They show the size of the pieces in the octaves that the grid can see.

::: check chk:hlp-computing
1. Which pieces of the samples are not $0$ if $f$ is constant? Which are not $0$ if $f(\frac in) = (-1)^i$?
2. How large is @eq:hlp-aliasing for $\gamma = \frac12$, $n = 2^{16}$ and $j = 10$?
3. For $\lvert \sin \pi x \rvert^{3/2}$ the program finds an exponent near $\frac32$. Is the function in $C^{0,3/2}$?
:::
