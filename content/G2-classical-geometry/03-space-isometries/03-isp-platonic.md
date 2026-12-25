---
title: The Platonic solids
---

A cube has six square faces, three at each corner, and each face, edge and corner looks like each other one. Four more solids have this property, and no more. Euclid ended the *Elements* with this fact [@heath1908]. In this section we prove it with Euler's formula and build the five solids with coordinates.

A convex polyhedron is a bounded intersection of finitely many closed half-spaces with an interior point. Its boundary is made of convex polygons, the faces. Two faces meet in an edge or a vertex or not at all, and each edge lies on exactly two faces. Two faces with a common edge make an angle, the dihedral angle at that edge.

::: definition def:isp-regular-polyhedron (Regular polyhedron) {lean="none: the definition uses the faces and dihedral angles of a convex polyhedron, which this library has not defined yet"}
A **regular polyhedron** is a convex polyhedron with these properties: all its faces are congruent regular polygons, the same number of faces meet at each vertex, and all its dihedral angles are equal. A regular polyhedron is also called a **Platonic solid**.
:::

::: definition def:isp-schlafli (Schläfli symbol) {lean="none: the definition uses regular polyhedra, which this library has not defined yet"}
A regular polyhedron whose faces are regular $p$-gons, with $q$ faces at each vertex, has the **Schläfli symbol** $\{p, q\}$.
:::

A face has at least $3$ sides and a vertex lies on at least $3$ faces, so $p \ge 3$ and $q \ge 3$. The cube is $\{4, 3\}$. Ludwig Schläfli used these symbols for regular figures in each dimension [@schlafli1901].

::: proposition prop:isp-schlafli-inequality (The Schläfli inequality) {lean="none: Lean proves the formulas and (p - 2)(q - 2) < 4 only for numbers V, E and F that are assumed to satisfy Euler's formula and the counts qV = 2E and pF = 2E; Lean has no polyhedra"}
A regular polyhedron $\{p, q\}$ with $V$ vertices, $E$ edges and $F$ faces has
$$\frac{1}{p} + \frac{1}{q} = \frac{1}{2} + \frac{1}{E}, \qquad V = \frac{2E}{q}, \qquad F = \frac{2E}{p}.$$
In particular $(p - 2)(q - 2) < 4$.
:::

::: proof
Count the pairs (face, edge of that face). Each face has $p$ edges and each edge lies on $2$ faces, so $pF = 2E$. Count the pairs (vertex, edge at that vertex) in the same way. Each vertex lies on $q$ edges and each edge has $2$ ends, so $qV = 2E$. Put $V = 2E/q$ and $F = 2E/p$ into Euler's formula $V - E + F = 2$, which @thm:sph-legendre-euler proves for each convex polyhedron. Divide by $2E$:
$$\frac{1}{q} - \frac{1}{2} + \frac{1}{p} = \frac{1}{E}.$$
The right side is positive, so $1/p + 1/q > 1/2$. Multiply by $2pq$: $2q + 2p > pq$, which is $(p - 2)(q - 2) < 4$.
:::

The pairs $(p, q)$ with $p, q \ge 3$ and $(p - 2)(q - 2) < 4$ are $(3, 3)$, $(3, 4)$, $(4, 3)$, $(3, 5)$ and $(5, 3)$. For each, the formula gives $E$, and then $V$ and $F$.

| Symbol | Name | $V$ | $E$ | $F$ |
|---|---|---|---|---|
| $\{3, 3\}$ | tetrahedron | $4$ | $6$ | $4$ |
| $\{4, 3\}$ | cube | $8$ | $12$ | $6$ |
| $\{3, 4\}$ | octahedron | $6$ | $12$ | $8$ |
| $\{5, 3\}$ | dodecahedron | $20$ | $30$ | $12$ |
| $\{3, 5\}$ | icosahedron | $12$ | $30$ | $20$ |

There is a second view of the inequality, which is Euclid's. An angle of a regular $p$-gon is $(1 - 2/p)\pi$. At a vertex of a convex polyhedron the face angles add up to less than $2\pi$, since the faces fold up out of a plane. So $q(1 - 2/p)\pi < 2\pi$, and this is again $(p - 2)(q - 2) < 4$. @fig:isp-schlafli shows the five cases. Six triangles, four squares or three hexagons fill the angle $2\pi$ exactly, so they lie flat and tile the plane, as in Chapter 4.

::: figure fig:isp-schlafli {fig=g2-isp-schlafli width=1}
The faces at one vertex, unfolded into the plane. For $\{3, 3\}$, $\{3, 4\}$, $\{3, 5\}$, $\{4, 3\}$ and $\{5, 3\}$ a gap is left, and closing the gap folds the faces into a corner. Three hexagons $\{6, 3\}$ leave no gap and stay flat.
:::

## The five solids exist

::: theorem thm:isp-five-solids (The five regular polyhedra) {lean="none: the statement uses regular polyhedra, which this library has not defined yet"}
The Schläfli symbol of a regular polyhedron is one of $\{3, 3\}$, $\{4, 3\}$, $\{3, 4\}$, $\{5, 3\}$ and $\{3, 5\}$. For each of these symbols there is a regular polyhedron.
:::

::: proof
The first claim is @prop:isp-schlafli-inequality and the list after it. For the second, let $\varphi = (1 + \sqrt{5})/2$, so $\varphi^2 = \varphi + 1$. Take the convex hulls of these points.

1. Tetrahedron: $(1, 1, 1)$, $(1, -1, -1)$, $(-1, 1, -1)$, $(-1, -1, 1)$.
2. Cube: the $8$ points $(\pm 1, \pm 1, \pm 1)$.
3. Octahedron: the $6$ points $(\pm 1, 0, 0)$, $(0, \pm 1, 0)$, $(0, 0, \pm 1)$.
4. Icosahedron: the $12$ points $(0, \pm 1, \pm\varphi)$, $(\pm 1, \pm\varphi, 0)$, $(\pm\varphi, 0, \pm 1)$.
5. Dodecahedron: the $8$ points $(\pm 1, \pm 1, \pm 1)$ and the $12$ points $(0, \pm\varphi, \pm\varphi^{-1})$, $(\pm\varphi^{-1}, 0, \pm\varphi)$, $(\pm\varphi, \pm\varphi^{-1}, 0)$.

In each case the faces and their numbers can be checked by hand, and @exr:isp-icosahedron-edges does it for the icosahedron. Each model is also regular. In @sec:isp-solid-groups we find, for each model, a group of rotations that maps the model onto itself and moves each directed edge to each other directed edge. A rotation keeps lengths and angles. So all faces are congruent, all vertices lie on the same number of faces, and all dihedral angles are equal. The faces are regular because a rotation about the centre of a face moves its edges in a cycle.
:::

::: example ex:isp-icosahedron
In the icosahedron, take the vertex $a = (0, 1, \varphi)$. With $\varphi^2 = \varphi + 1$, the squared distance from $a$ to $(1, \varphi, 0)$ is $1 + (\varphi - 1)^2 + \varphi^2 = 4$. The five vertices at distance $2$ from $a$ are $(0, -1, \varphi)$, $(\pm 1, \varphi, 0)$ and $(\pm\varphi, 0, 1)$, and the other six are farther away. The edges have length $2$, five of them meet at $a$, and they end in a regular pentagon. Five triangles meet at $a$, as $\{3, 5\}$ says.
:::

@fig:isp-opening at the start of the chapter shows the five models. The theorem says nothing about uniqueness. Two regular polyhedra with the same symbol are similar, and @exr:isp-five-solids-unique asks for a proof. The proof builds the solid face by face: the faces at a vertex are fixed by $p$ and $q$ up to an isometry, and then so are the faces next to them [@coxeter1948].

## Duals

Put a point at the centre of each face of a cube. The six points are the vertices of an octahedron. Put a point at the centre of each face of that octahedron, and the eight points are the vertices of a smaller cube.

::: definition def:isp-dual (Dual polyhedron) {lean="none: the definition uses regular polyhedra, which this library has not defined yet"}
The **dual polyhedron** of a regular polyhedron $P$ is the convex hull of the centres of the faces of $P$.
:::

If $P$ is $\{p, q\}$, its dual is $\{q, p\}$. A face of $P$ gives a vertex of the dual, and the $q$ faces at a vertex of $P$ give a face of the dual with $q$ sides. So the dual of the tetrahedron is a tetrahedron, the cube and the octahedron are dual to each other, and the dodecahedron and the icosahedron are dual to each other. @fig:isp-duals shows the three pairs.

::: example ex:isp-cube-dual
The centres of the faces of the cube $(\pm 1, \pm 1, \pm 1)$ are $(\pm 1, 0, 0)$, $(0, \pm 1, 0)$ and $(0, 0, \pm 1)$. These are the vertices of the octahedron of @thm:isp-five-solids. The centre of the face $x + y + z = 1$ of that octahedron is $(1/3, 1/3, 1/3)$, so the dual of the octahedron is the cube with the vertices $(\pm 1/3, \pm 1/3, \pm 1/3)$.
:::

::: figure fig:isp-duals {fig=g2-isp-duals width=1}
The three dual pairs. Each solid is drawn with its dual inside it, whose vertices are the centres of the faces. (a) The tetrahedron and its dual tetrahedron. (b) The cube and the octahedron. (c) The dodecahedron and the icosahedron.
:::

::: check chk:isp-platonic
1. Use @prop:isp-schlafli-inequality to find $E$ for $\{3, 5\}$.
2. Which symbol is the dual of $\{5, 3\}$?
3. Why can no regular polyhedron have hexagonal faces?
:::
