---
title: Fourier coefficients
---

A1 defined the [[fourier-coefficient|Fourier coefficients]] of a vector with respect to an orthonormal system. For the system $e_n(\theta) = e^{i n \theta}$ of $L^2(\mathbb{T})$, the coefficient of $f$ is $\langle e_n, f \rangle$. The integral that defines it makes sense for every $f \in L^1(\mathbb{T})$, and this is the setting of the whole volume.

## Coefficients and series

::: definition def:fser-fourier-coefficient (Fourier coefficient)
Let $f \in L^1(\mathbb{T})$ and $n \in \mathbb{Z}$. The $n$-th Fourier coefficient of $f$ is
$$ \hat f(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta) e^{-i n \theta} \, d\theta . $$ {#eq:fser-coefficient}
:::

Since $|e^{-i n \theta}| = 1$, each coefficient is bounded by the norm:
$$ |\hat f(n)| \le \lVert f \rVert_1 \qquad (n \in \mathbb{Z}) . $$ {#eq:fser-coefficient-bound}
The map $f \mapsto \hat f(n)$ is linear, and by @eq:fser-shift the integral may run over any interval of length $2\pi$. For $f \in L^2(\mathbb{T})$, $\hat f(n) = \langle e_n, f \rangle$.

::: definition def:fser-fourier-series (Fourier series)
The **Fourier series** of $f \in L^1(\mathbb{T})$ is the formal series $\sum_{n \in \mathbb{Z}} \hat f(n) e^{i n \theta}$. We write
$$ f \sim \sum_{n \in \mathbb{Z}} \hat f(n) e^{i n \theta} . $$
:::

The series is formal: it is a list of coefficients, and it says nothing yet about convergence. To speak of convergence we sum symmetrically.

::: definition def:fser-partial-sum (Partial sum)
Let $f \in L^1(\mathbb{T})$ and $N \ge 0$. The **partial sum of the Fourier series** of $f$ of order $N$ is the trigonometric polynomial
$$ S_N f(\theta) = \sum_{n = -N}^{N} \hat f(n) e^{i n \theta} . $$ {#eq:fser-partial-sum}
The series converges at $\theta$ when $S_N f(\theta)$ converges as $N \to \infty$.
:::

By @thm:hilb-parseval and @thm:hilb-trig-complete, $S_N f \to f$ in $L^2(\mathbb{T})$ for each $f \in L^2(\mathbb{T})$, and $\lVert f \rVert_2^2 = \sum |\hat f(n)|^2$. For $f \in L^1(\mathbb{T})$ outside $L^2(\mathbb{T})$ these tools give nothing. Convergence at a point, uniformly or in $L^1$ is the subject of Chapters 2 to 4.

The real form of the series groups the terms for $n$ and $-n$. Put
$$ a_n = \hat f(n) + \hat f(-n) = \frac{1}{\pi} \int_{-\pi}^{\pi} f(\theta) \cos n \theta \, d\theta , \qquad b_n = i \big( \hat f(n) - \hat f(-n) \big) = \frac{1}{\pi} \int_{-\pi}^{\pi} f(\theta) \sin n \theta \, d\theta . $$ {#eq:fser-real-form}
Then $\hat f(\pm n) = (a_n \mp i b_n)/2$ for $n \ge 1$, and $\hat f(n) e^{i n \theta} + \hat f(-n) e^{-i n \theta} = a_n \cos n\theta + b_n \sin n\theta$. So
$$ S_N f(\theta) = \frac{a_0}{2} + \sum_{n = 1}^{N} \big( a_n \cos n \theta + b_n \sin n \theta \big) . $$
For a real $f$ the numbers $a_n$ and $b_n$ are real, and $\hat f(-n) = \overline{\hat f(n)}$.

::: example ex:fser-three-waves (The coefficients of the three waves)
For the square wave, $\hat f(0) = 0$, and for $n \ne 0$
$$ \hat f(n) = \frac{1}{2\pi} \Big( \int_0^{\pi} e^{-i n \theta} \, d\theta - \int_{-\pi}^{0} e^{-i n \theta} \, d\theta \Big) = \frac{1}{2\pi} \cdot \frac{2 \big( 1 - (-1)^n \big)}{i n} . $$
So $\hat f(n) = 2/(\pi i n)$ for odd $n$ and $0$ for even $n$, and $b_n = 4/(\pi n)$ for odd $n$. In particular $|\hat f(\pm 1)| = 2/\pi \approx 0.63662$.

The triangle wave $|\theta|$ is even, so $\hat f(n) = \frac{1}{\pi} \int_0^{\pi} \theta \cos n \theta \, d\theta$. This gives $\hat f(0) = \pi/2$, and an integration by parts (@thm:integration-by-parts) gives, for $n \ne 0$,
$$ \hat f(n) = \frac{1}{\pi} \Big[ \frac{\theta \sin n\theta}{n} + \frac{\cos n\theta}{n^2} \Big]_0^{\pi} = \frac{(-1)^n - 1}{\pi n^2} . $$
So $\hat f(n) = -2/(\pi n^2)$ for odd $n$ and $0$ for even $n \ne 0$, and $a_n = -4/(\pi n^2)$ for odd $n$.

For the sawtooth, N7 found $\hat f(0) = 0$ and $\hat f(n) = (-1)^n i / n$ (@sec:hilb-fourier). Then $b_n = i \cdot 2 (-1)^n i / n = 2 (-1)^{n+1} / n$. These three results are the series @eq:fser-three-waves.
:::

## Computing the coefficients

Take $M$ points $\theta_j = 2\pi j / M$, $j = 0, \dots, M - 1$, and replace the integral over $[0, 2\pi]$ by the trapezoid rule. For a periodic function the two end values of the rule agree, and the rule becomes the mean of the samples:
$$ c_n = \frac{1}{M} \sum_{j = 0}^{M - 1} f(\theta_j) e^{-i n \theta_j} . $$ {#eq:fser-trapezoid}
This is the discrete Fourier transform of A2. With its normalization, $X_k = \frac{1}{\sqrt M} \sum_j x_j e^{-2\pi i j k / M}$ (@alg:cip-dft), the sample vector $x_j = f(\theta_j)$ gives $c_n = X_n / \sqrt M$ and $c_{-n} = X_{M - n} / \sqrt M$ for $0 < n < M$.

::: algorithm alg:fser-coefficients (Fourier coefficients from samples)
1. input: a function $f$ on $\mathbb{T}$, the number $M$ of samples, the order $N < M/2$
2. for $j = 0, \dots, M - 1$:
3. | $x_j \leftarrow f(2\pi j / M)$
4. for $n = -N, \dots, N$:
5. | $c_n \leftarrow \frac{1}{M} \sum_{j} x_j e^{-2\pi i m / M}$, where $m = n j \bmod M$
6. return $c_{-N}, \dots, c_N$
:::

```go file=examples/N8/fseries/fseries.go region=coefficients
x := make([]float64, M)
for j := range x {
    x[j] = f(2 * math.Pi * float64(j) / float64(M))
}
c := make([]complex128, 2*N+1)
for n := -N; n <= N; n++ {
    var sum complex128
    for j := 0; j < M; j++ {
        // exp(-i n theta_j), with n j reduced modulo M
        m := ((n*j)%M + M) % M
        sum += complex(x[j], 0) * cmplx.Rect(1, -2*math.Pi*float64(m)/float64(M))
    }
    c[n+N] = sum / complex(float64(M), 0)
}
```

The rule is exact for a trigonometric polynomial $P = \sum_{|m| < M/2} p_m e_m$. Indeed $\frac{1}{M} \sum_j e^{i (m - n) \theta_j}$ is $1$ when $M$ divides $m - n$ and $0$ otherwise, as a finite geometric series shows. For $|m|, |n| < M/2$ the only such $m$ is $n$. For other functions the rule has an error. The test of the Go package computes the coefficients of the square wave with $M = 1024$ samples, with the value $0$ at the jumps, and finds $|c_1| = 0.63662$. @exr:fser-dft-square finds the error for $n \le 50$.

## The Poisson kernel

N5 introduced the [[poisson-kernel|Poisson kernel]] (@def:harm-poisson-kernel). For $0 \le r < 1$ it is
$$ P_r(\theta) = \sum_{n \in \mathbb{Z}} r^{|n|} e^{i n \theta} = \frac{1 - r^2}{1 - 2 r \cos \theta + r^2} , $$
by @eq:harm-kernel. The series gives its coefficients at once.

::: proposition prop:fser-poisson-coefficients (Coefficients of the Poisson kernel)
For $0 \le r < 1$ and $n \in \mathbb{Z}$, $\hat P_r(n) = r^{|n|}$. In particular $P_r > 0$ and $\frac{1}{2\pi} \int_{-\pi}^{\pi} P_r = 1$.
:::

::: proof
The terms of the series satisfy $|r^{|m|} e^{i m \theta}| \le r^{|m|}$, and $\sum_m r^{|m|} = (1 + r)/(1 - r)$ is finite. By the M-test (@thm:weierstrass-m-test), applied to the real and the imaginary parts, the series converges uniformly in $\theta$. So does the series for $P_r(\theta) e^{-i n \theta}$, and we may integrate term by term (@thm:uniform-limit-integral). By @eq:fser-orthogonality,
$$ \hat P_r(n) = \sum_{m \in \mathbb{Z}} r^{|m|} \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i (m - n) \theta} \, d\theta = r^{|n|} . $$
The case $n = 0$ is the mean. The closed form has the numerator $1 - r^2 > 0$ and the denominator $|1 - r e^{i\theta}|^2 > 0$.
:::

@fig:fser-poisson shows $P_r$ for three values of $r$. Its peak $P_r(0) = (1 + r)/(1 - r)$ grows as $r \to 1$, while its mean stays $1$ and its coefficients $r^{|n|}$ all tend to $1$.

::: figure fig:fser-poisson {fig=n8-fser-poisson width=0.95}
Left: the Poisson kernel $P_r$ on $[-\pi, \pi]$ for $r = 0.5$, $0.8$ and $0.95$, with the peaks $3$, $9$ and $39$ at $\theta = 0$. Each has the mean $1$. Right: its coefficients $r^{|n|}$ for $|n| \le 10$. As $r$ grows, the kernel concentrates at $0$ and the coefficients flatten towards $1$.
:::

## Symmetries

The coefficients turn the simple operations on functions into simple operations on sequences.

::: proposition prop:fser-symmetries (Translation, modulation, conjugation, reflection)
Let $f \in L^1(\mathbb{T})$, $a \in \mathbb{R}$ and $k \in \mathbb{Z}$. For all $n \in \mathbb{Z}$:

1. the translate $g(\theta) = f(\theta - a)$ has $\hat g(n) = e^{-i n a} \hat f(n)$;
2. the modulation $g(\theta) = e^{i k \theta} f(\theta)$ has $\hat g(n) = \hat f(n - k)$;
3. the conjugate $g = \overline{f}$ has $\hat g(n) = \overline{\hat f(-n)}$;
4. the reflection $g(\theta) = f(-\theta)$ has $\hat g(n) = \hat f(-n)$.
:::

::: proof
For 1, substitute $\theta = \varphi + a$ and use @eq:fser-shift: $\hat g(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\varphi) e^{-i n (\varphi + a)} \, d\varphi = e^{-i n a} \hat f(n)$. For 2, $e^{i k \theta} e^{-i n \theta} = e^{-i (n - k) \theta}$. For 3, take the conjugate of the integral for $\hat f(-n)$. For 4, substitute $\theta = -\varphi$, which maps $[-\pi, \pi]$ onto itself.
:::

So a translation keeps the sizes $|\hat f(n)|$ and turns the phases, and a modulation moves the coefficients along $\mathbb{Z}$. @fig:fser-modulation shows both for a Poisson kernel. Parts 3 and 4 give the familiar cases. A real $f$ has $\hat f(-n) = \overline{\hat f(n)}$. An even $f$ has $\hat f(-n) = \hat f(n)$, so $b_n = 0$ and its series is a cosine series. An odd $f$ has $\hat f(-n) = -\hat f(n)$, so $a_n = 0$ and its series is a sine series. The triangle wave is real and even, and its coefficients are real. The square wave and the sawtooth are real and odd, and their coefficients are imaginary.

::: figure fig:fser-modulation {fig=n8-fser-modulation width=0.95}
Left: $f = P_{0.6}$ and its translate $f(\theta - \pi/2)$. Right: the sizes of the coefficients for $|n| \le 8$. The function and its translate have the same sizes $0.6^{|n|}$ (filled dots). The modulation $e^{4 i \theta} f$ has the sizes $0.6^{|n - 4|}$ (hollow dots), the same values moved $4$ places to the right.
:::

::: check chk:fser-coefficients
1. Let $f \in L^1(\mathbb{T})$. Find the coefficients of $g(\theta) = f(\theta) \cos \theta$ in terms of those of $f$.
2. Find the coefficients of the function equal to $\theta$ on $(0, 2\pi)$, extended with the period $2\pi$. Compare with the sawtooth $(\pi - \theta)/2$ of A2 (@ex:cip-sawtooth).
3. Without computing, decide whether the coefficients of $\theta^2$ on $[-\pi, \pi]$ are real or imaginary, and whether $\hat f(-n) = \hat f(n)$.
:::
