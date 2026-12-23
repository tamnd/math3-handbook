---
title: Computing with the formula
---

The formula @eq:cif-coefficients turns derivatives into integrals. Derivatives are hard to compute from values, since a difference quotient divides a small difference by a small step. An integral over a circle averages values and does not lose digits in this way. This section computes Taylor coefficients from values of $f$ on a circle and finds the error.

## The discrete formula

Put $\zeta = a + r e^{it}$ in @eq:cif-coefficients. Then $d\zeta = i r e^{it} \, dt$, and
$$ a_n = \frac{1}{2\pi r^n} \int_0^{2\pi} f(a + r e^{it}) \, e^{-int} \, dt . $$
The integrand is periodic, and Chapter 3 showed that the trapezoid rule @eq:cint-trapezoid is the natural rule for such integrals. With $N$ equal steps and $\omega = e^{2\pi i/N}$, it gives
$$ \tilde a_n = \frac{1}{N r^n} \sum_{k = 0}^{N - 1} f(a + r \omega^k) \, \omega^{-kn} \quad (0 \le n < N) . $$ {#eq:cif-discrete}
The sum is a discrete Fourier transform of the $N$ values $f(a + r\omega^k)$. It gives all $N$ coefficients at once.

::: algorithm alg:cif-coefficients (Taylor coefficients from values on a circle)
Input: a function $f$, a centre $a$, a radius $r > 0$, the count $N$ of points and an index $m < N$.

1. For $k = 0, \dots, N - 1$, compute $v_k = f(a + r \omega^k)$.
2. For $n = 0, \dots, m$, compute $\tilde a_n = \frac{1}{N r^n} \sum_k v_k \omega^{-kn}$.
3. Return $\tilde a_0, \dots, \tilde a_m$. The derivative $f^{(n)}(a)$ is approximately $n! \, \tilde a_n$.
:::

The Go function below does step 1 and step 2. It reduces the exponent $jk$ modulo $N$ before it computes $\omega^{-jk}$, so the angles stay small.

```go file=examples/N5/cauchy/cauchy.go region=coefficients
vals := make([]complex128, n)
for k := 0; k < n; k++ {
    vals[k] = f(c + complex(r, 0)*cmplx.Rect(1, 2*math.Pi*float64(k)/float64(n)))
}
a := make([]complex128, m+1)
for j := 0; j <= m; j++ {
    var s complex128
    for k := 0; k < n; k++ {
        s += vals[k] * cmplx.Rect(1, -2*math.Pi*float64(j*k%n)/float64(n))
    }
    a[j] = s / complex(float64(n)*math.Pow(r, float64(j)), 0)
}
```

The direct sums take about $N (m + 1)$ operations. A fast Fourier transform takes about $N \log N$ operations for all $N$ coefficients, but for small $N$ the direct sums are enough.

## The aliasing error

The error of @eq:cif-discrete has an exact form. The coefficient $a_n$ shares the $N$ sample points with the coefficients $a_{n + N}, a_{n + 2N}, \dots$, and the sum cannot tell them apart. This is called [aliasing]{.idx}.

::: proposition prop:cif-trapezoid-error (Error of the discrete formula) {lean="none: needs the exchange of a power series with the sums over the roots of unity; the proof is long"}
Let $f$ be holomorphic on $D(a, R)$, let $0 < r < \rho < R$, and let $M = \max_{C(a, \rho)} |f|$. Let $f(z) = \sum_m a_m (z - a)^m$. Then for $0 \le n < N$,
$$ \tilde a_n = \sum_{j = 0}^{\infty} a_{n + jN} \, r^{jN}, \qquad |\tilde a_n - a_n| \le \frac{M}{\rho^n} \, \frac{q^N}{1 - q^N}, \quad q = \frac{r}{\rho} . $$ {#eq:cif-aliasing}
:::

::: proof
By @thm:cif-analytic, $f(a + r\omega^k) = \sum_m a_m r^m \omega^{km}$, and the series converges absolutely. Put it into @eq:cif-discrete and change the order of the finite sum and the series:
$$ \tilde a_n = \frac{1}{r^n} \sum_{m = 0}^{\infty} a_m r^m \cdot \frac{1}{N} \sum_{k = 0}^{N - 1} \omega^{k(m - n)} . $$
If $N$ divides $m - n$, each term of the inner mean is $1$, so the mean is $1$. Otherwise $w = \omega^{m - n} \ne 1$ and $w^N = 1$, so the geometric sum $\sum_k w^k = (w^N - 1)/(w - 1)$ is $0$. With $m \ge 0$ and $0 \le n < N$, the numbers $m$ with $N \mid m - n$ are $m = n + jN$ for $j \ge 0$. This gives the first formula. By @thm:cif-estimates, $|a_{n + jN}| \le M \rho^{-n - jN}$, so
$$ |\tilde a_n - a_n| \le \sum_{j = 1}^{\infty} M \rho^{-n} \Big( \frac{r}{\rho} \Big)^{jN} = \frac{M}{\rho^n} \, \frac{q^N}{1 - q^N} . $$
:::

So the error falls geometrically in $N$, with the ratio $q = r/\rho$, where $\rho$ can be any radius below the radius of convergence. For $f(z) = 1/(1 - z)$ and $a = 0$, each $a_m$ is $1$, and the first formula of @eq:cif-aliasing gives $\tilde a_n = 1/(1 - r^N)$ exactly. With $r = 0.5$ and $N = 16$, the error is about $1.5 \cdot 10^{-5}$.

::: example ex:cif-trapezoid (A function with two poles)
Let $f(z) = e^z/(1 + z^2)$. It is holomorphic on the unit disc and has poles at $\pm i$, so the radius of convergence at $0$ is $1$. The coefficients satisfy $a_n + a_{n-2} = 1/n!$, from $(1 + z^2) f(z) = e^z$, and they begin
$$ 1, \quad 1, \quad -\tfrac12, \quad -\tfrac56, \quad \tfrac{13}{24}, \quad \tfrac{101}{120}, \quad -\tfrac{389}{720} . $$
The Go program with $r = 0.5$ gives the error $2.1 \cdot 10^{-3}$ in $a_2$ for $N = 8$, then $8.2 \cdot 10^{-6}$ for $N = 16$ and $1.3 \cdot 10^{-10}$ for $N = 32$. Each doubling of $N$ squares the factor $q^N$, as @eq:cif-aliasing predicts with $q$ near $r$. With $r = 0.8$, the error for $N = 64$ is still $3.4 \cdot 10^{-7}$. @fig:cif-trapezoid-error shows the two cases.
:::

::: figure fig:cif-trapezoid-error {fig=n5-cif-trapezoid-error width=0.7}
The error $e_N$ of the coefficient $a_2$ of $e^z/(1 + z^2)$, computed from $N$ values on the circle $|z| = r$, for $r = 0.5$ and $r = 0.8$. The dashed lines have the slope $\log_{10} r$, the rate of $r^N$ from @eq:cif-aliasing with $\rho$ near $1$. For $r = 0.5$ the error stops near $10^{-16}$, the size of the rounding error.
:::

## The rounding error

The discrete formula also has a second error. Each value $f(a + r\omega^k)$ has a rounding error of about $\varepsilon \max_{C(a, r)} |f|$, with $\varepsilon \approx 1.1 \cdot 10^{-16}$ in double precision. The sum in @eq:cif-discrete is a mean, so it does not make this error larger, but the factor $1/r^n$ does. The rounding error in $\tilde a_n$ is thus about
$$ \frac{\varepsilon}{r^n} \max_{C(a, r)} |f| . $$ {#eq:cif-rounding}
This is the Cauchy estimate @eq:cif-estimates with $\varepsilon$ in place of $1$. A small radius makes the aliasing error small but the rounding error large, and a large radius does the opposite.

::: example ex:cif-best-radius (The best radius for $e^z$)
Let $f = \exp$, $a = 0$, $n = 20$ and $N = 64$, so that $a_{20} = 1/20! \approx 4.1 \cdot 10^{-19}$. The relative rounding error from @eq:cif-rounding is $\varepsilon \, e^r \, 20!/r^{20}$. Its logarithm $r - 20 \ln r$ has its minimum at $r = 20$, where Stirling's formula gives $e^{20} \, 20!/20^{20} \approx \sqrt{40\pi} \approx 11$. The Go program finds these relative errors:

| $r$ | $0.1$ | $1$ | $5$ | $10$ | $20$ | $40$ |
|---|---|---|---|---|---|---|
| error | $7.8 \cdot 10^{21}$ | $1.5 \cdot 10^{2}$ | $9.1 \cdot 10^{-11}$ | $4.3 \cdot 10^{-14}$ | $2.5 \cdot 10^{-15}$ | $2.5 \cdot 10^{-6}$ |

For $r = 0.1$ the result is pure noise. Near $r = 20$ the error is close to $11 \varepsilon$. For $r = 40$ the aliasing term $a_{84} r^{64}$ of @eq:cif-aliasing is back, and $40^{64} \, 20!/84! \approx 2.5 \cdot 10^{-6}$.
:::

So the best radius for the $n$-th coefficient is near the radius where $|f|$ on the circle and $r^n$ grow at the same rate. For an entire function this radius grows with $n$. For a function with a finite radius of convergence $R$, the error stays near $\varepsilon \max |f| / r^n$ for $r$ close to $R$, and high coefficients lose digits when $R < 1$. A rescaled variable $z = R w$ moves the problem to the unit disc.

::: pitfall
The Cauchy formula does not make numerical differentiation free. The radius must lie inside the disc where $f$ is holomorphic, and $N$ must be larger than the highest coefficient you want. The Go function returns an error for $m \ge N$, since the sum @eq:cif-discrete gives only $N$ distinct coefficients.
:::

::: check chk:cif-computing
1. Compute $\tilde a_0$ and $\tilde a_1$ from @eq:cif-discrete for $f(z) = z^2$, $a = 0$, $r = 1$ and $N = 2$. Which coefficient does $a_2$ alias with?
2. For $f(z) = 1/(2 - z)$, $a = 0$ and $r = 1$, how large must $N$ be for an error below $10^{-10}$ in $a_0$?
3. Why is the radius $r = 0.1$ a bad choice for $a_{20}$ of $e^z$, though @eq:cif-aliasing gives a tiny aliasing error?
:::
