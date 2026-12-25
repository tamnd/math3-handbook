---
title: The Fourier transform
---

The transform is one more operation that moves to the test function. By @thm:ftr-schwartz-invariant the map $\varphi \mapsto \hat \varphi$ takes $\mathcal{S}(\mathbb{R}^n)$ into itself and is continuous. That is, for each $N$ there are $C$ and $M$ with
$$ q_N(\hat \varphi) \le C \, q_M(\varphi) \qquad \text{for all } \varphi \in \mathcal{S}(\mathbb{R}^n) . $$ {#eq:tdis-hat-bound}

::: definition def:tdis-fourier (Fourier transform on the tempered distributions)
Let $T \in \mathcal{S}'(\mathbb{R}^n)$. The **Fourier transform of a tempered distribution** $T$ is the tempered distribution $\hat T$ with
$$ \hat T(\varphi) = T(\hat \varphi) \qquad \text{for all } \varphi \in \mathcal{S}(\mathbb{R}^n) . $$ {#eq:tdis-fourier}
:::

::: lean def:tdis-fourier
:::

By @eq:tdis-hat-bound, $|\hat T(\varphi)| \le C' q_N(\hat \varphi) \le C C' q_M(\varphi)$, so $\hat T$ is tempered. The new definition must not change the old transforms.

::: proposition prop:tdis-agreement (Agreement with the transforms on $L^1$ and $L^2$) {lean="none: this library has the agreement on `L²`, but not on `L¹`"}
1. Let $f \in L^1(\mathbb{R}^n)$. The transform of the tempered distribution $f$ is the function $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$.
2. Let $f \in L^2(\mathbb{R}^n)$. The transform of the tempered distribution $f$ is the function $\mathcal{F} f$ of @def:plch-transform-l2.
:::

::: proof
Part 1 is the multiplication formula (@thm:ftr-multiplication): $T_f(\hat \varphi) = \int f \hat \varphi = \int \hat f \varphi$. For part 2, take $f_k \in \mathcal{S}(\mathbb{R}^n)$ with $f_k \to f$ in $L^2$ (@prop:ftr-schwartz-dense). Then $\int f_k \hat \varphi = \int \hat f_k \varphi$ by part 1. By Plancherel's theorem $\hat f_k \to \mathcal{F} f$ in $L^2$. By the Cauchy-Schwarz inequality both sides converge, and $\int f \hat \varphi = \int (\mathcal{F} f) \varphi$.
:::

By part 1 of @prop:tdis-examples the function is determined almost everywhere by the distribution. So the three transforms agree wherever two of them are defined, and we write $\hat f$ for all. Chapter 6 left the case $f \in L^p(\mathbb{R}^n)$ with $p > 2$ to this chapter. Such an $f$ is a tempered distribution, so $\hat f$ exists. It need not be a function, as $f = 1$ in $L^\infty$ shows.

## Rules

::: proposition prop:tdis-rules (Rules) {lean="none: this library has only the rule for one derivative, not the rules for translations and convolutions"}
Let $T \in \mathcal{S}'(\mathbb{R}^n)$, let $\beta$ be a multi-index, $h, \eta \in \mathbb{R}^n$ and $\varphi \in \mathcal{S}(\mathbb{R}^n)$. Then

1. $\widehat{\partial^\beta T} = (2\pi i \xi)^\beta \, \hat T$, and $\widehat{x^\beta T} = \big( \frac{i}{2\pi} \big)^{|\beta|} \partial^\beta \hat T$;
2. the transform of $T(\cdot - h)$ is $e^{-2\pi i h \cdot \xi} \, \hat T$, and the transform of $e^{2\pi i x \cdot \eta} \, T$ is $\hat T(\cdot - \eta)$;
3. $\widehat{T * \varphi} = \hat \varphi \, \hat T$.
:::

::: proof
Part 1. By @prop:ftr-derivative, $\partial_j \hat \varphi$ is the transform of $-2\pi i x_j \varphi$. So
$$ \widehat{\partial_j T}(\varphi) = -T(\partial_j \hat \varphi) = T\big( \widehat{2\pi i x_j \varphi} \big) = \hat T(2\pi i \xi_j \, \varphi) = (2\pi i \xi_j \hat T)(\varphi) . $$
Also $2\pi i \xi_j \hat \varphi$ is the transform of $\partial_j \varphi$, so $\widehat{x_j T}(\varphi) = T(\xi_j \hat \varphi) = \frac{1}{2\pi i} \hat T(\partial_j \varphi) = -\frac{1}{2\pi i} (\partial_j \hat T)(\varphi)$, and $-\frac{1}{2\pi i} = \frac{i}{2\pi}$. Repeat for each factor of $\beta$. Part 2 follows in the same way from the rules of @prop:ftr-rules for $\varphi$.

Part 3. Let $\psi \in \mathcal{S}(\mathbb{R}^n)$. By @prop:plch-product the transform of $\hat \varphi \psi$ is $\hat{\hat \varphi} * \hat \psi$, and $\hat{\hat \varphi} = \tilde \varphi$ by inversion. So part 2 of @prop:tdis-convolution-smooth gives $\widehat{T * \varphi}(\psi) = T(\tilde \varphi * \hat \psi) = T(\widehat{\hat \varphi \psi}) = \hat T(\hat \varphi \psi) = (\hat \varphi \hat T)(\psi)$.
:::

## Deltas, waves and polynomials

::: proposition prop:tdis-delta-transform (Deltas, waves and polynomials) {lean="none: this library has only the transform of the delta at `0`, not those of waves and polynomials"}
Let $a \in \mathbb{R}^n$ and let $\beta$ be a multi-index.

1. $\hat \delta_a = e^{-2\pi i a \cdot \xi}$. In particular $\hat \delta = 1$, and $\widehat{\partial^\beta \delta} = (2\pi i \xi)^\beta$.
2. The transform of $e^{2\pi i a \cdot x}$ is $\delta_a$. In particular $\hat 1 = \delta$.
3. The transform of $x^\beta$ is $\big( \frac{i}{2\pi} \big)^{|\beta|} \, \partial^\beta \delta$. On $\mathbb{R}$, $\hat x = \frac{i}{2\pi} \delta'$ and $\widehat{x^2} = -\frac{1}{4\pi^2} \, \delta''$.
:::

::: proof
For part 1, $\hat \delta_a(\varphi) = \hat \varphi(a) = \int e^{-2\pi i a \cdot x} \varphi(x) \, dx$. For part 2, inversion gives $\int e^{2\pi i a \cdot x} \hat \varphi(x) \, dx = \varphi(a)$. The rest follows from @prop:tdis-rules, applied to $\delta$ and to $1$.
:::

We check the sign in part 3 on the Gaussian $\varphi(x) = e^{-\pi x^2}$, where $\hat \varphi = \varphi$ and $\varphi''(0) = -2\pi$. The left side gives $\int x^2 e^{-\pi x^2} \, dx = \frac{1}{2\pi} = 0.159155$. The right side gives $-\frac{1}{4\pi^2} \varphi''(0) = \frac{1}{2\pi}$.

A program can make such checks, since both sides are numbers.

::: algorithm alg:tdis-pairing (Pairing with a test function)
1. input: a function $g$ or nothing, points $a_i$ with coefficients $c_i$, a test function $\varphi$, a half-width $A$ and a step count $M$
2. set $s = \sum_i c_i \, \varphi(a_i)$
3. if there is a function $g$, add to $s$ the trapezoid rule with $M$ steps for $\int_{-A}^{A} g \varphi \, dx$
4. return $s$, the value of $g + \sum_i c_i \delta_{a_i}$ at $\varphi$
:::

```go file=examples/N8/tempered/tempered.go region=pairing
for _, d := range deltas {
    s += d.C * phi(d.At)
}
if g == nil {
    return s
}
h := 2 * a / float64(m)
for j := 0; j <= m; j++ {
    w := h
    if j == 0 || j == m {
        w = h / 2
    }
    x := -a + float64(j)*h
    s += complex(w, 0) * g(x) * phi(x)
}
return s
```

Let $T = 1 + 2 \cos 2\pi x = 1 + e^{2\pi i x} + e^{-2\pi i x}$. By part 2, $\hat T = \delta_0 + \delta_1 + \delta_{-1}$. For $\varphi(x) = e^{-\pi(x - 1/2)^2}$ we have $\hat T(\varphi) = 2 e^{-\pi/4} + e^{-9\pi/4} = 0.912728$. With $A = 6$ and $M = 240$ the algorithm gives $T(\hat \varphi)$, where $\hat \varphi(x) = e^{-\pi i x} e^{-\pi x^2}$, and the two values agree within $10^{-14}$.

## The sign function and the principal value

::: proposition prop:tdis-principal-value (The sign and the principal value) {lean="none: Mathlib has no principal value distribution"}
On $\mathbb{R}$,
$$ \widehat{\operatorname{sgn}} = \frac{1}{\pi i} \operatorname{pv} \frac{1}{\xi} , \qquad \widehat{\operatorname{pv} \tfrac1x} = -\pi i \operatorname{sgn}(\xi) . $$ {#eq:tdis-sign}
:::

::: proof
For $\varepsilon > 0$ let $f_\varepsilon(x) = e^{-\varepsilon |x|} \operatorname{sgn}(x)$. Then $f_\varepsilon \to \operatorname{sgn}$ in $\mathcal{S}'(\mathbb{R})$ as $\varepsilon \to 0$, by dominated convergence. So $\hat f_\varepsilon(\varphi) = f_\varepsilon(\hat \varphi) \to \operatorname{sgn}(\hat \varphi) = \widehat{\operatorname{sgn}}(\varphi)$. Since $f_\varepsilon \in L^1$,
$$ \hat f_\varepsilon(\xi) = \int_0^\infty e^{-\varepsilon x} \big( e^{-2\pi i x \xi} - e^{2\pi i x \xi} \big) \, dx = \frac{1}{\varepsilon + 2\pi i \xi} - \frac{1}{\varepsilon - 2\pi i \xi} = \frac{-4\pi i \xi}{\varepsilon^2 + 4\pi^2 \xi^2} , $$
which is odd. Hence
$$ \hat f_\varepsilon(\varphi) = -4\pi i \int_0^\infty \frac{\xi^2}{\varepsilon^2 + 4\pi^2 \xi^2} \cdot \frac{\varphi(\xi) - \varphi(-\xi)}{\xi} \, d\xi . $$
The first factor is at most $\frac{1}{4\pi^2}$ and tends to it, and the second is integrable by the proof of @prop:tdis-examples. So the limit is $-\frac{i}{\pi} \int_0^\infty \frac{\varphi(\xi) - \varphi(-\xi)}{\xi} \, d\xi$, and $-\frac{i}{\pi} = \frac{1}{\pi i}$.

For the second formula, $\hat{\hat \varphi}(x) = \varphi(-x)$, so the first one at $\hat \varphi$ gives $\frac{1}{\pi i} \operatorname{pv} \frac{1}{\xi} (\hat \varphi) = \operatorname{sgn}(\hat{\hat \varphi}) = -\operatorname{sgn}(\varphi)$. Multiply by $\pi i$.
:::

Take $\varphi(x) = x e^{-\pi x^2}$ with $\hat \varphi(\xi) = -i \xi e^{-\pi \xi^2}$. Then $\operatorname{sgn}(\hat \varphi) = -i \int |\xi| e^{-\pi \xi^2} \, d\xi = -\frac{i}{\pi}$. The right side is $\frac{1}{\pi i} \int e^{-\pi x^2} \, dx = -\frac{i}{\pi}$ too. The formula also fits $\operatorname{sgn}' = 2\delta$: by @prop:tdis-rules and @eq:tdis-products the transform of $\operatorname{sgn}'$ is $2\pi i \xi \cdot \frac{1}{\pi i} \operatorname{pv} \frac1\xi = 2$.

@fig:tdis-sign shows the sign function and its transform.

::: figure fig:tdis-sign {fig=n8-tdis-sign width=0.95}
Left: the sign function (solid) and the damped function $e^{-|x|/2} \operatorname{sgn}(x)$ (dashed). Right: the transforms divided by $-i$. The solid curve is $\frac{1}{\pi \xi}$, and the dashed curve is $\frac{4\pi \xi}{\varepsilon^2 + 4\pi^2 \xi^2}$ for $\varepsilon = \frac12$, which is odd and stays bounded near $0$.
:::

This explains the multiplier of Chapter 6. For $\varphi \in \mathcal{S}(\mathbb{R})$ the functions $H_\varepsilon \varphi$ of @prop:plch-principal-value tend to $H \varphi$ in $L^2$. They tend to $\frac1\pi \operatorname{pv} \frac1x * \varphi$ at every point. So $H \varphi$ is this convolution almost everywhere. Part 3 of @prop:tdis-rules gives its transform as $\frac1\pi (-\pi i) \operatorname{sgn}(\xi) \, \hat \varphi = -i \operatorname{sgn}(\xi) \, \hat \varphi$, as in @def:plch-hilbert.

::: check chk:tdis-fourier
1. Find the transform of $\delta_1 - \delta_{-1}$ on $\mathbb{R}$.
2. Find the transform of $x e^{2\pi i x}$ on $\mathbb{R}$.
3. Let $f(x) = 1$ for $x > 0$ and $f(x) = 0$ for $x \le 0$. Write $f$ with $1$ and $\operatorname{sgn}$, and find $\hat f$.
:::
