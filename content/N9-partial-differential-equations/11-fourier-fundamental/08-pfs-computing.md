---
title: Computing with the fast transform
---

## A solver without time steps

Let $g$ and $h$ have the period $\ell$ on the line. The transform is then a list of coefficients for the wave numbers $k = \frac{2\pi j}{\ell}$. Each of our equations multiplies the coefficient by known factors: $e^{-k^2 t}$ for heat, $\cos kt$ and $\frac{\sin kt}{k}$ for waves, and $\cos \omega t$ and $\frac{\sin \omega t}{\omega}$ with $\omega = \sqrt{k^2 + \mu^2}$ for Klein-Gordon.

::: algorithm alg:pfs-spectral (Periodic solver)
Input: the values of $g$ and $h$ at $N$ equally spaced points of a period $\ell$, $N$ a power of $2$, a time $t$, and the two factors $\alpha(k, t)$ and $\beta(k, t)$ of the equation. Output: the values of $u(\cdot, t)$ at the points.

1. $c \leftarrow$ the fast transform of $g$, and $d \leftarrow$ the fast transform of $h$.
2. For each index with its wave number $k$: $c_k \leftarrow \alpha(k, t) \, c_k + \beta(k, t) \, d_k$.
3. Return the inverse fast transform of $c$.
:::

```go file=examples/N9/fourier/fourier.go region=spectral
// Solve returns the samples of u at the time t for the samples g and h
// of the data over one period.
func Solve(g, h []complex128, period, t float64, f Factors) []complex128 {
    c, d := pde.Forward(g), pde.Forward(h)
    for j := range c {
        k := 2 * math.Pi * pde.Freq(j, len(c), period)
        a, b := f(k, t)
        c[j] = complex(a, 0)*c[j] + complex(b, 0)*d[j]
    }
    return pde.Backward(c)
}

// KleinGordon returns the factors of u_tt = u_xx - mu^2 u, mu > 0.
func KleinGordon(mu float64) Factors {
    return func(k, t float64) (float64, float64) {
        w := math.Hypot(k, mu)
        return math.Cos(w * t), math.Sin(w*t) / w
    }
}
```

The program takes the fast transform from the package of N8 (@alg:fpde-heat). There the user knows one equation at a time. Here the equation is an argument.

*Exact in time.* Let $g$ and $h$ be trigonometric polynomials with $|j| < \frac N2$. The discrete transform finds their coefficients without an error, since the $N$ waves are orthogonal on the grid. So the result is the exact solution at the grid points, up to rounding, for each $t$. There is no time step and no Courant number. The leapfrog scheme of @sec:pwv-leapfrog needs $k\delta \ll 1$ and many steps. In our test with $N = 64$ and $t = 7.3$ the largest error is below $10^{-12}$ for all three equations, and the energy of Klein-Gordon is constant to $10^{-10}$.

*The error from sampling.* A coefficient with $|j| \ge \frac N2$ is counted at another index. For smooth data these coefficients fall faster than any power of $\frac1N$, so a moderate $N$ is enough.

*The error from the period.* For data on the whole line we choose $\ell$ so large that $g$ and $h$ are small outside $[-\frac\ell2, \frac\ell2]$. The computed function is then nearly the solution for the periodic data $\sum_j g(x + j\ell)$. By linearity it is $\sum_j u(x + j\ell, t)$, the sum of $u$ and its shifted copies. For heat with $g = e^{-x^2}$ we know $u = (1 + 4t)^{-1/2} e^{-x^2/(1 + 4t)}$ from @eq:pht-gaussian-solution. The error is largest at the ends $x = \pm\frac\ell2$, where the nearest copy is as large as $u$ itself:
$$ \text{error} \approx \frac{1}{\sqrt{1 + 4t}} \, e^{-\ell^2/(4(1 + 4t))} . $$ {#eq:pfs-period-error}
For $t = 1$ and $\ell = 16$ this is $1.2 \cdot 10^{-6}$. For waves the copies arrive after a finite time. If the data are $0$ for $|x| > a$, then the error at $|x| \le b$ is $0$ as long as $|t| \le \ell - a - b$. So a fast solver knows nothing of infinity, and the user must choose the period from the support of the kernel.

::: check chk:pfs-computing
1. Give the factors $\alpha$ and $\beta$ for $u_t + cu_x = 0$. Why must the program be changed for them?
2. The data vanish for $|x| > 1$, and we need the wave at $|x| \le 3$ up to $t = 20$. Which period is enough?
3. Why does @alg:pfs-spectral need no condition like $\tau \le \delta$?
:::
