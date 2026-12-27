---
title: Chebyshev series
---

How fast does $E_n(f)$ fall? For $e^{x}$ the Go example of @sec:bap-near-best gives $E_8 = 1.1 \cdot 10^{-8}$; for $\lvert x \rvert$ we found $E_{10} = 0.028$. Runge's function $1/(1 + 25 x^2)$ is analytic on the whole real line, yet its errors fall much more slowly than those of $e^{x}$. The coefficients of an expansion in Chebyshev polynomials show all three rates at a glance, as @fig:bap-coefficients shows.

::: figure fig:bap-coefficients {fig=c1-bap-coefficients width=0.95}
The Chebyshev coefficients $\lvert a_k \rvert$ against $k$, on a scale of powers of ten, for $e^{x}$ (black dots), Runge's function $1/(1 + 25 x^2)$ (accent) and $\lvert x \rvert$ (hollow). The odd coefficients of the two even functions are $0$ and are not drawn. The coefficients of $e^{x}$ reach $10^{-15}$ by $k = 14$, those of Runge's function follow the dashed line $\rho^{-k}$ with $\rho = 1.2198$, and those of $\lvert x \rvert$ fall like $k^{-2}$.
:::

## The series

Under $x = \cos \theta$ a function $f \in C[-1, 1]$ becomes $F(\theta) = f(\cos \theta)$, which is even and $2\pi$-periodic. Its Fourier series has cosines only, and $\cos k\theta = T_k(x)$.

::: definition def:bap-chebyshev-series (Chebyshev series)
The Chebyshev coefficients of $f \in C[-1, 1]$ are
$$ a_k = \frac{2}{\pi} \int_{-1}^{1} \frac{f(x) T_k(x)}{\sqrt{1 - x^2}} \, dx = \frac{2}{\pi} \int_0^{\pi} f(\cos \theta) \cos k\theta \, d\theta \qquad (k \ge 1) , $$ {#eq:bap-cheb-coeff}
and $a_0$ is half of this expression with $k = 0$. The **Chebyshev series** of $f$ is $\sum_{k \ge 0} a_k T_k(x)$, and $f_n = \sum_{k = 0}^{n} a_k T_k$ is its truncation of degree $n$.
:::

::: lean def:bap-chebyshev-series
:::

The $a_k$ are the [[fourier-coefficient|Fourier coefficients]] of $F$, the continuous form of the discrete ones in A1 (@def:fourier-coefficient). By @eq:bap-chebyshev-orth they are also the coefficients @eq:bap-ls-orth of the orthogonal basis $T_k$, so $f_n$ is the best approximation of degree $n$ in the 2-norm with the weight $(1 - x^2)^{-1/2}$. For example, $a_k = 2 I_k(1)$ for $e^{x}$, with the Bessel function $I_k$:
$$ e^{x} = 1.2661 + 1.1303 \, T_1(x) + 0.2715 \, T_2(x) + 0.0443 \, T_3(x) + 0.0055 \, T_4(x) + \cdots . $$
A non-example: the Taylor coefficients of $e^{x}$, $1, 1, \frac{1}{2}, \frac{1}{6}, \frac{1}{24}$, fall more slowly. The Taylor series is the best expansion near one point, and the Chebyshev series spreads the accuracy over the interval.

In practice we compute coefficients from samples. The trapezoidal rule in $\theta$ with the $n + 1$ points $\theta_j = j\pi/n$ gives
$$ c_k = \frac{2}{n} \sum_{j = 0}^{n}{}'' f(\cos \theta_j) \cos k\theta_j , $$ {#eq:bap-coeff-sum}
where the double prime halves the terms $j = 0$ and $j = n$, and $c_0$ and $c_n$ are halved too. By the discrete orthogonality of the cosines at the points $\theta_j$, these are the exact coefficients of the interpolant of $f$ at the Chebyshev points: $\sum_k c_k T_k$ has the values $f(\cos \theta_j)$. The Go function does the sum directly, with $O(n^2)$ operations; Chapter 5 does it in $O(n \log n)$ with the FFT.

```go file=examples/C1/approx/approx.go region=chebyshev-coeffs
fx := make([]float64, n+1)
for j := range fx {
    fx[j] = f(math.Cos(float64(j) * math.Pi / float64(n)))
}
c := make([]float64, n+1)
for k := 0; k <= n; k++ {
    s := 0.0
    for j := 0; j <= n; j++ {
        term := fx[j] * math.Cos(float64(j*k)*math.Pi/float64(n))
        if j == 0 || j == n {
            term /= 2 // the end points count half
        }
        s += term
    }
    c[k] = 2 * s / float64(n)
}
c[0] /= 2
c[n] /= 2
return c
```

## Decay and smoothness

The first rate concerns functions with finitely many derivatives. For a function $g$ that is continuously differentiable on $[-1, 1]$ except at finitely many points, where it may jump, we let $V(g)$ be $\int_{-1}^{1} \lvert g' \rvert \, dx$ plus the sum of the sizes of the jumps. This is the total variation of $g$.

::: proposition prop:bap-bv-decay (Decay for limited smoothness) {lean="none: Mathlib has no Chebyshev series, and the proof needs integration by parts against a function of bounded variation"}
Let $\nu \ge 0$, let $f, f', \dots, f^{(\nu - 1)}$ be continuous on $[-1, 1]$, and let $f^{(\nu)}$ be of the kind above with total variation $V$. Then for $k > \nu$
$$ \lvert a_k \rvert \le \frac{2V}{\pi \, k (k - 1) \cdots (k - \nu)} . $$
:::

::: proof
We prove the case $\nu = 0$; the case $\nu = 1$ is an exercise and the general case is [@trefethen2019, Theorem 7.1]. Let $G(\theta) = f(\cos \theta)$ and let $0 < \theta_1 < \dots < \theta_m < \pi$ be the images of the points where $f$ jumps or $f'$ fails to exist. On each piece between them integrate by parts:
$$ \int G(\theta) \cos k\theta \, d\theta = \Bigl[ G(\theta) \frac{\sin k\theta}{k} \Bigr] - \frac{1}{k} \int G'(\theta) \sin k\theta \, d\theta . $$
At $\theta = 0$ and $\pi$ the sine is $0$, so the boundary terms add up to $-\frac{1}{k} \sum_i J_i \sin k\theta_i$, where $J_i$ is the jump of $G$ at $\theta_i$. Since $\lvert \sin \rvert \le 1$,
$$ \lvert a_k \rvert \le \frac{2}{\pi k} \Bigl( \sum_i \lvert J_i \rvert + \int_0^{\pi} \lvert G'(\theta) \rvert \, d\theta \Bigr) = \frac{2V}{\pi k} . $$
The last step holds because $x = \cos \theta$ is monotone: the jumps are the same, and $\int_0^{\pi} \lvert G' \rvert \, d\theta = \int_{-1}^{1} \lvert f' \rvert \, dx$.
:::

For $\lvert x \rvert$ we may take $\nu = 1$: the derivative is $\operatorname{sign} x$, with one jump of size $2$ and $V = 2$. The bound is $4/(\pi k (k - 1))$, and the true even coefficients are $4/(\pi (k^2 - 1))$ in size. With $\nu = 0$ the bound would give only $4/(\pi k)$.

## Analytic functions

Runge's function is smooth on $[-1, 1]$, but its coefficients fall at the geometric rate $\rho^{-k}$ only. The rate is set by the poles $\pm i/5$ in the complex plane, through the following curves.

::: definition def:bap-bernstein-ellipse (Bernstein ellipse)
For $\rho > 1$ the **Bernstein ellipse** $E_\rho$ is the image of the circle $\lvert z \rvert = \rho$ under the map $x = \frac{1}{2}(z + z^{-1})$. It is an ellipse with foci $\pm 1$ and semi-axes $\frac{1}{2}(\rho + \rho^{-1})$ and $\frac{1}{2}(\rho - \rho^{-1})$.
:::

::: lean def:bap-bernstein-ellipse
:::

The map sends the unit circle onto $[-1, 1]$, twice, and the annulus $1 < \lvert z \rvert < \rho$ onto the region inside $E_\rho$ minus the interval. A point $x_0$ lies on $E_\rho$ for $\rho = \lvert x_0 + \sqrt{x_0^2 - 1} \rvert$, with the root chosen to make this at least $1$. For $x_0 = i/5$ this gives $\rho = \frac{1}{5} + \sqrt{1.04} = 1.2198$, as @fig:bap-bernstein-ellipses shows.

::: figure fig:bap-bernstein-ellipses {fig=c1-bap-bernstein-ellipses width=0.7}
Bernstein ellipses $E_\rho$ for $\rho = 1.22$, $1.5$ and $2$ around the interval $[-1, 1]$ (thick). The poles $\pm i/5$ of Runge's function (dots) lie on the ellipse with $\rho = 1.2198$ (accent).
:::

::: theorem thm:bap-analytic-decay (Decay for analytic functions) {lean="none: the proof needs Chebyshev series and a contour integral on the Bernstein ellipse, which Mathlib does not have"}
Let $f$ be analytic in the open region bounded by $E_\rho$, with $\lvert f \rvert \le M$ there. Then

1. $\lvert a_k \rvert \le 2M \rho^{-k}$ for $k \ge 1$;
2. $\lVert f - f_n \rVert_\infty \le \dfrac{2M \rho^{-n}}{\rho - 1}$ for the truncation $f_n$;
3. $\lVert f - p_n \rVert_\infty \le \dfrac{4M \rho^{-n}}{\rho - 1}$ for the interpolant $p_n$ at the Chebyshev points $\cos(j\pi/n)$.
:::

::: proof
1. The function $\Phi(z) = f\bigl( \frac{1}{2}(z + z^{-1}) \bigr)$ is analytic in the annulus $\rho^{-1} < \lvert z \rvert < \rho$, with $\lvert \Phi \rvert \le M$ and $\Phi(z) = \Phi(1/z)$. On the unit circle $\Phi(e^{i\theta}) = f(\cos \theta)$ is even in $\theta$, so
$$ a_k = \frac{1}{\pi} \int_{-\pi}^{\pi} \Phi(e^{i\theta}) e^{-ik\theta} \, d\theta = \frac{1}{\pi i} \oint_{\lvert z \rvert = 1} \Phi(z) \, z^{-k - 1} \, dz . $$
By Cauchy's theorem the integral does not change if the circle $\lvert z \rvert = 1$ is replaced by $\lvert z \rvert = s$ with $1 < s < \rho$. On that circle the integrand is at most $M s^{-k - 1}$ and the length is $2\pi s$, so $\lvert a_k \rvert \le 2M s^{-k}$. Let $s \to \rho$.
2. Part 1 shows that the series converges uniformly, and its sum is $f$, since $F$ is the sum of its Fourier series. As $\lvert T_k \rvert \le 1$, $\lVert f - f_n \rVert_\infty \le \sum_{k > n} 2M \rho^{-k} = 2M \rho^{-n}/(\rho - 1)$.
3. At the points $x_j = \cos(j\pi/n)$, for $k = 2mn \pm r$ with $0 \le r \le n$, $T_k(x_j) = \cos(k j\pi/n) = \cos(r j\pi/n) = T_r(x_j)$. So for $k > n$ the interpolant of $T_k$ is some $T_r$ with $r \le n$; this is aliasing. Interpolation is linear and the series converges at the nodes, so $p_n = f_n + \sum_{k > n} a_k T_{r(k)}$ and $f - p_n = \sum_{k > n} a_k (T_k - T_{r(k)})$. Each term is at most $2 \lvert a_k \rvert$, and part 1 gives the bound.
:::

The theorem explains the accent dots of @fig:bap-coefficients and the convergence of Chebyshev interpolation in @fig:itp-convergence. For Runge's function $M$ grows without bound as $\rho \to 1.2198$, but every smaller $\rho$ works, and the observed error of $p_n$ is close to $\rho^{-n}$: $2.26 \cdot 10^{-9}$ for $n = 100$ against $1.2198^{-100} = 2.35 \cdot 10^{-9}$. For an entire function such as $e^{x}$ every $\rho$ works, so the coefficients fall faster than any geometric sequence. A non-example: $\lvert x \rvert$ is not analytic at $0$, which lies inside every $E_\rho$, so the theorem does not apply, and the coefficients fall only algebraically.

::: pitfall pit:bap-complex-poles
Smoothness on the interval does not decide the rate. Runge's function and $1/(1 + x^2)$ are both analytic on the real line, but the poles $\pm i$ of the second give $\rho = 1 + \sqrt{2}$, so about $0.38$ digits per degree against $0.086$ for Runge's function. Look for the nearest singularity in the complex plane, measured by the ellipses $E_\rho$, not by the distance to the interval.
:::

::: check chk:bap-series
1. Find the Chebyshev coefficients of $x^3$ from $T_3 = 4x^3 - 3x$.
2. What is $\rho$ for $f(x) = 1/(x - 2)$ on $[-1, 1]$, and about how many digits does each extra degree give?
3. Use @prop:bap-bv-decay with $\nu = 0$ to bound the coefficients of $\operatorname{sign} x$, and compare with $\lvert x \rvert$.
:::
