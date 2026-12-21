---
title: Products, convolution and autocorrelation
---

For integrable functions the transform turns convolution into a product. On $L^2$ the roles turn around: the product of two functions of $L^2$ is integrable, and its transform is the convolution of the two transforms.

The rules of Chapter 5 for translation, modulation and conjugation hold on $L^2(\mathbb{R}^n)$. For $f \in L^2$ and $h, \eta \in \mathbb{R}^n$,
$$ \mathcal{F}\big(f(\cdot - h)\big)(\xi) = e^{-2\pi i h \cdot \xi} \mathcal{F} f(\xi) , \quad \mathcal{F}\big(e^{2\pi i x \cdot \eta} f\big)(\xi) = \mathcal{F} f(\xi - \eta) , \quad \mathcal{F} \overline{f}(\xi) = \overline{\mathcal{F} f(-\xi)} , $$ {#eq:plch-rules}
almost everywhere. Indeed, by part 2 of @thm:plch-plancherel they hold on $L^1 \cap L^2$, which contains the dense set $\mathcal{S}(\mathbb{R}^n)$. Each side is a continuous function of $f$ with values in $L^2$, by part 1. So each rule extends to $L^2$.

::: proposition prop:plch-product (Transform of a product)
Let $f, g \in L^2(\mathbb{R}^n)$. Then $f g \in L^1(\mathbb{R}^n)$, the integral
$$ (\mathcal{F} f * \mathcal{F} g)(\xi) = \int \mathcal{F} f(\zeta) \, \mathcal{F} g(\xi - \zeta) \, d\zeta $$
converges absolutely for every $\xi$, and $\widehat{f g}(\xi) = (\mathcal{F} f * \mathcal{F} g)(\xi)$ for every $\xi$.
:::

::: proof
Both integrability claims follow from the Cauchy-Schwarz inequality. Fix $\xi$, and let $u = \overline{f}$ and $v(x) = g(x) e^{-2\pi i x \cdot \xi}$. Then $\widehat{f g}(\xi) = \int \overline{u} \, v = \langle u, v \rangle$, which equals $\langle \mathcal{F} u, \mathcal{F} v \rangle$ by @thm:plch-plancherel. By @eq:plch-rules, $\mathcal{F} u(\eta) = \overline{\mathcal{F} f(-\eta)}$ and $\mathcal{F} v(\eta) = \mathcal{F} g(\eta + \xi)$. Hence
$$ \widehat{f g}(\xi) = \int \mathcal{F} f(-\eta) \, \mathcal{F} g(\eta + \xi) \, d\eta , $$
and the substitution $\zeta = -\eta$ gives the convolution.
:::

## The autocorrelation

For $f \in L^2(\mathbb{R}^n)$, the autocorrelation of $f$ is
$$ A_f(x) = \int \overline{f(y)} \, f(y + x) \, dy = \langle f, f(\cdot + x) \rangle . $$ {#eq:plch-autocorrelation}
It measures how much $f$ looks like its own translate. By the Cauchy-Schwarz inequality it is defined for every $x$, with $|A_f(x)| \le A_f(0) = \lVert f \rVert_2^2$. It is continuous, by the continuity of translation in $L^2$ (@prop:lsp-translation).

::: proposition prop:plch-autocorrelation (The autocorrelation and $|\hat f|^2$)
Let $f \in L^2(\mathbb{R}^n)$. Then $|\mathcal{F} f|^2 \in L^1(\mathbb{R}^n)$, and for every $x$
$$ A_f(x) = \int |\mathcal{F} f(\xi)|^2 \, e^{2\pi i x \cdot \xi} \, d\xi . $$ {#eq:plch-autocorrelation-transform}
If moreover $A_f \in L^1(\mathbb{R}^n)$, then $\hat A_f = |\mathcal{F} f|^2$ almost everywhere.
:::

::: proof
The first claim is part 1 of @thm:plch-plancherel. By @eq:plch-rules with $h = -x$, the transform of $f(\cdot + x)$ is $e^{2\pi i x \cdot \xi} \mathcal{F} f$. So Plancherel's theorem gives $A_f(x) = \langle \mathcal{F} f, e^{2\pi i x \cdot \xi} \mathcal{F} f \rangle$, which is @eq:plch-autocorrelation-transform. Let $\Phi = |\mathcal{F} f|^2$. Then @eq:plch-autocorrelation-transform says $\hat \Phi(x) = A_f(-x)$. If $A_f$ is integrable, Fourier inversion for integrable functions of Chapter 5 gives $\Phi(\xi) = \int A_f(-x) e^{2\pi i x \cdot \xi} \, dx = \hat A_f(\xi)$ almost everywhere.
:::

At $x = 0$, @eq:plch-autocorrelation-transform is again $\lVert f \rVert_2^2 = \lVert \mathcal{F} f \rVert_2^2$. The quantity $|\mathcal{F} f(\xi)|^2$ is the energy of $f$ at the frequency $\xi$. The proposition says that the energy spectrum is the transform of the autocorrelation.

Let $f(x) = e^{-x}$ for $x > 0$ and $f(x) = 0$ for $x \le 0$. Then $\hat f(\xi) = \frac{1}{1 + 2\pi i \xi}$, so $|\hat f(\xi)|^2 = \frac{1}{1 + 4\pi^2 \xi^2}$. For $x \ge 0$, $A_f(x) = \int_0^\infty e^{-y} e^{-y - x} \, dy = \frac12 e^{-x}$, and $A_f$ is even since $f$ is real. So $A_f(x) = \frac12 e^{-|x|}$, whose transform is indeed $\frac{1}{1 + 4\pi^2 \xi^2}$ by Section 6.1.

::: figure fig:plch-autocorrelation {fig=n8-plch-autocorrelation width=0.95}
Left: $f(x) = e^{-x}$ for $x > 0$. Middle: its autocorrelation $A_f(x) = \frac12 e^{-|x|}$, with $A_f(0) = \lVert f \rVert_2^2 = \frac12$. Right: $|\hat f(\xi)|^2 = \frac{1}{1 + 4\pi^2 \xi^2}$, with total area $\frac12$.
:::

## The integral of $(\sin x / x)^4$

The box $\chi$ is real and even, so $A_\chi(x) = \int \chi(y) \chi(y + x) \, dy$ is the length of $[-\frac12, \frac12] \cap [-\frac12 - x, \frac12 - x]$. That is the triangle $\Lambda(x) = \max(1 - |x|, 0)$, which is integrable. By @prop:plch-autocorrelation, $\hat \Lambda(\xi) = \big( \frac{\sin \pi \xi}{\pi \xi} \big)^2$, as Chapter 5 found by the convolution theorem. Plancherel's theorem for $\Lambda$ and the substitution $x = \pi \xi$ give
$$ \int_{-\infty}^{\infty} \Big( \frac{\sin x}{x} \Big)^4 dx = \pi \int_{-\infty}^{\infty} \hat \Lambda(\xi)^2 \, d\xi = \pi \lVert \Lambda \rVert_2^2 = 2\pi \int_0^1 (1 - x)^2 \, dx = \frac{2\pi}{3} . $$ {#eq:plch-sinc-fourth}

The algorithm below checks such identities. It computes both norms by the trapezoid rule, with each value of the transform itself a trapezoid sum.

::: algorithm alg:plch-check (The norms of a function and of its transform)
1. input: a function $f$ that is small outside $[-A, A]$, a frequency window $[-B, B]$, and numbers $M$ and $K$ of steps
2. compute $N$, the trapezoid rule with $M$ steps for $\int_{-A}^{A} |f|^2$
3. for $\xi_j = -B + 2Bj/K$, $j = 0, \dots, K$, compute $T_j$, the trapezoid rule with $M$ steps for $\int_{-A}^{A} f(x) e^{-2\pi i x \xi_j} \, dx$
4. compute $\hat N$, the trapezoid rule for $\int_{-B}^{B} |\hat f|^2$ from the values $|T_j|^2$
5. return $\sqrt{N}$ and $\sqrt{\hat N}$
:::

```go file=examples/N8/plancherel/plancherel.go region=check
h := 2 * a / float64(m)
for j := 0; j <= m; j++ {
    w := h
    if j == 0 || j == m {
        w = h / 2
    }
    v := f(-a + float64(j)*h)
    nf += w * v * v
}
g := 2 * b / float64(k)
for j := 0; j <= k; j++ {
    w := g
    if j == 0 || j == k {
        w = g / 2
    }
    v := cmplx.Abs(Transform(f, -b+float64(j)*g, a, m))
    nhat += w * v * v
}
nf, nhat = math.Sqrt(nf), math.Sqrt(nhat)
```

For $\Lambda$ with $A = 1$, $M = 4000$, $B = 50$ and $K = 10000$, $\pi \hat N$ is $2.094395$, against $\frac{2\pi}{3} = 2.0943951$. For $e^{-|x|}$ with $A = 30$, $M = 30000$, $B = 10$ and $K = 2000$, $\hat N / 4$ is $0.25000$, the value of $\int \frac{d\xi}{(1 + 4\pi^2 \xi^2)^2}$ from Section 6.1. The part of $\int |\hat f|^2$ outside $[-B, B]$ is about $\frac{1}{6\pi^4 B^3}$ for $e^{-|x|}$, which is $1.7 \cdot 10^{-6}$ for $B = 10$.

::: check chk:plch-convolution
1. Why is $f g$ integrable for $f, g \in L^2(\mathbb{R}^n)$?
2. Compute the autocorrelation of $\mathbf{1}_{[0, 2]}$.
3. For $f \in L^2$, show that $A_f(-x) = \overline{A_f(x)}$.
:::
