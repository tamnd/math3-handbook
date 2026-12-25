---
title: Dual cells
---

This section proves duality for triangulated surfaces with the dual cells of Poincaré. The proof is short, and it shows why the transposed boundary matrices of Chapter 9 appear. Its gap in higher dimensions leads to the singular methods of the later sections.

## The dual cells of a surface

Let $\mathcal{K}$ be a finite simplicial complex (@def:shom-simplicial-complex) whose polyhedron is a closed surface $M$. We assume that each edge lies in exactly two triangles, and that the triangles at each vertex $v$ form one cycle, in which two neighbours share an edge at $v$. All the triangulations of Chapters 5 and 6 have these two properties. Write $b(s)$ for the barycentre of a simplex $s$. The barycentric subdivision of $\mathcal{K}$ (@def:exc-subdivision) has the simplices $[b(s_0), \ldots, b(s_m)]$ with $s_0 \subsetneq s_1 \subsetneq \cdots \subsetneq s_m$.

::: definition def:pdual-dual-cells (Dual cells) {lean="none: the definition uses the barycentric subdivision of a simplicial complex, which Mathlib does not have"}
The dual cell $s^\vee$ of a simplex $s$ of $\mathcal{K}$ is the union of the simplices $[b(s_0), \ldots, b(s_m)]$ of the barycentric subdivision with $s_0 = s$. The cells $s^\vee$ form the **dual cell decomposition** of $M$.
:::

On a surface there are three cases.

- The dual cell of a triangle $t$ is the point $b(t)$.
- The dual cell of an edge $e$ is the path from $b(t)$ through $b(e)$ to $b(t')$, where $t$ and $t'$ are the two triangles at $e$. It crosses $e$ once, at its midpoint.
- The dual cell of a vertex $v$ is the union of the small triangles $[b(v), b(e), b(t)]$ with $v \in e \subset t$. It is a polygon round $v$, with one corner $b(t)$ for each triangle at $v$, and one side for each edge at $v$.

So a vertex with $d$ edges gives a polygon with $d$ sides. On the torus of @fig:pdual-opening each vertex has $6$ edges, and the dual cells of the vertices are hexagons.

::: proposition prop:pdual-dual-surface (Duality for a triangulated surface) {lean="none: the statement uses dual cells, which this library has not defined yet"}
Let $\mathcal{K}$ triangulate a closed surface $M$ as above, with $V$ vertices, $E$ edges and $F$ triangles.

1. The dual cells are the cells of a CW structure on $M$ with $F$ cells of dimension $0$, $E$ of dimension $1$ and $V$ of dimension $2$.
2. With coefficients in $\mathbb{Z}/2$, the cellular chain complex of the dual structure is the simplicial cochain complex of $\mathcal{K}$ with the degrees reversed: $s^\vee \mapsto s^*$ maps $C_{2-k}$ onto $C^k$ and the boundary onto the coboundary.
3. Suppose that the triangles can be oriented so that the two triangles at each edge induce opposite orientations on it. Then the same holds over $\mathbb{Z}$, with the matrices
$$ \partial^\vee_1 = \partial_2^T , \qquad \partial^\vee_2 = - \partial_1^T . $$ {#eq:pdual-dual-matrices}

So $H_{2-k}(M; \mathbb{Z}/2) \cong H^k(M; \mathbb{Z}/2)$ for every such $M$, and $H_{2-k}(M) \cong H^k(M)$ in case 3.
:::

::: proof
1. The interior of $s^\vee$ is $s^\vee$ minus the cells of the edges and triangles that contain $s$. It is a point, an open arc or an open disc. Each simplex $[b(s_0), \ldots, b(s_m)]$ lies in $s_0^\vee$, and its interior points lie in the interior of $s_0^\vee$ only. So the interiors of the dual cells partition $M$. The boundary of $e^\vee$ is $\{ b(t), b(t') \}$, and the boundary of $v^\vee$ is the union of the cells $e^\vee$ for the edges $e$ at $v$. So the dual cells form a CW structure.
2. The cell $e^\vee$ ends at the points $b(t)$ and $b(t')$ of the two triangles at $e$. The polygon $v^\vee$ runs once along each side $e^\vee$ with $v \in e$. So the cellular boundary has an entry $\pm 1$ at $(t^\vee, e^\vee)$ exactly when $e \subset t$, and at $(e^\vee, v^\vee)$ exactly when $v \in e$ (@def:cell-degree). Modulo $2$ these are the entries of $\partial_2^T$ and $\partial_1^T$, which are the matrices of the coboundaries by @eq:coh-coboundary and @alg:coh-coboundary.
3. Orient $e^\vee$ from the triangle that gives $e$ the sign $-1$ to the one that gives $+1$. Then $\partial e^\vee = \sum_t [\partial t : e] \, t^\vee$, so $\partial^\vee_1 = \partial_2^T$. Orient each polygon $v^\vee$ in the sense of the triangles at $v$. Draw $v$ at the origin, the triangles at $v$ counterclockwise, and an edge $e$ from a point $a$ of the positive real axis to $v$. The triangle that gives $e$ the sign $+1$ runs along $e$ from $a$ to $v$, so it lies below the axis. Then $e^\vee$ crosses the axis downward, which is the clockwise sense round $v$. So $e^\vee$ enters $\partial v^\vee$ with the sign $- [\partial e : v]$, and $\partial^\vee_2 = - \partial_1^T$. The maps $v^\vee \mapsto - v^*$, $e^\vee \mapsto e^*$ and $t^\vee \mapsto t^*$ then form an isomorphism of chain complexes.

Both CW structures compute $H_\bullet(M)$ by @thm:cell-cellular-singular, and the simplicial cochains compute $H^\bullet(M)$ by @prop:coh-cellular. This gives the last statement.
:::

The condition of part 3 says that $\sum_t t$ is a cycle for a choice of signs. Section 11.3 shows that this is an orientation of $M$, and that the cycle is the fundamental class. With the universal coefficient theorem in the form @eq:coh-uct-z, $H^k(M) \cong \mathbb{Z}^{b_k} \oplus T_{k-1}$. So part 3 gives $b_0 = b_2$ and a free group $H_1(M)$, since $T_0 = 0$.

## Dual cells by computer

The Go package `duality` builds the dual complex of a list of triangles.

::: algorithm alg:pdual-dual-complex (The dual complex of a surface)
1. input: the triangles of $\mathcal{K}$, as triples of vertices numbered $0, \ldots, V - 1$
2. list the edges, and check that each edge lies in exactly two triangles and that the triangles at each vertex form one cycle
3. orient one triangle, and pass the orientation to each neighbour so that the shared edge gets opposite signs; if this meets a conflict, work modulo $2$
4. give each edge $e$ the dual edge from its triangle with the sign $-1$ to its triangle with the sign $+1$, so that $\partial^\vee_1 = \partial_2^T$
5. for each vertex $v$, walk round the cycle of its triangles to get the sides of $v^\vee$ in order, so that $\partial^\vee_2 = - \partial_1^T$
6. check $\partial^\vee_1 \partial^\vee_2 = 0$, and compute the homology of the dual complex with the Smith normal form (@thm:shom-snf-homology)
7. return the cell counts, the two matrices and the polygons
:::

For the torus of @fig:pdual-opening the program finds $14$, $21$ and $7$ dual cells, $7$ hexagons and the homology $\mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}$. For the surface of genus $2$, the connected sum of two such tori with $11$ vertices, $39$ edges and $26$ triangles, it finds $26$, $39$ and $11$ cells and the homology $\mathbb{Z}, \mathbb{Z}^4, \mathbb{Z}$. For $\mathbb{R}P^2$ with $6$ vertices, step 3 meets a conflict. Modulo $2$ the dual has $10$ vertices, $15$ edges and $6$ pentagons, and $H_1 \cong \mathbb{Z}/2$.

## The symmetry of the Betti numbers

Part 3 of @prop:pdual-dual-surface gives $b_k = b_{2-k}$ for the torus and the surfaces $M_g$. The same symmetry holds for other closed orientable manifolds, as in @fig:pdual-betti. The real projective space $\mathbb{R}P^3$ has $H_\bullet = \mathbb{Z}, \mathbb{Z}/2, 0, \mathbb{Z}$ by @prop:cell-rpn, so its Betti numbers are $1, 0, 0, 1$. The space $\mathbb{C}P^2$ has $1, 0, 1, 0, 1$ by @prop:cell-cpn.

::: figure fig:pdual-betti {fig=g5-pdual-betti width=0.85}
The Betti numbers $b_0, \ldots, b_n$ of some closed manifolds as bars. For $S^2$, the torus, $M_2$, $\mathbb{R}P^3$ and $\mathbb{C}P^2$ they read the same from both ends. For $\mathbb{R}P^2$ the integral Betti numbers $1, 0, 0$ are not symmetric, but the dimensions $1, 1, 1$ over $\mathbb{Z}/2$ are.
:::

The projective plane fails, since its triangles cannot be oriented as in part 3. Over $\mathbb{Z}/2$ there is no such condition, and $H_\bullet(\mathbb{R}P^2; \mathbb{Z}/2)$ has the dimensions $1, 1, 1$ (@prop:coh-rpn).

## Poincaré's idea and its gap

In dimension $n$ the dual cell of a $k$-simplex has dimension $n - k$. So $C_{n-k}$ of the dual structure is $C^k(\mathcal{K})$, and Poincaré expected the boundary matrices to be the transposed ones, up to signs [@poincare1899b]. This gives $b_k = b_{n-k}$.

The gap is in part 1. The dual cell of $s$ is a cone on a subdivision of the link of $s$, the union of the simplices that are disjoint from $s$ and span a simplex with it. It is a cell when the link is a sphere, as it is for a surface. In higher dimensions the link of a simplex has the homology of a sphere, but it need not be a sphere, and some manifolds have no triangulation. The following sections avoid triangulations and work with singular homology.

::: check chk:pdual-examples
1. The boundary of a tetrahedron is a sphere with $4$ vertices, $6$ edges and $4$ triangles. Describe its dual cells, and name the solid whose surface they form.
2. A vertex of a triangulated surface lies on $5$ edges. How many sides has its dual cell, and how many triangles meet it?
3. Why does part 2 of @prop:pdual-dual-surface need no orientation of the triangles?
:::
