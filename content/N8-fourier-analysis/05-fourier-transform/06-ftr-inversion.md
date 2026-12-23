---
title: The inversion formula
---

The Riemann sum @eq:ftr-riemann-sum suggested that $f$ is recovered from $\hat f$ by the same integral with the opposite sign. We name that integral, prove a formula that moves the hat from one factor to the other, and then prove the inversion.

::: definition def:ftr-inverse (Inverse transform)
Let $g \in L^1(\mathbb{R}^n)$. Its inverse transform is the function
$$ \check g(x) = \int_{\mathbb{R}^n} g(\xi) \, e^{2\pi i x \cdot \xi} \, d\xi , \qquad x \in \mathbb{R}^n . $$
:::

::: lean def:ftr-inverse
:::

So $\check g(x) = \hat g(-x)$, and everything proved for $\hat g$ holds for $\check g$.

::: theorem thm:ftr-multiplication (The multiplication formula)
Let $f, g \in L^1(\mathbb{R}^n)$. Then
$$ \int_{\mathbb{R}^n} \hat f(y) \, g(y) \, dy = \int_{\mathbb{R}^n} f(x) \, \hat g(x) \, dx . $$ {#eq:ftr-multiplication}
:::

::: proof
Both integrals converge, since $\hat f$ and $\hat g$ are bounded. The function $f(x) g(y) e^{-2\pi i x \cdot y}$ is integrable on $\mathbb{R}^n \times \mathbb{R}^n$, with the integral of its modulus equal to $\lVert f \rVert_1 \lVert g \rVert_1$. Integrating it in $x$ first gives the left side, and in $y$ first gives the right side, by @thm:fub-fubini.
:::

::: lean thm:ftr-multiplication
:::

This identity is the **multiplication formula**. Chapter 6 uses it to prove Plancherel's theorem on $\mathcal{S}(\mathbb{R}^n)$. Chapter 8 uses it to define the transform of a tempered distribution $T$ by $\hat T(\varphi) = T(\hat \varphi)$.

The inversion needs a substitute for the missing unit of convolution (Section 5.3). On the circle, Chapter 2 used good kernels: positive functions of mean $1$ whose mass gathers at $0$ (@def:fejr-good-kernel). On $\mathbb{R}^n$ the Gaussians serve. For $\delta > 0$ let
$$ G_\delta(x) = \delta^{-n/2} e^{-\pi |x|^2 / \delta} , \qquad \hat G_\delta(\xi) = e^{-\pi \delta |\xi|^2} , $$ {#eq:ftr-gauss-kernel}
where the transform comes from part 2 of @thm:ftr-gaussian with $\frac{1}{\delta}$ in place of $\delta$. Then $G_\delta > 0$ and $\int G_\delta = \hat G_\delta(0) = 1$. The substitution $x = \sqrt{\delta} \, y$ gives $\int_{|x| > \eta} G_\delta = \int_{|y| > \eta / \sqrt{\delta}} e^{-\pi |y|^2} \, dy$, which tends to $0$ as $\delta \to 0$ for each $\eta > 0$.

These are the properties 1 to 3 of @def:fejr-good-kernel, with $\mathbb{R}^n$ for the circle and $\delta \to 0$ for $n \to \infty$. The proof of parts 2 and 3 of @thm:fejr-good-kernel works without change. Split the integral $\int G_\delta(y) (f(x - y) - f(x)) \, dy$ at $|y| = \eta$. If $f$ is bounded and uniformly continuous, then $G_\delta * f \to f$ uniformly. If $f \in L^1(\mathbb{R}^n)$, then $\lVert G_\delta * f - f \rVert_1 \to 0$, by the continuity of translation (@prop:lsp-translation).

::: theorem thm:ftr-inversion (Fourier inversion)
1. Let $f \in \mathcal{S}(\mathbb{R}^n)$. Then $f(x) = \int_{\mathbb{R}^n} \hat f(\xi) \, e^{2\pi i x \cdot \xi} \, d\xi$ for every $x$. The Fourier transform is a bijection of $\mathcal{S}(\mathbb{R}^n)$ onto itself, with the inverse $g \mapsto \check g$, and both maps are continuous.
2. Let $f \in L^1(\mathbb{R}^n)$ with $\hat f \in L^1(\mathbb{R}^n)$. Then $f(x) = \int_{\mathbb{R}^n} \hat f(\xi) \, e^{2\pi i x \cdot \xi} \, d\xi$ for almost every $x$, and at every $x$ where $f$ is continuous.
:::

::: lean thm:ftr-inversion
:::

The formula $f = (\hat f)^\vee$ is the **Fourier inversion formula**. It says that $f$ is a superposition of the waves $e^{2\pi i x \cdot \xi}$ with the amplitudes $\hat f(\xi)$.

::: proof
The plan has three steps.

1. The multiplication formula writes $G_\delta * f$ as an integral of $\hat f$ against a Gaussian factor.
2. As $\delta \to 0$, that integral tends to $\check{\hat f}$ by dominated convergence.
3. The kernel property gives $G_\delta * f \to f$, uniformly or in $L^1$.

Step 1. Fix $x$ and let $g(\xi) = e^{2\pi i x \cdot \xi} e^{-\pi \delta |\xi|^2}$. By part 2 of @thm:ftr-gaussian and part 2 of @prop:ftr-rules, $\hat g(y) = G_\delta(y - x)$. Since $G_\delta$ is even, @thm:ftr-multiplication gives
$$ \int_{\mathbb{R}^n} \hat f(\xi) \, e^{-\pi \delta |\xi|^2} e^{2\pi i x \cdot \xi} \, d\xi = \int_{\mathbb{R}^n} f(y) \, G_\delta(x - y) \, dy = (G_\delta * f)(x) . $$ {#eq:ftr-gauss-means}

Step 2. In both parts $\hat f \in L^1$: in part 1 by @thm:ftr-schwartz-invariant. The integrand on the left is bounded by $|\hat f|$ and tends to $\hat f(\xi) e^{2\pi i x \cdot \xi}$. By @thm:mct-dominated the left side tends to $\check{\hat f}(x)$ for every $x$ as $\delta \to 0$.

Step 3. In part 1, $f$ is bounded and uniformly continuous, so $G_\delta * f(x) \to f(x)$ for every $x$. This gives $f = \check{\hat f}$. The map $g \mapsto \check g$ sends $\mathcal{S}(\mathbb{R}^n)$ continuously into itself, because $\check g(x) = \hat g(-x)$. Applied to $f(-x)$, the formula gives $(\check f)^\wedge = f$. So the two maps are inverse to each other.

In part 2, $G_\delta * f \to f$ in $L^1$. By @thm:lsp-riesz-fischer a sequence $\delta_k \to 0$ gives $G_{\delta_k} * f \to f$ almost everywhere. So $f = \check{\hat f}$ almost everywhere. The function $\check{\hat f}$ is continuous by @thm:ftr-riemann-lebesgue. If $f$ is continuous at $x$, then every neighborhood of $x$ contains points where the two functions agree, so $f(x) = \check{\hat f}(x)$.
:::

Part 1 also gives $\hat{\hat f}(x) = f(-x)$ on $\mathcal{S}(\mathbb{R}^n)$, so four transforms give the identity. Chapter 6 finds the eigenvalues $1$, $-i$, $-1$ and $i$ that this allows. The hypothesis $\hat f \in L^1$ of part 2 fails for the indicator of an interval. Section 5.7 inverts that transform as an improper integral.

::: corollary cor:ftr-injective (Uniqueness) {lean="none: Mathlib has Fourier inversion for continuous functions with integrable transform but no uniqueness for all of L1"}
Let $f, g \in L^1(\mathbb{R}^n)$ with $\hat f = \hat g$. Then $f = g$ almost everywhere.
:::

::: proof
The transform of $f - g$ is $0$, which is integrable. By part 2 of @thm:ftr-inversion, $f - g$ is $0$ almost everywhere.
:::

The inversion integral can be computed over $[-R, R]$ in place of the line.

::: algorithm alg:ftr-inverse (Inverse transform by the trapezoid rule)
1. input: $g$, a point $x$, a half-width $R$ and a step count $M$
2. set $h = 2R / M$ and $\xi_j = -R + jh$ for $j = 0, \dots, M$
3. return $h \sum_{j=0}^{M} w_j g(\xi_j) e^{2\pi i x \xi_j}$, with $w_0 = w_M = \frac12$ and the other $w_j = 1$
:::

```go file=examples/N8/ftrans/ftrans.go region=inverse
h := 2 * R / float64(M)
var s complex128
for j := 0; j <= M; j++ {
    xi := -R + float64(j)*h
    w := h
    if j == 0 || j == M {
        w = h / 2
    }
    s += complex(w*g(xi), 0) * cmplx.Exp(complex(0, 2*math.Pi*x*xi))
}
return s
```

For $g(\xi) = \frac{2}{1 + 4\pi^2 \xi^2}$ the integral over $[-R, R]$ at $x = 0$ is $\frac{2}{\pi} \arctan(2\pi R)$. @alg:ftr-inverse returns $0.8995$ for $R = 1$ and $0.9747$ for $R = 4$. The limit is $e^{0} = 1$, approached like $1 - \frac{1}{\pi^2 R}$. @fig:ftr-inversion shows the truncated integrals as functions of $x$. They are smooth, and they round off the corner of $e^{-|x|}$.

::: figure fig:ftr-inversion {fig=n8-ftr-inversion width=0.85}
The integrals $\int_{-R}^{R} \frac{2}{1 + 4\pi^2 \xi^2} \, e^{2\pi i x \xi} \, d\xi$ for $R = 1$ (dotted) and $R = 4$ (dashed), and their limit $e^{-|x|}$ (solid), on $[-2, 2]$. At $x = 0$ they are $0.8995$ and $0.9747$. Away from $0$ the curves are close to $e^{-|x|}$, with small ripples.
:::

::: check chk:ftr-inversion
1. Use @thm:ftr-multiplication with $f = g = e^{-\pi x^2}$ to check it in one case.
2. Compute $\check g$ for $g(\xi) = e^{-\pi \xi^2} e^{2\pi i \xi}$.
3. Let $f \in L^1(\mathbb{R})$ with $\hat f(\xi) = e^{-2\pi |\xi|}$. What is $f$, and why is it unique?
:::
