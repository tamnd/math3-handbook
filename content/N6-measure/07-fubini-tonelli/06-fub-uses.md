---
title: Uses
---

Many computations become easy when we write a number as an integral and then change the order. This section gives three of them.

## The layer-cake formula

@fig:fub-layer-cake shows the region under $f(x) = |\sin \pi x|$ on $[0, 2]$. Cut it by vertical lines, and the cut at $x$ has the length $f(x)$. Cut it by horizontal lines, and the cut at the height $t$ is the set $\{f > t\}$, two intervals of total length $\lambda(t) = 2 - \frac{4}{\pi} \arcsin t$ for $0 \le t \le 1$. Both ways give the area $\frac{4}{\pi}$: $\int_0^2 |\sin \pi x| \, dx = \frac{4}{\pi}$, and $\int_0^1 \lambda(t) \, dt = 2 - \frac{4}{\pi}\big(\frac{\pi}{2} - 1\big) = \frac{4}{\pi}$.

::: figure fig:fub-layer-cake {fig=n6-fub-layer-cake width=0.95}
Left: the region under $f(x) = |\sin \pi x|$ on $[0, 2]$, with the vertical cut at $x = 0.3$ of length $f(0.3)$, and the horizontal cut at $t = 0.6$, the set $\{f > 0.6\}$ of two intervals on the $x$ axis. Right: the function $\lambda(t) = m\{f > t\} = 2 - \frac{4}{\pi} \arcsin t$. The area under it is again $\frac{4}{\pi}$.
:::

::: proposition prop:fub-layer-cake (Layer-cake formula)
Let $\mu$ be σ-finite and let $f : X \to [0, \infty]$ be measurable. Then
$$ \int_X f \, d\mu = \int_0^\infty \mu\{f > t\} \, dt . $$ {#eq:fub-layer-cake}
:::

::: proof
For each $x$, $f(x) = \int_0^\infty \mathbf{1}_{\{t < f(x)\}} \, dt$. The set $\{(x, t) : f(x) > t\}$ is in $\mathcal{A} \otimes \mathcal{B}([0, \infty))$, since $(x, t) \mapsto f(x) - t$ is measurable where $f < \infty$, and $\{f = \infty\} \times [0, \infty)$ is a rectangle. Tonelli's theorem for $\mu \otimes m$ changes the order:
$$ \int_X f \, d\mu = \int_X \int_0^\infty \mathbf{1}_{\{f(x) > t\}} \, dt \, d\mu(x) = \int_0^\infty \mu\{f > t\} \, dt . $$
:::

We call @eq:fub-layer-cake the **layer-cake formula**: the region under $f$ is a stack of layers, and the layer at the height $t$ has the area $\mu\{f > t\} \, dt$.

With $|f|$ in place of $f$, the right side is $\int_0^\infty \lambda_f(t) \, dt$, with the function $\lambda_f$ of @prop:mfn-distribution-function. So the integral of $|f|$ depends only on how much of the space lies above each level.

## Convolution

::: definition def:fub-convolution (Convolution)
Let $f$ and $g$ be integrable on $\mathbb{R}^n$. The **convolution of integrable functions** $f$ and $g$ is
$$ (f * g)(x) = \int_{\mathbb{R}^n} f(x - y) \, g(y) \, dy $$
at each $x$ where the integral converges absolutely.
:::

For example, let $f = g = \mathbf{1}_{[0, 1]}$ on $\mathbb{R}$. Then $(f * g)(x) = m([0, 1] \cap [x - 1, x])$, the tent function that rises from $0$ at $x = 0$ to $1$ at $x = 1$ and falls to $0$ at $x = 2$. Its integral is $1 = \int f \int g$. In P1 the same formula gives the density of a sum of two independent variables (@thm:convolution-density).

::: proposition prop:fub-convolution-l1
Let $f$ and $g$ be integrable on $\mathbb{R}^n$. Then $(f * g)(x)$ converges absolutely for almost every $x$, $f * g$ is integrable, and
$$ \int |f * g| \le \int |f| \int |g|, \qquad \int f * g = \int f \int g . $$ {#eq:fub-convolution}
:::

::: proof
Set $f = 0$ where $|f| = \infty$, and the same for $g$. Then change $f$ and $g$ on null sets so that they are Borel measurable; the proof of @prop:mfn-borel-version works on $\mathbb{R}^n$ as on $\mathbb{R}$. This does not change $f * g$ at any point. The map $(x, y) \mapsto x - y$ is continuous, so $(x, y) \mapsto f(x - y) g(y)$ is Borel measurable on $\mathbb{R}^{2n}$, and so measurable for the product by @prop:fub-borel-plane. By Tonelli's theorem and translation invariance (@prop:lint-translation),
$$ \int \int |f(x - y)| \, |g(y)| \, dx \, dy = \int |g(y)| \Big( \int |f(x - y)| \, dx \Big) dy = \int |f| \int |g| < \infty . $$
So the function is integrable on $\mathbb{R}^{2n}$. Fubini's theorem gives the rest: the inner integral in $y$ converges absolutely for almost every $x$, and integrating in the other order gives $\int f * g = \int f \int g$. The inequality follows from $|f * g(x)| \le \int |f(x - y)| \, |g(y)| \, dy$.
:::

## The integral of $e^{-x^2}$

::: example ex:fub-gaussian
Let $I = \int_0^\infty e^{-x^2} \, dx$. Then
$$ I^2 = \int_0^\infty \int_0^\infty e^{-x^2 - y^2} \, dy \, dx . $$
For fixed $x > 0$, put $y = xs$ in the inner integral, with $dy = x \, ds$:
$$ I^2 = \int_0^\infty \int_0^\infty x e^{-x^2 (1 + s^2)} \, ds \, dx . $$
The integrand is positive, so Tonelli's theorem changes the order. The inner integral in $x$ is now elementary:
$$ I^2 = \int_0^\infty \Big[ -\frac{e^{-x^2 (1 + s^2)}}{2(1 + s^2)} \Big]_{x=0}^{\infty} ds = \int_0^\infty \frac{ds}{2(1 + s^2)} = \frac{\pi}{4} . $$
So $I = \frac{\sqrt{\pi}}{2}$ and $\int_{-\infty}^\infty e^{-x^2} \, dx = \sqrt{\pi}$. Only substitutions on the line were used. Chapter 11 gives the usual proof with polar coordinates.
:::

::: check chk:fub-uses
1. Use @eq:fub-layer-cake to find $\int_0^1 x^2 \, dx$ from $m\{x \in [0, 1] : x^2 > t\}$.
2. Find $\mathbf{1}_{[0, 1]} * \mathbf{1}_{[0, 2]}$ and check @eq:fub-convolution.
3. In @ex:fub-gaussian, where is it used that the integrand is positive?
:::
