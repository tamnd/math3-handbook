---
title: Tangent planes of regular surfaces
---

G3 defined tangent planes and differentials for surfaces in $\mathbb{R}^3$, by curves. This section shows that they agree with the tangent spaces and the differentials of this chapter, through the inclusion of the surface in $\mathbb{R}^3$.

## The tangent plane and the differential of G3 {#sec:tgt-link-g3-planes link=G3}

Let $S$ be a [[regular-surface|regular surface]]. By @prop:smf-regular-surface, it is a smooth $2$-manifold whose charts are the inverses of its parametrizations. G3 calls a vector $\mathbf{w} \in \mathbb{R}^3$ tangent to $S$ at $\mathbf{p}$ when it is the velocity of a curve on $S$ through $\mathbf{p}$, and the set of these vectors is the [[tangent-plane-surface|tangent plane]] $T_{\mathbf{p}}S$ of G3 (@def:rsf-tangent-plane). By @thm:rsf-tangent-plane, it is the image $d\mathbf{x}_{\mathbf{q}}(\mathbb{R}^2)$ for a parametrization $\mathbf{x}$ with $\mathbf{x}(\mathbf{q}) = \mathbf{p}$.

The charts of $S$ satisfy the conditions of @prop:tgt-level-set. A parametrization $\mathbf{x}$ is smooth into $\mathbb{R}^3$, and its inverse is near each point the restriction of a smooth map on an open set of $\mathbb{R}^3$, by @lem:rsf-smooth-inverse of G3. After we shrink the charts, @prop:tgt-level-set applies, and $d\iota_{\mathbf{p}}$ is an isomorphism of the tangent space $T_{\mathbf{p}}S$ of @def:tgt-tangent-space onto the tangent plane of G3. The coordinate tangent vectors of the chart $\mathbf{x}^{-1}$ go to the vectors $\mathbf{x}_u(\mathbf{q})$ and $\mathbf{x}_v(\mathbf{q})$, by @eq:tgt-coordinate-vector:
$$ d\iota_{\mathbf{p}}\Big( \frac{\partial}{\partial u}\Big|_{\mathbf{p}} \Big) = \mathbf{x}_u(\mathbf{q}) , \qquad d\iota_{\mathbf{p}}\Big( \frac{\partial}{\partial v}\Big|_{\mathbf{p}} \Big) = \mathbf{x}_v(\mathbf{q}) . $$

Now let $\boldsymbol{\varphi} \colon S_1 \to S_2$ be a [[smooth-map-of-surfaces|smooth map of surfaces]] (@def:rsf-smooth-map). In the charts $\mathbf{x}^{-1}$ and $\mathbf{y}^{-1}$ its local representative is $\mathbf{y}^{-1} \circ \boldsymbol{\varphi} \circ \mathbf{x}$, so it is a smooth map of manifolds in the sense of @def:tgt-smooth-map, and conversely. G3 defines its [[differential-of-map|differential]] by $d\boldsymbol{\varphi}_{\mathbf{p}}(\boldsymbol{\alpha}'(0)) = (\boldsymbol{\varphi} \circ \boldsymbol{\alpha})'(0)$ (@def:rsf-differential). By @prop:tgt-velocity-derivation, the differential of @def:tgt-differential obeys the same rule. So under the identification by $d\iota$, the two differentials are the same linear map.

The inverse function theorem for surfaces, @thm:rsf-inverse-function, is the case $\dim = 2$ of @thm:tgt-inverse-function. G3 proved it in the same way, by passing to charts and using the theorem of N2.

What does the new view add for surfaces? The tangent plane of G3 is a plane in $\mathbb{R}^3$, and two tangent planes at different points may meet. The tangent spaces of this chapter belong to the surface itself, and they are disjoint by construction, as the fibres of $TS$. A tangent vector of G3 is a vector of $\mathbb{R}^3$, and a tangent vector of this chapter is a derivation; @prop:tgt-level-set matches the two. The view by derivations works on $\mathbb{R}P^2$, which is not a regular surface, as Chapter 1 noted. G3 also used the normal vector $\mathbf{N}$ of a surface, which needs the space around it. A manifold has no normal vector, and Chapter 9 replaces the choice of a unit normal by an orientation.

::: check chk:tgt-link-g3
1. Let $\mathbf{x}(u, v) = (\cos u \cos v, \sin u \cos v, \sin v)$ be the parametrization of $S^2$ by longitude and latitude. Find $d\iota(\partial/\partial u)$ and $d\iota(\partial/\partial v)$ at the point $(1, 0, 0)$.
2. Let $\boldsymbol{\varphi}$ be the rotation of $S^2$ by $\pi/2$ about the $z$-axis. What is $d\boldsymbol{\varphi}_{\mathbf{p}}$ at $\mathbf{p} = (1, 0, 0)$, as a map of planes in $\mathbb{R}^3$?
:::
