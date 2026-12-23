---
title: The groups of the solids
---

A cube can be put back in its box in $24$ ways. In this section we find the rotations that map each Platonic solid onto itself, count them, and identify the groups. They are the alternating group $A_4$, the symmetric group $S_4$ and the alternating group $A_5$ of A3.

Let $P$ be a convex polyhedron. Its symmetry group $\operatorname{Sym}(P)$ is the group of the isometries $g$ with $g(P) = P$, as in @def:grp-symmetry, and its rotation group $\operatorname{Rot}(P)$ is the subgroup of the direct ones. A symmetry maps vertices to vertices, since the vertices are the points of $P$ that are not between two other points of $P$. So it fixes the centroid of the vertices. For the models of @thm:isp-five-solids this centroid is $0$, so each symmetry is a matrix in $O(3)$ and each rotation is a matrix in $SO(3)$.

::: lemma lem:isp-conjugate (Conjugate rotations) {lean="none: this library has not stated it yet"}
If $g$ is in $SO(3)$, then $g R_{\mathbf{u}, \theta} g^{-1} = R_{g\mathbf{u}, \theta}$.
:::

::: proof
The map $g$ sends the basis $\mathbf{v}, \mathbf{w}, \mathbf{u}$ to the orthonormal basis $g\mathbf{v}, g\mathbf{w}, g\mathbf{u}$, and $g\mathbf{v} \times g\mathbf{w} = g\mathbf{u}$ since $\det g = 1$. The matrix of $g R_{\mathbf{u}, \theta} g^{-1}$ in the new basis is the matrix of $R_{\mathbf{u}, \theta}$ in the old one.
:::

So conjugate rotations have the same angle, and the conjugates of a rotation are the rotations by the same angle about the images of its axis.

## Counting with directed edges

A directed edge of $P$ is an edge with a choice of a first end. A polyhedron with $E$ edges has $2E$ directed edges, and a rotation of $P$ maps directed edges to directed edges.

::: proposition prop:isp-order (The order of a rotation group) {lean="none: the statement uses the edges of a convex polyhedron, which this library has not defined yet"}
Let $P$ be a convex polyhedron with $E$ edges and with $0$ inside it. If a group $G$ of rotations of $P$ moves each directed edge to each other one, then $G = \operatorname{Rot}(P)$ and $|G| = 2E$.
:::

::: proof
Let $g$ in $\operatorname{Rot}(P)$ fix the directed edge from $v$ to $w$. Then $g$ fixes $v$ and $w$. The line through $v$ and $w$ does not pass through the interior point $0$, so $v$ and $w$ are linearly independent. A rotation $g \ne I$ fixes only the vectors on its axis, by @thm:isp-euler, so $g = I$. Hence the stabilizer of a directed edge in $\operatorname{Rot}(P)$ is trivial, and by @thm:act-orbit-stabilizer each orbit has $|\operatorname{Rot}(P)|$ elements. The orbit under $G$ has all $2E$ directed edges, so $2E \le |G| \le |\operatorname{Rot}(P)| = 2E$.
:::

A group $G$ of rotations of $P$ moves each directed edge to each other one when it has two properties. First, it moves each vertex to each other vertex. Second, for a vertex $v$ with $q$ edges, it has a rotation about the axis through $v$ that moves the $q$ edges at $v$ in a cycle. To move the directed edge $(v, w)$ to $(v', w')$, move $v$ to $v'$, then turn about $v'$ until the image of $w$ is $w'$.

::: proposition prop:isp-dual-group (A solid and its dual) {lean="none: the statement uses regular polyhedra, which this library has not defined yet"}
Let $P$ be a regular polyhedron with centre $0$ and dual $P^*$. A rotation of $P$ is a rotation of $P^*$. If a group $G$ of rotations of $P$ moves each directed edge of $P$ to each other one, then $G$ does the same for $P^*$, and $\operatorname{Rot}(P) = \operatorname{Rot}(P^*)$.
:::

::: proof
A rotation $g$ of $P$ maps faces to faces and keeps lengths, so it maps the centre of a face to the centre of the image face. It permutes the vertices of $P^*$, and so $g(P^*) = P^*$. An edge of $P^*$ joins the centres of the two faces of $P$ at an edge $e$ of $P$. Look at $P$ from outside along a directed edge $(v, w)$ of $P$, and let $f$ be the face on the left. The map $(v, w) \mapsto$ (the edge of $P^*$ across $e$, directed from the centre of $f$) is a bijection from the directed edges of $P$ to those of $P^*$. A rotation keeps left and right, so this bijection commutes with $G$, and $G$ moves each directed edge of $P^*$ to each other one. Now @prop:isp-order gives $\operatorname{Rot}(P) = G = \operatorname{Rot}(P^*)$.
:::

## The tetrahedral group

::: theorem thm:isp-tetrahedral (The rotations of the tetrahedron) {lean="none: the statement uses the rotation group of a polyhedron, which this library has not defined yet"}
The rotation group of the tetrahedron has $12$ elements, and it is isomorphic to $A_4$. It is the **tetrahedral group** $\mathcal{T}$.
:::

::: proof
Let $v_1 = (1, 1, 1)$, $v_2 = (1, -1, -1)$, $v_3 = (-1, 1, -1)$, $v_4 = (-1, -1, 1)$. The cyclic matrix $C$ of @ex:isp-cyclic fixes $v_1$ and moves $v_2 \mapsto v_3 \mapsto v_4 \mapsto v_2$, so it moves the three edges at $v_1$ in a cycle. The half-turns $\operatorname{diag}(1, -1, -1)$, $\operatorname{diag}(-1, 1, -1)$ and $\operatorname{diag}(-1, -1, 1)$ map $v_1$ to $v_2$, $v_3$ and $v_4$, and they map the set of the four vertices to itself. By the remark after @prop:isp-order, the group $\mathcal{T}$ that these rotations generate moves each directed edge to each other one, so $|\mathcal{T}| = 2 \cdot 6 = 12$ and $\mathcal{T}$ is the whole rotation group.

The group $\mathcal{T}$ acts on the four vertices. A rotation that fixes all four fixes three linearly independent vectors, so it is $I$. So the action gives an injective homomorphism $\mathcal{T} \to S_4$, and its image is a subgroup of order $12$. By @lem:cls-s4-twelve the image is $A_4$.
:::

@fig:isp-tetrahedron-axes shows the axes. The $12$ rotations are the identity, the rotations by $\pm 2\pi/3$ about the four lines through a vertex and the centre of the opposite face, and three half-turns. The axes of the half-turns are the lines through the midpoints of opposite edges. That is $1 + 8 + 3 = 12$. In $A_4$ these are the identity, the eight $3$-cycles and the three products of two disjoint transpositions.

::: figure fig:isp-tetrahedron-axes {fig=g2-isp-tetrahedron-axes width=0.9}
The axes of the tetrahedral group. (a) An axis through a vertex and the centre of the opposite face, about which the rotations by $\pm 2\pi/3$ map the tetrahedron to itself. (b) An axis through the midpoints of two opposite edges, for a half-turn. The tetrahedron has four axes of the first kind and three of the second.
:::

## The octahedral group

::: theorem thm:isp-octahedral (The rotations of the cube) {lean="none: the statement uses the rotation group of a polyhedron, which this library has not defined yet"}
The rotation group of the cube has $24$ elements, and it is isomorphic to $S_4$. It is also the rotation group of the octahedron. It is the **octahedral group** $\mathcal{O}$.
:::

::: proof
The rotations by $\pi/2$ about the three coordinate axes map the cube $(\pm 1, \pm 1, \pm 1)$ to itself and move each vertex to each other vertex. The matrix $C$ fixes $(1, 1, 1)$ and moves the three edges there in a cycle. So by @prop:isp-order the rotation group has $2 \cdot 12 = 24$ elements, and by @prop:isp-dual-group it is also the rotation group of the octahedron.

The cube has four diagonals, the lines through $0$ and $v_1$, $v_2$, $v_3$, $v_4$ of the last proof. A rotation of the cube permutes them, and this gives a homomorphism $\mathcal{O} \to S_4$. Let $g$ be in its kernel. Then $g v_i = \varepsilon_i v_i$ with signs $\varepsilon_i = \pm 1$. Since $v_1 + v_2 + v_3 + v_4 = 0$, we have $v_4 = -(v_1 + v_2 + v_3)$. Apply $g$:
$$-\varepsilon_4 (v_1 + v_2 + v_3) = \varepsilon_4 v_4 = g v_4 = -(\varepsilon_1 v_1 + \varepsilon_2 v_2 + \varepsilon_3 v_3).$$
The vectors $v_1, v_2, v_3$ are linearly independent, so all four signs are equal and $g = \pm I$. Since $\det(-I) = -1$, we get $g = I$. The homomorphism is injective, and $|\mathcal{O}| = 24 = |S_4|$, so it is an isomorphism.
:::

The $24$ rotations are the identity and $9$ rotations by $\pi/2$, $\pi$ or $3\pi/2$ about the three lines through the centres of opposite faces. The others are $8$ rotations by $\pm 2\pi/3$ about the four diagonals, and $6$ half-turns about the lines through the midpoints of opposite edges. @fig:isp-cube-diagonals shows how a quarter-turn moves the diagonals. In $S_4$ the quarter-turn is a $4$-cycle.

::: figure fig:isp-cube-diagonals {fig=g2-isp-cube-diagonals width=0.9}
The four diagonals of the cube, the diagonal through $v_i$ marked $i$. (a) The cube. (b) After the quarter-turn about the vertical axis, the diagonals are moved in the $4$-cycle $(1\,2\,4\,3)$.
:::

## The icosahedral group

The dodecahedron of @thm:isp-five-solids contains the cube $(\pm 1, \pm 1, \pm 1)$, since these eight points are among its vertices. Each edge of this cube is a diagonal of a pentagonal face. @fig:isp-icosahedron-cubes shows the five cubes that we find in this way.

::: theorem thm:isp-icosahedral (The rotations of the icosahedron) {lean="none: the statement uses the rotation group of a polyhedron, which this library has not defined yet"}
The rotation group of the icosahedron has $60$ elements, and it is isomorphic to $A_5$. It is also the rotation group of the dodecahedron. It is the **icosahedral group** $\mathcal{I}$.
:::

::: proof
The matrix $C$ and the three half-turns $\operatorname{diag}(\pm 1, \pm 1, \pm 1)$ with two minus signs map the icosahedron and the dodecahedron to themselves. They move the vertex $a = (0, 1, \varphi)$ of the icosahedron to each of the twelve vertices. The rotation by $2\pi/5$ about $a$ is
$$R = \frac{1}{2} \begin{pmatrix} \varphi^{-1} & -\varphi & 1 \\ \varphi & 1 & \varphi^{-1} \\ -1 & \varphi^{-1} & \varphi \end{pmatrix},$$
as @prop:isp-trace-angle confirms: its trace is $(\varphi^{-1} + 1 + \varphi)/2 = \varphi = 1 + 2\cos(2\pi/5)$. It maps both solids to themselves, and it moves the five neighbours of $a$ in a cycle. By @prop:isp-order the rotation group $\mathcal{I}$ of the icosahedron has $2 \cdot 30 = 60$ elements, and by @prop:isp-dual-group it is also that of the dodecahedron.

The $60$ elements are the identity, $24$ rotations of order $5$ about the $6$ axes through opposite vertices, and $20$ rotations of order $3$ about the $10$ axes through the centres of opposite faces. The other $15$ are the half-turns about the axes through the midpoints of opposite edges. The group $\mathcal{I}$ moves each vertex, face and edge to each other one. So by @lem:isp-conjugate the conjugacy classes have the sizes $1$, $12$, $12$, $20$ and $15$. The rotations by $\pm 2\pi/5$ form one class, and those by $\pm 4\pi/5$ the other class of $12$. A normal subgroup $N$ is a union of classes with $1$ in it, and $|N|$ divides $60$. No sum of $1$ and some of $12$, $12$, $15$, $20$ divides $60$ except $1$ and $60$. So $\mathcal{I}$ is simple.

The stabilizer of the cube $(\pm 1, \pm 1, \pm 1)$ in $\mathcal{I}$ contains $\mathcal{T}$, generated by $C$ and the half-turns. It is a subgroup of the rotation group $\mathcal{O}$ of the cube. It is not all of $\mathcal{O}$, since the quarter-turn $(x, y, z) \mapsto (-y, x, z)$ moves the vertex $(0, \varphi, \varphi^{-1})$ of the dodecahedron to $(-\varphi, 0, \varphi^{-1})$, which is not a vertex. So the stabilizer is $\mathcal{T}$, of order $12$, and the orbit of the cube has $60 / 12 = 5$ cubes. The action on them gives a homomorphism $\mathcal{I} \to S_5$. Its kernel is a normal subgroup, not all of $\mathcal{I}$, so it is trivial since $\mathcal{I}$ is simple. The image has order $60$ and index $2$ in $S_5$, so it is normal (@prop:hom-index-two), and by @cor:alt-normal-sn it is $A_5$.
:::

The proof gives a second proof that $A_5$ is simple, beside @thm:alt-a5-simple. The geometry finds the class sizes, and the class sizes do the rest.

::: figure fig:isp-icosahedron-cubes {fig=g2-isp-icosahedron-cubes width=1}
The five cubes in the dodecahedron. Each panel draws the dodecahedron and one of its five inscribed cubes, whose edges are diagonals of the pentagonal faces. Each vertex of the dodecahedron lies on two of the cubes.
:::

::: check chk:isp-solid-groups
1. How many rotations map a regular octahedron to itself, and which group is it?
2. A rotation of the tetrahedron fixes one vertex and is not $I$. What is its order?
3. Why does the icosahedral group have exactly $15$ half-turns?
:::
