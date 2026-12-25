---
title: Plane graphs recalled
---

D1 drew graphs with polygonal arcs as edges (@def:plane-graph), and a drawing divides the rest of the plane into faces (@def:face). A plane graph is a graph with one such drawing. This section adds the dual of a plane graph and the plane triangulations.

## Facts from the topology of the plane

The proofs of this chapter use the Jordan curve theorem (@thm:col-jordan) and three more facts on drawings. We state them without proofs, which are long; see [@diestel2017, Chapter 4].

::: theorem thm:kur-plane-facts (Facts on drawings) {lean="none: needs the topology of plane drawings, such as the Jordan curve theorem, which Mathlib does not have"}
Let $G$ be a plane graph.

1. An edge of $G$ that lies on a cycle has two different faces on its two sides. A bridge has the same face on both sides.
2. Let $F$ be a face whose boundary is a cycle $C$, and let $P$ be a path from $a$ to $b$ with $a, b \in C$, drawn in $F$ except for its ends. Then $P$ divides $F$ into two faces. Their boundaries are the two cycles that $P$ makes with the two paths of $C$ from $a$ to $b$.
3. For each face $F$ of $G$ there is a drawing of $G$ whose outer face has the same boundary as $F$.
:::

Fact 1 is in D1. Fact 2 follows from the Jordan curve theorem. For fact 3, put the plane onto a sphere so that every point of the plane goes to a point of the sphere other than the north pole. Turn the sphere until a point of $F$ is at the north pole, and put the sphere back onto the plane. The face $F$ now contains all points far from the origin, so it is the outer face. Lines become circles under this map, so the edges are now made of arcs of circles, and we replace each such arc by a polygonal arc close to it.

::: proposition prop:kur-face-cycles (Faces of 2-connected graphs) {lean="none: needs the faces of plane drawings, which Mathlib does not have"}
In a 2-connected plane graph the boundary of each face is a cycle.
:::

::: proof
By @thm:kcon-whitney-two-connected the graph $G$ has an ear decomposition $G_0 \subseteq G_1 \subseteq \dots \subseteq G_k = G$, where $G_0$ is a cycle and each $G_{i+1}$ adds a path $P$ whose ends lie in $G_i$. We draw each $G_i$ as a part of the drawing of $G$, and use induction on $i$. The drawing of the cycle $G_0$ has two faces, both bounded by $G_0$, by the Jordan curve theorem. The inner points of $P$ do not meet $G_i$, so they lie in one face $F$ of $G_i$, whose boundary is a cycle $C$ by induction. By fact 2, $P$ divides $F$ into two faces bounded by cycles. The other faces of $G_i$ stay faces of $G_{i+1}$.
:::

## The dual of a plane graph

Color the countries of a map, with different colors for countries that share a border. This is a coloring of the faces of a plane graph, and it becomes a coloring of vertices when we pass to the dual. Duals may have loops and multiple edges, so they are [[multigraph|multigraphs]].

::: definition def:kur-dual (Dual graph) {lean="none: needs the faces of plane drawings, which Mathlib does not have"}
Let $G$ be a connected plane graph. Its **dual graph** $G^{*}$ is the plane multigraph with one vertex $f^{*}$ in each face $f$ of $G$. For each edge $e$ of $G$ it has an edge $e^{*}$ that joins the vertices of the two faces on the two sides of $e$. The arc of $e^{*}$ crosses the arc of $e$ once and meets no other part of the drawing of $G$.
:::

If $e$ is a bridge, both sides of $e$ lie in one face by fact 1, and $e^{*}$ is a loop. If two faces share two edges, the dual has two edges between their vertices. @fig:kur-dual shows a plane graph and its dual.

::: figure fig:kur-dual {fig=d3-kur-dual width=0.55}
A plane graph $G$ (dots, solid edges) with 5 vertices, 6 edges and 3 faces, and its dual $G^{*}$ (rings, dashed edges). The bridge of $G$ at the vertex of degree 1 gives a loop of $G^{*}$. The outer face shares two edges with each of the two triangles, so $G^{*}$ has two edges from the outer vertex to each other vertex.
:::

::: proposition prop:kur-dual-faces (Counts for the dual) {lean="none: needs the faces of plane drawings and Euler's formula"}
Let $G$ be a connected plane graph with $n$ vertices, $m$ edges and $f$ faces. Then $G^{*}$ is connected and has $f$ vertices, $m$ edges and $n$ faces. The degree of $f^{*}$ in $G^{*}$ is the length of the face $f$.
:::

::: proof
The numbers of vertices and edges hold by the construction. Two faces of $G$ are joined by a curve that avoids the vertices of $G$ and crosses edges one at a time. Each crossing of an edge $e$ is a step along $e^{*}$, so $G^{*}$ is connected. Euler's formula holds for plane multigraphs with the same proof as @thm:euler-formula, so $G^{*}$ has $2 - f + m$ faces, and this is $n$ by Euler's formula for $G$. The face $f$ has length $\ell$ when $\ell$ sides of edges lie on it, where a bridge inside $f$ counts twice. Each side gives one end of an edge at $f^{*}$, so $f^{*}$ has degree $\ell$, where a loop counts twice.
:::

In fact each face of $G^{*}$ contains exactly one vertex of $G$, and $(G^{*})^{*}$ is $G$ again; @exr:kur-dual-dual asks for this. A coloring of the faces of $G$ in which faces with a common edge get different colors is a coloring of the vertices of $G^{*}$. So the four color theorem for maps is the four color theorem for planar graphs, applied to the duals.

## Triangulations

A plane graph with many edges has short faces. The extreme case has only triangles.

::: definition def:kur-triangulation (Plane triangulation) {lean="none: needs the faces of plane drawings, which Mathlib does not have"}
A **plane triangulation** is a plane graph with at least three vertices in which the boundary of every face is a triangle. A planar graph is a **maximal planar graph** if the addition of any new edge gives a graph that is not planar.
:::

The graph $K_4$ drawn as a triangle with a vertex inside is a plane triangulation, and so are the octahedron and the icosahedron of @fig:platonic-graphs. Chapter 7 used the near-triangulations (@def:lcol-near-triangulation), in which the outer face may be longer.

::: proposition prop:kur-triangulation-edges (Triangulations) {lean="none: needs the faces of plane drawings and Euler's formula"}
Let $n \ge 3$.

1. A plane triangulation with $n$ vertices has $3n - 6$ edges and $2n - 4$ faces.
2. A planar graph with $n$ vertices is maximal planar if and only if it has $3n - 6$ edges. Then each of its drawings is a plane triangulation.
3. Each planar graph with $n$ vertices is a spanning subgraph of a maximal planar graph.
4. A plane triangulation with $n \ge 4$ vertices is 3-connected.
:::

::: proof
1. A face whose boundary is a triangle touches one component, so a plane triangulation is connected. Each face has length 3, so $3f = 2m$. Euler's formula $n - m + f = 2$ then gives $m = 3n - 6$ and $f = 2n - 4$.

2. A graph with $3n - 6$ edges is maximal planar, since one more edge breaks @eq:col-planar-edges. Conversely, let $G$ be maximal planar and draw it. If a face is not bounded by a triangle, a new edge fits inside it [@diestel2017, Section 4.2], which contradicts maximality. So the drawing is a triangulation, and it has $3n - 6$ edges by part 1.

3. Add edges to the planar graph as long as it stays planar. The process stops, and it ends with a maximal planar graph.

4. Let $T$ be a plane triangulation and $x$ a vertex. The faces at $x$ are triangles $x u_1 u_2, x u_2 u_3, \dots, x u_d u_1$, where $u_1, \dots, u_d$ are the neighbours of $x$ in their order around $x$. So the neighbours of $x$ lie on a cycle $L_x$ of $T - x$, the [link]{.idx} of $x$. If $d = 2$, both faces at $x$ are bounded by the triangle $x u_1 u_2$, so this triangle is all of $T$, against $n \ge 4$. Hence $d \ge 3$.

First, $T - x$ is connected. Each component of $T - x$ contains a neighbour of $x$, and all neighbours of $x$ lie on the connected graph $L_x$. So $T$ is 2-connected. Next, let $y \ne x$. Each component of $T - \{x, y\}$ contains a neighbour of $x$, or else $\{y\}$ would separate it from $x$, against 2-connectivity. The neighbours of $x$ other than $y$ lie on $L_x - y$, which is a path or a cycle and so is connected. Hence $T - \{x, y\}$ is connected, and $T$ is 3-connected.
:::

By parts 3 and 4, Chapter 7 and Chapter 6 could add edges to a plane graph until it was a triangulation. The dual of a triangulation with $n \ge 4$ vertices is cubic, since each face has length 3, and it has no bridge, since $T$ has no loop (@exr:kur-dual-loops).

::: check chk:kur-plane-graphs
1. A plane triangulation has 12 vertices. How many edges and faces does it have?
2. Draw the dual of the plane graph $C_5$. Which multigraph is it?
3. The cube $Q_3$ has 8 vertices and 12 edges. Is it maximal planar?
:::
