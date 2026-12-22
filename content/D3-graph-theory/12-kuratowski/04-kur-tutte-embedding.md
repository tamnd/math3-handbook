---
title: Tutte's spring drawing
---

D1 drew edges as polygonal arcs. This section shows that straight segments are enough, and that a 3-connected planar graph even has a drawing in which every face is a convex polygon. The method is due to W. T. Tutte [@tutte1963]. Fix the vertices of one face on a convex polygon, and think of the edges as springs. Each other vertex then comes to rest at the average of its neighbours.

## Convex drawings

::: definition def:kur-convex-drawing (Convex drawing) {lean="none: needs the faces of straight-line drawings, which Mathlib does not have"}
A **convex drawing** of a graph $G$ is a drawing in which each edge is a straight segment and each inner face is the inside of a convex polygon. The outer face must be the outside of a convex polygon.
:::

Let $G$ be a connected graph, and let $C$ be a cycle $c_1 c_2 \dots c_k$ of $G$. Put $c_1, \dots, c_k$ at the corners $q_1, \dots, q_k$ of a convex polygon, in this order, with no three corners on a line. We call the other vertices the inner vertices, and we look for points $p_v$ in the plane, one for each vertex $v$, such that $p_{c_i} = q_i$ and
$$ \deg(v)\, p_v = \sum_{w \in N(v)} p_w \qquad \text{for each inner vertex } v . $$ {#eq:kur-barycentre}
So each inner vertex lies at the [barycentre]{.idx} of its neighbours. The two coordinates give two systems of linear equations with the same matrix.

::: proposition prop:kur-barycentre-solution (The spring equations have one solution) {lean="none: needs the spring equations and the faces of a drawing; the proof is long"}
Let $G$ be connected. Then @eq:kur-barycentre has exactly one solution. If $G$ is 3-connected, every inner vertex lies strictly inside the polygon.
:::

::: proof
Let $I$ be the set of inner vertices, and let $M$ be the matrix of the system for the $x$ coordinates, indexed by $I$. The entry $(v, v)$ is $\deg(v)$, and the entry $(v, w)$ is $-1$ if $vw$ is an edge and $0$ otherwise. For $\mathbf{x} \in \mathbb{R}^I$, as in @eq:gmx-laplacian-form,
$$ \mathbf{x}^{\mathsf T} M \mathbf{x} = \sum_{vw \in E(G[I])} (x_v - x_w)^2 + \sum_{v \in I} d_C(v)\, x_v^2 , $$
where $d_C(v)$ is the number of neighbours of $v$ on $C$. If this is 0, then $\mathbf{x}$ is constant on each component $D$ of $G[I]$, and $x_v = 0$ when $v$ has a neighbour on $C$. Each $D$ has such a vertex, since $G$ is connected. So $\mathbf{x} = 0$, the matrix $M$ is positive definite and invertible, and the system has one solution.

Now let $G$ be 3-connected, and let $\ell$ be a linear function on the plane with maximum $\mu$ on the polygon. At most two corners have $\ell = \mu$, since no three are on a line. Suppose that some inner vertex has $\ell(p_v) \ge \mu$, and let $\nu \ge \mu$ be the largest value of $\ell(p_v)$ over all vertices. Let $D$ be a component of $G[I]$ with a vertex at the value $\nu$. A vertex at the value $\nu$ is the average of its neighbours, so all its neighbours are at $\nu$ as well. Hence all of $D$ and all neighbours of $D$ on $C$ are at $\nu$. These neighbours are corners, so $\nu = \mu$ and $D$ has at most two neighbours on $C$. They separate $D$ from the other vertices of $C$, against 3-connectivity. So $\ell(p_v) < \mu$ for all inner $v$ and all $\ell$, which says that $p_v$ is strictly inside the polygon.
:::

The rest of Tutte's theorem needs a longer argument on the order of the neighbours around each vertex, and we only state it.

::: theorem thm:kur-tutte-embedding (Tutte's theorem) {lean="none: Tutte's embedding theorem is not in Mathlib, and it needs the faces of drawings"}
Let $G$ be a 3-connected planar graph, and let $C$ be the boundary of a face of some drawing of $G$. Put the vertices of $C$ on a convex polygon in their order, and solve @eq:kur-barycentre. Then the segments $p_v p_w$ for the edges $vw$ form a convex drawing of $G$ with $C$ as the outer face.
:::

The proof is in [@tutte1963] and in [@diestel2017, Chapter 4]. As an example take the cube $Q_3$, drawn with the outer square at the corners $u_1, \dots, u_4$ of a square with center $0$. Each inner vertex $v_i$ has the neighbours $u_i$, $v_{i-1}$ and $v_{i+1}$. Try $p_{v_i} = t u_i$. Then $u_{i-1} + u_{i+1} = 0$, and @eq:kur-barycentre reads $3 t u_i = u_i$, so $t = 1/3$. The inner square is the outer square scaled by $1/3$, as in @fig:kur-tutte-embedding.

::: algorithm alg:kur-tutte-embedding (Tutte's drawing)
Input: a 3-connected planar graph $G$ and a face cycle $c_1 \dots c_k$ of a drawing of $G$.

1. put $c_1, \dots, c_k$ at the corners of a convex polygon, in this order
2. for each other vertex $v$, write the two equations of @eq:kur-barycentre for the coordinates of $p_v$
3. solve the two linear systems
4. draw each edge $vw$ as the segment from $p_v$ to $p_w$
:::

The function `Tutte` in `examples/D3/planarity` puts the outer vertices at the points $(k, k^2)$ for $k = 0, 1, 2, \dots$, which lie on a parabola and so form a convex polygon. It solves the system exactly, over the rational numbers:

```go file=examples/D3/planarity/planarity.go region=tutte
idx, free := map[int]int{}, []int{}
for v := 0; v < n; v++ {
    if !fixed[v] {
        idx[v] = len(free)
        free = append(free, v)
    }
}
k := len(free)
// row i: deg(v) x_v - (sum of x_w over free neighbours w) = sum of x_w over fixed neighbours w
a := make([][]*big.Rat, k)
for i, v := range free {
    a[i] = make([]*big.Rat, k+2)
    for j := range a[i] {
        a[i][j] = new(big.Rat)
    }
    a[i][i].SetInt64(int64(g.Degree(v)))
    for _, w := range g.Neighbors(v) {
        if fixed[w] {
            a[i][k].Add(a[i][k], pt[w].X)
            a[i][k+1].Add(a[i][k+1], pt[w].Y)
        } else {
            a[i][idx[w]].Sub(a[i][idx[w]], big.NewRat(1, 1))
        }
    }
}
solve(a)
for i, v := range free {
    pt[v] = Point{a[i][k], a[i][k+1]}
}
```

The tests check, with exact arithmetic, that no two edges cross for 200 random triangulations with up to 20 vertices, and for the cube and the dodecahedron.

::: figure fig:kur-tutte-embedding {fig=d3-kur-tutte-embedding width=0.8}
Tutte drawings. (a) The cube: the inner square is the outer square scaled by $1/3$. (b) The dodecahedron with an outer pentagon: the inner vertices crowd toward the center, but every face is convex.
:::

## Straight edges for every planar graph

::: theorem thm:kur-fary (Fáry's theorem) {lean="none: Fáry's theorem is not in Mathlib, and it needs straight-line drawings"}
Every planar graph has a drawing in which every edge is a straight segment.
:::

::: proof
Graphs with at most three vertices have such drawings. Let $G$ be planar with $n \ge 4$ vertices. By @prop:kur-triangulation-edges, $G$ is a spanning subgraph of a maximal planar graph $T$, and $T$ is 3-connected. Each drawing of $T$ is a triangulation, so a face of it is bounded by a triangle $C$. @thm:kur-tutte-embedding draws $T$ with straight edges and $C$ as the outer triangle. Delete the edges of $T$ that are not in $G$.
:::

I. Fáry proved this in 1948 by a direct induction [@fary1948]. Tutte's method gives more: the drawing comes from a linear system, and its faces are convex. Its weak point is the size of the numbers. Vertices far from the outer face come close together, as in the dodecahedron of @fig:kur-tutte-embedding.

## One drawing for each 3-connected graph

For a 3-connected planar graph the faces do not depend on the drawing. A cycle $C$ of a 3-connected plane graph bounds a face if and only if $C$ is an induced cycle and $G - V(C)$ is connected [@diestel2017, Chapter 4]. This condition does not mention the drawing, and it gives the following theorem of H. Whitney.

::: theorem thm:kur-whitney-unique (Whitney's theorem on unique drawings) {lean="none: needs the faces of plane drawings, which Mathlib does not have"}
In all drawings of a 3-connected planar graph, the same cycles bound the faces.
:::

So a 3-connected planar graph has one set of faces, and one dual. A 2-connected graph may have many: flip one side of a 2-separation over, and some faces change. The cube has 6 faces in each drawing, and Tutte's method can use any of them as the outer face.

::: check chk:kur-tutte
1. Draw $K_4$ by @alg:kur-tutte-embedding with a triangle as the outer face. Where is the fourth vertex?
2. Why must the outer face be a face of some drawing for @thm:kur-tutte-embedding?
3. The wheel $W_5$ has a center joined to a cycle of length 5. Which cycles bound its faces?
:::
