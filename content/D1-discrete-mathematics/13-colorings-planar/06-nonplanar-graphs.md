---
title: Graphs that are not planar
---

Three houses each need a line to each of three utilities: water, gas and power. Can the nine lines be laid in the plane without crossings? The graph of this puzzle is the complete bipartite graph $K_{3,3}$, and people have tried the puzzle for more than a century. Every attempt leaves at least one crossing, as in @fig:k5-k33. To prove that no attempt can succeed, we need a property of all planar graphs, and Euler's formula provides one.

::: figure fig:k5-k33 {fig=d1-k5-k33 width=0.9}
Drawings of $K_5$ and $K_{3,3}$ with one crossing each, ringed. (a) $K_5$: a triangle with one vertex inside and one below; one edge goes around the outside, and one edge must still cross a side of the triangle. (b) $K_{3,3}$: a hexagon whose corners alternate between the two parts, with one long diagonal inside, one around the outside, and the third one crossing the one inside.
:::

## Planar graphs have few edges

::: proposition prop:planar-edge-bound (Planar graphs have few edges)
Let $G$ be a connected planar graph with $v \ge 3$ vertices and $e$ edges. Then
$$ e \le 3v - 6 . $$ {#eq:col-planar-edges}
If $G$ has no triangle, then $e \le 2v - 4$.
:::

::: proof
Draw $G$ in the plane, and let it have $f$ faces. Each face has length at least 3. A face of length 1 or 2 would be bounded by a loop or by two edges with the same ends, and a simple graph has neither. The only other case is a graph that is a single edge, with only 2 vertices. The lengths of the faces add up to $2e$, so $3f \le 2e$. By @thm:euler-formula, $f = 2 - v + e$, so $3(2 - v + e) \le 2e$, which gives $e \le 3v - 6$.

If $G$ has no triangle, a face of length 3 would be bounded by a cycle of length 3, which is a triangle. So each face has length at least 4, and $4f \le 2e$. With $f = 2 - v + e$ this gives $4(2 - v + e) \le 2e$, that is $e \le 2v - 4$.
:::

The bound is attained by the planar graphs in which every face is a triangle, such as $K_4$ with $6 = 3 \cdot 4 - 6$ edges, and the octahedron and the icosahedron of @fig:platonic-graphs.

::: corollary cor:col-k5-k33 ($K_5$ and $K_{3,3}$ are not planar)
The complete graph $K_5$ and the complete bipartite graph $K_{3,3}$ are not planar.
:::

::: proof
The graph $K_5$ is connected with $v = 5$ and $e = 10$. But $3v - 6 = 9 < 10$, so @eq:col-planar-edges fails, and $K_5$ is not planar. The graph $K_{3,3}$ is connected with $v = 6$ and $e = 9$, and it has no triangle, since it is bipartite and a triangle is an odd cycle. But $2v - 4 = 8 < 9$, so $K_{3,3}$ is not planar.
:::

So the three houses cannot all be served without a crossing.

::: pitfall pit:col-edge-bound-one-way (The edge bound is not a test for planarity)
@prop:planar-edge-bound says that a planar graph has few edges. It does not say that a graph with few edges is planar. The graph $K_{3,3}$ has $9 \le 3 \cdot 6 - 6$ edges and is not planar. The bound can prove that a graph is not planar; it can never prove that a graph is planar. For that you need a drawing.
:::

## A vertex of small degree

The bound on the number of edges gives a bound on the smallest degree, and this is what the coloring proofs need.

::: corollary cor:col-degree-five (A vertex of degree at most five)
Every planar graph with at least one vertex has a vertex of degree at most 5.
:::

::: proof
Let $H$ be a connected component of the graph. If $H$ has at most 6 vertices, each vertex of $H$ has degree at most 5. Otherwise $H$ is a connected planar graph with $v \ge 7$ vertices and, by @eq:col-planar-edges, at most $3v - 6$ edges. By @thm:handshake the degrees in $H$ add up to $2e \le 6v - 12 < 6v$. So the average degree in $H$ is less than 6, and some vertex has degree at most 5.
:::

## Kuratowski's theorem

If a graph is planar, so is each of its subgraphs, since a drawing of the graph contains a drawing of the subgraph. So a graph that contains $K_5$ or $K_{3,3}$ as a subgraph is not planar. More is true. A subdivision of a graph $H$ replaces the edges of $H$ by paths whose inner vertices are new and distinct. A drawing of a subdivision gives a drawing of $H$: read each path as one arc. So a graph that contains a subdivision of $K_5$ or of $K_{3,3}$ is not planar. In 1930 K. Kuratowski proved that these are the only obstacles [@kuratowski1930].

::: theorem thm:col-kuratowski (Kuratowski's theorem)
A graph is planar if and only if it has no subgraph that is a subdivision of $K_5$ or of $K_{3,3}$.
:::

We do not prove the theorem; the proof is in [@diestel2017, Section 4.4]. The Petersen graph is not planar, since it has a subgraph that is a subdivision of $K_{3,3}$. @exr:col-petersen-nonplanar asks you for a shorter proof by counting.

## The Platonic solids

A convex solid gives a plane graph. Put the solid on a table, and look into it from a point close above its top face. You see its corners and edges as a drawing, and the top face becomes the outer face. @fig:platonic-graphs shows the five Platonic solids drawn this way.

::: figure fig:platonic-graphs {fig=d1-platonic-graphs width=1.0}
The five Platonic solids as plane graphs. Each face of the solid is a face of the drawing, and the outer face is the face nearest to the eye. Below each drawing is Euler's formula $v - e + f = 2$ for it.
:::

In a Platonic solid every face is a regular polygon with $p$ sides, and $q$ faces meet at each corner. So the graph is $q$-regular and every face has length $p$. Euler's formula then allows only five pairs $(p, q)$, and @exr:col-platonic asks you to prove this. This is why there are exactly five Platonic solids.

::: check chk:col-nonplanar
1. Use @prop:planar-edge-bound to show that $K_6$ is not planar.
2. A connected planar graph without triangles has 10 vertices. At most how many edges can it have?
3. The graph $K_{2,4}$ has 6 vertices and 8 edges. Is it planar?
:::
