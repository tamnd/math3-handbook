---
title: Triangulations
---

A surface can be cut into triangles, and a manifold of dimension $n$ into simplices of dimension $n$. This section states that every smooth manifold can be cut in this way, with simplices that are smooth, and connects the result with the triangulations of surfaces that G3 used.

## Smooth triangulations

A simplex of dimension $k$ in $\mathbb{R}^N$ is the convex hull of $k + 1$ points in general position: a segment, a triangle, a tetrahedron, and so on. A simplicial complex $K$ is a family of simplices in $\mathbb{R}^N$ that contains the faces of its members and in which two members meet in a common face or not at all. Also, each point has a neighbourhood that meets finitely many members. Its union $\lvert K \rvert$ is a closed subset of $\mathbb{R}^N$.

::: definition def:pou-triangulation (Triangulation of a manifold) {lean="none: this library has no triangulations of manifolds yet"}
Let $M$ be a smooth $n$-manifold. A **triangulation of a manifold** $M$ is a simplicial complex $K$ with a homeomorphism $t \colon \lvert K \rvert \to M$. It is smooth when the restriction of $t$ to each closed simplex $\sigma$ of $K$ extends to a smooth map on a neighbourhood of $\sigma$ in its plane. This map must have an injective differential at each point of $\sigma$.
:::

The torus of revolution has a smooth triangulation with $9$ vertices: divide the square $[0, 2\pi]^2$ of the angles into a $3 \times 3$ grid of squares and cut each square along a diagonal. Then map the $18$ triangles to the torus. The grid needs $3$ squares in each direction. With $2$, two different triangles would have the same three vertices, which a simplicial complex does not allow.

::: theorem thm:pou-triangulation (Smooth manifolds have triangulations) {lean="none: Mathlib has no triangulations of manifolds"}
Each smooth manifold has a smooth triangulation. Two smooth triangulations of one manifold have subdivisions that are isomorphic as simplicial complexes.
:::

Cairns proved the existence for compact manifolds in 1935 [@cairns1935], and Whitehead gave the general theorem with the uniqueness in 1940 [@whitehead1940]. The proof embeds $M$ in $\mathbb{R}^N$ by @thm:pou-whitney, cuts $\mathbb{R}^N$ into small cubes in general position with respect to $M$, and uses transversality to triangulate the pieces of $M$ inside each cube. We do not give it. Topological manifolds of dimension $4$ and more need not have triangulations at all, so the smooth structure matters here.

## Triangulations of the surfaces of G3 {#sec:pou-link-g3-surfaces link=G3}

G3 needed triangulations of a compact regular surface for its global theorem of Gauss and Bonnet, and took their existence from topology (@thm:ggb-triangulations-exist). A regular surface is a smooth $2$-manifold, by Chapter 1. So @thm:pou-triangulation gives a smooth triangulation of it, with triangles whose edges are smooth arcs and whose differentials are injective, as G3 asks of its [[triangulation-of-surface|triangulations]]. To make each triangle lie in one of a given family of open sets, subdivide: the barycentric subdivision of a triangulation repeated often enough has triangles as small as we like.

The [[euler-characteristic|Euler characteristic]] $V - E + F$ of G3 (@def:ggb-euler-characteristic) is computed from such a triangulation. For the triangulation of the torus above, $V - E + F = 9 - 27 + 18 = 0$. G3 showed that the number does not depend on the triangulation, by the theorem of Gauss and Bonnet (@thm:ggb-chi-invariant). Chapter 10 reads it from de Rham cohomology, as an alternating sum of dimensions of vector spaces that the manifold determines, with no triangulation at all.

::: check chk:pou-link-g3
1. The boundary of a tetrahedron is a simplicial complex whose union is homeomorphic to $S^2$. Count its vertices, edges and triangles, and compute $V - E + F$.
2. Why does the triangulation of the torus above have $27$ edges?
3. Let $K$ be the boundary of the square with the vertices $(\pm 1, \pm 1)$, with four edges, and $t(\mathbf{x}) = \mathbf{x} / \lVert \mathbf{x} \rVert$. Is $t$ a smooth triangulation of $S^1$?
:::
