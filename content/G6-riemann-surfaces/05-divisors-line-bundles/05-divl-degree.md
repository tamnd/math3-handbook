---
title: The degree of a line bundle
---

The degree of a line bundle counts zeros minus poles of a section. This section shows that the same number is an integral over the surface that needs no section.

## Degree

::: definition def:divl-bundle-degree (Degree of a line bundle) {lean="none: the definition needs a meromorphic section of the bundle, and Mathlib has no theorem that one exists"}
Let $L$ be a holomorphic line bundle on a compact Riemann surface $X$, and let $s$ be a nonzero meromorphic section of $L$. The **degree of a line bundle** $L$ is $\deg L = \deg(\operatorname{div} s)$.
:::

The degree does not depend on $s$: another nonzero section is $t = f s$ with a meromorphic function $f$, the quotient of the coordinates, and $\deg(\operatorname{div} f) = 0$ by @thm:divl-principal-degree. For a general $L$ the section $s$ exists by @thm:divl-meromorphic-section, which we did not prove. The bundle $O(D)$ has the section with the divisor $D$, so
$$ \deg O(D) = \deg D $$ {#eq:divl-degree-od}
without that theorem. If $s$ and $t$ are nonzero meromorphic sections of $L$ and $M$, then $\operatorname{div}(s \otimes t) = \operatorname{div} s + \operatorname{div} t$, so $\deg(L \otimes M) = \deg L + \deg M$. The canonical bundle has degree $2g - 2$, and on $\mathbb{P}^1$ the tautological bundle has degree $-1$. If $\deg L < 0$, then $L$ has no holomorphic section but $0$, since the divisor of a holomorphic section is effective.

## Hermitian metrics and curvature

A hermitian metric on $L$ is a hermitian inner product on each fibre $L_p$ that depends smoothly on $p$. In the coordinates over $U_i$ it is a smooth function $h_i > 0$ on $U_i$, and a section $s$ has the length
$$ |s|^2 = h_i \, |s_i|^2 , \qquad h_j = |g_{ij}|^2 \, h_i \quad \text{on } U_i \cap U_j . $$ {#eq:divl-metric}
The second equation follows from $s_i = g_{ij} s_j$. Metrics exist on every $L$: take the metrics $|s_i|^2$ over the $U_i$ and add them with a partition of unity (@thm:pou-partition-exists).

The curvature of the metric is the $2$-form
$$ \Theta = \bar{\partial} \partial \log h_i . $$ {#eq:divl-curvature}
It does not depend on $i$. Let $g = g_{ij}$, a holomorphic function without zeros. Locally $\log |g|^2 = \log g + \log \bar{g}$, so $\partial \log |g|^2 = dg/g$ is holomorphic, and $\bar{\partial}$ of it is $0$. Hence $\bar{\partial} \partial \log h_j = \bar{\partial} \partial \log h_i$ on the overlap, and $\Theta$ is a smooth $2$-form on all of $X$. In a chart $z = x + iy$, @eq:sdf-laplace and $\bar{\partial} \partial = - \partial \bar{\partial}$ give $\Theta = \frac{i}{2} (\Delta \log h_i) \, dx \wedge dy$.

::: theorem thm:divl-degree-curvature (The degree as an integral) {lean="none: Mathlib has no curvature forms and no integration of forms over a surface"}
Let $L$ be a holomorphic line bundle with a hermitian metric on a compact Riemann surface $X$, with a nonzero meromorphic section. Then
$$ \deg L = \frac{i}{2 \pi} \int_X \Theta . $$ {#eq:divl-degree-curvature}
In particular the integral is the same integer for all metrics on $L$.
:::

::: proof
Let $s$ be a nonzero meromorphic section, and let $p_1, \dots, p_m$ be its zeros and poles, with the orders $n_1, \dots, n_m$. On $X \setminus \{ p_1, \dots, p_m \}$ the function $\log |s|^2$ is smooth. There $\log |s|^2 = \log h_i + \log |s_i|^2$ and $\bar{\partial} \partial \log |s_i|^2 = 0$, as for $g$ above. So the form $\alpha = \partial \log |s|^2$ of type $(1, 0)$ satisfies
$$ d \alpha = \bar{\partial} \alpha = \Theta . $$

Choose charts $z_k$ centred at $p_k$, and let $X_\varepsilon$ be $X$ without the discs $|z_k| < \varepsilon$, which are disjoint for small $\varepsilon$. As the boundary of $X_\varepsilon$, each circle $|z_k| = \varepsilon$ runs clockwise, since $X_\varepsilon$ lies outside it. By Stokes's theorem (@thm:stk-stokes)
$$ \int_{X_\varepsilon} \Theta = - \sum_{k=1}^m \oint_{|z_k| = \varepsilon} \alpha , $$ {#eq:divl-stokes}
where the circles on the right run counterclockwise. Near $p_k$ we have $s_i = z_k^{n_k} u$ with $u$ holomorphic and without zeros, so
$$ \alpha = \partial \log h_i + \frac{ds_i}{s_i} = n_k \, \frac{dz_k}{z_k} + \frac{du}{u} + \partial \log h_i . $$
The last two terms are smooth at $p_k$, and their integrals tend to $0$ with $\varepsilon$. So $\oint \alpha \to 2 \pi i \, n_k$. For $\varepsilon \to 0$ this gives $\int_X \Theta = - 2 \pi i \sum_k n_k = - 2 \pi i \deg L$. Multiply by $i/(2 \pi)$.
:::

That the integral does not depend on the metric can also be seen without a section. Two metrics differ by a factor $e^{\varphi}$ with a smooth function $\varphi$ on $X$. Then $\Theta$ changes by $\bar{\partial} \partial \varphi = d(\partial \varphi)$, whose integral over $X$ is $0$ by @eq:sdf-stokes. So the right side of @eq:divl-degree-curvature is defined for every line bundle on $X$, also without @thm:divl-meromorphic-section.

## The Fubini-Study metric

::: proposition prop:divl-fubini-study (The Fubini-Study metric on O(1)) {lean="none: this library has not stated the metric on O(1) and its curvature form yet"}
On the bundle $O(1)$ on $\mathbb{P}^1$ the function $h_0 = 1/(1 + |z|^2)$ defines a hermitian metric. Its curvature satisfies
$$ \frac{i}{2 \pi} \Theta = \frac{1}{\pi} \, \frac{dx \wedge dy}{(1 + |z|^2)^2} , \qquad \frac{1}{\pi} \int_{\mathbb{C}} \frac{dx \, dy}{(1 + x^2 + y^2)^2} = 1 . $$ {#eq:divl-fubini-study}
:::

::: proof
By @eq:divl-on with $n = 1$, $g_{01} = z$. So @eq:divl-metric gives $h_1 = |z|^2/(1 + |z|^2) = 1/(1 + |w|^2)$ on $U_0 \cap U_1$, which extends to a smooth positive function on $U_1$. This is a metric. Next, $\log h_0 = - \log(1 + z \bar{z})$, so
$$ \partial \log h_0 = - \frac{\bar{z} \, dz}{1 + z \bar{z}} , \qquad \Theta = - \frac{d\bar{z} \wedge dz}{(1 + |z|^2)^2} = \frac{dz \wedge d\bar{z}}{(1 + |z|^2)^2} = \frac{-2i \, dx \wedge dy}{(1 + |z|^2)^2} , $$
with $\frac{\partial}{\partial \bar{z}} \frac{\bar{z}}{1 + z \bar{z}} = \frac{1}{(1 + z \bar{z})^2}$ and @eq:sdf-area. Multiplication by $i/(2 \pi)$ gives the first formula. In polar coordinates the integral over the disc $|z| < R$ is
$$ \frac{1}{\pi} \int_0^{2 \pi} \int_0^R \frac{r \, dr \, d\theta}{(1 + r^2)^2} = \Big[ - \frac{1}{1 + r^2} \Big]_0^R = \frac{R^2}{1 + R^2} , $$ {#eq:divl-fs-disc}
which tends to $1$ for $R \to \infty$.
:::

So $\deg O(1) = 1$, as @eq:divl-degree-od says. The metric is natural: on the tautological bundle $O(-1)$ the vector $(z, 1)$ has the squared length $|z|^2 + 1$ in $\mathbb{C}^2$, and the dual metric is $h_0$. The density in @eq:divl-fubini-study is the area of the unit sphere under stereographic projection, divided by its total $4 \pi$. @fig:divl-fubini-study shows it. The metric $h_0^n$ on $O(n)$ has $n$ times the curvature, so its integral is $n$.

::: figure fig:divl-fubini-study {fig=g6-divl-fubini-study width=0.95}
(a) The density $1/(\pi (1 + |z|^2)^2)$ along the real axis. Over the whole plane its integral is $1 = \deg O(1)$. (b) The part $R^2/(1 + R^2)$ of the integral over the disc $|z| < R$. The unit disc, a hemisphere of $\mathbb{P}^1$, has the part $\frac{1}{2}$.
:::

::: check chk:divl-degree
1. Find the degree of the bundle on $\mathbb{P}^1$ with the transition function $g_{10} = 5 z^3$.
2. Let $L$ have degree $0$ on a compact surface and a holomorphic section $s \neq 0$. Show that $L$ is trivial.
3. Show that $h = 1$ defines a metric on the canonical bundle of $\mathbb{C}/\Lambda$ with $|dz| = 1$, and find its curvature.
:::
