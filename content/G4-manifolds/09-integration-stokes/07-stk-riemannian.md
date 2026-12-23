---
title: Integration on Riemannian manifolds
---

The sphere of radius $r$ in the spherical chart has the induced metric $g = r^2 \, d\varphi^2 + r^2 \sin^2\varphi \, d\theta^2$. A small coordinate rectangle has the sides $r \, d\varphi$ and $r \sin\varphi \, d\theta$, at a right angle, so its area is $r^2 \sin\varphi \, d\varphi \, d\theta$, and $\sqrt{\det g} = r^2 \sin\varphi$. On an oriented Riemannian manifold this factor gives one volume form, and with it we integrate functions, measure volumes, and prove a divergence theorem without coordinates.

## The Riemannian volume form

::: definition def:stk-riemannian-volume (Riemannian volume form) {lean="none: this library has orientations and volume forms, but not the Riemannian volume form"}
Let $(M, g)$ be an oriented Riemannian manifold of dimension $n \ge 1$ (@def:tlie-riemannian-metric). Its **Riemannian volume form** $dV_g$ is the $n$-form with $dV_g(e_1, \dots, e_n) = 1$ for each positive orthonormal basis of each tangent space. The volume of $M$ is $\operatorname{Vol}(M) = \int_M dV_g$, and a function $f$ with compact support has the integral $\int_M f \, dV_g$.
:::

The form exists and is unique. Two positive orthonormal bases differ by an orthogonal matrix with the determinant $1$, so the value $1$ on one of them fixes the value on all bases. In a positive chart, let $\partial_i = \sum_j A_{ji} e_j$ for a positive orthonormal basis $(e_j)$. Then $g_{ij} = (A^{\mathsf T} A)_{ij}$, so $\det(g_{ij}) = (\det A)^2$, and $dV_g(\partial_1, \dots, \partial_n) = \det A > 0$. So
$$ dV_g = \sqrt{\det(g_{ij})} \, dx^1 \wedge \dots \wedge dx^n , $$ {#eq:stk-volume-chart}
which is smooth. For an oriented surface in $\mathbb{R}^3$ with the induced metric, $dV_g$ is the area form $dA$ of @lem:stk-dictionary. The sphere of radius $r$ has the area $\int_0^{2\pi}\!\int_0^\pi r^2 \sin\varphi \, d\varphi \, d\theta = 4\pi r^2$, and the torus has the area $4\pi^2 R r$ of @prop:stk-torus-area.

::: example ex:stk-so3-volume (The volume of the rotation group)
Give $SO(3)$ the bi-invariant metric of @ex:tlie-so3-metric, induced from $\mathbb{R}^9$ with $\langle A, B \rangle = \operatorname{tr}(A^{\mathsf T} B)$. By @prop:smf-so3-ball the rotation $\exp(\hat w)$, by the angle $t = |w|$ about the axis $w/|w|$, gives a chart on the open ball $|w| < \pi$, which misses the rotations by the angle $\pi$, a set of dimension $2$. In this chart the density of @eq:stk-volume-chart is
$$ \sqrt{\det g} = 2\sqrt{2} \cdot \frac{2(1 - \cos t)}{t^2} . $$
At $w = 0$ it is $2\sqrt{2}$, since $\hat e_1, \hat e_2, \hat e_3$ are orthogonal of length $\sqrt{2}$ in $\mathbb{R}^9$. The factor $2(1 - \cos t)/t^2$ comes from the differential of $\exp$, and we do not derive it here. We check it numerically instead: the program `SO3Density` computes $\sqrt{\det g}$ from the derivatives of the rotation, and it agrees with the formula to $10^{-8}$. In spherical coordinates of $w$, by @lem:stk-null-sets,
$$ \operatorname{Vol}(SO(3)) = 2\sqrt{2} \int_0^\pi \frac{2(1 - \cos t)}{t^2} \, 4\pi t^2 \, dt = 2\sqrt{2} \cdot 4\pi \cdot 2\pi = 16\sqrt{2} \, \pi^2 \approx 223.3 . $$
With the metric $\frac{1}{2} \operatorname{tr}(A^{\mathsf T} B)$, for which $\hat e_1, \hat e_2, \hat e_3$ are orthonormal, the volume is $8\pi^2$.
:::

## Divergence and the Laplace operator

On $\mathbb{R}^n$ the divergence measures how a flow changes the volume: $\mathcal{L}_X \mathrm{vol} = (\operatorname{div} X) \, \mathrm{vol}$ (@prop:dfm-divergence-free). On a Riemannian manifold we take this as the definition.

::: definition def:stk-divergence (Divergence and the Laplace-Beltrami operator) {lean="none: the definition uses the Lie derivative, which this library has not defined yet"}
Let $(M, g)$ be an oriented Riemannian manifold, and let $X$ be a vector field on $M$. The **divergence on a Riemannian manifold** of $X$ is the function $\operatorname{div} X$ with
$$ \mathcal{L}_X dV_g = (\operatorname{div} X) \, dV_g . $$ {#eq:stk-divergence}
The **Laplace-Beltrami operator** takes a function $f$ to $\Delta f = \operatorname{div}(\operatorname{grad} f)$.
:::

By Cartan's formula (@thm:dfm-cartan), $\mathcal{L}_X dV_g = d(i_X dV_g) + i_X(d \, dV_g) = d(i_X dV_g)$, since $d \, dV_g$ is an $(n + 1)$-form on an $n$-manifold. In a chart with $\sqrt{g} = \sqrt{\det(g_{ij})}$, @eq:dfm-interior-covectors gives $i_X dV_g = \sum_i (-1)^{i-1} \sqrt{g} X^i \, dx^1 \wedge \dots \wedge \widehat{dx^i} \wedge \dots \wedge dx^n$, and $d$ of it is
$$ \operatorname{div} X = \frac{1}{\sqrt{g}} \sum_{i} \frac{\partial (\sqrt{g} X^i)}{\partial x^i} , \qquad \Delta f = \frac{1}{\sqrt{g}} \sum_{i, j} \frac{\partial}{\partial x^i} \Big( \sqrt{g} \, g^{ij} \frac{\partial f}{\partial x^j} \Big) . $$ {#eq:stk-divergence-chart}
On $\mathbb{R}^n$ these are the divergence and the [[laplacian|Laplacian]] of N2. The formulas do not use the orientation, so the divergence and $\Delta$ are defined on every Riemannian manifold.

::: theorem thm:stk-divergence (The divergence theorem on a Riemannian manifold) {lean="none: the proof needs the Stokes theorem on manifolds, which Mathlib does not have"}
Let $(M, g)$ be a compact oriented Riemannian manifold with boundary. Let $\partial M$ have the induced metric, the boundary orientation and the outward unit normal $N$. For each vector field $X$ on $M$,
$$ \int_M (\operatorname{div} X) \, dV_g = \int_{\partial M} \langle X, N \rangle \, dV_{\partial M} . $$ {#eq:stk-divergence-theorem}
:::

::: proof
By @eq:stk-divergence and Cartan's formula, $(\operatorname{div} X) \, dV_g = d(i_X dV_g)$, and Stokes's theorem gives $\int_M (\operatorname{div} X) \, dV_g = \int_{\partial M} \iota^*(i_X dV_g)$. At $p \in \partial M$ write $X = \langle X, N \rangle N + T$ with $T$ tangent to $\partial M$. On $n - 1$ vectors of $T_p\partial M$, $i_T dV_g$ is $0$, since $n$ vectors of a space of dimension $n - 1$ are dependent. For a positive orthonormal basis $(e_1, \dots, e_{n-1})$ of $T_p\partial M$, the basis $(N, e_1, \dots, e_{n-1})$ of $T_pM$ is positive and orthonormal, so $(i_N dV_g)(e_1, \dots, e_{n-1}) = 1$. So $\iota^*(i_X dV_g) = \langle X, N \rangle \, dV_{\partial M}$.
:::

::: example ex:stk-cap (A cap of the sphere)
Let $Y = \operatorname{grad} z = e_3 - z p$ on $S^2$ (@eq:tlie-gradient-height). By @eq:dfm-gradient-lie, $\mathcal{L}_Y \omega = -2z \, \omega$, so $\operatorname{div} Y = -2z$ and $\Delta z = -2z$. Let $D$ be the cap $z \ge c$, with $-1 < c < 1$. By Archimedes, the area between the heights $z$ and $z + dz$ is $2\pi \, dz$, so
$$ \int_D (\operatorname{div} Y) \, dA = \int_c^1 (-2z) \, 2\pi \, dz = -2\pi(1 - c^2) . $$
The boundary circle $z = c$ has the length $2\pi\sqrt{1 - c^2}$. The outward normal $N$ of the cap points south along the meridian, and $Y$ points north with the length $\sqrt{1 - c^2}$, so $\langle Y, N \rangle = -\sqrt{1 - c^2}$. The flux is $-2\pi(1 - c^2)$, as @thm:stk-divergence says. @fig:stk-divergence draws the field and the cap.
:::

::: figure fig:stk-divergence {fig=g4-stk-divergence width=1.0}
The divergence theorem on a cap of $S^2$. (a) The field $\operatorname{grad} z$ on the sphere, which flows from the south pole to the north pole, with the cap $z \ge 0.3$ shaded and its boundary circle. (b) The function $\operatorname{div} Y = -2z$ along a meridian, against $z$. (c) The two sides of @eq:stk-divergence-theorem as functions of $c$: the integral of $-2z$ over the cap as a curve and the flux through its edge as dots, both on $-2\pi(1 - c^2)$.
:::

The field flows into the cap through its edge and is compressed there, since the divergence is negative where $z > 0$. On the whole sphere, which has no boundary, $\int_{S^2} (-2z) \, dA = 0$, as the theorem requires.

## Green's identities

::: proposition prop:stk-green-identities (Green's identities) {lean="none: the proof needs the Stokes theorem on manifolds, which Mathlib does not have"}
Let $(M, g)$ be a compact oriented Riemannian manifold with boundary, with the outward unit normal $N$ on $\partial M$, and let $f$ and $h$ be smooth functions. Then
$$ \int_M \big( f \, \Delta h + \langle \operatorname{grad} f, \operatorname{grad} h \rangle \big) \, dV_g = \int_{\partial M} f \, \langle \operatorname{grad} h, N \rangle \, dV_{\partial M} , $$ {#eq:stk-green-first}
$$ \int_M (f \, \Delta h - h \, \Delta f) \, dV_g = \int_{\partial M} \big( f \, \langle \operatorname{grad} h, N \rangle - h \, \langle \operatorname{grad} f, N \rangle \big) \, dV_{\partial M} . $$
If $\partial M$ is empty, then $\int_M \Delta f \, dV_g = 0$ and $\int_M f \, \Delta f \, dV_g = -\int_M |\operatorname{grad} f|^2 \, dV_g$.
:::

::: proof
For a vector field $X$, the product rule of $d$ gives $d(f \, i_X dV_g) = df \wedge i_X dV_g + f \, d(i_X dV_g)$. Since $df \wedge dV_g = 0$, the antiderivation rule of $i_X$ gives $df \wedge i_X dV_g = (Xf) \, dV_g$. So $\operatorname{div}(fX) = Xf + f \operatorname{div} X$. With $X = \operatorname{grad} h$ and $Xf = \langle \operatorname{grad} f, \operatorname{grad} h \rangle$, @thm:stk-divergence gives the first identity. Exchange $f$ and $h$ and subtract for the second. For $\partial M$ empty, take $f = 1$, then $h = f$, in the first identity.
:::

On a compact connected manifold without boundary, a function with $\Delta f = 0$ has $\operatorname{grad} f = 0$ by the last identity, so it is constant. On $S^2$, $\Delta z = -2z$ gives $\int_{S^2} z \, dA = 0$ and $\int_{S^2} |\operatorname{grad} z|^2 \, dA = 2 \int_{S^2} z^2 \, dA$ (@exr:stk-green-sphere). The Laplace operator on a Riemannian manifold and its eigenvalues are the subject of G8.

::: check chk:stk-riemannian
1. Find $dV_g$ for the metric $g = du^2 + \cosh^2 u \, dv^2$ on $\mathbb{R}^2$.
2. Use @eq:stk-divergence-chart to compute $\Delta f$ for $f(\varphi, \theta) = \cos\varphi$ on the unit sphere, and compare with @ex:stk-cap.
3. On a compact oriented $M$ without boundary, show that $\int_M \operatorname{div} X \, dV_g = 0$ for every vector field $X$.
:::
