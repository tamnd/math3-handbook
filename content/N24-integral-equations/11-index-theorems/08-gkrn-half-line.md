---
title: The half-line
---

The function $t(\omega) = \frac{\omega - i}{\omega + i}$ of @sec:whop-krein maps the real line onto the circle without the point 1. In Chapter 9 it had the role that $z$ has for Toeplitz operators. This section shows that this is more than a similarity. A unitary map carries $H^2$ to $L^2(0, \infty)$, and it carries each Toeplitz operator with a continuous symbol to a Wiener-Hopf operator. So the index theorem holds on the half-line, for a class of symbols that is larger than the one of Chapter 9.

## From the circle to the line

The map $t$ sends $-\infty, -1, 0, 1, \infty$ to $1, i, -1, -i, 1$, so $t(\omega)$ goes once around the circle in the positive direction as $\omega$ runs from $-\infty$ to $\infty$ (@fig:gkrn-cayley). The inverse map is $\omega = i \, \frac{1 + z}{1 - z}$. With $z = e^{i\theta} = t(\omega)$ we have
$$ dm = \frac{d\theta}{2\pi} = \frac{1}{2\pi} \Big| \frac{dt}{d\omega} \Big| \, d\omega = \frac{d\omega}{\pi (1 + \omega^2)} . $$ {#eq:gkrn-cayley-measure}

::: figure fig:gkrn-cayley {fig=n24-gkrn-cayley width=0.85}
The map $t(\omega) = \frac{\omega - i}{\omega + i}$. Left: the real line in the $\omega$-plane with five marked points, and the upper half-plane (shaded). Right: the images on the unit circle. The upper half-plane goes to the disc, and the point $i$ to 0. Both ends of the line go to $z = 1$.
:::

We use the transform of Chapter 9 with the factor that makes it unitary,
$$ (\mathcal{F}u)(\omega) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^\infty u(x) \, e^{i\omega x} \, dx $$ {#eq:gkrn-fourier}
on $L^2(\mathbb{R})$ (@rem:whop-transform). We regard $L^2(0, \infty)$ as the space of those $u \in L^2(\mathbb{R})$ that are 0 on $(-\infty, 0)$. Let $P_{>}$ be the orthogonal projection of $L^2(\mathbb{R})$ onto it, that is, the multiplication by the indicator function of $(0, \infty)$.

The operator $W_\sigma$ was defined in @def:whop-operator for $\sigma = 1 - \hat k$ with $k \in L^1(\mathbb{R})$. On $L^2$ we need only that $\sigma$ is bounded. We say that $\sigma$ is *continuous with equal limits* if $\sigma$ is continuous on $\mathbb{R}$ and has the same finite limit $\sigma(\infty)$ for $\omega \to -\infty$ and for $\omega \to \infty$. In other words, there is an $a \in C(\mathbb{T})$ with $\sigma(\omega) = a(t(\omega))$ and $a(1) = \sigma(\infty)$.

::: definition def:gkrn-wiener-hopf (Wiener-Hopf operator with a continuous symbol) {lean="none: rests on the Fourier transform on the space L2 and a projection; Mathlib has no Wiener-Hopf operators"}
Let $\sigma$ be continuous with equal limits. The operator $W_\sigma$ on $L^2(0, \infty)$ is
$$ W_\sigma u = P_{>} \, \mathcal{F}^{-1} \big( \sigma \cdot \mathcal{F}u \big) . $$ {#eq:gkrn-wiener-hopf}
:::

For $\sigma = 1 - \hat k$ this is the operator of Chapter 9. For $u \in L^1 \cap L^2$ the transform of $k * u$ is $\hat k \, \hat u$, so $\mathcal{F}^{-1}(\sigma \mathcal{F}u) = u - k * u$. Both sides are bounded operators on $L^2$, and such $u$ are dense. In the new definition $\lVert W_\sigma \rVert \le \sup |\sigma|$.

::: proposition prop:gkrn-cayley (Toeplitz operators on the half-line) {lean="none: the library has no Hardy space of the circle and no Wiener-Hopf operators"}
For $f \in L^2(\mathbb{T})$ let
$$ (Uf)(\omega) = \frac{1}{\sqrt\pi \, (\omega + i)} \, f\Big( \frac{\omega - i}{\omega + i} \Big) . $$ {#eq:gkrn-cayley}

1. $U$ is a unitary operator from $L^2(\mathbb{T})$ onto $L^2(\mathbb{R})$, and $U H^2 = \mathcal{F} L^2(0, \infty)$.
2. Let $\Phi = \mathcal{F}^{-1} U$, as an operator from $H^2$ onto $L^2(0, \infty)$. If $a \in C(\mathbb{T})$ and $\sigma(\omega) = a(t(\omega))$, then
$$ W_\sigma = \Phi \, T(a) \, \Phi^{-1} . $$ {#eq:gkrn-equivalence}
:::

::: proof
1. By @eq:gkrn-cayley-measure $\int_{\mathbb{R}} |Uf|^2 \, d\omega = \int_{\mathbb{R}} \frac{|f(t(\omega))|^2}{\pi(\omega^2 + 1)} \, d\omega = \int_{\mathbb{T}} |f|^2 \, dm$. So $U$ keeps the norm. It is onto, because each $h \in L^2(\mathbb{R})$ is $Uf$ with $f(t(\omega)) = \sqrt\pi \, (\omega + i) \, h(\omega)$.

Let $n \ge 0$. Then
$$ (U z^n)(\omega) = \frac{1}{\sqrt\pi} \, \frac{1}{\omega + i} \, \Big( \frac{\omega - i}{\omega + i} \Big)^n . $$ {#eq:gkrn-laguerre}
For $n = 0$ this is a multiple of the transform of the function $e^{-x}$ on $(0, \infty)$, because $\int_0^\infty e^{-x + i\omega x} \, dx = \frac{1}{1 - i\omega} = \frac{i}{\omega + i}$. Now $t(\omega) = 1 - 2 \, \frac{i}{\omega + i}$, and the transform of a convolution is a product. So for $u \in L^2(0, \infty)$ the product of $t$ and $\mathcal{F}u$ is the transform of the function $u(x) - 2\int_0^x e^{-(x-y)} u(y) \, dy$. This is the first operator of @eq:whop-shifts. The new function is again 0 on $(-\infty, 0)$. So $U z^n \in \mathcal{F} L^2(0, \infty)$ for all $n \ge 0$. This space is closed and the powers $z^n$, $n \ge 0$, span $H^2$, so $U H^2 \subseteq \mathcal{F} L^2(0, \infty)$.

Let $n \ge 1$. On the real line
$$ (U z^{-n})(\omega) = \frac{1}{\sqrt\pi} \, \frac{(\omega + i)^{n-1}}{(\omega - i)^n} = \overline{(U z^{n-1})(\omega)} . $$
If $h = \mathcal{F}u$, then $\overline{h}$ is the transform of $\overline{u(-x)}$. So $U z^{-n} \in \mathcal{F} L^2(-\infty, 0)$, and $U$ maps the orthogonal complement of $H^2$ into $\mathcal{F} L^2(-\infty, 0)$. The two spaces $\mathcal{F} L^2(0, \infty)$ and $\mathcal{F} L^2(-\infty, 0)$ are orthogonal complements, and $U$ is onto. So both inclusions are equalities.

2. From the definition $U(af) = \sigma \cdot Uf$. By part 1 $U$ carries the projection $P$ onto $H^2$ to the projection onto $\mathcal{F} L^2(0, \infty)$, which is $\mathcal{F} P_{>} \mathcal{F}^{-1}$. So for $f \in H^2$ and $u = \Phi f$, that is, $\mathcal{F} u = Uf$,
$$ \Phi \, T(a) f = \mathcal{F}^{-1} U P(af) = P_{>} \mathcal{F}^{-1}(\sigma \cdot Uf) = P_{>} \mathcal{F}^{-1}(\sigma \cdot \mathcal{F}u) = W_\sigma u . $$
:::

So the powers of $z$ correspond to functions on the half-line. By @eq:gkrn-laguerre with $n = 0$, $\Phi 1$ is a multiple of $e^{-x}$. The function $\Phi z^n$ is $e^{-x}$ times a polynomial of degree $n$, because the operator with the symbol $t$ keeps this form. These functions are an orthonormal basis of $L^2(0, \infty)$, and in this basis $W_\sigma$ has the Toeplitz matrix of $a$. The operators $W_t$ and $W_{1/t}$ of @eq:whop-shifts are the two shifts.

## The index on the half-line

Let $\sigma$ have no zero on $\mathbb{R}$ and $\sigma(\infty) \ne 0$. As in Chapter 9, $\operatorname{wind} \sigma$ is the number of turns of $\sigma(\omega)$ around 0 while $\omega$ runs from $-\infty$ to $\infty$. This is the winding number (@def:rhpr-index) of the function $a$ on the circle with $a(t(\omega)) = \sigma(\omega)$.

::: theorem thm:gkrn-half-line (Index on the half-line) {lean="none: rests on thm:gkrn-gohberg-krein"}
Let $\sigma$ be continuous with equal limits, and let $K$ be a compact operator on $L^2(0, \infty)$.

1. $W_\sigma + K$ is a Fredholm operator on $L^2(0, \infty)$ if and only if $\sigma$ has no zero on $\mathbb{R}$ and $\sigma(\infty) \ne 0$. In this case $\operatorname{ind}(W_\sigma + K) = -\operatorname{wind} \sigma$.
2. $W_\sigma$ is invertible if and only if in addition $\operatorname{wind} \sigma = 0$. For $\operatorname{wind} \sigma > 0$ it is injective, and for $\operatorname{wind} \sigma < 0$ it is onto.
:::

::: proof
Let $a \in C(\mathbb{T})$ be the function with $a(t(\omega)) = \sigma(\omega)$ and $a(1) = \sigma(\infty)$. By @prop:gkrn-cayley $W_\sigma + K = \Phi \big( T(a) + \Phi^{-1} K \Phi \big) \Phi^{-1}$, and $\Phi^{-1} K \Phi$ is compact. So $W_\sigma + K$ is a Fredholm operator exactly when $T(a) + \Phi^{-1} K \Phi$ is one, and the indices are equal. The function $a$ has no zero exactly when $\sigma$ has none and $\sigma(\infty) \ne 0$. Since $t(\omega)$ runs around the circle in the positive direction, $\operatorname{wind} a$ is the number of turns of $\sigma(\omega)$ for $\omega$ from $-\infty$ to $\infty$. Now part 1 is @thm:gkrn-gohberg-krein. Part 2 is @eq:gkrn-both-dimensions together with @thm:gkrn-spectrum.
:::

With $\sigma - \lambda$ in place of $\sigma$ we get the spectrum of $W_\sigma$: it is the closed curve $\sigma(\mathbb{R}) \cup \{\sigma(\infty)\}$ with all points around which the curve has a winding number other than 0. For $p = 2$ the theorem contains @prop:whop-critical, where $\sigma(\omega) = \frac{\omega^2 + 1 - 2\lambda}{\omega^2 + 1}$ has a real zero.

::: example ex:gkrn-slow-symbol (A symbol outside Chapter 9)
Let
$$ g(\omega) = \frac{\omega}{(1 + |\omega|) \, \log(e + |\omega|)} , \qquad \sigma(\omega) = \frac{\omega - i}{\omega + i} \, \Big( 1 + \tfrac12 g(\omega) \Big) . $$ {#eq:gkrn-slow-symbol}
The function $g$ is real, odd and continuous, $|g| < 1$, and $g(\omega) \to 0$ for $\omega \to \pm\infty$, but only as slowly as $\frac{1}{\log |\omega|}$. So $\sigma$ is continuous with equal limits, and $\sigma(\infty) = 1$. The factor $1 + \frac12 g$ is positive, so $\operatorname{wind} \sigma = 1$. By the theorem $W_\sigma$ is injective on $L^2(0, \infty)$ with one condition.

This does not follow from Chapter 9, because $\sigma - 1$ is not the transform of a function in $L^1(\mathbb{R})$. We first show this for $g$. Suppose $g = \hat h$ with $h \in L^1(\mathbb{R})$. Since $g$ is odd, we may replace $h(x)$ by $\frac12(h(x) - h(-x))$. Then $g(\omega) = 2i \int_0^\infty h(x) \sin(\omega x) \, dx$, and for $R > 1$
$$ \int_1^R \frac{g(\omega)}{\omega} \, d\omega = 2i \int_0^\infty h(x) \int_x^{Rx} \frac{\sin v}{v} \, dv \, dx . $$
The inner integral is bounded for all $x$ and $R$, so the right side is bounded. But the left side is $\int_1^R \frac{d\omega}{(1 + \omega) \log(e + \omega)}$, which grows without bound like $\log \log R$. So $g$ is not such a transform. If $\sigma - 1$ were one, then $\sigma$ and $\frac1t$ would be of the form $\text{constant} + \hat k$ with $k \in L^1(\mathbb{R})$. Products keep this form, and $\frac12 g = \frac{\sigma}{t} - 1$ would have it with the constant 0.
:::

What do we gain compared with @thm:whop-krein, and what do we lose?

| | @thm:whop-krein | @thm:gkrn-half-line |
| --- | --- | --- |
| symbols | $\sigma = 1 - \hat k$ with $k \in L^1$ | all continuous $\sigma$ with equal limits |
| spaces | $L^p(0, \infty)$ for $1 \le p \le \infty$ | only $L^2(0, \infty)$ |
| method | factorization of $\sigma$ | deformation of the curve |
| result | inverse, null vectors and conditions as formulas | the dimensions |
| compact terms | not treated | allowed |
| symbols with a zero | one example (@prop:whop-critical) | never a Fredholm operator |

On $L^2$ an operator with a small symbol has a small norm, because $\lVert W_\sigma \rVert \le \sup |\sigma|$. This is the reason why continuity is enough here. For $p \ne 2$ this bound does not hold.

::: pitfall pit:gkrn-infinity (The point at infinity)
A continuous function $\sigma$ on $\mathbb{R}$ without zeros is not enough. The limit $\sigma(\infty)$ is a value of $a$ too, at $z = 1$, and it must be different from 0. For $\sigma = -\hat k$, that is, for an equation of the first kind on the half-line, $\sigma(\infty) = 0$, and the operator is never a Fredholm operator. If the limits at $-\infty$ and $\infty$ are different, then $a$ has a jump at $z = 1$. @sec:gkrn-systems treats such symbols.
:::

::: check chk:gkrn-half-line
1. Which $a \in C(\mathbb{T})$ belongs to $\sigma(\omega) = \frac{\omega^2}{\omega^2 + 1}$? Is $W_\sigma$ a Fredholm operator?
2. Find the index of $W_\sigma$ for $\sigma(\omega) = \Big( \frac{\omega + i}{\omega - i} \Big)^2$, and the powers of $z$ that belong to null vectors.
3. Show that $W_\sigma^* = W_{\overline{\sigma}}$.
:::
