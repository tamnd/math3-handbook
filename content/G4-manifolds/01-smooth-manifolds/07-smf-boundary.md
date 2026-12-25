---
title: Manifolds with boundary
---

The closed disc is not a manifold: a point of its edge circle has no neighbourhood homeomorphic to an open set of $\mathbb{R}^2$. Near an edge point it looks like a piece of a half-plane. Stokes's theorem in Chapter 9 needs such spaces, since it relates an integral over a region to an integral over its edge.

## The half-space

::: definition def:smf-half-space (Closed upper half-space)
The **closed upper half-space** of dimension $n \ge 1$ is
$$ \mathbb{H}^n = \{ (x^1, \dots, x^n) \in \mathbb{R}^n : x^n \ge 0 \} , $$
with the subspace topology. Its interior in $\mathbb{R}^n$ is the set $x^n > 0$, and its boundary is the hyperplane $x^n = 0$, which we write $\partial \mathbb{H}^n$ and identify with $\mathbb{R}^{n-1}$.
:::

::: lean def:smf-half-space
:::

The open sets of $\mathbb{H}^n$ are the sets $O \cap \mathbb{H}^n$ with $O$ open in $\mathbb{R}^n$. Such a set may contain points of $\partial \mathbb{H}^n$, like the half-disc $\{ \lVert \mathbf{x} \rVert < 1, x^n \ge 0 \}$. A map on it needs a meaning of smoothness at those points, where no small ball fits in the domain.

A map $F$ from a set $A \subseteq \mathbb{R}^n$ to $\mathbb{R}^k$ is smooth when each point of $A$ has an open neighbourhood $O$ in $\mathbb{R}^n$ and a smooth map $\tilde F \colon O \to \mathbb{R}^k$ that agrees with $F$ on $O \cap A$. For an open set $A$ of $\mathbb{R}^n$ this is the usual meaning. For a map on an open set of $\mathbb{H}^n$, the partial derivatives of $\tilde F$ at a point of $\partial \mathbb{H}^n$ are limits of difference quotients of $F$ from inside $\mathbb{H}^n$. So they do not depend on the extension.

## Charts with an edge

::: definition def:smf-manifold-with-boundary (Manifold with boundary)
A topological **manifold with boundary** of dimension $n$ is a Hausdorff, second countable space $M$ that looks locally like $\mathbb{H}^n$. That is, each point of $M$ has an open neighbourhood $U$ with a homeomorphism $\varphi$ of $U$ onto an open set of $\mathbb{H}^n$. Such a pair $(U, \varphi)$ is a chart of $M$. A smooth atlas of $M$ is a family of charts that cover $M$, with smooth transition maps in the sense above. A smooth manifold with boundary is such a space with a maximal smooth atlas.
:::

::: lean def:smf-manifold-with-boundary
:::

Each point of an $n$-manifold has a chart onto an open ball of $\mathbb{R}^n$, and a translation moves the ball into the open set $x^n > 0$ of $\mathbb{H}^n$. So each manifold is a manifold with boundary. The results of @sec:smf-atlases hold with the same proofs: each smooth atlas lies in exactly one maximal atlas.

::: definition def:smf-boundary (Boundary and interior)
Let $M$ be a manifold with boundary. A point $p \in M$ is an interior point if some chart at $p$ maps it into the interior $x^n > 0$ of $\mathbb{H}^n$, and a boundary point if some chart maps it into $\partial \mathbb{H}^n$. The **boundary of a manifold** $M$ is the set $\partial M$ of its boundary points. The **interior of a manifold** $M$ is the set $\operatorname{Int} M$ of its interior points.
:::

::: lean def:smf-boundary
:::

These words differ from the boundary and the interior of a subset in topology, which depend on a space around the subset. The open disc, as a subset of $\mathbb{R}^2$, has the circle as its topological boundary. As a manifold it has an empty boundary, since the identity is a chart into $\mathbb{R}^2$. For the closed disc $\bar D$ the two meanings give the same circle, but for a reason that needs proof: @ex:smf-closed-ball.

Could a point be both an interior point and a boundary point? Then a chart would map it into $x^n > 0$ and a second chart into $\partial \mathbb{H}^n$. The transition map would be a homeomorphism from an open set of $\mathbb{R}^n$ onto a neighbourhood of a point of $\partial \mathbb{H}^n$ in $\mathbb{H}^n$. This is impossible. For smooth manifolds Chapter 2 proves it with the inverse function theorem, and for topological manifolds G5 proves it with the tools of the invariance of dimension. We use it now.

::: theorem thm:smf-boundary-manifold (The boundary is a manifold) {lean="none: Mathlib has the interior and the boundary of a manifold, but not the smooth structure of the boundary"}
Let $M$ be a smooth $n$-manifold with boundary, $n \ge 2$. Then $M = \operatorname{Int} M \cup \partial M$, a disjoint union. The interior $\operatorname{Int} M$ is open in $M$, and it is a smooth $n$-manifold. The boundary $\partial M$ is closed in $M$, and it is a smooth manifold of dimension $n - 1$ without boundary, with the charts
$$ \big( U \cap \partial M, \ \varphi|_{U \cap \partial M} \big) $$
for the charts $(U, \varphi)$ of $M$, where we read $\varphi(U \cap \partial M) \subseteq \partial \mathbb{H}^n = \mathbb{R}^{n-1}$.
:::

::: proof
Each point lies in a chart, which maps it into $x^n > 0$ or into $x^n = 0$. So each point is interior or boundary, and not both, by the remark before the theorem. For the same reason, a chart $(U, \varphi)$ maps the boundary points of $U$ into $\partial \mathbb{H}^n$ and the interior points into $x^n > 0$: so $U \cap \partial M = \varphi^{-1}(\partial \mathbb{H}^n)$. The set $\operatorname{Int} M \cap U = \varphi^{-1}(\{ x^n > 0 \})$ is open in $U$. So $\operatorname{Int} M$ is open in $M$, and $\partial M$ is closed. The charts restricted to $\operatorname{Int} M$ map onto open sets of $\mathbb{R}^n$, so $\operatorname{Int} M$ is a smooth manifold.

The restriction of $\varphi$ to $U \cap \partial M$ is a homeomorphism onto $\varphi(U) \cap \partial \mathbb{H}^n$, which is open in $\mathbb{R}^{n-1}$. These charts cover $\partial M$, and $\partial M$ is Hausdorff and second countable as a subspace of $M$. A transition map of two restricted charts is the restriction to an open set of $\mathbb{R}^{n-1}$ of a transition map of $M$. That map is smooth, so it has smooth local extensions, and their restrictions to $\mathbb{R}^{n-1}$ are smooth.
:::

For $n = 1$ the same proof shows that $\partial M$ is a discrete set of points, a manifold of dimension $0$. The closed interval $[0, 1]$ has the boundary $\{ 0, 1 \}$.

## Examples

::: example ex:smf-closed-ball (The closed ball)
Let $\bar B^n$ be the closed unit ball of $\mathbb{R}^n$. On the open ball we use the identity chart. Near the sphere we use the radius as the last coordinate. Let $(W, \psi)$ be a chart of the sphere $S^{n-1}$, such as a stereographic chart. On the set of the points $\mathbf{x} \ne \mathbf{0}$ of $\bar B^n$ with $\mathbf{x}/\lVert \mathbf{x} \rVert \in W$, let
$$ \varphi(\mathbf{x}) = \big( \psi(\mathbf{x}/\lVert \mathbf{x} \rVert), \ 1 - \lVert \mathbf{x} \rVert \big) \in \mathbb{R}^{n-1} \times [0, 1) \subseteq \mathbb{H}^n . $$
Its inverse is $(\mathbf{u}, t) \mapsto (1 - t)\psi^{-1}(\mathbf{u})$. Both maps are smooth, as compositions of smooth maps on open sets of $\mathbb{R}^n \setminus \{ \mathbf{0} \}$ and of $\mathbb{R}^n$. So these charts and the identity chart form a smooth atlas, and $\partial \bar B^n = S^{n-1}$, since the charts send the unit sphere to $t = 0$.
:::

@fig:smf-boundary shows a chart of the closed disc $\bar B^2$ at an edge point, and a chart of the solid torus.

::: figure fig:smf-boundary {fig=g4-smf-boundary width=1.0}
Charts of manifolds with boundary. A shaded piece of the closed disc at its edge goes onto a half-disc of the half-plane $\mathbb{H}^2$, with the edge on the line $x^2 = 0$. A patch of the solid torus at its surface goes onto a box that rests on the floor $\partial \mathbb{H}^3$ of the half-space.
:::

Here are more examples, with the details left to the exercises.

1. The closed upper hemisphere $\{ \mathbf{x} \in S^2 : z \ge 0 \}$. Near a point of the equator with $x > 0$, the map $(x, y, z) \mapsto (y, z)$ is a chart into $\mathbb{H}^2$. Its boundary is the equator.
2. The product $M \times [0, 1]$ of a manifold $M$ without boundary and an interval. Its charts are the products of the charts of $M$ with charts of $[0, 1]$. Its boundary is $M \times \{ 0 \} \cup M \times \{ 1 \}$.
3. The solid torus $S^1 \times \bar B^2$. Its boundary is the torus $S^1 \times S^1$.

::: pitfall
The closed square $[0, 1]^2$ is a topological manifold with boundary, since it is homeomorphic to the closed disc. But in $\mathbb{R}^2$ it is not a smooth manifold with boundary in the natural way. At a corner it looks like the quarter-plane $\{ x \ge 0, y \ge 0 \}$, and no diffeomorphism of a neighbourhood of $0$ in $\mathbb{R}^2$ maps a quarter-plane onto a half-plane. Its differential at $0$ would map the quarter-plane onto a half-plane. But an invertible linear map takes the quarter-plane onto a sector of angle less than $\pi$. The product of two manifolds with boundary, such as $[0, 1] \times [0, 1]$, has corners in the same way. Some books, and Mathlib, use manifolds with corners, whose charts map into the sets $\{ x^1 \ge 0, \dots, x^k \ge 0 \}$. G4 does not develop them. Chapter 9 states the form of Stokes's theorem that allows corners, so that it applies to a cube.
:::

::: check chk:smf-boundary
1. Is the half-open interval $[0, 1)$ a manifold with boundary? What is its boundary?
2. What is the boundary of the closed annulus $\{ 1 \le \lVert \mathbf{x} \rVert \le 2 \}$ in $\mathbb{R}^2$?
3. Which points of the closed ball $\bar B^3$ are interior points of the manifold, and which are boundary points?
:::
