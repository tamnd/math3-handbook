---
title: Regular surfaces are manifolds
---

Readers of G3 have met smooth surfaces before, as subsets of $\mathbb{R}^3$. This section shows that they are smooth manifolds of dimension $2$, and says what the new definition adds.

## Regular surfaces are manifolds {#sec:smf-link-g3-surfaces link=G3}

G3 defined a [[regular-surface|regular surface]] $S \subseteq \mathbb{R}^3$ by local parametrizations (@def:rsf-regular-surface). Each point $\mathbf{p} \in S$ lies in the image of a smooth map $\mathbf{x} \colon U \to S$, defined on an open set $U$ of $\mathbb{R}^2$, which is a homeomorphism onto an open set $\mathbf{x}(U)$ of $S$. The differential of $\mathbf{x}$ is one to one at each point (@def:rsf-parametrization).

::: proposition prop:smf-regular-surface (Regular surfaces are smooth manifolds) {lean="none: this library has not stated it yet"}
Let $S$ be a regular surface. The pairs $\big( \mathbf{x}(U), \mathbf{x}^{-1} \big)$, for the parametrizations $\mathbf{x} \colon U \to S$, form a smooth atlas of $S$. So $S$ is a smooth $2$-manifold.
:::

::: proof
$S$ has the subspace topology of $\mathbb{R}^3$, so it is Hausdorff and second countable. Each $\mathbf{x}^{-1}$ is a homeomorphism of the open set $\mathbf{x}(U)$ of $S$ onto the open set $U$ of $\mathbb{R}^2$, so it is a chart, and these charts cover $S$. The transition map of two such charts is $\mathbf{x}^{-1} \circ \mathbf{y}$, the change of parameters, which is a diffeomorphism by @thm:rsf-change-of-parameters. So the charts are smoothly compatible.
:::

So each regular surface of G3 is a smooth manifold: the spheres, the tori of revolution and the other surfaces of revolution of @prop:rsf-revolution, and the level sets of regular values of @thm:rsf-level-set. For $S^2$ the stereographic charts of @prop:rsf-stereographic are the charts of @sec:smf-charts. G3 proved @thm:rsf-change-of-parameters with the inverse function theorem, since a parametrization is smooth as a map into $\mathbb{R}^3$ and the space around $S$ is available. A smooth manifold has no space around it, so this compatibility becomes part of the definition.

What does the new definition add? First, spaces that are not given in $\mathbb{R}^3$. The projective plane $\mathbb{R}P^2$ is a compact smooth $2$-manifold, by @thm:smf-projective. It is not a regular surface in any position: Chapter 9 shows that each compact regular surface is orientable, and $\mathbb{R}P^2$ is not. Second, the dimension is free: $SO(3)$ and $\mathbb{R}P^3$ have dimension $3$, and the Grassmannians have every dimension $k(n - k)$. Third, the charts are now the main objects, and the parametrizations of G3 are their inverses. In return, G4 cannot use the normal vector of a surface or the first fundamental form inherited from $\mathbb{R}^3$, as G3 did. Chapter 7 puts a Riemannian metric on a manifold as an extra structure in their place.

::: check chk:smf-link-g3
1. Which chart of $S^2$ corresponds to the parametrization $\mathbf{x}(u, v) = (u, v, \sqrt{1 - u^2 - v^2})$ of G3?
2. The cone $z^2 = x^2 + y^2$ is not a regular surface. Is the cone without its vertex a smooth manifold?
:::
