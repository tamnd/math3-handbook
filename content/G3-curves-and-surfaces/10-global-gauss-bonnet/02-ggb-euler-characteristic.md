---
title: The Euler characteristic
---

Count the corners, the edges and the faces of a cube: $8$, $12$ and $6$. Then $8 - 12 + 6 = 2$. For the tetrahedron of @sec:ggb-triangulations we get $4 - 6 + 4 = 2$, and for the octahedron $6 - 12 + 8 = 2$. For the grid on the torus we get $mn - 3mn + 2mn = 0$, and for the seven-vertex torus $7 - 21 + 14 = 0$. The number $V - E + F$ does not seem to care how we cut a surface. It seems to care only about the surface.

## The definition

::: definition def:ggb-euler-characteristic (Euler characteristic)
Let $\mathcal{T}$ be a triangulation of a regular region $R$ with $V$ vertices, $E$ edges and $F$ triangles. The **Euler characteristic** of $\mathcal{T}$ is the integer
$$ \chi(\mathcal{T}) = V - E + F . $$ {#eq:ggb-chi}
:::

We write $\chi$ for the Greek letter chi. In @sec:ggb-consequences we prove that all triangulations of $R$ have the same Euler characteristic, and then we write $\chi(R)$. Until then the number belongs to the triangulation. Here are the values we know so far.

::: example ex:ggb-chi-values (First values)
1. The sphere: the tetrahedron, the octahedron and the icosahedron of @sec:ggb-triangulations give $4 - 6 + 4$, $6 - 12 + 8$ and $12 - 30 + 20$, all equal to $2$.
2. The torus: the grid gives $mn - 3mn + 2mn = 0$, and the seven-vertex torus gives $7 - 21 + 14 = 0$.
3. A triangle: one triangle is a triangulation of itself, with $\chi = 3 - 3 + 1 = 1$. Cut it into three triangles from a point inside, and we get $4 - 6 + 3 = 1$ again.
4. A band on the cylinder $x^2 + y^2 = 1$, $0 \le z \le 1$: put $m \ge 3$ vertices on each of its two boundary circles, the vertex $k$ below the vertex $k'$, and take the triangles $\{k, k + 1, (k + 1)'\}$ and $\{k, (k + 1)', k'\}$. Then $V = 2m$, $E = 4m$ and $F = 2m$, so $\chi = 0$.
:::

A non-example shows that the count needs the conditions of @def:ggb-triangulation. Cut the square $[0, 1]^2$ into two triangles by a diagonal. Cut the square $[1, 2] \times [0, 1]$ next to it into three triangles by the segments from the point $(1, \frac12)$ to the corners $(2, 0)$ and $(2, 1)$. The five pieces cover the rectangle $[0, 2] \times [0, 1]$. But the vertex $(1, \frac12)$ of the right triangles lies in the middle of an edge of a left triangle, which condition 2 forbids. The count $V - E + F$ then has no clear meaning. There are $7$ points and $5$ triangles, and the segment from $(1, 0)$ to $(1, 1)$ is one edge on the left and two edges on the right. With $12$ edges the count gives $0$, and with $11$ edges it gives $1$.

## Refinement

The first reason why $V - E + F$ does not change is that the simplest ways to cut a triangulation finer do not change it. @fig:ggb-refinement shows the three moves.

::: figure fig:ggb-refinement {fig=g3-ggb-refinement width=1.0}
Three moves that refine a triangulation. Left: a new vertex inside a triangle, joined to its three vertices. Middle: a new vertex inside an edge between two triangles, joined to their opposite vertices. Right: a new vertex inside an edge on the boundary of $R$, joined to the opposite vertex. Under each panel are the changes of $V$, $E$ and $F$. In each case the change of $V - E + F$ is $0$.
:::

::: theorem thm:ggb-refinement (Refinement does not change the Euler characteristic)
Let $\mathcal{T}$ be a triangulation of a regular region $R$, and let $\mathcal{T}'$ be a triangulation of $R$ obtained from $\mathcal{T}$ by one of these moves:

1. choose a point $\mathbf{p}$ inside a triangle $T$, and replace $T$ by three triangles, each bounded by one edge of $T$ and two new edges from $\mathbf{p}$ to the ends of that edge;
2. choose a point $\mathbf{p}$ inside an edge $e$ that lies in two triangles $T_1$ and $T_2$, and replace each $T_i$ by two triangles, cut by a new edge from $\mathbf{p}$ to the vertex of $T_i$ that is not on $e$;
3. choose a point $\mathbf{p}$ inside an edge $e$ on the boundary of $R$, in the triangle $T$, and replace $T$ by two triangles, cut by a new edge from $\mathbf{p}$ to the vertex of $T$ that is not on $e$.

Then $\chi(\mathcal{T}') = \chi(\mathcal{T})$. So each triangulation obtained from $\mathcal{T}$ by finitely many moves has the Euler characteristic of $\mathcal{T}$.
:::

::: proof
We count what each move adds and removes.

1. One new vertex $\mathbf{p}$. Three new edges, from $\mathbf{p}$ to the vertices of $T$, and no edge is lost. One triangle is lost and three are new. So $V$, $E$ and $F$ change by $+1$, $+3$ and $+2$, and $V - E + F$ changes by $1 - 3 + 2 = 0$.
2. One new vertex. The edge $e$ becomes two edges, which adds one edge, and the two cuts add two more. Two triangles are lost and four are new. So the changes are $+1$, $+3$ and $+2$, and again $1 - 3 + 2 = 0$.
3. One new vertex. The edge $e$ becomes two edges, and the cut adds one more. One triangle is lost and two are new. So the changes are $+1$, $+2$ and $+1$, and $1 - 2 + 1 = 0$.

The last claim follows by induction on the number of moves.
:::

The theorem assumes that the new edges can be chosen so that $\mathcal{T}'$ is a triangulation. In a chart in which the triangle is convex, straight segments do this.

The theorem does not yet show that all triangulations of $R$ have the same Euler characteristic. For that, it is enough to show that two triangulations have a common refinement, a third triangulation obtained from each of them by moves. This is true, but the proof is delicate, since the edges of two triangulations can cross each other infinitely often. We take another path. In @sec:ggb-consequences the Gauss-Bonnet theorem shows the invariance at once.

## Euler's formula for convex polyhedra

A **convex polyhedron** is a bounded set $P \subseteq \mathbb{R}^3$ that is the intersection of finitely many closed half spaces and has an interior point. Its boundary is made of convex polygons, its faces, which meet along edges and at vertices. Euler stated in 1758 that $V - E + F = 2$ for every convex polyhedron [@euler1758]. The first proof that holds for all of them is due to Legendre [@legendre1794], and it is a proof by area. We give it in the language of the last chapter.

::: theorem thm:ggb-euler-polyhedra (Euler's formula for convex polyhedra)
Let $P$ be a convex polyhedron with $V$ vertices, $E$ edges and $F$ faces. Then
$$ V - E + F = 2 . $$ {#eq:ggb-euler-polyhedra}
:::

::: proof
Move $P$ so that the origin is an interior point of $P$. Let $\pi(\mathbf{p}) = \mathbf{p}/\lVert \mathbf{p} \rVert$ be the radial projection onto the unit sphere $S^2$. Each ray from the origin meets the boundary of $P$ in exactly one point: it leaves the bounded set $P$ at some point, and each point of the open segment from an interior point to a point of a convex set is an interior point. So $\pi$ maps the boundary of $P$ one to one onto $S^2$.

Let $f$ be a face with $n_f$ sides. It lies in a plane $\mathbf{n} \cdot \mathbf{p} = c$ with $c > 0$, since the origin lies inside $P$ and so not on this plane. An edge of $f$ lies in a plane through the origin, so $\pi$ maps it onto an arc of a great circle, a geodesic of $S^2$. Cut $f$ into $n_f - 2$ triangles by the diagonals from one of its vertices. They lie in $f$, since $f$ is convex. The image of each of these triangles is a geodesic triangle of $S^2$, and it lies in the open hemisphere $\mathbf{n} \cdot \mathbf{p} > 0$. On this hemisphere the central projection to the plane of $f$ is a chart in which the image is a triangle with straight sides, so the image is a simple region. On the unit sphere $K = 1$, and @thm:lgb-angle-sum says that the interior angles of a geodesic triangle $\Delta$ add up to $\pi + \iint_{\Delta} K\,dA = \pi + \operatorname{area}(\Delta)$. The angles of the $n_f - 2$ triangles add up to the angles of $\pi(f)$, since the angles at the common vertex add up to the angle of $\pi(f)$ there. So
$$ \operatorname{area}(\pi(f)) = (\text{sum of the interior angles of } \pi(f)) - (n_f - 2)\pi . $$
Now add over all faces. The images of the faces cover $S^2$ and overlap only along arcs, which have area $0$, so the areas add up to $4\pi$. At each vertex $\mathbf{v}$ of $P$ the faces with the vertex $\mathbf{v}$ cover a neighbourhood of $\mathbf{v}$ in the boundary of $P$, so their images cover a neighbourhood of $\pi(\mathbf{v})$, and their angles at $\pi(\mathbf{v})$ add up to $2\pi$. So the sum of all interior angles is $2\pi V$. Each edge is a side of exactly two faces, so $\sum_f n_f = 2E$. Hence
$$ 4\pi = 2\pi V - \pi \sum_f n_f + 2\pi F = 2\pi V - 2\pi E + 2\pi F , $$
and $V - E + F = 2$.
:::

The proof uses no triangulation of the faces in the count: a face with $n_f$ sides counts once. If we cut each face into triangles by diagonals, each diagonal adds one edge and one face, and $V - E + F$ stays $2$. So the radial projection of the cut polyhedron is a triangulation of $S^2$ with $\chi = 2$, as in @ex:ggb-chi-values.

::: example ex:ggb-chi-worked (A worked count: the truncated cube)
Cut each corner off a cube, with a plane that meets the three edges at the corner at a third of their length. The new solid has $8$ triangles, one at each old corner, and $6$ octagons, one in each old face, so $F = 14$. Each triangle has $3$ vertices, and each vertex of the new solid lies on exactly one triangle, so $V = 8 \cdot 3 = 24$. Each vertex lies on $3$ edges and each edge has $2$ ends, so $E = 24 \cdot 3/2 = 36$. Then $V - E + F = 24 - 36 + 14 = 2$, as @thm:ggb-euler-polyhedra says. A count of the edges by the faces checks this: the faces have $8 \cdot 3 + 6 \cdot 8 = 72$ sides, and each edge is the side of two faces.
:::

::: pitfall pit:ggb-nonconvex
The formula $V - E + F = 2$ needs the polyhedron to be convex, or at least to have the shape of a sphere. A picture frame made of four square beams has a hole. Cut its surface into $16$ convex faces: four trapezoids on the top, four on the bottom and eight rectangles on the sides. There are $16$ vertices and $32$ edges. Then $V - E + F = 16 - 32 + 16 = 0$, the value of the torus. The Gauss-Bonnet theorem explains this: it is the total curvature that decides.
:::

## The double torus

The values $2$ for the sphere and $0$ for the torus have a third companion. @sec:ggb-genus constructs a surface with two holes, the double torus, and finds $\chi = -2$ for it. The same count works for the surface of a block with two square holes, made of unit cubes: the program of @sec:ggb-discrete counts $48$ vertices, $150$ edges and $100$ triangles, and $48 - 150 + 100 = -2$. Each new hole lowers $V - E + F$ by $2$.

::: check chk:ggb-euler-characteristic
1. A pyramid has a square base. Find $V$, $E$ and $F$, and check @eq:ggb-euler-polyhedra.
2. Apply the move of item 1 of @thm:ggb-refinement to each triangle of the tetrahedron on $S^2$. What are the new $V$, $E$ and $F$?
3. A convex polyhedron has only triangular faces. Show that $3F = 2E$, and find $E$ and $F$ in terms of $V$.
:::
