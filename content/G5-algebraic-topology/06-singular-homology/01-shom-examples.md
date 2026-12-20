---
title: Counting holes
---

Euler found that each convex polyhedron with $V$ vertices, $E$ edges and $F$ faces has $V - E + F = 2$. On a torus cut into faces the same count gives $0$. This section looks for the reason, and finds it in the closed curves on the surface that bound and the ones that do not.

## Euler's count

The cube has $8$ vertices, $12$ edges and $6$ faces, and $8 - 12 + 6 = 2$. The tetrahedron has $4 - 6 + 4 = 2$, and the octahedron has $6 - 12 + 8 = 2$. Each of these surfaces is a sphere, cut into polygons.

Chapter 5 cut the torus into $14$ triangles with $7$ vertices and $21$ edges (@fig:cw-triangulation). Here $7 - 21 + 14 = 0$. The square with the word $a b a^{-1} b^{-1}$ gives the torus with one vertex, two edges and one face, and again $1 - 2 + 1 = 0$. So the count does not depend on the cut. It depends on the surface, and a hole changes it by $2$.

The count also changes when we add a vertex in the middle of an edge, but only in a way that cancels. The new vertex adds $1$ to $V$, and the edge becomes two edges, which adds $1$ to $E$. A new edge across a face adds $1$ to $E$ and cuts the face into two, which adds $1$ to $F$. Euler's count survives each such move. This is a check, not a proof: two cuts of a surface need not have a common refinement by these moves in an obvious way. Section 6.7 gives the reason in terms of homology.

## Curves that bound

On a sphere each closed curve without self crossings cuts the surface into two pieces, and it is the edge of each piece. On a torus this fails. The curve $z_2$ of @fig:shom-opening goes once round the tube. If we cut the torus along it we get a tube, which is connected. So $z_2$ is the edge of no piece of the surface. The small curve $z_1$ of the same figure is the edge of a disc.

Riemann used such curves to measure surfaces. He counted the cuts that a surface allows before it falls apart. The first cut of a closed surface is a closed curve, and each later cut runs from an edge to an edge. The sphere allows no cut. The torus allows two: the cut round the tube leaves a tube, and a cut along the tube from one edge circle to the other leaves a square. Riemann called a surface that allows $n$ cuts $(n+1)$ times connected, so the torus is triply connected.

## Chains and cycles

Poincaré made the count into algebra. Write the torus as the square of @fig:shom-torus-delta, with one vertex $v$, the three edges $a$, $b$ and $c$, and the two triangles $\sigma$ and $\tau$. Each edge has an arrow, and each triangle has an order of its vertices. A $1$-chain is a formal sum $x a + y b + z c$ with integer coefficients. The boundary of an edge is its end minus its start, so here each edge has the boundary $v - v = 0$.

The boundary of a triangle is the sum of its three edges, each with the sign $+1$ if its arrow agrees with the order of the triangle and $-1$ if not. Section 6.3 computes
$$ \partial \sigma = a + b - c , \qquad \partial \tau = a + b - c . $$
So the chain $\sigma - \tau$ has the boundary $0$. Its two triangles are the whole torus, and the two copies of each edge cancel. A $1$-chain with boundary $0$ is a cycle, and the boundary of a $2$-chain is a boundary. The edge $a$ is a cycle, since its two ends are the vertex $v$. It is not a boundary, since each boundary $m \, \partial \sigma + n \, \partial \tau$ has equal coefficients at $a$ and $b$.

The quotient of the cycles by the boundaries is
$$ \frac{\mathbb{Z} a \oplus \mathbb{Z} b \oplus \mathbb{Z} c}{\mathbb{Z} (a + b - c)} \cong \mathbb{Z}^2 , $$
with the classes of $a$ and $b$ as a basis. This is the group $H_1(T^2)$. Its rank $2$ counts the two independent curves that bound nothing: the curve round the tube and the curve through the hole. In dimension $2$ the cycles are the multiples of $\sigma - \tau$, and there are no boundaries, so $H_2(T^2) \cong \mathbb{Z}$. In dimension $0$ each vertex is a cycle and nothing is a boundary, so $H_0(T^2) \cong \mathbb{Z}$.

Now $V - E + F = 1 - 3 + 2 = 0$ and $1 - 2 + 1 = 0$, where the second sum is $\operatorname{rank} H_0 - \operatorname{rank} H_1 + \operatorname{rank} H_2$. Section 6.7 proves that the two sums always agree. That explains Euler's count: it is an alternating sum of ranks of homology groups, and these depend on the space, not on the cut.

## Graphs

For a graph the homology is a count of independent cycles. Take the theta graph, with two vertices $u$ and $w$ and three edges $e_1$, $e_2$, $e_3$, each from $u$ to $w$. The $1$-chain $x_1 e_1 + x_2 e_2 + x_3 e_3$ has the boundary $(x_1 + x_2 + x_3)(w - u)$. So the cycles are the chains with $x_1 + x_2 + x_3 = 0$, a free group with the basis $e_1 - e_2$ and $e_2 - e_3$. A graph has no $2$-cells, so there are no boundaries in dimension $1$, and $H_1 \cong \mathbb{Z}^2$. The two basis cycles are the two loops of the theta graph, which is homotopy equivalent to the figure eight.

For each connected finite graph, the cycles form a free group of rank $E - V + 1$. This is the number of edges outside a maximal tree, and the rank of the free group $\pi_1$ of the graph (@thm:svk-graph-free). The group $H_1$ is the abelianization $\mathbb{Z}^{E - V + 1}$ of this free group. Section 6.6 proves this relation for each path connected space.

## The plan

Homology counts holes in each dimension. The group $H_0$ counts the pieces of the space, $H_1$ counts the closed curves that bound nothing, and $H_2$ counts the closed surfaces inside the space that bound nothing. The rest of the chapter makes this precise in two ways. Simplicial homology works with a fixed cut of the space into simplices, and it gives a finite computation. Singular homology works with all maps of simplices into the space. It is an invariant of the space by definition, but it is infinite. Chapter 7 proves that the two agree.

::: check chk:shom-examples
1. Compute $V - E + F$ for the icosahedron, with $12$ vertices, $30$ edges and $20$ faces.
2. On the torus of this section, is $a + b$ a boundary? Is $a + b - c$ a boundary?
3. A connected graph has $10$ vertices and $14$ edges. What is the rank of its group of $1$-cycles?
:::
