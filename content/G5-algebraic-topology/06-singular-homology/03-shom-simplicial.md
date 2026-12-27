---
title: Simplicial complexes and Delta complexes
---

To compute homology we cut a space into simplices: points, segments, triangles, tetrahedra and their analogues in higher dimensions. The simplices carry an order of their vertices, which gives the signs of the boundary. This section builds the chain complex of such a cut and computes the homology of the torus, the projective plane and the Klein bottle.

## Simplices

::: definition def:shom-standard-simplex (Standard simplex)
The **standard simplex** of dimension $n$ is the set
$$ \Delta^n = \{ (t_0, \ldots, t_n) \in \mathbb{R}^{n+1} : t_i \ge 0 \text{ for all } i, \ t_0 + \cdots + t_n = 1 \} . $$
Its vertices are the unit vectors $e_0, \ldots, e_n$. For $0 \le i \le n$ the face map $\delta_i \colon \Delta^{n-1} \to \Delta^n$ puts a $0$ at the place $i$:
$$ \delta_i (t_0, \ldots, t_{n-1}) = (t_0, \ldots, t_{i-1}, 0, t_i, \ldots, t_{n-1}) . $$
:::

::: lean def:shom-standard-simplex
:::

So $\Delta^0$ is a point, $\Delta^1$ is a segment, $\Delta^2$ is a triangle and $\Delta^3$ is a tetrahedron (@fig:shom-simplices). The simplex $\Delta^n$ is convex and compact. The face map $\delta_i$ is the affine map that sends the vertices $e_0, \ldots, e_{n-1}$ of $\Delta^{n-1}$ to the vertices of $\Delta^n$ other than $e_i$, keeping their order. Its image is the face opposite to $e_i$.

::: figure fig:shom-simplices {fig=g5-shom-simplices width=0.95}
The simplices $\Delta^0$, $\Delta^1$, $\Delta^2$ and $\Delta^3$ with their vertices in order. Each edge has an arrow from the lower vertex to the higher one. The face of $\Delta^3$ opposite to $e_0$ is shaded.
:::

The face maps satisfy one identity. For $i < j$, the composite $\delta_j \circ \delta_i \colon \Delta^{n-2} \to \Delta^n$ puts zeros at the places $i$ and $j$. The composite $\delta_i \circ \delta_{j-1}$ first puts a zero at the place $j - 1$, and then a zero at the place $i \le j - 1$, which moves the first zero to the place $j$. So
$$ \delta_j \circ \delta_i = \delta_i \circ \delta_{j-1} \qquad \text{for } i < j . $$ {#eq:shom-face-identity}

More generally, let $v_0, \ldots, v_n$ be points of $\mathbb{R}^m$. We write $[v_0, \ldots, v_n] \colon \Delta^n \to \mathbb{R}^m$ for the affine map $(t_0, \ldots, t_n) \mapsto t_0 v_0 + \cdots + t_n v_n$. Then $[v_0, \ldots, v_n] \circ \delta_i = [v_0, \ldots, \hat{v}_i, \ldots, v_n]$, where the hat means that $v_i$ is left out.

## Simplicial complexes

::: definition def:shom-simplicial-complex (Simplicial complex)
A **simplicial complex** $\mathcal{K}$ on a set $V$ is a set of finite nonempty subsets of $V$, the simplices. Each one point set $\{ v \}$ must be a simplex, and each nonempty subset of a simplex must be a simplex. A simplex with $n + 1$ elements has dimension $n$. The complex is ordered if $V$ has a total order.
:::

::: lean def:shom-simplicial-complex
:::

For a finite set $V = \{ 0, 1, \ldots, m \}$ the space of $\mathcal{K}$ is the union $|\mathcal{K}| \subseteq \mathbb{R}^{m+1}$ of the convex hulls of the sets $\{ e_v : v \in s \}$ for $s \in \mathcal{K}$. For example, the nonempty subsets of $\{ 0, 1, 2, 3 \}$ with at most three elements form a simplicial complex, and its space is the boundary of the tetrahedron $\Delta^3$, a sphere. The $14$ triangles $\{ i, i+1, i+3 \}$ and $\{ i, i+2, i+3 \}$ modulo $7$ of @fig:cw-triangulation, with all their nonempty subsets, form a simplicial complex whose space is the torus. A simplicial complex whose space is homeomorphic to $X$ is a triangulation of $X$.

A simplicial complex is rigid. Two distinct edges have distinct pairs of ends, so a complex with $V$ vertices has at most $V(V-1)/2$ edges. In a triangulation of the torus each edge lies in two triangles, so $2E = 3F$. With $V - E + F = 0$ (@prop:shom-euler) this gives $E = 3V$, and then $3V \le V(V-1)/2$ gives $V \ge 7$. The next notion allows a simplex to be glued to itself, and it gives the torus with one vertex.

## Delta complexes

::: definition def:shom-delta-complex (Delta complex)
A **Delta complex** $X$ is a family of sets $X_0, X_1, X_2, \ldots$ with maps $d_i \colon X_n \to X_{n-1}$ for $n \ge 1$ and $0 \le i \le n$, the face maps, such that
$$ d_i \circ d_j = d_{j-1} \circ d_i \qquad \text{for } i < j . $$ {#eq:shom-delta-identity}
The elements of $X_n$ are the $n$-simplices. The space $|X|$ of $X$ is the quotient of the disjoint union of the spaces $X_n \times \Delta^n$, with $X_n$ discrete, by the relation $(d_i x, t) \sim (x, \delta_i t)$ for all $x \in X_n$ and $t \in \Delta^{n-1}$. The map $\sigma_x \colon \Delta^n \to |X|$, $t \mapsto [x, t]$, is the characteristic map of $x$.
:::

::: lean def:shom-delta-complex
:::

A Delta complex structure on a space $Y$ is a Delta complex $X$ with a homeomorphism $|X| \cong Y$. The complex is finite if all $X_n$ are finite and $X_n$ is empty for large $n$. The relation glues the $i$-th face of each $n$-simplex $x$ to the simplex $d_i x$. The identity @eq:shom-delta-identity matches @eq:shom-face-identity, so the gluings agree on the faces of the faces: $\sigma_x \circ \delta_j \circ \delta_i = \sigma_x \circ \delta_i \circ \delta_{j-1}$ is the characteristic map of $d_i d_j x = d_{j-1} d_i x$.

The space $|X|$ is a CW complex with one $n$-cell for each $x \in X_n$. Its $n$-skeleton comes from the $(n-1)$-skeleton by attaching one copy of $\Delta^n$ for each $x \in X_n$, along the restriction of $\sigma_x$ to the boundary of $\Delta^n$. The simplex $\Delta^n$ is homeomorphic to the disc $D^n$, with its boundary on the sphere, so this is a cell attachment as in @def:cw-complex. The open cell is the image of the open simplex, the points with all $t_i > 0$.

An ordered simplicial complex $\mathcal{K}$ is a Delta complex. Let $X_n$ be the set of its simplices of dimension $n$. Write each simplex as $[v_0, \ldots, v_n]$ with $v_0 < \cdots < v_n$, and let $d_i$ leave out $v_i$. For $i < j$ both sides of @eq:shom-delta-identity leave out $v_i$ and $v_j$. The space $|X|$ is homeomorphic to $|\mathcal{K}|$ by the map $[x, t] \mapsto [v_0, \ldots, v_n](t)$, with $v_k$ read as $e_{v_k}$.

The circle has a Delta complex structure with one vertex $v$ and one edge $e$, with $d_0 e = d_1 e = v$. Its space is $\Delta^1$ with the two ends glued, which is $S^1$. A simplicial complex needs three vertices for the circle.

## Simplicial homology

Let $X$ be a Delta complex. The group $C^\Delta_n(X)$ of simplicial $n$-chains is the free abelian group with the basis $X_n$. Its elements are the finite sums $\sum_x m_x x$ with integers $m_x$. The boundary of an $n$-simplex is the alternating sum of its faces,
$$ \partial x = \sum_{i=0}^{n} (-1)^i \, d_i x , $$ {#eq:shom-boundary}
and $\partial$ extends to chains by linearity. For an edge $e$ we get $\partial e = d_0 e - d_1 e$, its end minus its start. For a triangle $[v_0, v_1, v_2]$ we get $[v_1, v_2] - [v_0, v_2] + [v_0, v_1]$. The edge $[v_0, v_2]$ runs against the way round the triangle, so it has the sign $-1$ (@fig:shom-boundary).

::: figure fig:shom-boundary {fig=g5-shom-boundary width=0.75}
The boundary of the $2$-simplex $[v_0, v_1, v_2]$. On the left the triangle with its arrows. On the right its boundary $[v_1, v_2] - [v_0, v_2] + [v_0, v_1]$: the edge $[v_0, v_2]$ has the sign $-1$, and with this sign the three edges run once round the triangle. The boundary of this $1$-chain is $(v_2 - v_1) - (v_2 - v_0) + (v_1 - v_0) = 0$.
:::

::: proposition prop:shom-dd (Two boundaries give zero)
Let $X$ be a family of sets $X_n$ with maps $d_i \colon X_n \to X_{n-1}$ that satisfy @eq:shom-delta-identity, and let $\partial$ be given by @eq:shom-boundary on the free abelian groups with the bases $X_n$. Then $\partial \circ \partial = 0$.
:::

::: proof
For $x \in X_n$,
$$ \partial \partial x = \sum_{j=0}^{n} \sum_{i=0}^{n-1} (-1)^{i+j} \, d_i d_j x . $$
Split the sum into the terms with $i < j$ and the terms with $i \ge j$. For $i < j$, @eq:shom-delta-identity gives $d_i d_j x = d_{j-1} d_i x$, which is the term with the index pair $(i', j') = (j - 1, i)$. This pair has $i' \ge j'$, and its sign $(-1)^{i + j - 1}$ is opposite to $(-1)^{i+j}$. The map $(i, j) \mapsto (j - 1, i)$ is a bijection from the pairs with $i < j$ onto the pairs with $i' \ge j'$, with the inverse $(i', j') \mapsto (j', i' + 1)$. So the terms cancel in pairs, and $\partial \partial x = 0$.
:::

::: lean prop:shom-dd
:::

So the groups $C^\Delta_n(X)$ with the boundary @eq:shom-boundary form a chain complex in the sense of @def:shom-chain-complex.

::: definition def:shom-simplicial-homology (Simplicial homology)
The **simplicial homology** of a Delta complex $X$ is the homology of its chain complex: $H^\Delta_n(X) = H_n(C^\Delta(X))$.
:::

::: lean def:shom-simplicial-homology
:::

If $X$ is finite, $C^\Delta_n(X) \cong \mathbb{Z}^{c_n}$ with $c_n$ the number of $n$-simplices, and @thm:shom-snf-homology computes $H^\Delta_n(X)$. A priori the groups depend on the Delta complex, not only on its space. Section 6.7 states that they depend only on the space.

::: example ex:shom-tetrahedron (The boundary of a tetrahedron)
Let $X$ be the ordered simplicial complex of the nonempty proper subsets of $\{ 0, 1, 2, 3 \}$. It has $4$ vertices, $6$ edges and $4$ triangles, and its space is the sphere $S^2$. Each pair of vertices is joined by an edge, so each vertex $j$ is homologous to the vertex $0$, and $H^\Delta_0(X) \cong \mathbb{Z}$.

Let $z$ be a $1$-cycle. For $1 \le i < j \le 3$ the triangle $[0, i, j]$ has the boundary $[i, j] - [0, j] + [0, i]$. So we can subtract multiples of these boundaries from $z$ until no edge $[i, j]$ with $1 \le i < j$ is left. What is left is a cycle $\sum_i m_i [0, i]$, with the boundary $\sum_i m_i \, i - (\sum_i m_i) \, 0$. It is $0$ only if all $m_i = 0$. So each cycle is a boundary, and $H^\Delta_1(X) = 0$.

A $2$-cycle $\sum m_s s$ has the coefficient $0$ at each edge in its boundary. Each edge lies in exactly two triangles, so this fixes the coefficient of each triangle by that of its neighbour, and all four coefficients are determined by one. The chain
$$ [1, 2, 3] - [0, 2, 3] + [0, 1, 3] - [0, 1, 2] = \partial [0, 1, 2, 3] $$
is a cycle, and it generates the cycles. There are no $3$-simplices, so $H^\Delta_2(X) \cong \mathbb{Z}$.
:::

## Three surfaces

Each surface below is a square cut by one diagonal into two triangles, with sides glued. The corners of the square are $(0, 0)$, $(1, 0)$, $(1, 1)$ and $(0, 1)$. The diagonal $c$ runs from $(0, 0)$ to $(1, 1)$. The lower triangle $\sigma$ and the upper triangle $\tau$ have their vertices in an order that agrees with all arrows. So each surface is the space of a Delta complex with two $2$-simplices and three $1$-simplices $a$, $b$, $c$. In each case the family of the two triangle words is a family of words in the sense of @def:cw-polygon-word, so @prop:cw-word-surface makes the space a closed surface.

::: proposition prop:shom-torus (The homology of the torus) {lean="none: the proof needs the homology by the Smith normal form, which this library has not stated yet"}
The torus has $H^\Delta_0 \cong \mathbb{Z}$, $H^\Delta_1 \cong \mathbb{Z}^2$, $H^\Delta_2 \cong \mathbb{Z}$, and $H^\Delta_n = 0$ for $n \ge 3$, for the Delta complex of @fig:shom-torus-delta.
:::

::: figure fig:shom-torus-delta {fig=g5-shom-torus-delta width=0.45}
The torus as a Delta complex. The sides $a$ and $b$ are glued with matching arrows, so all four corners are one vertex $v$. The diagonal $c$ cuts the square into the lower triangle $\sigma$ and the upper triangle $\tau$. The small numbers give the order of the vertices of each triangle.
:::

::: proof
The edge $a$ runs along the bottom and the top from left to right. The edge $b$ runs along the left and the right side upwards. All four corners are glued to one vertex $v$, so $\partial a = \partial b = \partial c = v - v = 0$. The lower triangle is $\sigma = [(0, 0), (1, 0), (1, 1)]$, with the faces $d_0 \sigma = b$, $d_1 \sigma = c$ and $d_2 \sigma = a$. The upper triangle is $\tau = [(0, 0), (0, 1), (1, 1)]$, with $d_0 \tau = a$, $d_1 \tau = c$ and $d_2 \tau = b$. So
$$ \partial \sigma = a + b - c , \qquad \partial \tau = a + b - c . $$
Since $\partial_1 = 0$, we get $H^\Delta_0 = \mathbb{Z} v$. The cycles of degree $1$ are all of $\mathbb{Z}^3$, and the boundaries are the multiples of $a + b - c$. The vectors $a$, $b$, $a + b - c$ form a basis of $\mathbb{Z}^3$, so $H^\Delta_1 \cong \mathbb{Z}^2$, with the classes of $a$ and $b$ as a basis. A $2$-chain $m \sigma + n \tau$ has the boundary $(m + n)(a + b - c)$, which is $0$ exactly when $n = -m$. So $H^\Delta_2 = \mathbb{Z} (\sigma - \tau) \cong \mathbb{Z}$.
:::

::: proposition prop:shom-rp2 (The homology of the projective plane) {lean="none: the proof needs the homology by the Smith normal form, which this library has not stated yet"}
The projective plane has $H^\Delta_0 \cong \mathbb{Z}$, $H^\Delta_1 \cong \mathbb{Z}/2$ and $H^\Delta_n = 0$ for $n \ge 2$, for the Delta complex of @fig:shom-rp2-delta.
:::

::: figure fig:shom-rp2-delta {fig=g5-shom-rp2-delta width=0.45}
The projective plane as a Delta complex. Opposite sides of the square are glued by the reflection in its centre, so the corners form two vertices: $v$ at $(0, 0)$ and $(1, 1)$, and $w$ at $(1, 0)$ and $(0, 1)$. Each of the edges $a$ and $b$ runs from $v$ to $w$, and the diagonal $c$ runs from $v$ to $v$.
:::

::: proof
The square with each boundary point $p$ glued to the point $(1, 1) - p$ is the disc with antipodal boundary points glued, which is $\mathbb{R}P^2$. The edge $a$ runs from $(0, 0)$ to $(1, 0)$ and from $(1, 1)$ to $(0, 1)$. The edge $b$ runs from $(0, 0)$ to $(0, 1)$ and from $(1, 1)$ to $(1, 0)$. So $\partial a = \partial b = w - v$ and $\partial c = 0$. The triangles are $\sigma = [(0, 0), (1, 1), (1, 0)]$ and $\tau = [(0, 0), (1, 1), (0, 1)]$, and
$$ \partial \sigma = b - a + c , \qquad \partial \tau = a - b + c . $$
The image of $\partial_1$ is $\mathbb{Z} (w - v)$, so $H^\Delta_0 \cong \mathbb{Z}^2 / \mathbb{Z} (w - v) \cong \mathbb{Z}$. The $1$-cycles $x a + y b + z c$ are those with $x + y = 0$. They form a free group with the basis $a - b$ and $c$. In this basis $\partial \sigma = -(a - b) + c$ and $\partial \tau = (a - b) + c$. The matrix with the columns $(-1, 1)$ and $(1, 1)$ has the determinant $-2$, and its Smith form is $\operatorname{diag}(1, 2)$. So $H^\Delta_1 \cong \mathbb{Z}/2$, generated by the class of $c$. Finally $\partial (m \sigma + n \tau) = (n - m)(a - b) + (m + n) c$ is $0$ only for $m = n = 0$, so $H^\Delta_2 = 0$.
:::

::: proposition prop:shom-klein (The homology of the Klein bottle) {lean="none: the proof needs the homology by the Smith normal form, which this library has not stated yet"}
The Klein bottle has $H^\Delta_0 \cong \mathbb{Z}$, $H^\Delta_1 \cong \mathbb{Z} \oplus \mathbb{Z}/2$ and $H^\Delta_n = 0$ for $n \ge 2$, for the Delta complex of @fig:shom-klein-delta.
:::

::: figure fig:shom-klein-delta {fig=g5-shom-klein-delta width=0.45}
The Klein bottle as a Delta complex. The bottom and the top carry the edge $a$ from left to right. The left side carries $b$ upwards and the right side carries $b$ downwards, so the gluing of the sides has a twist. All corners form one vertex $v$.
:::

::: proof
The gluing is $(s, 0) \sim (s, 1)$ and $(0, t) \sim (1, 1 - t)$. Reading the boundary counterclockwise from $(0, 0)$ gives the word $a b^{-1} a^{-1} b^{-1}$. If we rename $b^{-1}$ as $a$ and $a$ as $b$, this becomes $b a b^{-1} a$, a cyclic shift of $a b a b^{-1}$. So the space is the Klein bottle $K$ of @prop:svk-surfaces. All corners are one vertex, so $\partial_1 = 0$ and $H^\Delta_0 \cong \mathbb{Z}$. The triangles are $\sigma = [(0, 0), (1, 1), (1, 0)]$ and $\tau = [(0, 0), (0, 1), (1, 1)]$, with
$$ \partial \sigma = b - a + c , \qquad \partial \tau = a - c + b . $$
The vectors $e_1 = a + b - c$, $b$ and $c$ form a basis of $\mathbb{Z}^3$, since $a = e_1 - b + c$. In this basis $\partial \tau = e_1$ and $\partial \sigma = 2b - e_1$. So the boundaries are spanned by $e_1$ and $2b$, and $H^\Delta_1 \cong \mathbb{Z}/2 \oplus \mathbb{Z}$, with $b$ of order $2$ and $c$ of order infinity. The boundary $\partial (m \sigma + n \tau) = (n - m) a + (m + n) b + (m - n) c$ is $0$ only for $m = n = 0$, so $H^\Delta_2 = 0$.
:::

The three surfaces differ in $H_2$ and in the torsion of $H_1$. The torus has a $2$-cycle, the sum of its triangles with signs that cancel on each edge. The other two surfaces have none: for them each such sum leaves an edge with a coefficient $\pm 2$. This is the algebraic trace of their one sided bands. The torsion of $\mathbb{R}P^2$ comes from the edge $c$: the two triangles together have the boundary $2c$, so $2c$ is a boundary but $c$ is not.

## Boundary matrices by machine

A finite simplicial complex is given by its facets, the simplices that lie in no larger simplex. The program lists the faces and builds the matrices.

::: algorithm alg:shom-boundary (Boundary matrices from the facets)
1. input: a list of facets, each a set of vertices from an ordered set
2. for each facet, add all its nonempty subsets to a set of simplices; write each simplex as a sorted list $[v_0, \ldots, v_n]$
3. sort the simplices of each dimension $n$ and number them $0, 1, \ldots, c_n - 1$
4. for each $n \ge 1$ start with the zero matrix $D_n$ of size $c_{n-1} \times c_n$
5. for each $n$-simplex $s$ with the number $k$ and each $i$ from $0$ to $n$, find the number $j$ of $s$ with $v_i$ left out. Set the entry $(j, k)$ of $D_n$ to $(-1)^i$
6. return $c_0, c_1, \ldots$ and $D_1, D_2, \ldots$
:::

The function `Boundary` of `examples/G5/homology/homology.go` carries out @alg:shom-boundary, and `Homology` then carries out @alg:shom-homology. For the $7$-vertex torus of @fig:cw-triangulation the counts are $c = (7, 21, 14)$. The ranks are $r_1 = 6$ and $r_2 = 13$, and all invariant factors are $1$. @fig:shom-snf shows $D_1$ and its Smith normal form. So $b_0 = 7 - 6 = 1$, $b_1 = 21 - 6 - 13 = 2$ and $b_2 = 14 - 13 = 1$, the same groups $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$ as for the Delta complex with one vertex (@prop:shom-torus).

::: figure fig:shom-snf {fig=g5-shom-snf width=0.95}
The boundary matrix $D_1$ of the $7$-vertex torus, with $7$ rows for the vertices and $21$ columns for the edges, before and after @alg:shom-snf. A dark cell is $+1$ and a light cell is $-1$. Each column of $D_1$ has one $-1$ and one $+1$. Its Smith normal form has six entries $1$ on the diagonal, so $r_1 = 6$.
:::

The tests of the package also run the $6$-vertex projective plane. Its ten triangles are $\{0,1,2\}$, $\{0,2,3\}$, $\{0,3,4\}$, $\{0,4,5\}$, $\{0,1,5\}$, $\{1,2,4\}$, $\{2,3,5\}$, $\{1,3,4\}$, $\{2,4,5\}$, $\{1,3,5\}$. Its counts are $(6, 15, 10)$, with $r_1 = 5$ and $r_2 = 10$. The invariant factors of $D_2$ are nine times $1$ and once $2$. So $H_0 \cong \mathbb{Z}$, $H_1 \cong \mathbb{Z}/2$ and $H_2 = 0$, as for the Delta complex with two triangles.

::: check chk:shom-simplicial
1. Compute $\partial [v_0, v_1, v_2, v_3]$ and check by hand that its boundary is $0$.
2. Give a Delta complex structure on $S^2$ with two triangles. How many vertices and edges does it need?
3. In @prop:shom-rp2, show that $c$ is not a boundary but $2c$ is.
:::
