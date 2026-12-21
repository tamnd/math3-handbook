---
title: The Hilbert transform
---

On the circle, the conjugate of $\cos n\theta$ is $\sin n\theta$, and the conjugate function multiplies the coefficient $\hat f(n)$ by $-i \operatorname{sgn}(n)$. Then $f + i \tilde f$ has no negative frequencies, which makes it the boundary value of a function holomorphic in the disc. Plancherel's theorem gives the same operation on the line.

::: definition def:plch-hilbert (Hilbert transform)
For $f \in L^2(\mathbb{R})$, the **Hilbert transform** of $f$ is
$$ H f = \mathcal{F}^{-1} \big( m \, \mathcal{F} f \big) , \qquad m(\xi) = -i \operatorname{sgn}(\xi) . $$
:::

::: theorem thm:plch-hilbert-unitary (The Hilbert transform on $L^2$)
The Hilbert transform is a unitary operator of $L^2(\mathbb{R})$, with $H^2 = -I$ and $\langle H f, g \rangle = -\langle f, H g \rangle$. If $f$ is real, then $H f$ is real.
:::

::: proof
Multiplication by $m$ is linear on $L^2(\mathbb{R})$ and keeps norms, since $|m| = 1$ almost everywhere. Since $m^2 = -1$ almost everywhere, it is its own inverse up to the sign, so it is onto. Thus $H$ is a composition of three unitary operators, and $H^2 = \mathcal{F}^{-1} m^2 \mathcal{F} = -I$. By Plancherel's theorem and $\overline{m} = -m$,
$$ \langle H f, g \rangle = \int \overline{m \, \mathcal{F} f} \, \mathcal{F} g = -\int \overline{\mathcal{F} f} \, m \, \mathcal{F} g = -\langle f, H g \rangle . $$
Let $f$ be real and $u = H f$. By the conjugation rule @eq:plch-rules, $\mathcal{F} f(-\xi) = \overline{\mathcal{F} f(\xi)}$, and $m(-\xi) = \overline{m(\xi)}$. Hence $\mathcal{F} \overline{u}(\xi) = \overline{m(-\xi) \mathcal{F} f(-\xi)} = m(\xi) \mathcal{F} f(\xi) = \mathcal{F} u(\xi)$, so $\overline{u} = u$.
:::

For example, let $P(x) = \frac{1}{\pi (1 + x^2)}$. By Chapter 5, $\hat P(\xi) = e^{-2\pi |\xi|}$. The function $m \hat P$ is integrable, and
$$ H P(x) = -i \int_0^\infty e^{-2\pi \xi (1 - i x)} \, d\xi + i \int_0^\infty e^{-2\pi \xi (1 + i x)} \, d\xi = \frac{-i}{2\pi} \Big( \frac{1}{1 - ix} - \frac{1}{1 + ix} \Big) = \frac{x}{\pi (1 + x^2)} . $$
Here $P + i H P = \frac{i}{\pi (x + i)}$, which is holomorphic in the upper half plane.

## The principal value

The multiplier $-i \operatorname{sgn}(\xi)$ is the limit of the transforms of the truncated kernels $\frac{1}{\pi y}$, and this gives a formula for $H f$ in the variable $x$.

::: proposition prop:plch-principal-value (The Hilbert transform as a principal value)
For $f \in L^1(\mathbb{R}) \cap L^2(\mathbb{R})$ and $0 < \varepsilon < 1$, let
$$ H_\varepsilon f(x) = \frac{1}{\pi} \int_{\varepsilon < |y| < 1/\varepsilon} \frac{f(x - y)}{y} \, dy . $$
Then $\lVert H_\varepsilon f - H f \rVert_2 \to 0$ as $\varepsilon \to 0$. If $f$ is moreover continuously differentiable with compact support, then the limit $\lim_{\varepsilon \to 0} H_\varepsilon f(x)$ exists for every $x$, and it equals $H f(x)$ for almost every $x$.
:::

::: proof
Let $k(y) = \frac{1}{\pi y}$ for $\varepsilon < |y| < \frac{1}{\varepsilon}$ and $k(y) = 0$ otherwise. Then $k \in L^1$, and $H_\varepsilon f = k * f$ lies in $L^1 \cap L^2$ by Young's inequality (@prop:lsp-young-convolution). Its transform is $\hat k \hat f$ by the convolution theorem of Chapter 5, so $\mathcal{F}(H_\varepsilon f) = \hat k \, \mathcal{F} f$ by part 2 of @thm:plch-plancherel. Since $k$ is odd,
$$ \hat k(\xi) = -\frac{2i}{\pi} \int_\varepsilon^{1/\varepsilon} \frac{\sin 2\pi y \xi}{y} \, dy = -\frac{2i}{\pi} \operatorname{sgn}(\xi) \int_{2\pi |\xi| \varepsilon}^{2\pi |\xi| / \varepsilon} \frac{\sin t}{t} \, dt . $$
For $1 \le a < b$, integration by parts gives $\big| \int_a^b \frac{\sin t}{t} dt \big| \le \frac1a + \frac1b + \big( \frac1a - \frac1b \big) \le 2$. On $[0, 1]$ the integrand is at most $1$. So the integral over any interval in $(0, \infty)$ is at most $3$, and $|\hat k| \le \frac{6}{\pi} < 2$. For $\xi \ne 0$, $\hat k(\xi) \to m(\xi)$ by the Dirichlet integral (@prop:res-dirichlet-integral). By Plancherel's theorem,
$$ \lVert H_\varepsilon f - H f \rVert_2^2 = \int |\hat k(\xi) - m(\xi)|^2 \, |\mathcal{F} f(\xi)|^2 \, d\xi , $$
which tends to $0$ by dominated convergence, with the bound $9 |\mathcal{F} f|^2$.

Now let $f$ be continuously differentiable with compact support. Since $\frac{1}{y}$ is odd,
$$ \pi H_\varepsilon f(x) = \int_{\varepsilon < |y| < 1} \frac{f(x - y) - f(x)}{y} \, dy + \int_{1 \le |y| < 1/\varepsilon} \frac{f(x - y)}{y} \, dy . $$
The first integrand is bounded by $\sup |f'|$, so the first integral converges as $\varepsilon \to 0$. The second does not change once $\frac{1}{\varepsilon}$ is large enough for the support of $f(x - \cdot)$. So $H_\varepsilon f(x)$ converges for every $x$. Convergence in $L^2$ gives convergence in measure (@prop:lsp-modes), so a subsequence converges to $H f$ almost everywhere (@prop:lsp-riesz-subsequence), so the two limits agree almost everywhere.
:::

So $H f$ is the convolution of $f$ with $\frac{1}{\pi x}$, taken as a [[cauchy-principal-value|principal value]] at $0$ and at infinity, as in @def:res-principal-value. For the box $\mathbf{1}_{[-1, 1]}$ and $x \ne \pm 1$, the set of $y$ with $x - 1 \le y \le x + 1$ and $\varepsilon < |y| < \frac{1}{\varepsilon}$ is one or two intervals, and the integrals of $\frac1y$ over them give
$$ H \mathbf{1}_{[-1, 1]}(x) = \frac{1}{\pi} \ln \Big| \frac{x + 1}{x - 1} \Big| . $$ {#eq:plch-hilbert-box}
By the first part of @prop:plch-principal-value this holds almost everywhere. @fig:plch-hilbert shows the logarithmic peaks at the jumps.

::: figure fig:plch-hilbert {fig=n8-plch-hilbert width=0.85}
The box $\mathbf{1}_{[-1, 1]}$ (dashed) and its Hilbert transform $\frac{1}{\pi} \ln \big| \frac{x + 1}{x - 1} \big|$. It is odd, with logarithmic peaks at $\pm 1$. It takes the value $\frac{\ln 3}{\pi} = 0.3497$ at $2$ and at $\frac12$, and it decays like $\frac{2}{\pi x}$. Its integral of the square is $2$, as for the box.
:::

The example shows what fails outside $L^2$. The box is bounded and integrable, but its Hilbert transform is unbounded near $\pm 1$, and it is not integrable, since it behaves like $\frac{2}{\pi |x|}$ at infinity. For $1 < p < \infty$ there is no such failure. M. Riesz proved in 1928 that there is a constant $C_p$ with $\lVert H f \rVert_p \le C_p \lVert f \rVert_p$ for $f \in L^2 \cap L^p$, so $H$ extends to a bounded operator of $L^p$, and that the same holds for the conjugate function on the circle [@riesz1928]. We state this without proof.

## Computing the Hilbert transform

On $N$ samples of a period the discrete Fourier transform plays the part of $\mathcal{F}$, and the multiplier becomes $-i \operatorname{sgn}(k)$ for the frequencies $|k| < \frac{N}{2}$.

::: algorithm alg:plch-hilbert (The Hilbert transform by the discrete transform)
1. input: samples $f_j = f(x_j)$ at $x_j = -\frac{L}{2} + \frac{jL}{N}$, $j = 0, \dots, N - 1$, with $N$ a power of $2$
2. compute the discrete transform $c_k = \sum_j f_j e^{-2\pi i jk/N}$ by the fast Fourier transform
3. set $c_0 = c_{N/2} = 0$; multiply $c_k$ by $-i$ for $0 < k < \frac{N}{2}$ and by $i$ for $\frac{N}{2} < k < N$
4. return the real parts of $\frac{1}{N} \sum_k c_k e^{2\pi i jk/N}$
:::

```go file=examples/N8/plancherel/plancherel.go region=hilbert
c := make([]complex128, n)
for j := range f {
    c[j] = complex(f[j], 0)
}
FFT(c, false)
c[0], c[n/2] = 0, 0
for k := 1; k < n/2; k++ {
    c[k] *= -1i
    c[n-k] *= 1i
}
FFT(c, true)
for j := range out {
    out[j] = real(c[j]) / float64(n)
}
```

For a test take $f = \big( \frac{x}{1 + x^2} \big)' = \frac{1 - x^2}{(1 + x^2)^2}$. The operator $H$ commutes with $\frac{d}{dx}$, since both act by multipliers, and $H \frac{x}{1 + x^2} = \pi H^2 P = -\pi P$. So $H f = \big( \frac{-1}{1 + x^2} \big)' = \frac{2x}{(1 + x^2)^2}$. With $L = 400$ and $N = 16384$ the algorithm returns $H f$ with a largest error of $6.5 \cdot 10^{-6}$. On samples of $\cos 3\theta$ over one period it returns $\sin 3\theta$ to within $5 \cdot 10^{-15}$.

::: check chk:plch-hilbert
1. What is $H$ applied to $H f$, and what is $\lVert H f \rVert_2$?
2. Use @eq:plch-hilbert-box and the translation rule to find $H \mathbf{1}_{[0, 2]}$.
3. Why does the box show that $H$ does not map $L^\infty(\mathbb{R})$ into itself?
:::
