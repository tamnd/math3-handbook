---
title: Rectifiable and integral currents
---

The flow of @ex:curr-spread is no surface. For the problem of least area we want currents that live on the rectifiable sets of Chapter 4 and count sheets with whole numbers.

## Definitions

::: definition def:curr-rectifiable (Rectifiable current)
Let $1 \le m \le n$. A current $T \in \mathcal{D}_m(U)$ with compact support is *rectifiable* if there are

- an $m$-rectifiable set $E \subset U$,
- a measurable function $\theta \colon E \to \{1, 2, 3, \dots\}$, the *multiplicity*, with $\int_E \theta \, d\mathcal{H}^m < \infty$,
- a measurable map $\tau$ on $E$, the *orientation*, for which $\tau(x) = u_1 \wedge \dots \wedge u_m$ with an orthonormal basis of $T_xE$ at $\mathcal{H}^m$-almost every $x$,

such that
$$ T(\omega) = \int_E \langle \omega, \tau \rangle \, \theta \, d\mathcal{H}^m \qquad \text{for } \omega \in \mathcal{D}^m(U) . $$ {#eq:curr-rectifiable}
A rectifiable current of dimension $0$ is a finite sum $\sum_i z_i [\![p_i]\!]$ with whole numbers $z_i$.
:::

Some books say integer multiplicity current for this, and allow real $\theta$ in a rectifiable current. The plane $T_xE$ has two orientations, and $\tau$ chooses one of them. Since $\theta \ge 1$, the set $E$ has finite measure.

The field $\tau$ is simple, so $\lVert \tau \rVert = 1$. By the uniqueness in @prop:curr-finite-mass
$$ \lVert T \rVert = \theta \, \mathcal{H}^m \llcorner E , \qquad \vec{T} = \tau , \qquad \mathbf{M}(T) = \int_E \theta \, d\mathcal{H}^m . $$ {#eq:curr-rectifiable-mass}
So $T$ determines $E$ up to a null set, and $\theta$ and $\tau$ almost everywhere.

A sum of two rectifiable currents is rectifiable. At almost every point that belongs to both sets the tangent planes are equal (@cor:rcfb-locality), so the two orientations are equal or opposite, and the multiplicities add or subtract. Points where they cancel leave the set. An infinite sum of rectifiable currents with supports in one compact set is rectifiable if the sum of the masses is finite.

::: definition def:curr-integral (Integral current)
An **integral current** is a rectifiable current $T$ whose boundary $\partial T$ is rectifiable too. For $m = 0$ every rectifiable current is integral.
:::

An integral current is normal. The boundary theorem of Chapter 9 says that the second condition is weaker than it looks: a rectifiable current with a boundary of finite mass is integral. The boundary of an integral current is integral, because $\partial \partial T = 0$. Compact oriented surfaces with boundary give integral currents. So do *polyhedral chains*, the finite sums $\sum_i z_i [\![\sigma_i]\!]$ of oriented $m$-dimensional simplices with whole $z_i$.

## Images

::: proposition prop:curr-rectifiable-image (Images of rectifiable currents) {lean="none: Mathlib has no currents and no rectifiable sets"}
Let $T \in \mathcal{D}_m(\mathbb{R}^n)$ with $m \ge 1$ be rectifiable with $\mathbf{M}(\partial T) < \infty$, given by $E, \theta, \tau$. Let $f \colon \mathbb{R}^n \to \mathbb{R}^p$ be Lipschitz. Then
$$ f_\# T(\omega) = \int_E \langle \omega \circ f, \, \Lambda_m(d^E f) \, \tau \rangle \, \theta \, d\mathcal{H}^m , $$ {#eq:curr-rectifiable-image}
and $f_\# T$ is rectifiable. Almost every point $y$ of its set lies in $f(E)$, and its multiplicity there is $\big| \sum_x \pm \theta(x) \big|$ over the $x \in E$ with $f(x) = y$. The image of an integral current is integral.
:::

::: proof
If $p < m$, then $\mathbb{R}^p$ has no $m$-forms and no $m$-vectors except $0$, and both sides are $0$. Let $p \ge m$.

*Flat pieces.* Let $\varphi \in C_c^\infty(\mathbb{R}^m)$ and $S = [\![\mathbb{R}^m]\!] \llcorner \varphi$, a normal current. Let $g \colon \mathbb{R}^m \to \mathbb{R}^p$ be Lipschitz with mollifications $g_j$. For these, $g_{j\#} S(\omega) = \int \varphi \, \langle \omega \circ g_j, \partial_1 g_j \wedge \dots \wedge \partial_m g_j \rangle \, dy$. The derivatives of $g_j$ are the mollifications of those of $g$ (@thm:lipf-rademacher). So they are bounded, and by @prop:lsp-mollify on balls a subsequence converges almost everywhere to those of $g$. So by dominated convergence
$$ g_\# S(\omega) = \int_{\mathbb{R}^m} \varphi \, \langle \omega \circ g, \, \partial_1 g \wedge \dots \wedge \partial_m g \rangle \, dy . $$ {#eq:curr-flat-piece}

*Formula.* Let $K = K_i$ be a piece of $E$ from @lem:rcfb-pieces, in the image of a graph map $g$. Extend the function of the graph to $\mathbb{R}^m$ as a Lipschitz function, so that $g$ stays injective. By the area formula $T \llcorner K$ is integration as in @eq:curr-flat-piece, with $\rho = \pm \theta \circ g \in L^1(\mathbb{R}^m)$ in place of $\varphi$, and $\rho = 0$ outside $g^{-1}(K)$. Take $\varphi_j \in C_c^\infty(\mathbb{R}^m)$ with $\varphi_j \to \rho$ in $L^1$, and $N_j = g_\#([\![\mathbb{R}^m]\!] \llcorner \varphi_j)$. Then $\mathbf{M}(N_j - T \llcorner K) \to 0$. By @prop:curr-lipschitz-image, $f_\# N_j = (f \circ g)_\#([\![\mathbb{R}^m]\!] \llcorner \varphi_j)$. Use @eq:curr-flat-piece for $f \circ g$ and let $j \to \infty$. By @eq:rcfb-chain, $f_\# N_j(\omega)$ converges to the right side of @eq:curr-rectifiable-image with $K$ in place of $E$. Finite sums over $i$ approximate $T$ in mass. So there are normal currents $N$ with supports in one compact set, with $\mathbf{M}(T - N)$ as small as we like, for which $f_\# N(\omega)$ is as near as we like to the right side of @eq:curr-rectifiable-image. Since $T - N$ is normal, $|f_\# T(\omega) - f_\# N(\omega)| \le \operatorname{Lip}(f)^m \, \mathbf{M}(T - N) \sup \lVert \omega \rVert$. This proves the formula.

*Multiplicity.* Points with $J^E f = 0$ add nothing to @eq:curr-rectifiable-image. At the other points $\Lambda_m(d^E f) \tau = J^E f \, \zeta$ with a simple unit $m$-vector $\zeta(x)$ of the plane $d^E f(T_xE)$. By @thm:rcfb-area
$$ f_\# T(\omega) = \int_{f(E)} \Big\langle \omega(y), \, \sum_{x \in E, \, f(x) = y} \theta(x) \zeta(x) \Big\rangle \, d\mathcal{H}^m(y) , $$ {#eq:curr-image-sum}
and the sum is finite for almost every $y$. The set $F = f(E)$ is rectifiable with $\mathcal{H}^m(F) < \infty$. We claim that for almost every $y \in F$ every $x$ in the sum has $\zeta(x) = \pm \tau_F(y)$, where $\tau_F$ is an orientation of $F$. Cover $F$ up to a null set by pieces $K'_1, K'_2, \dots$, which lie in $C^1$ graphs $G'_l$. For a piece $K = g(A)$ of $E$ almost every $u \in A \cap (f \circ g)^{-1}(K'_l)$ is a density point of this set at which $f \circ g$ is differentiable. Difference quotients along the set show that the derivative maps into the tangent plane of $G'_l$, which is $T_yF$ for almost every $y \in K'_l$. The exceptional $x$ with $J^E f(x) > 0$ form a null set, and so do their images, by the area formula. The dimensions are equal, so $\zeta(x)$ is an orientation of $T_yF$.

So the sum in @eq:curr-image-sum is a whole multiple $z(y) \tau_F(y)$ with $z(y) = \sum_x \pm \theta(x)$. The set where $z \ne 0$, the multiplicity $|z|$ and the orientation $\pm \tau_F$ give a rectifiable current. If $T$ is integral, then $\partial f_\# T = f_\# \partial T$ is rectifiable by the same result, and for $m = 1$ it is a finite sum of points.
:::

If $T$ is rectifiable, then $[\![0, 1]\!] \times T$ is rectifiable, with the set $[0, 1] \times E$, the orientation $\partial_t \wedge \tau$ and the same multiplicity. This follows from the area formula for the maps $(t, u) \mapsto (t, g(u))$.

::: corollary cor:curr-integral-cone (Cones over integral currents) {lean="none: Mathlib has no currents"}
Let $m \ge 1$ and let $T \in \mathcal{D}_m(\mathbb{R}^n)$ be integral with $\partial T = 0$. Then every cone $C_a(T)$ is integral, with the boundary $T$.
:::

::: proof
By @eq:curr-product-boundary the boundary of $[\![0, 1]\!] \times T$ is $[\![1]\!] \times T - [\![0]\!] \times T$. So this rectifiable current is integral, and its image $C_a(T)$ is integral by @prop:curr-rectifiable-image, if we change $h$ far from the support to make it Lipschitz. The boundary is $T$ by @cor:curr-cone.
:::

::: check chk:curr-integral
1. Give $E$, $\theta$ and $\tau$ for $\partial([\![p, q, r_1]\!] + [\![p, q, r_2]\!] + [\![p, q, r_3]\!])$ in @ex:curr-triangles.
2. Is $\frac12 [\![S]\!]$ for a circle $S$ a normal current? Is it an integral current?
3. The projection of a circle to a line gives the image $0$. Which sum in @eq:curr-image-sum shows this?
:::
