---
title: A local test
---

So far we know few CAT(0) spaces. This section gives a test for spaces made of polygons. It looks only at the corners. We state two theorems without proof and use them for groups.

A complex of polygons is a connected space $K$ that arises from convex polygons in $E^2$ by gluing sides along isometries. The gluing map is injective on the interior of each polygon and of each side. The distance of two points is the infimum of the lengths of paths that consist of finitely many segments. We say that $K$ has finitely many shapes if its polygons are congruent to finitely many ones. Then $K$ is a complete geodesic space [@bridsonhaefliger1999, Theorem I.7.50].

::: definition def:catz-link (Link of a vertex)
Let $v$ be a vertex of a complex $K$ of polygons. The link of $v$ is a graph. Its vertices are the ends of edges of $K$ at $v$. For each corner of a polygon at $v$ it has an edge, which joins the ends of the two sides at this corner. The length of this edge is the angle of the corner.
:::

So the link of $v$ is a small circle around $v$, with the angles as lengths. An edge of $K$ with both ends at $v$ gives two vertices of the link (@fig:catz-links).

::: figure fig:catz-links {fig=g17-catz-links width=1.0}
Three complexes (top) and the link of a vertex (bottom). (a) A square with opposite sides glued is a torus. Its link is a loop of four edges. (b) At a corner of a cube three squares meet, and the loop has only the length $\frac{3\pi}{2}$. (c) Seven triangles with sides $x_i, x_{i+1}, x_{i+3}$, of which two are drawn. The link has $21$ edges of length $\frac\pi3$, and its shortest loops have six edges.
:::

::: definition def:catz-nonpositive (Nonpositive curvature)
A metric space $X$ is nonpositively curved if each $x \in X$ has a ball $B(x, r)$ with $r > 0$ that is a CAT(0) space for the distance of $X$.
:::

A circle of length $1$ is nonpositively curved, since its small balls are segments. It is not a CAT(0) space. So the local condition is weaker.

::: theorem thm:catz-link-condition (The link condition)
Let $K$ be a complex of polygons with finitely many shapes. Then $K$ is nonpositively curved exactly if for each vertex $v$ each injective loop in the link of $v$ has a length of at least $2\pi$.
:::

This is the **link condition** for complexes of dimension $2$. We do not prove it. The source is [@bridsonhaefliger1999, Theorem II.5.5 and Lemma II.5.6], where the general theorem is for complexes of polyhedra and says that the links are CAT(1) spaces, with the unit sphere in place of the plane. One direction is easy to see. Suppose that a shortest injective loop has the length $\theta < 2\pi$. Take two points near $v$ in opposite directions on it, with the angle $\frac\theta2 < \pi$ on both sides. They are joined by two shortest paths, one on each side.

::: theorem thm:catz-cartan-hadamard (Cartan and Hadamard for metric spaces)
Let $X$ be a complete connected metric space that is nonpositively curved. Then its universal cover, with the distance from lengths of paths as in @cor:qiso-universal-cover, is a CAT(0) space.
:::

This is stated without proof too [@bridsonhaefliger1999, Theorem II.4.1]. For manifolds the theorem is in G8. Together the two theorems turn a finite list of angles into a statement about a group.

::: corollary cor:catz-complexes (Groups of complexes)
Let $K$ be a finite complex of polygons that satisfies the link condition. Then its universal cover $\widetilde K$ is a contractible CAT(0) space, $\pi_1(K)$ acts on it geometrically, and $\pi_1(K)$ has no torsion. So $\pi_1(K)$ is infinite or trivial.
:::

::: proof
The space $K$ is compact, complete and geodesic. By the two theorems $\widetilde K$ is CAT(0), and it is contractible by @prop:catz-geodesics. By @cor:qiso-universal-cover the deck group acts geometrically, and it acts freely. By @lem:catz-proper $\widetilde K$ is complete, so by @thm:catz-fixed-point only the trivial finite subgroup is possible.
:::

::: example ex:catz-cones (Cones)
Glue $k$ quarter planes in a cycle around a common corner. The result is a cone with the total angle $\theta = \frac{k\pi}{2}$ at its apex (@fig:catz-cones).

1. Let $k = 3$. Two points at the distance $1$ from the apex, with the angle $\frac{3\pi}{4}$ between them on both sides, are joined by two geodesics of length $2\sin\frac{3\pi}{8} = 1.848$. So the cone is not a CAT(0) space.
2. For $k = 4$ the cone is the plane.
3. Let $k = 5$. Cut the quarter planes into unit squares. The link of the apex is a loop of length $\frac{5\pi}{2}$, and all other links are loops of length $2\pi$. The cone is simply connected, so it is its own universal cover, and it is a CAT(0) space. Two points at the distance $1$ from the apex with an angle of at least $\pi$ on both sides have the distance $2$, and their geodesic passes through the apex.
:::

::: figure fig:catz-cones {fig=g17-catz-cones width=1.0}
Cones with the total angles $\frac{3\pi}{2}$, $2\pi$ and $\frac{5\pi}{2}$, cut open. The two edges at a cut are glued. In (a) two geodesics join $p$ and $q$, and the second one crosses the cut. In (c) the cone does not fit into the plane, so one quarter is drawn apart. The geodesic from $p$ to $q$ passes through the apex.
:::

::: example ex:catz-seven (A group with seven generators)
Let $G$ have the generators $x_0, \dots, x_6$ and the relations $x_i x_{i+1} x_{i+3} = 1$ for $i = 0, \dots, 6$, with indices mod $7$. Glue seven equilateral triangles with side $1$ along these words. The complex $K$ has one vertex, seven edges and seven triangles, and $\pi_1(K) = G$.

The link has the $14$ vertices $x_i^-$ and $x_i^+$, the start and the end of the edge $x_i$. The corner between $x_i$ and $x_{i+1}$ joins $x_i^+$ to $x_{i+1}^-$. The two other corners join $x_{i+1}^+$ to $x_{i+3}^-$ and $x_{i+3}^+$ to $x_i^-$. So $x_j^+$ is joined to $x_{j+1}^-$, $x_{j+2}^-$ and $x_{j+4}^-$. The six differences of two numbers from $1, 2, 4$ are the six numbers $1, \dots, 6$ mod $7$, each once. So two different vertices $x_j^+$ and $x_k^+$ have exactly one common neighbour. The graph has no loop with two or four edges, and each loop has an even number of edges. So each loop has at least six edges and a length of at least $6 \cdot \frac\pi3 = 2\pi$.

By @cor:catz-complexes the group $G$ is infinite or trivial. It is not trivial, since the vectors
$$ (1,0,0),\ (0,1,0),\ (0,0,1),\ (1,1,0),\ (0,1,1),\ (1,1,1),\ (1,0,1) \in (\mathbb{Z}/2)^3 $$
satisfy the seven relations in this order. So $G$ is an infinite group without torsion. This is hard to see from the relations. Chapter 8 studies the same group with the same graph.
:::

::: check chk:catz-link
1. The four faces of a regular tetrahedron form a complex of triangles. Compute the length of the link of a vertex. Why can no choice of other triangles with the same gluing satisfy the link condition?
2. The relation $tat^{-1}a^{-2} = 1$ of $BS(1, 2)$ gives a regular pentagon with glued sides. Find a loop of three edges in its link, and compare its length with $2\pi$.
3. A complex of regular hexagons has no loops with one or two edges in its links. Does it satisfy the link condition?
:::
