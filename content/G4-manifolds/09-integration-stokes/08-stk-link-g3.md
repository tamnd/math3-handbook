---
title: Gauss-Bonnet through Stokes
---

G3 proved the local Gauss-Bonnet theorem with Green's theorem in the domain of a chart, and the global theorem by cutting a surface into triangles. This section reads the step with Green's theorem as Stokes's theorem for a $1$-form on the surface, and shows what the global theorem says about forms.

## The connection form {#sec:stk-link-g3-connection link=G3}

Let $S$ be an oriented surface in $\mathbb{R}^3$ with the unit normal $\mathbf{N}$, and let $\mathbf{e}_1, \mathbf{e}_2$ be a positive orthonormal frame on an open set $U \subseteq S$, with $\mathbf{e}_2 = \mathbf{N} \times \mathbf{e}_1$. The frame gives a $1$-form $\theta$ on $U$: for a tangent vector $v$, $\theta(v) = d\mathbf{e}_1(v) \cdot \mathbf{e}_2$, the rate at which $\mathbf{e}_1$ turns towards $\mathbf{e}_2$ when we move along $v$. For the frame $\mathbf{e}_1 = \mathbf{x}_u / \sqrt{E}$ of a positive chart $\mathbf{x}$ (@eq:lgb-frame), the pullback $\mathbf{x}^*\theta$ is $a \, du + b \, dv$ with the functions of @eq:lgb-connection. @lem:lgb-frame says $b_u - a_v = -K\sqrt{EG - F^2}$. Since $\sqrt{EG - F^2} \, du \wedge dv$ is the area form $dA$ in the chart (@lem:stk-dictionary), this is
$$ d\theta = -K \, dA . $$ {#eq:stk-connection-curvature}
The same holds for each positive orthonormal frame. Near a point, a second frame is $\mathbf{e}_1' = \cos\psi \, \mathbf{e}_1 + \sin\psi \, \mathbf{e}_2$ for a smooth angle $\psi$, and a short computation with $d\mathbf{e}_1 \cdot \mathbf{e}_1 = 0$ gives $\theta' = \theta + d\psi$. So $d\theta' = d\theta$.

In the proof of @thm:lgb-gauss-bonnet, Green's theorem turned $\oint a \, du + b \, dv$ into $-\iint_R K \, dA$. In the language of this chapter, this is @thm:stk-stokes for $\theta$ on the region $R$, with @eq:stk-connection-curvature:
$$ \int_{\partial R} \theta = \int_R d\theta = -\int_R K \, dA . $$
The boundary of a simple region has corners, so this is the version for manifolds with corners of @sec:stk-stokes. For the upper hemisphere, @prop:lgb-hemisphere found $\oint a \, du + b \, dv = -2\pi$ and $\iint_R K \, dA = 2\pi$, as the formula requires. @fig:stk-gauss-bonnet shows the same step for a triangle.

::: figure fig:stk-gauss-bonnet {fig=g4-stk-gauss-bonnet width=1.0}
The Stokes step of the local Gauss-Bonnet theorem. (a) The geodesic triangle of the first octant of $S^2$, with three right angles and the area $\pi/2$, and the frame $\mathbf{e}_1$ of the chart drawn along its sides. (b) Along the boundary, run once, the change $\varphi$ of the angle of the tangent against $\mathbf{e}_1$ on the sides and the integral of $\theta$, as functions of the arc length. Their sum is $\int \kappa_g \, ds = 0$. The angle changes by $\pi/2$, and the integral of $\theta$ ends at $-\pi/2$, which is $-\int_R K \, dA$.
:::

## The curvature form {#sec:stk-link-g3-global link=G3}

The form $\theta$ depends on the frame, but $d\theta = -K \, dA$ does not, so $K \, dA$ is a $2$-form on all of $S$. It is closed, as each $2$-form on a surface is. On a compact oriented surface @thm:ggb-gauss-bonnet gives
$$ \int_S K \, dA = 2\pi \chi(S) . $$
If $S$ has a vector field $X$ with no zero, the frame $\mathbf{e}_1 = X / |X|$ is defined on all of $S$, and so is $\theta$. Then $K \, dA = -d\theta$ is exact, and @prop:stk-exact-zero gives $\chi(S) = 0$. For the sphere, $\chi(S^2) = 2$, so each vector field on $S^2$ has a zero, and $K \, dA$ is the area form, which is not exact. For the torus, $\chi = 0$, and the field $\partial_u$ of the angle chart has no zero.

Two embeddings of $S$ in $\mathbb{R}^3$, or two metrics on $S$, give two forms $K \, dA$ with the same integral, $2\pi\chi(S)$. Chapter 10 shows that on a compact connected oriented surface, two closed $2$-forms with the same integral differ by an exact form. So the class of $K \, dA$ modulo exact forms depends only on the topology of $S$, a first case of the de Rham cohomology of Chapter 10. G8 proves the global theorem for each metric on a compact surface, with no embedding in $\mathbb{R}^3$. The theorem of Gauss, Bonnet and Chern, in G11, extends it to even dimensions.
