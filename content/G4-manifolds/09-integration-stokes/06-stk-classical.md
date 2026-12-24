---
title: The classical theorems
---

Take the upper hemisphere $H$ of $S^2$ with the outward normal, and the field $\mathbf{F} = (-y, x, 0)$, which turns about the $z$ axis. Its curl is $(0, 0, 2)$. The flux of the curl through $H$ is $\iint_H 2 N_z \, dA$, and $N_z \, dA$ is the area of the shadow of $H$ on the $xy$ plane, so the flux is $2\pi$. Along the equator, run counterclockwise seen from above, $\mathbf{F} \cdot d\mathbf{r} = (\sin^2 t + \cos^2 t) \, dt$, and the line integral is $2\pi$ as well. This is Stokes's theorem of N2, and this section shows that it is @thm:stk-stokes, as are the theorems of Green and Gauss.

## The dictionary

On an open set of $\mathbb{R}^3$, Chapter 8 matched a vector field $\mathbf{F}$ with the $1$-form $\omega_{\mathbf{F}} = F_1 \, dx + F_2 \, dy + F_3 \, dz$ and the $2$-form $\Phi_{\mathbf{F}} = i_{\mathbf{F}} \, \mathrm{vol}$, and a function $g$ with the $3$-form $g \, \mathrm{vol}$. Then $d$ is the gradient, the curl and the divergence (@prop:dfm-grad-curl-div). The integrals of these forms are the integrals of vector calculus.

::: lemma lem:stk-dictionary (Line integrals and fluxes) {lean="none: the statement uses the integral of a form over a manifold, which this library has not defined yet"}
1. For an oriented compact curve $C$ with the unit tangent $\mathbf{T}$, $\int_C \omega_{\mathbf{F}} = \int_C \mathbf{F} \cdot \mathbf{T} \, ds$.
2. For an oriented compact surface $S$ with the unit normal $\mathbf{N}$ of its orientation, $\iota^*\Phi_{\mathbf{F}} = (\mathbf{F} \cdot \mathbf{N}) \, dA$, where $dA = \iota^*(i_{\mathbf{N}} \mathrm{vol})$ is the area form. So $\int_S \Phi_{\mathbf{F}} = \iint_S \mathbf{F} \cdot \mathbf{N} \, dA$, the flux.
:::

::: proof
1. In a positive chart $c(t)$, $c^*\omega_{\mathbf{F}} = \mathbf{F}(c) \cdot c' \, dt$, with $c' = |c'| \mathbf{T}$, and $|c'| \, dt$ is the arc length.
2. At $p \in S$ write $\mathbf{F} = (\mathbf{F} \cdot \mathbf{N}) \mathbf{N} + \mathbf{T}$ with $\mathbf{T} \in T_pS$. For $v, w \in T_pS$, $(i_{\mathbf{T}} \mathrm{vol})(v, w) = \det(\mathbf{T}, v, w) = 0$, since three vectors of a plane are dependent. So $\iota^*\Phi_{\mathbf{F}} = (\mathbf{F} \cdot \mathbf{N}) \, \iota^*(i_{\mathbf{N}} \mathrm{vol})$. The form $\iota^*(i_{\mathbf{N}}\mathrm{vol})$ is the area form of @prop:stk-level-set-orientable, and in a positive chart $\psi$ it is $|\psi_u \times \psi_v| \, du \wedge dv$, the area element of N2.
:::

## Three theorems

A compact domain with smooth boundary in $\mathbb{R}^n$ is a compact set $D$ that is an $n$-manifold with boundary in $\mathbb{R}^n$, such as a closed ball, an annulus or a solid torus. It has the orientation of $\mathbb{R}^n$, and its boundary is a compact hypersurface. @fig:stk-classical shows the three cases side by side.

::: figure fig:stk-classical {fig=g4-stk-classical width=1.0}
One theorem in three dimensions. (a) A curve from $a$ to $b$, with $\int_C df = f(b) - f(a)$. (b) A plane region with a hole, with the outer boundary counterclockwise and the inner boundary clockwise, for Green's theorem. (c) A solid region with the outward normal on its boundary, for the divergence theorem. In each panel the boundary carries the orientation of @def:stk-boundary-orientation.
:::

::: proposition prop:stk-green (Green's theorem) {lean="none: Mathlib has the divergence theorem only for rectangles and boxes"}
Let $D \subseteq \mathbb{R}^2$ be a compact domain with smooth boundary, and let $P$ and $Q$ be smooth near $D$. Then
$$ \int_{\partial D} P \, dx + Q \, dy = \iint_D \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dx \, dy , $$
where $\partial D$ has the boundary orientation: each boundary curve runs with $D$ on its left.
:::

::: proof
Apply @thm:stk-stokes to $\omega = P \, dx + Q \, dy$, with $d\omega = (Q_x - P_y) \, dx \wedge dy$. At a boundary point with the outward normal $N$, a tangent vector $v$ is positive if $(N, v)$ turns counterclockwise. Then $v$ is $N$ turned by $\pi/2$ counterclockwise, which points along the boundary with $D$ on the left.
:::

This is @thm:green-general of N2 for boundaries that are smooth: the outer curve runs counterclockwise and the inner curves clockwise, as in @fig:stk-boundary.

::: proposition prop:stk-gauss (The divergence theorem of Gauss) {lean="none: Mathlib has the divergence theorem only for rectangles and boxes"}
Let $D \subseteq \mathbb{R}^3$ be a compact domain with smooth boundary, with the outward unit normal $\mathbf{N}$, and let $\mathbf{F}$ be a smooth vector field near $D$. Then
$$ \iiint_D \operatorname{div} \mathbf{F} \, dV = \iint_{\partial D} \mathbf{F} \cdot \mathbf{N} \, dA . $$ {#eq:stk-gauss}
:::

::: proof
Apply @thm:stk-stokes to $\Phi_{\mathbf{F}}$, with $d\Phi_{\mathbf{F}} = (\operatorname{div} \mathbf{F}) \, \mathrm{vol}$. The boundary orientation puts the outward normal first, so it is the orientation of $\partial D$ by $\mathbf{N}$, and @lem:stk-dictionary turns $\int_{\partial D} \Phi_{\mathbf{F}}$ into the flux.
:::

This recovers @thm:gauss-general of N2 for smooth boundaries. Domains with edges, such as the cube, are manifolds with corners, as in @sec:stk-stokes.

::: proposition prop:stk-classical-stokes (Stokes's theorem for surfaces) {lean="none: the proof needs the Stokes theorem on manifolds, which Mathlib does not have"}
Let $S \subseteq \mathbb{R}^3$ be a compact oriented surface with boundary, with the unit normal $\mathbf{N}$ of its orientation, and let $\mathbf{F}$ be a smooth vector field near $S$. Then
$$ \iint_S (\operatorname{curl} \mathbf{F}) \cdot \mathbf{N} \, dA = \int_{\partial S} \mathbf{F} \cdot \mathbf{T} \, ds , $$
where $\mathbf{T}$ is the unit tangent of the boundary orientation: $\mathbf{N} \times \mathbf{T}$ points into $S$.
:::

::: proof
Apply @thm:stk-stokes to $\iota^*\omega_{\mathbf{F}}$ on $S$, with $d\omega_{\mathbf{F}} = \Phi_{\operatorname{curl} \mathbf{F}}$, and use @lem:stk-dictionary on both sides. At $p \in \partial S$, let $\mathbf{n}$ be the outward vector of $S$, tangent to $S$. Then $\mathbf{T}$ is positive if $(\mathbf{n}, \mathbf{T})$ is positive in $T_pS$, that is, $\det(\mathbf{N}, \mathbf{n}, \mathbf{T}) > 0$, so $\mathbf{T} = \mathbf{N} \times \mathbf{n}$. Then $\mathbf{N} \times \mathbf{T} = -\mathbf{n}$ points into $S$.
:::

This is @thm:stokes-surface of N2, the right-hand rule: walk along $\partial S$ with the head along $\mathbf{N}$, and $S$ lies on the left. The theorems of Green, Gauss and Stokes and the fundamental theorem for line integrals of gradients are one theorem about forms.

## Both sides by computer

::: algorithm alg:stk-stokes-check (Both sides of Stokes's theorem)
Input: a polynomial vector field $\mathbf{F}$ on $\mathbb{R}^3$; a domain: the upper hemisphere, the side of the cylinder $x^2 + y^2 = 1$, $0 \le z \le h$, or the solid torus with the radii $R > r$.

1. Compute $\operatorname{curl} \mathbf{F}$ and $\operatorname{div} \mathbf{F}$ exactly, as polynomials.
2. Left side: integrate the pullback of $d\omega$ in a chart that misses a set of measure zero (@lem:stk-null-sets). For the hemisphere and the cylinder, $d\omega_{\mathbf{F}} = \Phi_{\operatorname{curl} \mathbf{F}}$ in the spherical and the cylindrical chart. For the solid torus, $d\Phi_{\mathbf{F}} = (\operatorname{div} \mathbf{F}) \, \mathrm{vol}$ in the chart $(\rho, u, v)$ with the Jacobian $\rho(R + \rho \cos v)$.
3. Right side: integrate $\omega$ over each boundary component with its boundary orientation. The equator runs counterclockwise from above. The bottom circle of the cylinder runs counterclockwise and the top circle clockwise. For the torus, take the flux of $\mathbf{F}$ with the outward normal.

Output: both sides, which agree up to the error of the quadrature.
:::

```go file=examples/G4/integrate/integrate.go region=stokes
// HemisphereStokes returns both sides of Stokes's theorem for the 1-form F . dx on the upper hemisphere z >= 0 of
// S^2 with the outward normal (alg:stk-stokes-check): the integral of d(F . dx) = Phi_{curl F} over the hemisphere,
// in spherical coordinates, and the integral of F . dx along the equator run counterclockwise seen from above.
func HemisphereStokes(F PolyField, m, n int) (lhs, rhs float64) {
    G := F.Curl().Field()
    lhs = Quad2(func(phi, th float64) float64 {
        p := Vec{math.Sin(phi) * math.Cos(th), math.Sin(phi) * math.Sin(th), math.Cos(phi)}
        return G(p).Dot(p) * math.Sin(phi)
    }, 0, math.Pi/2, 0, 2*math.Pi, m, n)
    c, dc := circle(1, 0)
    rhs = LineIntegral(F.Field(), c, dc, 0, 2*math.Pi, m, n)
    return
}
```

For three random fields with polynomial components of degree at most $4$, the two sides agree to $10^{-10}$ on all three domains, and also on the torus with a disc removed (@exr:stk-compute). For the field $(-y, x, 0)$ on the hemisphere both sides are $2\pi$.

::: check chk:stk-classical
1. Use @prop:stk-gauss to find the flux of $\mathbf{F} = (x, y, z)$ through the unit sphere.
2. On the cylinder side of @alg:stk-stokes-check with the outward normal, why does the top circle run clockwise seen from above?
3. Compute $\iint_D dx \, dy$ for the unit disc $D$ from the boundary integral of $\frac{1}{2}(x \, dy - y \, dx)$.
:::
