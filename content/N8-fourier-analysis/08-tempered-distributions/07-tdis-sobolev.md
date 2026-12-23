---
title: Sobolev spaces on $\mathbb{R}^n$
---

By @prop:tdis-rules a derivative of $T$ multiplies $\hat T$ by a power of $\xi$. So $T$ and its derivatives up to order $m$ lie in $L^2$ when $(1 + |\xi|^2)^{m/2} \hat T$ is square integrable. This has a meaning for every real $m$.

::: definition def:tdis-sobolev (Sobolev space)
Let $s \in \mathbb{R}$. The **Sobolev space** $H^s(\mathbb{R}^n)$ is the set of the $T \in \mathcal{S}'(\mathbb{R}^n)$ for which $\hat T$ is a measurable function with
$$ \lVert T \rVert_{H^s}^2 = \int_{\mathbb{R}^n} (1 + |\xi|^2)^s \, |\hat T(\xi)|^2 \, d\xi < \infty . $$ {#eq:tdis-sobolev}
:::

::: lean def:tdis-sobolev
:::

By @thm:tdis-l2-restriction, $H^0(\mathbb{R}^n) = L^2(\mathbb{R}^n)$ with the same norm. The weight grows with $s$, so $H^t \subset H^s$ for $t > s$ (@fig:tdis-sobolev). For $s \ge 0$ the elements are functions in $L^2$. For $s < 0$ they need not be functions, but their transforms always are. The definition is that of $H^s(\mathbb{T})$ (@def:ltwo-sobolev), with the integral over the frequencies $\xi \in \mathbb{R}^n$ in place of the sum over $n \in \mathbb{Z}$, and with negative $s$ allowed.

The multiplier $(1 + |\xi|^2)^{s/2}$ is of temperate growth. So $J_s T$, the inverse transform of $(1 + |\xi|^2)^{s/2} \hat T$, is defined for each $T \in \mathcal{S}'(\mathbb{R}^n)$, and $J_s$ is a bijection of $\mathcal{S}'(\mathbb{R}^n)$ with the inverse $J_{-s}$. The operators $J_{-s}$ with $s > 0$ are the Bessel potentials. By definition $J_s$ maps $H^s(\mathbb{R}^n)$ onto $L^2(\mathbb{R}^n)$ and keeps the norm. So $H^s(\mathbb{R}^n)$ is a Hilbert space.

::: figure fig:tdis-sobolev {fig=n8-tdis-sobolev width=0.85}
The weights $(1 + \xi^2)^s$ on $[-2, 2]$ for $s = -1, 0, 1, 2$. At $\xi = 1$ they are $\frac12, 1, 2, 4$.
:::

::: proposition prop:tdis-sobolev-integer (Integer order) {lean="none: Mathlib has Sobolev spaces by the Bessel potential and the derivatives of Sobolev functions, but not the characterization of integer order by derivatives in L2"}
Let $m \ge 0$ be an integer and $T \in \mathcal{S}'(\mathbb{R}^n)$. Then $T \in H^m(\mathbb{R}^n)$ if and only if $\partial^\beta T \in L^2(\mathbb{R}^n)$ for all $|\beta| \le m$.
:::

::: proof
By @thm:tdis-l2-restriction and @prop:tdis-rules, $\partial^\beta T \in L^2$ exactly when $(2\pi \xi)^\beta \hat T \in L^2$. The polynomial $\sum_{|\beta| \le m} (2\pi \xi)^{2\beta}$ contains the terms $1$ and $(2\pi \xi_j)^{2m}$, so it lies between $c (1 + |\xi|^2)^m$ and $C (1 + |\xi|^2)^m$ with constants $c, C > 0$.
:::

::: proposition prop:tdis-delta-sobolev (The delta) {lean="none: Mathlib has no computation of the Sobolev order of the delta"}
Let $a \in \mathbb{R}^n$. Then $\delta_a \in H^s(\mathbb{R}^n)$ if and only if $s < -\frac n2$.
:::

::: proof
$|\hat \delta_a| = |e^{-2\pi i a \cdot \xi}| = 1$. In polar coordinates (@thm:cvar-polar) $\int (1 + |\xi|^2)^s \, d\xi$ is a constant times $\int_0^\infty (1 + r^2)^s r^{n-1} \, dr$. For $r \ge 1$ the integrand lies between two multiples of $r^{2s + n - 1}$. So the integral is finite exactly when $2s + n < 0$.
:::

The box $\mathbf{1}_{[-1/2, 1/2]}$ on $\mathbb{R}$ has $|\hat f(\xi)|^2 = \big( \frac{\sin \pi \xi}{\pi \xi} \big)^2$, so it lies in $H^s(\mathbb{R})$ exactly for $s < \frac12$. This is the threshold of the square wave in Section 3.4. Its derivative $\delta_{-1/2} - \delta_{1/2}$ lies in $H^{s-1}$, one order lower.

::: theorem thm:tdis-sobolev-embedding (Sobolev embedding) {lean="none: Mathlib proves that the transform of a Sobolev function of order s greater than n/2 is in L1, but not that the function is of class Ck with these bounds"}
Let $s > \frac n2 + k$ with an integer $k \ge 0$, and let $T \in H^s(\mathbb{R}^n)$. Then $T$ is a function $f$ that is $k$ times continuously differentiable. For $|\beta| \le k$, $\partial^\beta f(x) \to 0$ as $|x| \to \infty$, and
$$ \sup_x |\partial^\beta f(x)| \le C \lVert f \rVert_{H^s} , \qquad C^2 = (2\pi)^{2|\beta|} \int_{\mathbb{R}^n} (1 + |\xi|^2)^{|\beta| - s} \, d\xi < \infty . $$ {#eq:tdis-embedding}
:::

::: proof
Let $|\beta| \le k$. By the Cauchy-Schwarz inequality,
$$ \int |(2\pi \xi)^\beta \hat T(\xi)| \, d\xi \le (2\pi)^{|\beta|} \int (1 + |\xi|^2)^{\frac{|\beta| - s}{2}} \, (1 + |\xi|^2)^{\frac s2} |\hat T(\xi)| \, d\xi \le C \lVert T \rVert_{H^s} . $$
Since $2(|\beta| - s) + n < 0$, $C$ is finite, as in the last proof. For $\beta = 0$ this says $\hat T \in L^1(\mathbb{R}^n)$. By @thm:tdis-isomorphism, $T$ is the inverse transform of $\hat T$, which is the function
$$ f(x) = \int \hat T(\xi) \, e^{2\pi i x \cdot \xi} \, d\xi . $$
It is continuous and tends to $0$ at infinity, by the Riemann-Lebesgue lemma (@thm:ftr-riemann-lebesgue). Since $(2\pi \xi)^\beta \hat T$ is integrable for $|\beta| \le k$, we may differentiate under the integral sign (@thm:mct-parameter-derivative). So $\partial^\beta f$ is the inverse transform of $(2\pi i \xi)^\beta \hat T$, which gives the bound and the limit $0$.
:::

The proof is that of @thm:ltwo-sobolev-embedding, with an integral in place of the series. The condition $s > \frac n2$ cannot be dropped: @exr:tdis-sobolev-embedding treats the limit case.

## Computing the norm

::: algorithm alg:tdis-sobolev (Sobolev norm of a sampled function)
1. input: $f$ on $\mathbb{R}$, small outside $[-A, A]$, an order $s$ and an even number $N$
2. set $h = \frac{2A}{N}$ and $x_j = -A + jh$ for $j = 0, \dots, N - 1$; set $\sigma = 0$
3. for $k = -\frac N2, \dots, \frac N2 - 1$, set $\xi_k = \frac{k}{2A}$, compute $F_k = h \sum_j f(x_j) \, e^{-2\pi i x_j \xi_k}$, and add $\frac{1}{2A} (1 + \xi_k^2)^s |F_k|^2$ to $\sigma$
4. return $\sqrt\sigma$
:::

```go file=examples/N8/tempered/tempered.go region=sobolev
for k := -n / 2; k < n/2; k++ {
    xi := float64(k) / (2 * a)
    var c complex128
    for j, v := range y {
        x := -a + float64(j)*h
        c += complex(h*v, 0) * cmplx.Exp(complex(0, -2*math.Pi*x*xi))
    }
    r := cmplx.Abs(c)
    total += math.Pow(1+xi*xi, s) * r * r / (2 * a)
}
return math.Sqrt(total)
```

For $f(x) = e^{-\pi x^2}$ the exact value is $\lVert f \rVert_{H^1}^2 = \int (1 + \xi^2) e^{-2\pi \xi^2} \, d\xi = \frac{1}{\sqrt2} \big( 1 + \frac{1}{4\pi} \big)$. With $A = 8$ and $N = 256$ the algorithm returns the root $0.873714$. For $n = s = 1$ and $\beta = 0$ the constant in @eq:tdis-embedding is $C = \sqrt\pi$, so the embedding gives $\sup |f| \le 1.5486$. The true value is $1$.

For the box with $A = 4$, sampled with the value $\frac12$ at $\pm\frac12$, the output at $s = 1$ grows from $1.38$ to $2.16$ when $N$ grows from $256$ to $1024$. At $s = \frac14$ it changes only from $1.03$ to $1.05$. This fits the box lying in $H^{1/4}$ and not in $H^1$.

::: check chk:tdis-sobolev
1. For which $s$ does $e^{-|x|}$ lie in $H^s(\mathbb{R})$?
2. Is the constant $1$ in some $H^s(\mathbb{R})$?
3. Let $T \in H^s(\mathbb{R}^n)$. In which space is $\Delta T$?
:::
