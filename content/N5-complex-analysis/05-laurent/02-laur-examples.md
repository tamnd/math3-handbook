---
title: Computing Laurent series
---

The integrals @eq:laur-coefficients are rarely the best way to find a Laurent series. By @prop:laur-uniqueness each series that converges to $f$ on the annulus is the Laurent series. So we may build it from geometric series, from the exponential series and from products and quotients of known series.

## One function on three annuli

::: example ex:laur-three-annuli (Three series for one function)
Partial fractions give $f(z) = \frac{1}{z(z - 1)} = \frac{1}{z - 1} - \frac{1}{z}$. The function is holomorphic on $\mathbb{C} \setminus \{0, 1\}$.

1. On $0 < |z| < 1$ we have $\frac{1}{z - 1} = -\sum_{n \ge 0} z^n$, so
$$ f(z) = -\frac{1}{z} - 1 - z - z^2 - \cdots . $$
2. On $|z| > 1$ we have $\frac{1}{z - 1} = \frac{1}{z} \cdot \frac{1}{1 - 1/z} = \sum_{n \ge 1} z^{-n}$. The term $z^{-1}$ cancels, and
$$ f(z) = \frac{1}{z^2} + \frac{1}{z^3} + \frac{1}{z^4} + \cdots . $$
3. On $0 < |z - 1| < 1$ put $u = z - 1$. Then $\frac{1}{z} = \frac{1}{1 + u} = \sum_{n \ge 0} (-1)^n u^n$, and
$$ f(z) = \frac{1}{z - 1} - 1 + (z - 1) - (z - 1)^2 + \cdots . $$
:::

The three series are the Laurent series of $f$ on the three rings of @fig:laur-opening. The first has one negative power, the second has only negative powers, and the third has one negative power again. The negative powers record what happens at the points inside the inner circle: the point $0$ in the first case, both points $0$ and $1$ in the second, and the point $1$ in the third.

## Series from the exponential

::: example ex:laur-exp-inverse (The function $e^{1/z}$)
Put $w = 1/z$ in the exponential series. For all $z \ne 0$,
$$ e^{1/z} = \sum_{n = 0}^{\infty} \frac{1}{n! \, z^n} = 1 + \frac{1}{z} + \frac{1}{2 z^2} + \frac{1}{6 z^3} + \cdots . $$
This is the Laurent series on the annulus $A(0; 0, \infty)$. It has infinitely many negative powers. @sec:laur-essential shows how strangely $e^{1/z}$ behaves near $0$ as a result.
:::

::: example ex:laur-product (A product of series)
On $0 < |z| < \infty$, the series of $e^z$ divided by $z^3$ gives
$$ \frac{e^z}{z^3} = \frac{1}{z^3} + \frac{1}{z^2} + \frac{1}{2z} + \frac16 + \frac{z}{24} + \cdots . $$
The coefficient $c_{-1} = 1/2$ is also $\frac{1}{2\pi i} \oint_{C(0, 1)} e^z z^{-3} \, dz$, by @eq:laur-coefficients with $n = -1$. So the series computes this integral without a parametrization. Chapter 6 builds a method on this idea.
:::

## The Bernoulli numbers

The function $g(z) = (e^z - 1)/z$ is the sum of the series $\sum_{n \ge 0} z^n/(n + 1)!$ for $z \ne 0$. We give it the value $g(0) = 1$, the value of the series at $0$, so $g$ is entire. Its zeros are the zeros of $e^z - 1$ other than $0$, the points $2\pi i k$ with $k \ne 0$ (@thm:cps-exp-periodic). So $1/g(z) = z/(e^z - 1)$ is holomorphic on the disc $D(0, 2\pi)$, and @thm:cif-analytic gives its Taylor series there. The coefficients are the Bernoulli numbers $B_n$:
$$ \frac{z}{e^z - 1} = \sum_{n = 0}^{\infty} \frac{B_n}{n!} \, z^n \quad (|z| < 2\pi) . $$ {#eq:laur-bernoulli}

::: proposition prop:laur-bernoulli (The Bernoulli numbers)
1. The series @eq:laur-bernoulli has the radius of convergence $2\pi$.
2. $B_0 = 1$, and $\sum_{k = 0}^{n} \binom{n + 1}{k} B_k = 0$ for each $n \ge 1$.
3. $B_1 = -\frac12$, and $B_n = 0$ for each odd $n \ge 3$.
4. For $0 < |z| < \pi$, with $\cot z = \cos z / \sin z$,
$$ \cot z = \sum_{k = 0}^{\infty} \frac{(-4)^k B_{2k}}{(2k)!} \, z^{2k - 1} = \frac{1}{z} - \frac{z}{3} - \frac{z^3}{45} - \cdots . $$ {#eq:laur-cot}
:::

::: proof
1. The radius is at least $2\pi$. If it were larger, the sum would be continuous at $2\pi i$, so bounded near it. But $|z/(e^z - 1)| \to \infty$ as $z \to 2\pi i$.

2. Multiply @eq:laur-bernoulli by $g(z)$. The product of the two series is $1$, by the Cauchy product of N1 (@thm:cauchy-product). The coefficient of $z^n$ for $n \ge 1$ gives
$$ \sum_{k = 0}^{n} \frac{B_k}{k!} \cdot \frac{1}{(n + 1 - k)!} = 0 . $$
Multiply by $(n + 1)!$. The constant term gives $B_0 = 1$.

3. Part 2 with $n = 1$ gives $B_0 + 2B_1 = 0$, so $B_1 = -\frac12$. Then
$$ \frac{z}{e^z - 1} + \frac{z}{2} = \frac{z}{2} \cdot \frac{e^z + 1}{e^z - 1} . $$
Replace $z$ by $-z$ and multiply the top and the bottom of the fraction by $-e^z$. The right side does not change, so it is an even function. Its series has no odd powers, and its coefficients are those of @eq:laur-bernoulli except at $n = 1$. So $B_n = 0$ for odd $n \ge 3$.

4. Put $z = 2iw$ in the even function of part 3. Since $e^{2iw} + 1 = 2 e^{iw} \cos w$ and $e^{2iw} - 1 = 2i e^{iw} \sin w$ (@eq:cps-sin-cos-exp), it becomes $iw \cos w / (i \sin w) = w \cot w$. Its series is $\sum_k B_{2k} (2iw)^{2k}/(2k)!$, for $|2iw| < 2\pi$, that is $|w| < \pi$. Divide by $w$.
:::

::: lean prop:laur-bernoulli
:::

Part 2 computes the numbers one by one. With $n = 2$ it gives $1 - \frac32 + 3B_2 = 0$, so $B_2 = \frac16$. With $n = 4$ it gives $B_4 = -\frac{1}{30}$, and then $B_6 = \frac{1}{42}$. The Laurent series @eq:laur-cot of $\cot z$ on the punctured disc $0 < |z| < \pi$ follows. In number theory the same numbers give the sums $1^m + 2^m + \dots + N^m$, and Chapter 12 finds the sums $\sum 1/n^{2k}$ from them.

## Coefficients from values on a circle

The integrals @eq:laur-coefficients can also be computed. Put $\zeta = a + \rho e^{it}$, so that
$$ c_n = \frac{1}{2\pi \rho^n} \int_0^{2\pi} f(a + \rho e^{it}) \, e^{-int} \, dt . $$
This is the formula of Chapter 4 for Taylor coefficients, now for all $n \in \mathbb{Z}$. The trapezoid rule with $N$ points and $\omega = e^{2\pi i/N}$ replaces it by a finite sum.

::: algorithm alg:laur-coefficients (Laurent coefficients from values on a circle)
Input: a function $f$ holomorphic on $A(a; r, R)$, a radius $\rho$ with $r < \rho < R$, the count $N$ of points and a bound $m$ with $2m < N$.

1. For $k = 0, \dots, N - 1$, compute $v_k = f(a + \rho \omega^k)$.
2. For $n = -m, \dots, m$, compute $\tilde c_n = \frac{1}{N \rho^n} \sum_k v_k \omega^{-kn}$.
3. Return $\tilde c_{-m}, \dots, \tilde c_m$.
:::

The Go function below does steps 1 and 2. It reduces the exponent $-jk$ modulo $N$ before it computes the power of $\omega$.

```go file=examples/N5/laurent/laurent.go region=coefficients
vals := make([]complex128, n)
for k := 0; k < n; k++ {
    vals[k] = f(a + cmplx.Rect(rho, 2*math.Pi*float64(k)/float64(n)))
}
c := make([]complex128, 2*m+1)
for j := -m; j <= m; j++ {
    var s complex128
    for k := 0; k < n; k++ {
        e := ((-j*k)%n + n) % n // the exponent -jk reduced modulo N
        s += vals[k] * cmplx.Rect(1, 2*math.Pi*float64(e)/float64(n))
    }
    c[j+m] = s / complex(float64(n)*math.Pow(rho, float64(j)), 0)
}
```

The error has the same form as in Chapter 4 (@prop:cif-trapezoid-error). Put the Laurent series into the sum. The powers $\omega^{kj}$ add up to $N$ when $N$ divides $j$ and to $0$ otherwise. So
$$ \tilde c_n = \sum_{l \in \mathbb{Z}} c_{n + lN} \, \rho^{lN} = c_n + c_{n + N} \rho^N + c_{n - N} \rho^{-N} + \cdots . $$ {#eq:laur-aliasing}
Choose $\rho_1 < \rho < \rho_2$ in the annulus. By @eq:laur-estimate, $|c_{n + lN} \rho^{lN}| \le M(\rho_2) \rho_2^{-n} (\rho/\rho_2)^{lN}$ for $l \ge 1$, and a similar bound with $\rho_1/\rho$ holds for $l \le -1$. So the error falls geometrically in $N$, and the best circle lies near the middle of the annulus, measured by the ratios of the radii.

::: example ex:laur-coefficients-numeric (A test of the algorithm)
For $f(z) = 1/(z(z - 1))$ the program, with $N = 64$, gives on the circle $|z| = 0.5$ the coefficients $\tilde c_{-1} = \tilde c_0 = \tilde c_1 = -1$ and $\tilde c_{-2} = 0$, with errors below $10^{-15}$. On the circle $|z| = 2$ it gives $\tilde c_{-2} = \tilde c_{-3} = 1$ and $\tilde c_{-1} = \tilde c_0 = 0$. On $|z - 1| = 0.5$ it gives $\tilde c_{-1} = 1$, $\tilde c_0 = -1$ and $\tilde c_1 = 1$. These are the coefficients of @ex:laur-three-annuli. The aliasing errors of @eq:laur-aliasing are near $2^{-64}$, so rounding errors are larger.
:::

::: check chk:laur-examples
1. Find the Laurent series of $1/(z(z - 1))$ on $|z - 1| > 1$.
2. Find the first three terms of the Laurent series of $1/\sin^2 z$ on $0 < |z| < \pi$, from the series of $\sin z$.
3. Find $\frac{1}{2\pi i} \oint_{C(0, 1)} z^2 e^{1/z} \, dz$ from @ex:laur-exp-inverse.
:::
