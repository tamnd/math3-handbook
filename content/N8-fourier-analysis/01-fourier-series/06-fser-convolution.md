---
title: Convolution on the circle
---

N6 defined the convolution of two integrable functions on $\mathbb{R}^n$ (@def:fub-convolution). On the circle the same integral runs over one period, with the measure $d\varphi / 2\pi$. The coefficients turn it into a product, and this is the main tool of the next chapters.

::: definition def:fser-convolution (Convolution on the circle)
Let $f, g \in L^1(\mathbb{T})$. The **convolution on the circle** of $f$ and $g$ is
$$ (f * g)(\theta) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta - \varphi) \, g(\varphi) \, d\varphi $$ {#eq:fser-convolution}
at each $\theta$ where the integral converges absolutely.
:::

By @eq:fser-shift, $f * g$ has the period $2\pi$, and the integral may run over any interval of length $2\pi$. The value $(f * g)(\theta)$ is a mean of the values of $f$ near $\theta$, weighted by $g$: the point $\theta - \varphi$ is $\theta$ moved back by $\varphi$.

::: theorem thm:fser-convolution (Convolution on the circle)
Let $f, g, k \in L^1(\mathbb{T})$.

1. The integral @eq:fser-convolution converges absolutely for almost every $\theta$, and $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$.
2. $\widehat{f * g}(n) = \hat f(n) \, \hat g(n)$ for all $n \in \mathbb{Z}$.
3. $f * g = g * f$ and $(f * g) * k = f * (g * k)$ almost everywhere.
4. If $g \in L^\infty(\mathbb{T})$, then @eq:fser-convolution converges at every $\theta$, $f * g$ is continuous, and $\lVert f * g \rVert_\infty \le \lVert f \rVert_1 \lVert g \rVert_\infty$. If $g \in L^p(\mathbb{T})$ with $1 \le p \le \infty$, then $\lVert f * g \rVert_p \le \lVert f \rVert_1 \lVert g \rVert_p$.
:::

::: proof
We prove parts 1 and 2. @exr:fser-convolution-proof proves parts 3 and 4.

1. The function $(\theta, \varphi) \mapsto f(\theta - \varphi) g(\varphi)$ on $[-\pi, \pi]^2$ is measurable, as in the proof of @prop:fub-convolution-l1. By Tonelli's theorem (@thm:fub-tonelli) and @eq:fser-shift,
$$ \frac{1}{4\pi^2} \int_{-\pi}^{\pi} \int_{-\pi}^{\pi} |f(\theta - \varphi)| \, |g(\varphi)| \, d\theta \, d\varphi = \frac{1}{2\pi} \int_{-\pi}^{\pi} |g(\varphi)| \, \lVert f \rVert_1 \, d\varphi = \lVert f \rVert_1 \lVert g \rVert_1 . $$
In the other order, the left side is $\frac{1}{2\pi} \int \big( \frac{1}{2\pi} \int |f(\theta - \varphi)| |g(\varphi)| \, d\varphi \big) d\theta$. So the inner integral is finite for almost every $\theta$, and $|f * g|$ is at most the inner integral. This gives the bound.
2. Write $e^{-i n \theta} = e^{-i n (\theta - \varphi)} e^{-i n \varphi}$. By part 1 the function $f(\theta - \varphi) g(\varphi) e^{-i n \theta}$ is integrable on the square, so Fubini's theorem (@thm:fub-fubini) lets us integrate first in $\theta$:
$$ \widehat{f * g}(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} g(\varphi) e^{-i n \varphi} \Big( \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta - \varphi) e^{-i n (\theta - \varphi)} \, d\theta \Big) d\varphi = \hat g(n) \, \hat f(n) , $$
since the inner integral is $\hat f(n)$ by @eq:fser-shift.
:::

## Partial sums and kernels

The functions $e_m$ pick out one coefficient:
$$ (e_m * f)(\theta) = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i m (\theta - \varphi)} f(\varphi) \, d\varphi = \hat f(m) \, e^{i m \theta} . $$
Adding over $|m| \le N$ writes the partial sum @eq:fser-partial-sum as a convolution,
$$ S_N f = D_N * f , \qquad D_N(\theta) = \sum_{|n| \le N} e^{i n \theta} . $$ {#eq:fser-partial-sum-kernel}
The trigonometric polynomial $D_N$ is the Dirichlet kernel. Chapter 2 finds a closed form for it and studies the convergence of $S_N f$ through it.

In the same way, N5 defined the Poisson integral of $g$ on the circle as $P[g](r e^{i \theta}) = \frac{1}{2\pi} \int_0^{2\pi} P_r(\theta - t) g(t) \, dt$ (@def:harm-poisson-integral). This is $(P_r * g)(\theta)$. By part 2 and @prop:fser-poisson-coefficients, its coefficients are $r^{|n|} \hat g(n)$. So $P_r * g$ is the series of $g$ with the factors $r^{|n|}$ put in, and as $r \to 1$ these factors tend to $1$.

Neither kernel is an identity for the convolution, and no function is. If $u * f = f$ for all $f \in L^1(\mathbb{T})$, then $f = e_n$ gives $\hat u(n) = 1$ for all $n$, against the Riemann-Lebesgue lemma. What exists are families $(u_k)$ with $u_k * f \to f$, and Chapters 2 and 3 build them.

## Smoothing

A convolution is at least as smooth as its smoother factor. Let $0 < \delta < \pi$, and let the hat $h_\delta$ be $\frac{2\pi}{\delta} (1 - |\theta|/\delta)$ for $|\theta| < \delta$ and $0$ elsewhere on $[-\pi, \pi]$. It is continuous, $h_\delta \ge 0$, and its mean is $\hat h_\delta(0) = 1$. For $n \ne 0$,
$$ \hat h_\delta(n) = \frac{1}{\delta} \int_{-\delta}^{\delta} \Big( 1 - \frac{|\theta|}{\delta} \Big) \cos n\theta \, d\theta = \Big( \frac{\sin(n \delta / 2)}{n \delta / 2} \Big)^2 , $$ {#eq:fser-hat}
by an integration by parts. Then $f * h_\delta$ is a mean of the values of $f$ on $[\theta - \delta, \theta + \delta]$, with the most weight at $\theta$. Since $h_\delta$ is bounded, part 4 shows that it is continuous for every $f \in L^1(\mathbb{T})$. @fig:fser-convolution shows it for a step function.

::: figure fig:fser-convolution {fig=n8-fser-convolution width=0.95}
Left: the hat $h_\delta$ for $\delta = 0.5$, with the peak $2\pi/\delta \approx 12.57$ and the mean $1$. Right: the step $f = \mathbf{1}_{(-\pi/2, \pi/2)}$ and $f * h_\delta$. The convolution is $1$ on $[-\pi/2 + \delta, \pi/2 - \delta]$ and $0$ for $\pi/2 + \delta \le |\theta| \le \pi$. On each ramp it passes through $\frac12$ at the jump of $f$, and it is $\frac18$ at $\pi/2 + \delta/2$.
:::

The coefficients of $f * h_\delta$ are $\hat f(n) \hat h_\delta(n)$. By @eq:fser-hat they are at most $4 |\hat f(n)| / (n \delta)^2$, so the smoothing shows as faster decay. Section 1.7 uses $f * h_\delta$ to approximate $f$ in $L^1$ by continuous functions with the same zero coefficients.

## Computing a convolution

Sampling $f$ and $g$ at $\theta_j = 2\pi j / M$ and applying the trapezoid rule to @eq:fser-convolution gives the cyclic sum $\frac{1}{M} \sum_{k} f(\theta_{j - k}) g(\theta_k)$, with the index $j - k$ taken modulo $M$. The discrete transform turns this sum into a product, exactly as part 2 does for the integral.

::: algorithm alg:fser-convolution (Convolution by the discrete transform)
1. input: functions $f$ and $g$ on $\mathbb{T}$, the number $M$ of samples
2. for $j = 0, \dots, M - 1$:
3. | $x_j \leftarrow f(\theta_j)$, $y_j \leftarrow g(\theta_j)$, where $\theta_j = 2\pi j / M$
4. $a \leftarrow$ the coefficients @eq:fser-trapezoid of $x$, $b \leftarrow$ those of $y$, for $n = 0, \dots, M - 1$
5. for $n = 0, \dots, M - 1$: $a_n \leftarrow a_n b_n$
6. for $j = 0, \dots, M - 1$: $w_j \leftarrow \sum_{n} a_n e^{2\pi i j n / M}$
7. return $w_0, \dots, w_{M - 1}$, the approximations of $(f * g)(\theta_j)$
:::

```go file=examples/N8/fseries/fseries.go region=convolution
x := make([]complex128, M)
y := make([]complex128, M)
for j := 0; j < M; j++ {
    theta := 2 * math.Pi * float64(j) / float64(M)
    x[j], y[j] = complex(f(theta), 0), complex(g(theta), 0)
}
a, b := dft(x, false), dft(y, false)
for n := range a {
    a[n] *= b[n] // the coefficient of f * g is the product
}
h := dft(a, true)
out := make([]float64, M)
for j := range out {
    out[j] = real(h[j])
}
```

Steps 4 to 6 give $w_j = \frac{1}{M} \sum_k x_{j-k} y_k$, by the orthogonality of the discrete exponentials. The function `dft` of the package is the direct sum, with $M^2$ terms. A fast transform would give the $M$ values with about $M \log M$ operations, against $M^2$ for the direct cyclic sum. With $M = 1024$ samples, the test of the package recovers the values $1$ at $0$, about $\frac12$ at $\pi/2$ and about $\frac18$ at $\pi/2 + \delta/2$ of @fig:fser-convolution.

::: check chk:fser-convolution
1. Let $f$ be the square wave. Find $e_2 * f$ and $e_1 * f$.
2. Show that $S_N(S_M f) = S_{\min(N, M)} f$ for $f \in L^1(\mathbb{T})$.
3. Let $f$ be the square wave. Find the coefficients of $f * f$, and compare them with those of the triangle wave.
:::
