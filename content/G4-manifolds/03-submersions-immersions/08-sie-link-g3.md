---
title: Regular surfaces as submanifolds
---

G3 studied surfaces in $\mathbb{R}^3$ through parametrizations, and proved that graphs and regular level sets are surfaces. This section shows that its surfaces are the embedded submanifolds of dimension $2$ of $\mathbb{R}^3$, and that its two main theorems are cases of the theorems of this chapter.

## Regular surfaces are embedded submanifolds {#sec:sie-link-g3-surfaces link=G3}

Let $S \subseteq \mathbb{R}^3$ be a [[regular-surface|regular surface]] (@def:rsf-regular-surface). By @prop:smf-regular-surface, it is a smooth $2$-manifold whose charts are the inverses $\mathbf{x}^{-1}$ of its [[surface-parametrization|parametrizations]]. In the chart $\mathbf{x}^{-1}$ and the identity chart of $\mathbb{R}^3$, the inclusion $\iota$ has the local representative $\mathbf{x}$. Its differential is one to one by condition 3 of the definition, so $\iota$ is an immersion. By condition 2, $\mathbf{x}$ is a homeomorphism onto the open set $V \cap S$ of $S$ in the subspace topology, so the topology of the manifold $S$ is the subspace topology. So $\iota$ is a smooth embedding, and $S$ is an embedded submanifold of $\mathbb{R}^3$ of dimension $2$.

Conversely, let $S$ be an embedded submanifold of $\mathbb{R}^3$ of dimension $2$, and $(V, \varphi)$ a slice chart. The map $\mathbf{x}(u, v) = \varphi^{-1}(u, v, 0)$, on the open set of $(u, v)$ with $(u, v, 0) \in \varphi(V)$, is smooth, it is a homeomorphism onto $V \cap S$, and its differential is one to one, because $\varphi^{-1}$ is a diffeomorphism. So $\mathbf{x}$ is a parametrization in the sense of G3, and $S$ is a regular surface. The two notions agree, and by the uniqueness in @thm:sie-slice-chart the smooth structures agree too.

The theorems of G3 now follow from this chapter.

- @thm:rsf-level-set is @thm:sie-regular-level-set for a function $F \colon W \to \mathbb{R}$ on an open set $W \subseteq \mathbb{R}^3$, with $m - n = 3 - 1 = 2$. The kernel formula @eq:sie-kernel says that the tangent plane at $\mathbf{p}$ is the plane orthogonal to $\nabla F(\mathbf{p})$.
- @thm:rsf-graph is @prop:sie-graph with $m = 2$ and $n = 1$. Its slice chart $(x, y, z) \mapsto (x, y, z - f(x, y))$ makes the graph flat.
- @prop:rsf-local-graph says that each regular surface is locally a graph over a coordinate plane. This is the slice chart of @prop:sie-graph, read backwards. It also follows from the rank theorem: the projection of $S$ to a coordinate plane on which $d\mathbf{x}$ has rank $2$ is a local diffeomorphism.
- @prop:rsf-cone shows that the cone $x^2 + y^2 = z^2$ is not regular at its vertex. @sec:sie-level-sets gives a second proof, by tangent vectors: the lines on the cone have velocities at the vertex that span $\mathbb{R}^3$.

What does the new view add? First, the ambient space can be any manifold, so the level sets of maps between matrix groups and spheres are covered by the same theorem. Second, G3 had no room for a surface that crosses itself. A parametrized surface with a one to one differential, such as an immersion of the torus with a curve of self-crossings, is now an immersed submanifold, or an immersion that is not injective. Third, the uniqueness in @thm:sie-slice-chart shows that the smooth structure of a regular surface depends only on the set, not on the chosen parametrizations.

::: check chk:sie-link-g3
1. Write the sphere of radius $2$ as a regular level set and give its tangent plane at $(0, 0, 2)$.
2. The surface $z = x^2 - y^2$ is a graph. Give a slice chart that covers all of it.
:::
