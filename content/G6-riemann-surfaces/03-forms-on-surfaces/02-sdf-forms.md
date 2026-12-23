---
title: Forms of type (1, 0) and (0, 1)
---

A Riemann surface is a smooth surface, so it has the differential forms of G4. The complex structure splits each complex $1$-form into two parts, one that behaves like $dz$ and one that behaves like $d\bar{z}$. The exterior derivative splits in the same way.

## Complex forms

Let $X$ be a Riemann surface. By @prop:rsurf-orientable it is an oriented smooth surface, on which every complex chart $z = x + i y$ is positive. A complex $k$-form on $X$ is a sum $\omega = \alpha + i \beta$ of two $k$-forms $\alpha$ and $\beta$ in the sense of @def:dfm-k-form. For $k = 1$ its value $\omega_p$ at a point is an $\mathbb{R}$-linear map $T_p X \to \mathbb{C}$, a combination of [[cotangent-space|covectors]] with complex coefficients (@def:tgt-cotangent-space). The wedge product, the exterior derivative (@def:dfm-exterior-derivative), pullbacks and integrals extend by $\mathbb{C}$-linearity, and $\bar{\omega} = \alpha - i \beta$. In this chapter forms are smooth and complex unless we say otherwise.

In a chart $z = x + i y$ put $dz = dx + i \, dy$ and $d\bar{z} = dx - i \, dy$. Then $dx = \frac{1}{2} (dz + d\bar{z})$ and $dy = \frac{1}{2i} (dz - d\bar{z})$. So each $1$-form is, on the domain of the chart,
$$ P \, dx + Q \, dy = \tfrac{1}{2} (P - i Q) \, dz + \tfrac{1}{2} (P + i Q) \, d\bar{z} . $$ {#eq:sdf-type-split}
For $2$-forms, $dx \wedge dx = 0 = dy \wedge dy$ gives
$$ dz \wedge d\bar{z} = -2 i \, dx \wedge dy , \qquad dx \wedge dy = \tfrac{i}{2} \, dz \wedge d\bar{z} . $$ {#eq:sdf-area}

Let $w$ be another chart. On the overlap $w$ is a holomorphic function of $z$, with derivative $w' = dw/dz$, and the Cauchy-Riemann equations give
$$ dw = w' \, dz , \qquad d\bar{w} = \overline{w'} \, d\bar{z} , \qquad dw \wedge d\bar{w} = |w'|^2 \, dz \wedge d\bar{z} . $$ {#eq:sdf-chart-change}
So a multiple of $dz$ is a multiple of $dw$, and a multiple of $d\bar{z}$ is a multiple of $d\bar{w}$.

::: definition def:sdf-type (Type of a 1-form) {lean="none: Mathlib has no differential forms on a manifold, so it has no forms of type (1, 0) and (0, 1)"}
A $1$-form $\omega$ on $X$ is a **form of type (1, 0)** if in each chart it is $f \, dz$ with a smooth function $f$. It is a **form of type (0, 1)** if in each chart it is $f \, d\bar{z}$. We also say that $\omega$ has type $(1, 0)$ or $(0, 1)$. By @eq:sdf-chart-change it is enough to check the charts of one atlas.
:::

By @eq:sdf-type-split each $1$-form is $\omega = \omega^{1,0} + \omega^{0,1}$ with parts of the two types. The parts are unique, since $dz$ and $d\bar{z}$ are linearly independent over $\mathbb{C}$ at each point. So they do not depend on the chart. If $\omega$ has type $(1, 0)$, then $\bar{\omega}$ has type $(0, 1)$. If $\omega$ and $\eta$ have the same type, then $\omega \wedge \eta = 0$, since $dz \wedge dz = 0$.

The types can be read without a chart. In a chart, the tangent vector $a \, \partial_x + b \, \partial_y$ corresponds to the complex number $a + i b$, and by @eq:sdf-chart-change multiplication by $i$ does not depend on the chart. Write $J \colon T_p X \to T_p X$ for it, so $J \partial_x = \partial_y$ and $J \partial_y = -\partial_x$. Then $dz(J v) = i \, dz(v)$ and $d\bar{z}(J v) = - i \, d\bar{z}(v)$. So $\omega$ has type $(1, 0)$ when each $\omega_p$ is $\mathbb{C}$-linear, and type $(0, 1)$ when each $\omega_p$ is antilinear (@fig:sdf-type).

::: figure fig:sdf-type {fig=g6-sdf-type width=0.95}
The real covector $\alpha = 1.2 \, dx + 0.8 \, dy$ and its two parts, as maps from the unit circle of tangent vectors $v = e^{it}$ to $\mathbb{C}$. (a) $\alpha^{1,0}(v) = a e^{it}$ with $a = 0.6 - 0.4 i$ turns with $v$. (b) $\alpha^{0,1}(v) = \bar{a} e^{-it}$ turns against $v$. (c) Their sum $\alpha(v) = 2 \operatorname{Re}(a e^{it})$ stays on the real axis, between $-2|a|$ and $2|a|$. The dots are the values at $t = 0$, $\pi/4$ and $\pi/2$.
:::

## The operators ∂ and ∂̄

Let $f$ be a smooth function on $X$. The two parts of $df$ are, in a chart, given by the [[wirtinger-derivatives]] (@def:hol-wirtinger): with $P = f_x$ and $Q = f_y$, @eq:sdf-type-split reads
$$ df = \frac{\partial f}{\partial z} \, dz + \frac{\partial f}{\partial \bar{z}} \, d\bar{z} . $$ {#eq:sdf-df-split}

::: definition def:sdf-dolbeault (The operators $\partial$ and $\bar{\partial}$) {lean="none: Mathlib has no differential forms on a manifold and no exterior derivative of such forms"}
For a function $f$ on $X$, $\partial f$ is the part of type $(1, 0)$ of $df$, and $\bar{\partial} f$ is the part of type $(0, 1)$. For a $1$-form $\omega$, put
$$ \partial \omega = d(\omega^{0,1}) , \qquad \bar{\partial} \omega = d(\omega^{1,0}) . $$ {#eq:sdf-dolbeault}
The operator $\bar{\partial}$ is the **Dolbeault operator** of $X$.
:::

So $d = \partial + \bar{\partial}$ on functions and on $1$-forms. In a chart, let $\omega = f \, dz + g \, d\bar{z}$ and write $f_{\bar{z}} = \partial f/\partial \bar{z}$, $g_z = \partial g/\partial z$. Then $\bar{\partial} \omega = df \wedge dz = f_{\bar{z}} \, d\bar{z} \wedge dz$ and $\partial \omega = dg \wedge d\bar{z} = g_z \, dz \wedge d\bar{z}$. By definition $\partial \partial f = d((\partial f)^{0,1}) = 0$, and in the same way $\bar{\partial} \bar{\partial} f = 0$. Since $d(df) = 0$ (@thm:dfm-dd-zero), it follows that $\partial \bar{\partial} f = - \bar{\partial} \partial f$. In a chart
$$ \partial \bar{\partial} f = \frac{\partial^2 f}{\partial z \, \partial \bar{z}} \, dz \wedge d\bar{z} = - \frac{i}{2} \Big( \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} \Big) \, dx \wedge dy , $$ {#eq:sdf-laplace}
because $4 \, \partial^2 f/\partial z \, \partial \bar{z}$ is the Laplacian $\Delta f = f_{xx} + f_{yy}$. The function $\Delta f$ depends on the chart, but the form $\partial \bar{\partial} f$ does not. So one can speak of harmonic functions on a Riemann surface.

::: proposition prop:sdf-holomorphic-dbar (Holomorphic functions) {lean="none: the statement uses the Dolbeault operators on forms on a surface, which Mathlib does not have"}
Let $f$ be a smooth function on a Riemann surface $X$. Then $f$ is holomorphic if and only if $\bar{\partial} f = 0$, and in that case $df = \partial f$.
:::

::: proof
By @eq:sdf-df-split, $\bar{\partial} f = 0$ if and only if $\partial f/\partial \bar{z} = 0$ in each chart. For a smooth $f$, this is the pair of Cauchy-Riemann equations, so it says that $f$ is holomorphic in each chart (@thm:hol-cauchy-riemann). Then $df = \partial f + \bar{\partial} f = \partial f$.
:::

A holomorphic map $F \colon X \to Y$ respects all of this. In charts $w = F(z)$, so $F^* dw = F'(z) \, dz$ and $F^* d\bar{w} = \overline{F'(z)} \, d\bar{z}$. So $F^*$ keeps the types, and since $F^* d = d F^*$ (@thm:dfm-pullback-d), also $F^* \partial = \partial F^*$ and $F^* \bar{\partial} = \bar{\partial} F^*$.

::: check chk:sdf-forms
1. Split $dx$ and $x \, dx + y \, dy$ into their parts of type $(1, 0)$ and $(0, 1)$ on $\mathbb{C}$.
2. Compute $\bar{\partial} f$ and $\partial \bar{\partial} f$ for $f = |z|^2$.
3. Let $f$ be smooth with $\partial f = 0$. Show that $\bar{f}$ is holomorphic.
:::
