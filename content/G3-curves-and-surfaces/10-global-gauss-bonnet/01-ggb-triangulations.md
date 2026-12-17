---
title: Regular regions and triangulations
---

The local Gauss-Bonnet theorem holds for a simple region: a region with one boundary curve that lies with its inside in one chart. A sphere is not a simple region, and neither is a band around a torus. To reach them we cut them into pieces, each a simple region with three corners. This section says which regions we cut and what a cut into triangles is. Throughout the chapter $S$ is an oriented surface, with the Gauss map $\mathbf{N}$.

## Regular regions

::: definition def:ggb-regular-region (Regular region)
A **regular region** of $S$ is a [[compact-set|compact set]] $R \subseteq S$ whose boundary in $S$ is the union of finitely many disjoint simple closed curves, each a curvilinear polygon (@def:lgb-curvilinear-polygon). The boundary may be empty.
:::

A compact surface is a regular region with an empty boundary. A simple region is a regular region with one boundary curve. A closed band between two latitudes of a sphere is a regular region with two boundary curves, and so is a torus with two small discs removed. A closed half plane is not a regular region, since it is not compact. Neither is the closed upper hemisphere with its north pole removed: it is not compact, and its boundary has a point that is not on a curve.

We orient each boundary curve so that $R$ lies on its left, as in @def:lgb-simple-region: at each point of a side, the vector $\mathbf{N} \times \boldsymbol{\alpha}'$ points into $R$. With this orientation the curves form the [positively oriented boundary]{.idx} of $R$. On the band between two latitudes of the unit sphere, with the outward normal, the lower latitude runs to the east and the upper one runs to the west.

## Triangles and triangulations

A **triangle** of $S$ is a simple region whose boundary has three vertices. Its three sides are its edges. A vertex at which the boundary does not turn, with the exterior angle $0$, still counts as a vertex. So the three edges of a triangle are curves of class $C^2$ that meet only at their ends.

::: definition def:ggb-triangulation (Triangulation)
A **triangulation** of a regular region $R$ is a finite set $\mathcal{T}$ of triangles $T_1, \dots, T_F$ of $S$ such that:

1. the union of the triangles is $R$;
2. two different triangles are disjoint, or they meet in one vertex of each, or they meet in one edge of each, with its two ends;
3. an edge that lies on the boundary of $R$ is an edge of exactly one triangle, and each other edge is an edge of exactly two triangles.

The vertices and the edges of the triangulation are those of its triangles. We write $V$, $E$ and $F$ for the numbers of vertices, edges and triangles.
:::

Condition 2 forbids a vertex of one triangle in the middle of an edge of another, and it forbids two triangles with two common edges. Condition 3 says that the triangles fit together like the faces of a closed polyhedron, except along the boundary of $R$. Since a triangle lies in the image of a chart, a triangulation of a compact surface needs several triangles: a sphere is not the image of one chart, and so it is not a triangle.

Two triangles with a common edge run through it in opposite directions, when each of them carries its positively oriented boundary. Each triangle lies on the left of its boundary, and the two triangles lie on the two sides of the edge, so seen from the side to which $\mathbf{N}$ points, one of them runs the edge one way and the other runs it back. This is the fact on which the whole chapter rests. @fig:ggb-proof in @sec:ggb-theorem shows it.

The first question is whether triangulations exist. They do, and they can be made as fine as we like. The theorem was proved for topological surfaces by Radó in 1925 [@rado1925]. For a regular region of a smooth surface one can also ask that the edges be smooth curves, as we do. We state the theorem and do not prove it.

::: theorem thm:ggb-triangulations-exist (Triangulations exist)
Let $R$ be a regular region of $S$, let $\{W_j\}$ be a family of open sets of $S$ that cover $R$, and let $P$ be a finite set of points of $R$ that are not on its boundary. Then $R$ has a triangulation in which each triangle lies in one of the sets $W_j$, each vertex of a boundary curve of $R$ is a vertex, and each point of $P$ lies inside a triangle, not on an edge.
:::

## Two examples

The sphere. Let $\Delta$ be a regular tetrahedron with its centre at the origin, and project its surface from the origin onto the unit sphere $S^2$, by $\mathbf{p} \mapsto \mathbf{p}/\lVert \mathbf{p} \rVert$. An edge of $\Delta$ lies in a plane through the origin, so it goes to an arc of a great circle. The four faces go to four triangles, each with the area $\pi$, a quarter of the sphere. Each of them lies in an open hemisphere, the one centred at the image of the centre of its face, and the projection from the origin to the tangent plane at that centre is a chart that contains it. Two triangles meet in one edge, so the four triangles form a triangulation of $S^2$ with
$$ V = 4 , \qquad E = 6 , \qquad F = 4 . $$
The same projection works for each convex polyhedron with triangular faces, and for any convex polyhedron after its faces are cut into triangles. The octahedron gives a triangulation of $S^2$ with $6$, $12$ and $8$, and the icosahedron one with $12$, $30$ and $20$.

The torus. Let $\mathbf{x}(u, v) = \big( (a + r\cos v)\cos u, \ (a + r\cos v)\sin u, \ r\sin v \big)$ be the torus of revolution with $0 < r < a$. The map $\mathbf{x}$ has the period $2\pi$ in $u$ and in $v$. Cut the square $[0, 2\pi]^2$ into $m \times n$ small rectangles, with $m, n \ge 3$, and each rectangle into two triangles by a diagonal. The images form a triangulation of the torus, shown in @fig:ggb-triangulation. Each grid point of the square gives one vertex, but the points on the right side are the points on the left side, and those on the top are those on the bottom. So
$$ V = mn , \qquad E = 3mn , \qquad F = 2mn , $$
since each rectangle contributes its lower edge, its left edge and its diagonal, and two triangles. The condition $m, n \ge 3$ is needed for condition 2: with $m = 2$, the two lower edges of the rectangles in a row join the same two vertices, and @exr:ggb-torus-grid shows that condition 2 does not allow this.

::: figure fig:ggb-triangulation {fig=g3-ggb-triangulation width=0.9}
Left: the square $[0, 2\pi]^2$ cut into $6 \times 4$ rectangles and $48$ triangles, with the left and the right side marked as the same, and the bottom and the top. Right: the image of the triangles on the torus of revolution. The marked triangle and its three neighbours are the same in both panels.
:::

The grid with $m = n = 3$ has $9$ vertices. A cleverer triangulation of the torus has only $7$, and each pair of its vertices is joined by an edge. Number the vertices $0, 1, \dots, 6$ and take the $14$ triangles
$$ \{i, \ i + 1, \ i + 3\} \quad\text{and}\quad \{i, \ i + 2, \ i + 3\} , \qquad i = 0, 1, \dots, 6 , $$
with the numbers taken mod $7$. Each of the $21$ pairs of vertices is an edge of exactly two of them. @fig:ggb-seven-vertex draws the $14$ triangles on a strip whose ends are glued, and whose long sides are glued with a shift of three places, which makes a torus. This triangulation has $V = 7$, $E = 21$ and $F = 14$. @exr:ggb-rado1925 shows that no triangulation of the torus has fewer vertices.

::: figure fig:ggb-seven-vertex {fig=g3-ggb-seven-vertex width=1.0}
The seven-vertex torus. The $14$ triangles lie on a strip of the triangular lattice. The vertex $(a, b)$ of the lattice has the number $a + 3b$ mod $7$. The two ends of the strip carry the same numbers and are glued, and the top side is glued to the bottom side where the numbers agree, three places to the right. The marked triangles are the $6$ triangles around the vertex $0$.
:::

::: check chk:ggb-triangulations
1. Is the closed disc $x^2 + y^2 \le 1$ in the plane $z = 0$ a regular region? Is the closed square $[0, 1]^2$?
2. The octahedron with the vertices $\pm\mathbf{e}_1$, $\pm\mathbf{e}_2$, $\pm\mathbf{e}_3$ is projected onto $S^2$. Describe the eight triangles.
3. Why does the grid on the torus with $m = n = 2$ fail condition 2?
:::
