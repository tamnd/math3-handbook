---
title: Cube complexes
---

::: definition def:spcc-cube-complex (Cube complex)
A **cube complex** is a connected cell complex $X$ with the following properties. Each $n$-cell is a copy of the cube $[0, 1]^n$. The gluing map of the $n$-cell sends each of its $2n$ faces by an isometry onto a cube $[0, 1]^{n-1}$, followed by the map of an $(n-1)$-cell into $X$. The dimensions of the cells are bounded.
:::

The largest dimension of a cell is the dimension of $X$. The distance of two points is the infimum of the lengths of paths that consist of finitely many segments, as in Section 9.4. Then $X$ is a complete geodesic space [@bridsonhaefliger1999, Theorem I.7.50]. A cube complex of dimension at most $2$ whose edges all lie in squares is a complex of polygons as in Chapter 9, and we call it a *square complex*.

Two faces of the same cube may be glued together. For example, a torus is one square with opposite sides glued. A graph is a cube complex of dimension $1$.

## Links and flags

Let $x$ be a vertex of $X$. Each corner of an $n$-cube at $x$, with $n \geq 1$, gives a simplex with $n$ vertices, one for each edge of the cube at this corner. The *link* $\operatorname{lk}(x)$ is glued from these simplices as $X$ is glued from the cubes. Its vertices are the oriented edges of $X$ that start in $x$. A loop at $x$ gives two of them. In dimension $2$ this is the graph of @def:catz-link, and each edge of the graph has the length $\frac\pi2$.

A link can have a simplex whose corners are not all different, or two simplices with the same corners. The next definition excludes both.

::: definition def:spcc-flag (Flag complex)
A simplicial complex is a **flag complex** if each finite set of vertices that are pairwise joined by edges is the set of the corners of a simplex. We say that a link *is flag* if it is a simplicial complex and a flag complex.
:::

In a flag complex the graph of vertices and edges determines all other simplices. So the link knows a cube as soon as it knows the squares at one corner (@fig:spcc-flag).

::: figure fig:spcc-flag {fig=g17-spcc-flag width=1.0}
Three squares at a corner, and the link of this corner. (a) The three squares without the cube. The link is a triangle without its interior, so it is not flag. Around the corner there is only the angle $\frac{3\pi}{2}$. (b) With the solid cube the triangle is filled, and the link is flag. (c) Four squares at a vertex. The link has four vertices, and no three of them are pairwise joined.
:::

::: theorem thm:spcc-gromov (Gromov's link condition)
A cube complex is nonpositively curved exactly if the link of each vertex is flag.
:::

We prove this for square complexes. For higher dimensions we state it: the source is [@gromov1987], with proofs in [@bridsonhaefliger1999, Theorem II.5.20]. If a cube is glued to itself, first cut each $n$-cube into $2^n$ equal cubes, two times. Then the cubes are embedded, and the condition on the links says the same.

::: proof
Let $X$ have dimension at most $2$. If an edge of $X$ lies in no square, attach a square along it by one side. This does not change whether $X$ is nonpositively curved or whether a link is flag, since the projection of the square to this side makes no path longer. So we may use @thm:catz-link-condition. In the link of a vertex an injective loop with $k$ edges has the length $\frac{k\pi}{2}$. So $X$ is nonpositively curved exactly if no link has an injective loop with $1$, $2$ or $3$ edges.

A loop with one edge is an edge from a vertex to itself. A loop with two edges is a pair of edges with the same ends. A graph is a simplicial complex exactly if it has neither. A loop with three edges in such a graph consists of three vertices that are pairwise joined. The link of a square complex contains no $2$-simplex, so it is a flag complex exactly if there is no such triple.
:::

::: corollary cor:spcc-cover (Universal covers)
Let $X$ be a cube complex in which each link is flag. Then its universal cover is a CAT(0) space, so it is contractible.
:::

::: proof
By @thm:spcc-gromov $X$ is nonpositively curved, and it is complete. So @thm:catz-cartan-hadamard applies. A CAT(0) space is contractible along its geodesics, by @prop:catz-geodesics.

This rests on @thm:catz-cartan-hadamard, and in dimension at least $3$ on @thm:spcc-gromov. We stated both without proof. Parts 2 and 3 of @prop:spcc-salvetti rest on them too.
:::

::: example ex:spcc-cubes (Four complexes)
1. The surface of a cube has the link of @fig:spcc-flag (a) at each vertex. It is not nonpositively curved, and the solid cube is.
2. The torus from one square with the word $[a, b]$ has one vertex. Let $a^+$ and $a^-$ be the oriented edges $a$ and $\bar a$ that start there (in Section 9.4 the signs are the other way). The link is the loop $a^+, b^+, a^-, b^-$ with four edges.
3. The *Klein bottle* from one square with the word $a\,a\,b\,b$ has one vertex. At a corner between two sides $s, t$ of the word the oriented edges $\bar s$ and $t$ are joined. So the edges of the link are $a^-a^+$, $a^-b^+$, $b^-b^+$ and $b^-a^+$. They form a loop $a^+, a^-, b^+, b^-$ with four edges, and the link is flag.
4. Let $T_1$ and $T_2$ be trees. Their product is a square complex with one square for each pair of edges. In the link of $(x, y)$ each edge of $T_1$ at $x$ is joined to each edge of $T_2$ at $y$, and there are no other edges. So all loops have even length, and the length $2$ does not occur. The link is flag.
:::

::: check chk:spcc-cubes
1. Glue two squares along their whole boundary. What is the link of a corner, and which condition fails?
2. How many vertices, edges and triangles does the link of a corner in the cube complex $\mathbb{R}^3$ with vertices in $\mathbb{Z}^3$ have?
:::
