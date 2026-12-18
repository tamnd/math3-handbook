---
title: Vector fields on the surfaces of G3
---

G3 used tangent vector fields on regular surfaces to prove the theorem of Poincaré and Hopf. This section shows that they are the vector fields of @sec:vff-fields, and reads the zeros of G3 with the flows of this chapter.

## Tangent fields and their zeros {#sec:vff-link-g3-zeros link=G3}

Let $S$ be a [[regular-surface|regular surface]]. G3 calls a map $\mathbf{w} \colon S \to \mathbb{R}^3$ with $\mathbf{w}(\mathbf{p})$ in the [[tangent-plane-surface|tangent plane]] at each $\mathbf{p}$ a vector field on $S$, smooth when its components in each parametrization are smooth. By the identification of the tangent plane with $T_{\mathbf{p}}S$ in Chapter 2, such a $\mathbf{w}$ is a vector field in the sense of @def:vff-vector-field. Its components in the chart $\mathbf{x}^{-1}$ are the functions $a$ and $b$ with $\mathbf{w} = a\,\mathbf{x}_u + b\,\mathbf{x}_v$, so the two notions of smoothness agree, as in @prop:vff-restriction. The fields of G3 are the smooth vector fields on $S$ as a $2$-manifold.

G3 defined the [[index-of-vector-field|index]] of an isolated zero by the winding number of the field along a small circle (@def:ggb-index). The four pictures of @fig:vff-singular-points have the indices $1$, $1$, $-1$ and $1$: the source, the sink and the centre turn once with the circle, and the saddle turns once the other way. The [[poincare-hopf-theorem|Poincaré-Hopf theorem]] (@thm:ggb-poincare-hopf) says that on a compact oriented surface the indices of a field with isolated zeros add up to the Euler characteristic.

The rotation field of @ex:vff-sphere-rotation has two zeros, the poles. Both are centres, by @eq:vff-stereographic-rotation and its analogue for the chart $\varphi_S$, each with the index $1$, and $1 + 1 = 2 = \chi(S^2)$. The field $\partial/\partial u + \alpha \, \partial/\partial v$ on the torus has no zeros, and $\chi(T^2) = 0$. The gradient of the height function on the torus standing upright has four zeros: a source at the bottom, a sink at the top and two saddles, with the sum $1 + 1 - 1 - 1 = 0$.

The [[hairy-ball-theorem|hairy ball theorem]] (@thm:ggb-hairy-ball) follows: every field on $S^2$ has a zero. The odd spheres of @prop:vff-odd-spheres show that the dimension matters. Chapter 10 proves the theorem for every even sphere, with the degree of the antipodal map instead of the curvature.
