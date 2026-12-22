---
title: Contour integrals
---

The integral of a function along a curve multiplies each value $f(z)$ by a small step $dz$ along the curve and adds. This section defines it, relates it to the line integrals of N2, and proves the estimate that most proofs of the chapter use.

## The definition

::: definition def:cint-contour-integral (Contour integral)
Let $\gamma \colon [a, b] \to \mathbb{C}$ be a piecewise smooth curve, and let $f$ be a continuous complex function on its trace $\gamma^*$. The **contour integral** of $f$ along $\gamma$ is
$$ \int_\gamma f(z) \, dz = \int_a^b f(\gamma(t)) \, \gamma'(t) \, dt . $$ {#eq:cint-contour-integral}
The integral of a complex function $g = g_1 + i g_2$ on $[a, b]$ is $\int_a^b g = \int_a^b g_1 + i \int_a^b g_2$. If $\gamma$ is smooth only on the pieces $[t_{j-1}, t_j]$, the right side is the sum of the integrals over the pieces. When $\gamma$ is closed, we also write $\oint_\gamma f(z) \, dz$.
:::

::: lean def:cint-contour-integral
:::

The integrand is continuous on each piece, so the integral exists. The fundamental theorem of calculus holds for complex functions on an interval, applied to both parts.

Write $f = u + iv$ and $\gamma = x + iy$. Then $f(\gamma) \gamma' = (u x' - v y') + i (v x' + u y')$, and so
$$ \int_\gamma f(z) \, dz = \int_\gamma (u \, dx - v \, dy) + i \int_\gamma (v \, dx + u \, dy) . $$ {#eq:cint-real-parts}
The two integrals on the right are line integrals of the vector fields $(u, -v)$ and $(v, u)$ (@def:line-integral-vector). The rule $dz = dx + i \, dy$ is a way to remember this formula.

::: proposition prop:cint-reparametrization (Rules of the contour integral)
Let $\gamma$, $\gamma_1$ and $\gamma_2$ be piecewise smooth curves, and let $f$ and $g$ be continuous on their traces.

1. The integral is linear: $\int_\gamma (\alpha f + \beta g) \, dz = \alpha \int_\gamma f \, dz + \beta \int_\gamma g \, dz$ for $\alpha, \beta \in \mathbb{C}$.
2. A reparametrization does not change the integral.
3. The reversed curve changes its sign: $\int_{-\gamma} f \, dz = -\int_\gamma f \, dz$.
4. If $\gamma_1$ ends where $\gamma_2$ starts, then $\int_{\gamma_1 + \gamma_2} f \, dz = \int_{\gamma_1} f \, dz + \int_{\gamma_2} f \, dz$.
:::

::: proof
Part 1 holds because the integral over $[a, b]$ is linear. Parts 2 and 3 follow from @eq:cint-real-parts and @thm:line-integral-reparametrization, or directly from the substitution $t = \varphi(s)$, with $\varphi(s) = a + b - s$ for part 3. Part 4 holds because the joined curve is $\gamma_1$ on one interval and a shift of $\gamma_2$ on the next one.
:::

::: lean prop:cint-reparametrization
:::

## Powers on circles

::: proposition prop:cint-circle-powers (Integrals of powers over circles)
Let $c \in \mathbb{C}$, $r > 0$ and $n \in \mathbb{Z}$. Then
$$ \oint_{C(c, r)} (z - c)^n \, dz = \begin{cases} 2\pi i , & n = -1 , \\ 0 , & n \ne -1 . \end{cases} $$ {#eq:cint-circle-powers}
:::

::: proof
On the circle $z = c + r e^{it}$, so $(z - c)^n = r^n e^{int}$ and $dz = i r e^{it} \, dt$. The integral is
$$ i r^{n+1} \int_0^{2\pi} e^{i(n+1)t} \, dt = i r^{n+1} \int_0^{2\pi} \big( \cos (n+1)t + i \sin (n+1)t \big) \, dt . $$
For $n = -1$ the integrand is $1$, and the integral is $2\pi i$. For $n \ne -1$ the cosine and the sine of $(n+1)t$ run over $|n+1|$ full periods, and both integrals are $0$.
:::

::: lean prop:cint-circle-powers
:::

The value does not depend on the radius. @fig:cint-circle-powers shows the result, and also the integral along the arc from $c + r$ to $c + r e^{it}$ as a point that moves with $t$.

::: figure fig:cint-circle-powers {fig=n5-cint-circle-powers width=0.85}
(a) The integrals of $z^n$ over the unit circle for $n = -3, \dots, 3$. Each real part is $0$, and the imaginary part is $2\pi \approx 6.283$ for $n = -1$ and $0$ otherwise. (b) The integral of $z^n$ along the arc of the unit circle from $1$ to $e^{it}$, as $t$ runs from $0$ to $2\pi$. For $n = 0, 1, 2$ it is $(e^{i(n+1)t} - 1)/(n + 1)$, which runs $n + 1$ times around a circle of radius $1/(n+1)$ and ends at $0$. For $n = -1$ it is $it$, which ends at $2\pi i$.
:::

::: example ex:cint-path-dependence (A closed curve with a nonzero integral)
Let $f(z) = \bar z$. On the unit circle $\bar z = e^{-it}$, so $\oint_{C(0,1)} \bar z \, dz = \int_0^{2\pi} e^{-it} \, i e^{it} \, dt = 2\pi i$. This closed curve gives a nonzero integral, although $\bar z$ is continuous everywhere.
:::

The function $\bar z$ has no complex derivative (@prop:hol-conjugate-nowhere), and the theorems of this chapter show that this is the reason.

## The estimate by length

::: lemma lem:cint-modulus-integral (The modulus of an integral)
Let $g \colon [a, b] \to \mathbb{C}$ be piecewise continuous. Then $\big| \int_a^b g(t) \, dt \big| \le \int_a^b |g(t)| \, dt$.
:::

::: proof
Let $I = \int_a^b g$. If $I = 0$ there is nothing to prove. Otherwise let $w = |I| / I$, a number with $|w| = 1$. Then
$$ |I| = w I = \int_a^b w g(t) \, dt = \int_a^b \operatorname{Re} \big( w g(t) \big) \, dt \le \int_a^b |w g(t)| \, dt = \int_a^b |g(t)| \, dt . $$
The third step holds because $wI$ is real, so the imaginary part of the integral is $0$.
:::

::: lean lem:cint-modulus-integral
:::

::: theorem thm:cint-estimate (The length estimate)
Let $\gamma$ be a piecewise smooth curve, and let $f$ be continuous on $\gamma^*$ with $|f(z)| \le M$ for all $z \in \gamma^*$. Then
$$ \Big| \int_\gamma f(z) \, dz \Big| \le M \, L(\gamma) . $$ {#eq:cint-estimate}
:::

::: proof
By @lem:cint-modulus-integral on each piece,
$$ \Big| \int_\gamma f(z) \, dz \Big| \le \int_a^b |f(\gamma(t))| \, |\gamma'(t)| \, dt \le M \int_a^b |\gamma'(t)| \, dt = M \, L(\gamma) . $$
:::

::: lean thm:cint-estimate
:::

We call @eq:cint-estimate the **length estimate**. The best choice of $M$ is the maximum of $|f|$ on the compact set $\gamma^*$, which exists by @thm:mcont-extreme-value.

::: example ex:cint-estimate (A large circle)
Let $R > 1$. On the circle $|z| = R$ we have $|z^2 + 1| \ge |z|^2 - 1 = R^2 - 1$. So
$$ \Big| \oint_{C(0, R)} \frac{dz}{z^2 + 1} \Big| \le \frac{2\pi R}{R^2 - 1} \to 0 \qquad (R \to \infty) . $$
The deformation theorem of @sec:cint-homotopy shows that this integral is the same for all $R > 1$. A constant that tends to $0$ is $0$, so the integral is $0$ for each $R > 1$.
:::

## Limits under the integral

::: proposition prop:cint-uniform-limit (Uniform limits)
Let $\gamma$ be a piecewise smooth curve, and let $f_n$ be continuous functions on $\gamma^*$ that converge uniformly on $\gamma^*$ to $f$. Then $\int_\gamma f_n \, dz \to \int_\gamma f \, dz$. If the series $\sum_n g_n$ of continuous functions converges uniformly on $\gamma^*$, then $\int_\gamma \sum_n g_n \, dz = \sum_n \int_\gamma g_n \, dz$.
:::

::: proof
The limit $f$ is continuous by @thm:nsp-uniform-limit. Let $M_n = \max_{\gamma^*} |f_n - f|$, which tends to $0$. By the length estimate, $|\int_\gamma f_n \, dz - \int_\gamma f \, dz| \le M_n L(\gamma) \to 0$. For the series, apply this to the partial sums.
:::

::: lean prop:cint-uniform-limit
:::

::: example ex:cint-coefficients (Coefficients of a power series)
Let $f(z) = \sum_{n \ge 0} a_n z^n$ have the radius of convergence $R$, and let $0 < r < R$. The series converges uniformly on the circle $|z| = r$ (@thm:cps-cauchy-hadamard). For $k \ge 0$ the series of $f(z)/z^{k+1} = \sum_n a_n z^{n - k - 1}$ converges uniformly there too. By @prop:cint-uniform-limit and @prop:cint-circle-powers, only the term $n = k$ survives:
$$ a_k = \frac{1}{2\pi i} \oint_{C(0, r)} \frac{f(z)}{z^{k+1}} \, dz . $$ {#eq:cint-coefficients}
:::

So the values of a power series on one circle determine all its coefficients. Chapter 4 extends this formula from power series to all holomorphic functions.

## Computing integrals over circles

On the circle $C(c, r)$, take $N$ equally spaced points $z_k = c + r \omega^k$ with $\omega = e^{2\pi i/N}$ and $k = 0, \dots, N - 1$. The trapezoid rule for the periodic integrand $f(c + re^{it}) \, i r e^{it}$ on $[0, 2\pi]$ gives
$$ T_N = \frac{2\pi i}{N} \sum_{k=0}^{N-1} f(z_k) (z_k - c) . $$ {#eq:cint-trapezoid}

::: algorithm alg:cint-trapezoid (Contour integrals over circles by the trapezoid rule)
1. given $f$, the centre $c$, the radius $r$ and the number $N$ of points
2. set $s = 0$
3. for $k = 0, 1, \dots, N - 1$
4. | set $w = r e^{2\pi i k/N}$ and add $f(c + w) \, w$ to $s$
5. return $T_N = 2\pi i s / N$
:::

The program follows the steps line by line.

```go file=examples/N5/contour/contour.go region=circle
var s complex128
for k := 0; k < n; k++ {
    w := cmplx.Rect(r, 2*math.Pi*float64(k)/float64(n))
    s += f(c+w) * w
}
return s * complex(0, 2*math.Pi/float64(n))
```

For $f(z) = (z - c)^m$ the sum @eq:cint-trapezoid is $\frac{2\pi i}{N} r^{m+1} \sum_k \omega^{k(m+1)}$. The sum of the powers of $\omega^{m+1}$ is $N$ when $N$ divides $m + 1$, and $0$ otherwise, as for the roots of unity of Chapter 1. Let $f(z) = \sum_{m \ge 0} a_m (z - c)^m$ on a disc of radius $\rho > r$. The exact integral is $0$, and the rule gives
$$ T_N = 2\pi i \sum_{j \ge 1} a_{jN - 1} \, r^{jN} . $$ {#eq:cint-trapezoid-error}
If $|a_m| \le K / \rho^m$ for all $m$, the error is at most $2\pi K \rho \, q^N / (1 - q^N)$ with $q = r/\rho < 1$. It falls geometrically with $N$.

For $f(z) = 1/(z - 2)$ on the unit circle, $a_m = -2^{-m-1}$, and @eq:cint-trapezoid-error gives $T_N = -2\pi i / (2^N - 1)$. The errors for $N = 10$, $20$ and $40$ are about $6.1 \cdot 10^{-3}$, $6.0 \cdot 10^{-6}$ and $5.7 \cdot 10^{-12}$. @exr:cint-trapezoid-compute asks for such runs.

::: check chk:cint-contour-integral
1. Compute $\int_{[0, 1 + i]} z^2 \, dz$ from the definition.
2. Bound $\big| \int_{[0, 1 + i]} e^{z^2} \, dz \big|$ by the length estimate, with $|e^{w}| = e^{\operatorname{Re} w}$.
3. Compute $\oint_{C(1, 2)} \frac{dz}{(z - 1)^3}$ and $\oint_{C(1, 2)} \frac{3}{z - 1} \, dz$.
:::
