---
title: Uniqueness and absolute convergence
---

Two questions remain from Section 1.1. Do the coefficients determine the function? And when does the series converge to it? This section answers the first for all of $L^1(\mathbb{T})$, and the second when the coefficients are summable. Then it sums the series of the triangle wave and the cosine series that N3 left open.

## Uniqueness

::: theorem thm:fser-uniqueness (Uniqueness of coefficients)
Let $f \in L^1(\mathbb{T})$ with $\hat f(n) = 0$ for all $n \in \mathbb{Z}$. Then $f = 0$ almost everywhere. So two functions of $L^1(\mathbb{T})$ with the same coefficients are equal almost everywhere.
:::

::: proof
*Step 1: a continuous function.* Let $g$ be continuous on $\mathbb{T}$ with $\hat g(n) = 0$ for all $n$. Then $g \in L^2(\mathbb{T})$ and $\langle e_n, g \rangle = \hat g(n) = 0$ for all $n$. By @thm:hilb-trig-complete the system $(e_n)$ is complete, so $\lVert g \rVert_2 = 0$. A continuous function with $\int |g|^2 = 0$ is $0$ everywhere.

*Step 2: smoothing.* Let $0 < \delta < \pi$, and let $h_\delta$ be the hat of Section 1.6. By @thm:fser-convolution, $f * h_\delta$ is continuous, and its coefficients are $\hat f(n) \hat h_\delta(n) = 0$. By step 1, $f * h_\delta = 0$.

*Step 3: the limit.* Since $h_\delta \ge 0$ has the mean $1$ and vanishes for $\delta \le |\varphi| \le \pi$,
$$ (f * h_\delta)(\theta) - f(\theta) = \frac{1}{2\pi} \int_{-\delta}^{\delta} \big( f(\theta - \varphi) - f(\theta) \big) h_\delta(\varphi) \, d\varphi $$
for almost every $\theta$. Take absolute values, integrate in $\theta$, and change the order by Tonelli's theorem:
$$ \lVert f * h_\delta - f \rVert_1 \le \frac{1}{2\pi} \int_{-\delta}^{\delta} \lVert f(\cdot - \varphi) - f \rVert_1 \, h_\delta(\varphi) \, d\varphi \le \sup_{|\varphi| \le \delta} \lVert f(\cdot - \varphi) - f \rVert_1 . $$
By @lem:fser-translation the right side tends to $0$ as $\delta \to 0$. Since $f * h_\delta = 0$, the left side is $\lVert f \rVert_1$ for every $\delta$. So $\lVert f \rVert_1 = 0$.
:::

N7 proved the same statement in the real form, as the part "one to one" of @prop:omap-fourier-not-onto. That proof integrated $f$ once and used the Lebesgue differentiation theorem; the proof here smooths $f$ by a convolution instead. Steps 2 and 3 are the first use of the method of the next chapters: a family of kernels $h_\delta$ of mean $1$ that concentrate at $0$ gives $f * h_\delta \to f$.

## Absolute convergence

::: theorem thm:fser-absolute-convergence (Summable coefficients)
Let $f \in L^1(\mathbb{T})$ with $\sum_{n \in \mathbb{Z}} |\hat f(n)| < \infty$. Then $S_N f$ converges uniformly on $\mathbb{T}$ to a continuous function $g$, and $f = g$ almost everywhere. If $f$ is continuous, then $S_N f \to f$ uniformly.
:::

::: proof
The terms $\hat f(n) e^{i n \theta}$ have the bounds $|\hat f(n)|$, with a finite sum. By the M-test (@thm:weierstrass-m-test), applied to the real and the imaginary parts, $S_N f$ converges uniformly to a function $g$. It is continuous by @thm:nsp-uniform-limit. For fixed $m$, $S_N f(\theta) e^{-i m \theta} \to g(\theta) e^{-i m \theta}$ uniformly, so by @thm:uniform-limit-integral and @eq:fser-orthogonality
$$ \hat g(m) = \lim_{N \to \infty} \frac{1}{2\pi} \int_{-\pi}^{\pi} S_N f(\theta) e^{-i m \theta} \, d\theta = \hat f(m) . $$
By @thm:fser-uniqueness, $f = g$ almost everywhere. If $f$ is continuous, then $f - g$ is continuous and $0$ almost everywhere, so $f = g$ everywhere.
:::

With the decay of Section 1.4 this gives an explicit rate.

::: corollary cor:fser-c2-convergence (Convergence for a smooth function)
Let $f \in C^1(\mathbb{T})$ with $f'$ piecewise $C^1$. Then for $N \ge 1$
$$ \sup_{\theta} |f(\theta) - S_N f(\theta)| \le \frac{2 \lVert f'' \rVert_1}{N} . $$
:::

::: proof
By @prop:fser-decay with $k = 2$, $|\hat f(n)| \le \lVert f'' \rVert_1 / n^2$ for $n \ne 0$, so the coefficients are summable and $f = \sum \hat f(n) e_n$ uniformly. So $|f - S_N f| \le \sum_{|n| > N} |\hat f(n)| \le 2 \lVert f'' \rVert_1 \sum_{n > N} n^{-2}$. Since $n^{-2} < \int_{n-1}^{n} x^{-2} \, dx$, the last sum is less than $\int_N^\infty x^{-2} \, dx = 1/N$.
:::

::: remark rem:fser-c1-convergence
Less smoothness is enough. Let $f$ be continuous on $\mathbb{T}$ and piecewise $C^1$. By @prop:fser-derivative and Bessel's inequality, $\sum_n |n \hat f(n)|^2 = \sum_n |\widehat{f'}(n)|^2 \le \lVert f' \rVert_2^2$. By the Cauchy-Schwarz inequality,
$$ \sum_{n \ne 0} |\hat f(n)| = \sum_{n \ne 0} \frac{1}{|n|} \, |n \hat f(n)| \le \Big( \sum_{n \ne 0} \frac{1}{n^2} \Big)^{1/2} \lVert f' \rVert_2 < \infty . $$
So $S_N f \to f$ uniformly. A jump spoils this: by @thm:nsp-uniform-limit a uniform limit of trigonometric polynomials is continuous.
:::

## The triangle wave

The triangle wave is continuous and piecewise $C^1$, and its coefficients $\pi/2$ and $-2/(\pi n^2)$ for odd $n$ are summable. By @thm:fser-absolute-convergence its series converges to it uniformly:
$$ |\theta| = \frac{\pi}{2} - \frac{4}{\pi} \sum_{k \text{ odd}} \frac{\cos k \theta}{k^2} \qquad (|\theta| \le \pi) . $$ {#eq:fser-triangle-sum}

::: corollary cor:fser-odd-squares (Sums of inverse squares)
$$ \sum_{k \text{ odd}} \frac{1}{k^2} = \frac{\pi^2}{8} , \qquad \sum_{n = 1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6} . $$
:::

::: proof
Put $\theta = 0$ in @eq:fser-triangle-sum: $0 = \frac{\pi}{2} - \frac{4}{\pi} \sum_{k \text{ odd}} k^{-2}$. For the second sum, the even terms are $\sum_m (2m)^{-2} = \frac14 \sum_n n^{-2}$. So $\frac34 \sum_n n^{-2} = \pi^2/8$.
:::

N7 found the second sum from Parseval's identity for the sawtooth (@prop:hilb-basel). Here it comes from convergence at a point. The error of the partial sum is
$$ |\theta| - S_N(\theta) = -\frac{4}{\pi} \sum_{k \text{ odd}, \, k > N} \frac{\cos k\theta}{k^2} , $$
and its size is largest at $\theta = 0$ and $\theta = \pm \pi$, where all the cosines are $\pm 1$. So the sup error is $\frac{4}{\pi} \big( \frac{\pi^2}{8} - \sum_{k \text{ odd}, \, k \le N} k^{-2} \big)$. It is $\frac{\pi}{2} - \frac{4}{\pi} \approx 0.2976$ for $N = 1$, $0.1052$ for $N = 5$ and $0.0635$ for $N = 10$. @fig:fser-triangle shows the sums and their errors.

::: figure fig:fser-triangle {fig=n8-fser-triangle width=0.95}
Left: the triangle wave $|\theta|$ (black) and its partial sums $S_1$ (dashed), $S_5$ (dotted) and $S_{10}$ (solid). Right: the errors $|\theta| - S_N$ in the same styles. Each is largest in size at $0$ and at $\pm\pi$, with the sup errors $0.2976$, $0.1052$ and $0.0635$. Since the even coefficients are $0$, $S_{10} = S_9$.
:::

A partial sum is evaluated from the coefficients in one loop, pairing $n$ with $-n$.

::: algorithm alg:fser-partial-sum (A partial sum at a point)
1. input: the coefficients $c_n$ for $|n| \le N$, the order $N$, a point $\theta$
2. $s \leftarrow c_0$
3. for $n = 1, \dots, N$:
4. | $s \leftarrow s + c_n e^{i n \theta} + c_{-n} e^{-i n \theta}$
5. return $s$
:::

```go file=examples/N8/fseries/fseries.go region=partialsum
s := c(0)
for n := 1; n <= N; n++ {
    s += c(n)*cmplx.Rect(1, float64(n)*theta) + c(-n)*cmplx.Rect(1, -float64(n)*theta)
}
```

The test of the Go package evaluates $S_1$, $S_5$ and $S_{10}$ of the triangle wave on a grid and confirms the three sup errors.

## The cosine series

N3 proved that $\sum \cos(k x)/k^2$ converges uniformly on $[0, 2\pi]$, and promised its sum (@ex:nsp-cosine-series). Here it is.

::: proposition prop:fser-cosine-series (A series of cosines)
For $0 \le x \le 2\pi$,
$$ \sum_{k = 1}^{\infty} \frac{\cos k x}{k^2} = \frac{\pi^2}{6} - \frac{\pi x}{2} + \frac{x^2}{4} . $$ {#eq:fser-cosine-series}
:::

::: proof
Let $g(x) = \frac{\pi^2}{6} - \frac{\pi x}{2} + \frac{x^2}{4}$ on $[0, 2\pi]$. Then $g(0) = g(2\pi) = \pi^2/6$, so $g$ extends to a continuous function on $\mathbb{T}$. It is piecewise $C^1$, with $g'(x) = (x - \pi)/2$ on $(0, 2\pi)$. This is $-1$ times the sawtooth $(\pi - x)/2$ of A2, whose coefficients are $-i/(2n)$ for $n \ne 0$ and $0$ for $n = 0$ (@ex:cip-sawtooth). So $\widehat{g'}(n) = i/(2n)$, and by @prop:fser-derivative
$$ \hat g(n) = \frac{\widehat{g'}(n)}{i n} = \frac{1}{2 n^2} \qquad (n \ne 0) . $$
Also $2\pi \hat g(0) = \int_0^{2\pi} g = \frac{\pi^3}{3} - \pi^3 + \frac{2\pi^3}{3} = 0$. The coefficients are summable and $g$ is continuous, so by @thm:fser-absolute-convergence, for all $x$,
$$ g(x) = \sum_{n \ne 0} \frac{e^{i n x}}{2 n^2} = \sum_{k = 1}^{\infty} \frac{\cos k x}{k^2} . $$
:::

At $x = 0$ the formula gives $\sum 1/k^2 = \pi^2/6$ once more. At $x = \pi$ it gives $\sum (-1)^k / k^2 = \pi^2/6 - \pi^2/2 + \pi^2/4 = -\pi^2/12$. @fig:fser-cosine-series shows the closed form with the band of N3.

::: figure fig:fser-cosine-series {fig=n8-fser-cosine-series width=0.6}
The sum $\frac{\pi^2}{6} - \frac{\pi x}{2} + \frac{x^2}{4}$ of $\sum \cos(k x)/k^2$ on $[0, 2\pi]$ (solid), in the band of half width $t_2 = \pi^2/6 - \frac54 \approx 0.395$ of the M-test. The partial sum $s_2 = \cos x + \frac14 \cos 2x$ (dashed) stays in the band and touches its lower edge at $0$ and $2\pi$, where every cosine is $1$.
:::

::: check chk:fser-partial-sums
1. Use @eq:fser-cosine-series to find $\sum_{k \ge 1} (-1)^{k+1} / k^2$.
2. Explain why the coefficients of the square wave are not summable, in two ways: from their values, and from the jump.
3. Which of $\theta^2$ on $[-\pi, \pi]$, $|\sin \theta|$ and the sawtooth have summable coefficients?
:::
