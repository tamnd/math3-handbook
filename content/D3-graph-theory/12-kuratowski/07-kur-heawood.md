---
title: Graphs on surfaces
---

A graph that is not planar may still have a drawing without crossings on another surface, such as a torus. For colorings on such surfaces P. J. Heawood found a bound in 1890 [@heawood1890]. On every closed surface except the Klein bottle his bound is the exact answer; on the Klein bottle it gives 7, but 6 colors are enough. For the sphere the bound is the four color theorem, which his argument does not prove. This section describes drawings on surfaces by a combinatorial object, the rotation system. It needs no topology beyond the definitions.

## Rotation systems

Draw a graph in the plane, and look at the edges at a vertex $v$ in the counterclockwise order. These orders, one for each vertex, already determine the faces. Walk along an edge from $u$ to $v$, and at $v$ turn to the edge that comes next after $vu$ in the order at $v$. Such a walk runs around a face with the face on the right side.

::: definition def:kur-rotation-system (Rotation system)
A **rotation system** of a graph $G$ is a choice of a cyclic order of $N(v)$ for each vertex $v$. A [dart]{.idx} is an edge with a direction, $(u, v)$ for an edge $uv$. The dart after $(u, v)$ is $(v, w)$, where $w$ follows $u$ in the cyclic order at $v$. A **face walk** is a cycle of darts under this rule. We write $f$ for the number of face walks.
:::

::: lean def:kur-rotation-system
:::

The rule is a permutation of the darts: the dart before $(v, w)$ is $(u, v)$, where $u$ comes before $w$ at $v$. So each dart lies in exactly one face walk. @alg:kur-faces follows the rule.

::: algorithm alg:kur-faces (Face tracing)
Input: a rotation system of a graph.

1. mark all darts as unused
2. for each unused dart $d$: follow the rule from $d$ until it returns to $d$, mark the darts on the way as used, and output them as one face walk
:::

The function `Faces` in `examples/D3/planarity` stores the place of each neighbour in the cyclic order, so each step takes constant time on average:

```go file=examples/D3/planarity/planarity.go region=faces
used := make([]map[int]bool, n)
for v := range used {
    used[v] = make(map[int]bool)
}
var faces [][][2]int
for u := range r {
    for _, v := range r[u] {
        if used[u][v] {
            continue
        }
        var face [][2]int
        for a, b := u, v; !used[a][b]; {
            used[a][b] = true
            face = append(face, [2]int{a, b})
            w := r[b][(pos[b][a]+1)%len(r[b])] // the neighbour after a around b
            a, b = b, w
        }
        faces = append(faces, face)
    }
}
```

Take $K_4$ with the vertices $0, 1, 2, 3$. The orders $0: (1, 2, 3)$, $1: (0, 3, 2)$, $2: (0, 1, 3)$, $3: (0, 2, 1)$ come from a plane drawing, and they give 4 face walks of length 3. If every vertex lists its neighbours in increasing order instead, the walk from $(0, 1)$ is $(0,1), (1,2), (2,3), (3,0)$, and the other 8 darts form one walk of length 8. So $f = 2$ for this rotation system.

## The genus

A drawing of a connected graph in the plane has $n - m + f = 2$ faces by Euler's formula. For other rotation systems $n - m + f$ is smaller, and it drops in steps of 2.

::: theorem thm:kur-genus-integer (Euler's inequality for rotation systems) {lean="none: needs rotation systems and counts of faces; the proof is long"}
For a rotation system of a connected graph, $2 - n + m - f$ is an even number and at least 0.
:::

::: proof
We count an isolated vertex as a face walk of its own, and we prove that $\Phi = n - m + f - 2c$ is even and at most 0, where $c$ is the number of components. For a connected graph this is the claim. Delete an edge $uv$ from the rotation system, that is, delete $v$ from the order at $u$ and $u$ from the order at $v$. Let $d = (u, v)$ and $d' = (v, u)$. The dart before $d$ now goes on to the dart after $d'$, and the dart before $d'$ goes on to the dart after $d$. All other steps stay.

If $d$ and $d'$ lie in two different face walks, these two walks join into one, and $f$ drops by 1. Here $uv$ is not a bridge, since a walk that leaves along a bridge must come back along it. So $\Phi$ does not change. If $d$ and $d'$ lie in one walk $d, A, d', B$, it splits into the two walks $A$ and $B$, and $f$ grows by 1. Then $\Phi$ grows by 2, or stays the same when $uv$ is a bridge and $c$ grows by 1. When all edges are gone, $\Phi = n - 0 + n - 2n = 0$. So $\Phi$ was even and at most 0 at the start.
:::

::: definition def:kur-genus (Genus)
The **genus** of a rotation system of a connected graph is $g = (2 - n + m - f)/2$. The genus $\gamma(G)$ of a connected graph $G$ is the least genus of its rotation systems.
:::

::: lean def:kur-genus
:::

Glue a polygon onto each face walk of a rotation system of genus $g$. The result is a closed surface, a sphere with $g$ handles, and the graph lies on it without crossings. Rotation systems of genus 0 are the drawings in the plane, and a connected graph is planar if and only if $\gamma(G) = 0$. We do not prove these facts from topology. G. Gonthier's formal proof of the four color theorem takes the equation $n - m + f = 2$ itself as the definition of a plane map [@gonthier2008], and Section 8 returns to this.

The rotation system of $K_4$ with increasing orders has $g = (2 - 4 + 6 - 2)/2 = 1$, so it lies on the torus. The tests in `examples/D3/planarity` try all rotation systems of $K_5$, $K_{3,3}$ and the Petersen graph, and find genus 1 for each.

The bound of @prop:planar-edge-bound extends to all surfaces. In a simple connected graph with $n \ge 3$ vertices, each face walk has length at least 3. So $3f \le 2m$, and $n - m + 2m/3 \ge 2 - 2g$ gives
$$ m \le 3(n - 2 + 2g) . $$ {#eq:kur-genus-edges}
Hence $\gamma(G) \ge (m - 3n + 6)/6$ for each such graph.

## Heawood's bound

For an integer $g \ge 0$, the number
$$ H(g) = \left\lfloor \frac{7 + \sqrt{1 + 48 g}}{2} \right\rfloor $$ {#eq:kur-heawood}
is the **Heawood number** of $g$. Thus $H(0) = 4$, $H(1) = 7$, $H(2) = 8$ and $H(3) = 9$. The number $h = H(g)$ is the largest integer with $(h - 3)(h - 4) \le 12 g$.

::: theorem thm:kur-heawood (Heawood's theorem) {lean="none: needs graphs on surfaces and Euler's formula for them"}
Let $g \ge 1$, and let $G$ be a graph whose components all have genus at most $g$. Then $\chi(G) \le H(g)$.
:::

::: proof
Let $h = \chi(G)$, and suppose $h \ge 8$; otherwise $h \le 7 = H(1) \le H(g)$. Some component of $G$ has chromatic number $h$, and it contains an $h$-critical subgraph $G'$, which is connected. Restrict a rotation system of genus at most $g$ of that component to $G'$. By the proof of @thm:kur-genus-integer, deleting edges and vertices does not lower $\Phi$, so the restriction has genus at most $g$. By @thm:vcol-critical-degree every vertex of $G'$ has degree at least $h - 1$. With $n$ and $m$ for $G'$ and @eq:kur-genus-edges,
$$ (h - 1)\, n \le 2m \le 6n - 12 + 12 g , \qquad \text{so} \qquad h - 7 \le \frac{12 g - 12}{n} \le \frac{12 g - 12}{h} , $$
since $n \ge h$ and $12 g - 12 \ge 0$. Hence $h^2 - 7h + 12 \le 12 g$, that is, $(h - 3)(h - 4) \le 12 g$, and $h \le H(g)$.
:::

For $g = 0$ the last step fails, since $12 g - 12 < 0$, and the bound $H(0) = 4$ is the four color theorem. So among the spheres with $g$ handles, the case $g = 0$ is the only one where Heawood's argument does not reach the truth.

::: corollary cor:kur-k7-torus (Seven colors on the torus) {lean="none: needs graphs on the torus; the drawing of K_7 is explicit but long"}
Graphs on the torus are 7-colorable, and $K_7$ lies on the torus.
:::

::: proof
The first claim is @thm:kur-heawood with $H(1) = 7$. For the second take the vertices $0, \dots, 6$ and the cyclic order $i + 1, i + 5, i + 4, i + 6, i + 2, i + 3$ at $i$, modulo 7. @alg:kur-faces gives 14 face walks, all of length 3, and $g = (2 - 7 + 21 - 14)/2 = 1$.
:::

@fig:kur-torus draws this rotation system on a square whose opposite sides are glued, which is the torus. So 7 is the exact answer for the torus. G. Ringel and J. W. T. Youngs completed the computation of the genus of the complete graphs in 1968 [@ringel1968].

::: theorem thm:kur-ringel-youngs (The genus of $K_n$) {lean="none: needs graphs on surfaces; the proof is very long"}
For $n \ge 3$, $\gamma(K_n) = \lceil (n - 3)(n - 4)/12 \rceil$.
:::

With $h = H(g)$ we have $(h - 3)(h - 4) \le 12 g$, so $K_h$ has genus at most $g$ and needs $h$ colors. Hence $H(g)$ is the exact bound for each $g \ge 1$, as @fig:kur-heawood shows.

::: figure fig:kur-torus {fig=d3-kur-torus width=0.55}
$K_7$ on the torus. Opposite sides of the square are glued. Vertex $i$ sits at the point $(i/7, 3i/7)$, taken modulo 1. The edges run along the three directions $(1, 3)/7$, $(2, -1)/7$ and $(3, 2)/7$, and the 14 faces are triangles. Every two vertices are adjacent, so 7 colors are needed.
:::

::: figure fig:kur-heawood {fig=d3-kur-heawood width=0.7}
The Heawood number $H(g)$ for $g = 0, 1, \dots, 10$ (dots), under the curve $(7 + \sqrt{1 + 48g})/2$. For $g \ge 1$ it is the largest chromatic number of a graph of genus $g$. At $g = 0$ the bound 4 needs the four color theorem.
:::

::: check chk:kur-heawood
1. Compute $H(4)$ and $H(5)$.
2. Use @eq:kur-genus-edges to show that $K_8$ does not lie on the torus.
3. A rotation system of a connected graph with 10 vertices and 20 edges has 8 face walks. What is its genus?
:::
