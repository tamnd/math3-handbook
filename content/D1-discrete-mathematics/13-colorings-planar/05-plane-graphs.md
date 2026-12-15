---
title: Plane graphs and Euler's formula
---

The graph of a map has a special property. Put a capital in each country and draw each edge as a road from one capital across the common border to the other capital. Roads in different countries never meet, so the graph is drawn in the plane without crossings. Graphs that can be drawn this way are the planar graphs.

## Drawings

To keep the geometry simple we draw edges as polygonal arcs. A polygonal arc is a curve made of finitely many line segments, joined end to end, that does not cross itself.

::: definition def:plane-graph (Plane graph)
A drawing of a graph $G$ in the plane puts each vertex at a point, with distinct points for distinct vertices. It draws each edge $uv$ as a polygonal arc from the point of $u$ to the point of $v$. Two arcs may meet only at a common end, and an arc passes through no vertex other than its two ends. A **plane graph** is a graph together with such a drawing. A graph is a **planar graph** if it has a drawing in the plane.
:::

A planar graph has many drawings, and a plane graph is one of them. The map of @fig:map-coloring gives a drawing of its graph in panel (b), so that graph is planar. The complete graph $K_4$ is planar: draw a triangle and put the fourth vertex inside, joined to the three corners. Section 6 proves that $K_5$ is not planar.

## Faces

Remove the points and arcs of a drawing from the plane. What is left falls apart into regions: two points lie in the same region when a polygonal arc joins them without meeting the drawing.

::: definition def:face (Face)
The **faces** of a plane graph are the regions into which its drawing divides the rest of the plane. Exactly one face is unbounded; it is the outer face. The length of a face is the number of edges on its boundary, where an edge counts twice if the face lies on both of its sides.
:::

@fig:plane-graph-faces shows a plane graph with its four faces.

::: figure fig:plane-graph-faces {fig=d1-plane-graph-faces width=0.55}
A plane graph with $v = 7$ vertices, $e = 9$ edges and $f = 4$ faces $f_1, \dots, f_4$; the face $f_4$ is the outer face. The faces $f_1$ and $f_3$ have length 3. The face $f_2$ has length 5, since the edge from 3 to 6 lies inside it and counts twice. The outer face has length 7, since the edge from 1 to 5 counts twice.
:::

Walk along each edge once on each of its two sides. Each side lies in exactly one face, so each edge adds 2 to the sum of the lengths of the faces. Thus the lengths of the faces add up to $2e$, a handshake count for faces. In the figure, $3 + 5 + 3 + 7 = 18 = 2 \cdot 9$.

We need one fact from the geometry of the plane. A closed polygon is a closed curve made of finitely many segments that does not cross itself.

::: theorem thm:col-jordan (The Jordan curve theorem for polygons)
A closed polygon divides the rest of the plane into exactly two regions, a bounded inside and an unbounded outside. Every polygonal arc from a point inside to a point outside meets the polygon.
:::

C. Jordan stated the theorem for all closed curves in 1887. For polygons the proof is elementary but long, and we do not give it here; see [@diestel2017, Section 4.1]. In a plane graph, a cycle of the graph is drawn as a closed polygon. So the two sides of an edge on a cycle lie in different faces: one side is inside the cycle and the other is outside.

## Euler's formula

In 1750 L. Euler noticed that the numbers of corners, edges and faces of a convex solid satisfy $v - e + f = 2$. A cube has $8 - 12 + 6 = 2$. The same holds for every connected plane graph. In the figure above, $7 - 9 + 4 = 2$.

::: theorem thm:euler-formula (Euler's formula)
Let $G$ be a connected plane graph with $v$ vertices, $e$ edges and $f$ faces. Then
$$ v - e + f = 2 . $$ {#eq:col-euler}
:::

::: proof
We use induction on $e$. If $e = 0$, then $G$ is a single vertex, since it is connected. Its drawing is one point, the rest of the plane is one face, and $1 - 0 + 1 = 2$.

Let $e \ge 1$, and suppose the formula holds for connected plane graphs with fewer edges. There are two cases, shown in @fig:euler-formula-steps.

Suppose first that $G$ has a cycle, and let $xy$ be an edge on it. By @thm:col-jordan the faces on the two sides of $xy$ are different, one inside the cycle and one outside. Remove the arc of $xy$. The graph $G - xy$ is still connected, since $x$ and $y$ are still joined by the rest of the cycle. The two faces next to the arc become one region, because the points near the arc on its two sides can now be joined. The other faces do not change. So $G - xy$ has $v$ vertices, $e - 1$ edges and $f - 1$ faces, and by induction $v - (e - 1) + (f - 1) = 2$. This is @eq:col-euler for $G$.

Suppose next that $G$ has no cycle. Then $G$ is a tree, and as $e \ge 1$ it has a leaf $x$ by @prop:tree-two-leaves. Let $xy$ be the edge at $x$. The same face lies on both sides of the arc of $xy$, because a short walk around the free end $x$ joins its two sides. Remove $x$ and its arc. The graph $G - x$ is connected, and the faces do not change. So $G - x$ has $v - 1$ vertices, $e - 1$ edges and $f$ faces, and by induction $(v - 1) - (e - 1) + f = 2$, which again is @eq:col-euler.
:::

::: figure fig:euler-formula-steps {fig=d1-euler-formula-steps width=1.0}
The two steps of the proof of Euler's formula. (a) The dashed edge lies on a cycle, so the faces on its two sides differ. (b) Without that edge the two faces are one: the number of edges and the number of faces both drop by 1. (c) In a tree there is one face; removing a leaf and its dashed edge lowers $v$ and $e$ by 1 each.
:::

The proof shows more than the formula. The number of faces does not depend on the drawing: every drawing of a connected planar graph has $f = 2 - v + e$ faces.

::: example ex:col-euler-examples (Euler's formula on examples)
1. A tree with $v$ vertices has $e = v - 1$ edges and one face: $v - (v - 1) + 1 = 2$.
2. The cycle $C_n$ drawn as a polygon has two faces, the inside and the outside: $n - n + 2 = 2$.
3. The drawing of $K_4$ as a triangle with a vertex inside has 4 faces, each of length 3: $4 - 6 + 4 = 2$.
:::

::: pitfall pit:col-euler-connected (Euler's formula needs a connected graph)
Draw two triangles side by side. The drawing has $v = 6$, $e = 6$ and $f = 3$ faces: the two insides and one outside. Then $v - e + f = 3$, not 2. The proof used connectedness in the base case and when it removed an edge on a cycle. For a plane graph with $k$ components the right formula is $v - e + f = 1 + k$, which is @exr:col-euler-components.
:::

::: check chk:col-plane
1. A connected plane graph has 10 vertices and 15 edges. How many faces does it have?
2. A plane graph has faces of lengths 3, 4, 4 and 5. How many edges does it have?
3. Can a connected plane graph have 5 vertices, 4 edges and 2 faces?
:::
