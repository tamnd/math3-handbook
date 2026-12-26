---
title: Convolution on the half-line
---

In the opening example the kernel is $f(t - s)$. It does not depend on the date, but only on the time that has passed. Now we study kernels $a(t - s)$ for all $t \ge 0$, and we ask what happens for large $t$. We also drop the continuity, since many densities jump.

Let $L^1_{\mathrm{loc}}$ be the set of measurable functions on $(0, \infty)$ that are integrable on $(0, T)$ for each $T > 0$. Functions that are equal almost everywhere are the same. For $a, b \in L^1_{\mathrm{loc}}$ let
$$ (a * b)(t) = \int_0^t a(t - s) \, b(s) \, ds . $$ {#eq:volt-convolution}
If we extend $a$ and $b$ by 0 to $t < 0$, this is the convolution of N6. For $t < T$ it needs the values on $(0, T)$ only. So @prop:fub-convolution-l1 shows that the integral exists for almost every $t$ and that $a * b \in L^1_{\mathrm{loc}}$. The product is commutative and associative.

::: definition def:volt-laplace (Laplace transform) {lean="none: Mathlib has no Laplace transform on a half-line as a function of a complex number"}
Let $c \in \mathbb{R}$, and let $e^{-ct} a(t)$ be integrable on $(0, \infty)$. The **Laplace transform** of $a$ is
$$ \hat a(z) = \int_0^\infty e^{-zt} \, a(t) \, dt , \qquad \operatorname{Re} z \ge c . $$ {#eq:volt-laplace}
:::

Two rules are enough for us. If $e^{-ct} a$ and $e^{-ct} b$ are integrable, then so is $e^{-ct} (a * b)$, since $e^{-ct}(a * b) = (e^{-ct} a) * (e^{-ct} b)$, and
$$ \widehat{a * b}(z) = \hat a(z) \, \hat b(z) \qquad (\operatorname{Re} z \ge c) $$ {#eq:volt-laplace-product}
by Fubini's theorem. If $\hat a = \hat b$ on the line $\operatorname{Re} z = c$, then $a = b$. For $z = c + 2\pi i \xi$ the number $\hat a(z)$ is the Fourier transform of $e^{-ct} a(t)$ at $\xi$, and @cor:ftr-injective applies.

::: proposition prop:volt-convolution-resolvent (The resolvent of a convolution kernel) {lean="none: Mathlib has no Volterra equations"}
Let $a \in L^1_{\mathrm{loc}}$.

1. There is exactly one $r \in L^1_{\mathrm{loc}}$ with $r = a + a * r$. It is the **resolvent** of $a$.
2. For each $g \in L^1_{\mathrm{loc}}$ the equation $u = g + a * u$ has exactly one solution in $L^1_{\mathrm{loc}}$, and it is $u = g + r * g$. If $g$ is continuous on $[0, \infty)$, then so is $u$.
3. Let $c \in \mathbb{R}$ with $\int_0^\infty e^{-ct} |a(t)| \, dt < 1$. Then $e^{-ct} r$ is integrable on $(0, \infty)$, and
$$ \hat r(z) = \frac{\hat a(z)}{1 - \hat a(z)} \qquad (\operatorname{Re} z \ge c) . $$ {#eq:volt-resolvent-transform}
:::

::: proof
Let $0 < T \le \infty$ and $c \in \mathbb{R}$, and let $q = \int_0^T e^{-ct} |a(t)| \, dt < 1$. Let $X$ be the space of functions on $(0, T)$ with the finite norm $\lVert u \rVert = \int_0^T e^{-ct} |u(t)| \, dt$. The map $u \mapsto e^{-ct} u$ takes $X$ onto $L^1(0, T)$ and keeps the norm, so $X$ is a Banach space. By @prop:fub-convolution-l1 for the functions $e^{-ct} a$ and $e^{-ct} u$, the map $Au = a * u$ satisfies $\lVert Au \rVert \le q \lVert u \rVert$. So the series $\sum \lVert A^n \rVert$ is finite, and by @prop:cmap-neumann $I - A$ is a bijection of $X$.

*Parts 1 and 2.* For $T < \infty$ the space $X$ is $L^1(0, T)$ with an equivalent norm. As $c \to \infty$, $q \to 0$ by dominated convergence, so we can choose $c$ with $q < 1$. So for each $T < \infty$ and each $g \in L^1_{\mathrm{loc}}$ the equation $u = g + a * u$ has exactly one solution in $L^1(0, T)$. The restriction of the solution for $T' > T$ to $(0, T)$ is the solution for $T$. So these solutions fit together to exactly one solution in $L^1_{\mathrm{loc}}$. The choice $g = a$ gives $r$. For $u = g + r * g$ we compute
$$ a * u = a * g + (a * r) * g = a * g + (r - a) * g = r * g = u - g . $$
Let $g$ be continuous. As $t' \to t$, the integral $(r * g)(t') = \int_0^\infty r(s) \, g(t' - s) \mathbf{1}_{\{s < t'\}} \, ds$ converges to $(r * g)(t)$ by dominated convergence. So $u$ is continuous.

*Part 3.* Now take $T = \infty$. The equation $r = a + a * r$ has a solution in $X$, and by part 1 this is the resolvent. So $e^{-ct} r$ is integrable. The rule @eq:volt-laplace-product gives $\hat r = \hat a + \hat a \hat r$ for $\operatorname{Re} z \ge c$. There $|\hat a(z)| \le q < 1$, so we may divide by $1 - \hat a(z)$.
:::

If $a$ is continuous on $[0, \infty)$, then $r(t - s)$ is the resolvent kernel of $a(t - s)$ in the sense of @thm:volt-resolvent. The iterated kernels are $k_n(t, s) = a^{*n}(t - s)$, where $a^{*n} = a * a * \cdots * a$ has $n$ factors. For $a(t) = t^{\beta - 1} / \Gamma(\beta)$ the rule @eq:volt-beta-integral of @sec:volt-weak says $a^{*n}(t) = t^{n\beta - 1} / \Gamma(n\beta)$.

::: example ex:volt-lamps-transform (The lamps again)
Let $f(t) = t e^{-t}$. Then $\hat f(z) = \frac{1}{(1 + z)^2}$ for $\operatorname{Re} z > -1$. By @eq:volt-lamps the function $h$ is the resolvent of $f$. For $c > 0$ the hypothesis of part 3 holds, since $\int_0^\infty e^{-ct} f = (1 + c)^{-2} < 1$. So for $\operatorname{Re} z > 0$
$$ \hat h(z) = \frac{\hat f(z)}{1 - \hat f(z)} = \frac{1}{(1 + z)^2 - 1} = \frac{1}{z (z + 2)} = \frac12 \Big( \frac1z - \frac{1}{z + 2} \Big) . $$ {#eq:volt-lamps-transform}
This is the transform of $\frac12 (1 - e^{-2t})$, and the transform determines the function. So $h(t) = \frac12 (1 - e^{-2t})$. The limit $\frac12$ comes from the pole at $z = 0$.
:::

::: example ex:volt-exponential-kernel (One exponential)
Let $a(t) = \lambda e^{-t}$ with $\lambda \in \mathbb{C}$. Then $\hat a(z) = \frac{\lambda}{1 + z}$ and
$$ \hat r(z) = \frac{\lambda}{1 + z - \lambda} , \qquad r(t) = \lambda e^{(\lambda - 1) t} . $$
The kernel always tends to 0 at the same speed, and the resolvent does not. For $\lambda = 2$ it is $2 e^t$, and it grows. For $\lambda = 1$ it is the constant 1. For $\lambda = -2$ it is $-2 e^{-3t}$, though $\int_0^\infty |a| = 2$ is the same as for $\lambda = 2$. So the size of $a$ does not decide if $r$ is integrable. The zero of $1 - \hat a$ at $z = \lambda - 1$ does.
:::

::: check chk:volt-convolution
1. Compute $1 * 1$ and $1 * 1 * 1$ on $(0, \infty)$, and find the resolvent of $a = 1$ with the Laplace transform.
2. Let $a(t) = e^{t^2}$. Show that no $c$ satisfies the hypothesis of part 3. Does $a$ have a resolvent?
3. Let $a \in L^1_{\mathrm{loc}}$ be real with $a \ge 0$. Show that $r \ge a$.
:::
