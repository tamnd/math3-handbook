---
title: Solutions
---

## Check yourself

::: answer chk:col-colorings
1. $\chi(C_6) = 2$. The colors $1, 2, 1, 2, 1, 2$ around the cycle give a 2-coloring, and the cycle has an edge, so one color is not enough.
2. $\omega(K_{3,4}) = 2$, since the graph has edges but no triangle. $\alpha(K_{3,4}) = 4$: each vertex of one part is joined to each vertex of the other part, so an independent set lies inside one part, and the larger part has 4 vertices.
3. It gives $\chi(G) \ge 10/3$, so $\chi(G) \ge 4$.
:::

::: answer chk:col-greedy
1. In the order $1, 4, 2, 3$, the vertices 1 and 4 get color 1, vertex 2 gets 2, and vertex 3 sees the colors 2 and 1 and gets 3. So greedy uses 3 colors. The order $1, 2, 3, 4$ gives the colors $1, 2, 1, 2$.
2. It gives $\chi \le 3 + 1 = 4$.
3. The terms are $\min(7, 1) = 1$, $\min(7, 2) = 2$ and $\min(3, i) = 3$ for $i \ge 3$. The bound is 3.
:::

::: answer chk:col-bipartite
1. $C_{100}$ is 2-colorable, since 100 is even. $C_{101}$ is not, since it is an odd cycle.
2. A square with both diagonals is $K_4$, so its chromatic number is 4.
3. The hub has distance 0 and gets color 1, and all five rim vertices have distance 1 and get color 2. Every rim edge joins two vertices of color 2, and with the hub it closes a triangle.
:::

::: answer chk:col-brooks
1. It is connected, not complete and not a cycle, so $\chi \le \Delta = 4$.
2. Every vertex of $C_5$ has degree $2 = \Delta$, so there is no vertex $r$ of smaller degree. Indeed $\chi(C_5) = 3 > \Delta$.
3. The complete graph $K_4$.
:::

::: answer chk:col-plane
1. $f = 2 - 10 + 15 = 7$.
2. The lengths add up to $16 = 2e$, so $e = 8$.
3. No. A connected graph with 5 vertices and 4 edges is a tree, and @thm:euler-formula gives $f = 2 - 5 + 4 = 1$.
:::

::: answer chk:col-nonplanar
1. $K_6$ is connected with $v = 6$ and $e = 15$, but $3v - 6 = 12 < 15$.
2. At most $2 \cdot 10 - 4 = 16$ edges.
3. Yes. Put the four vertices of one part on a horizontal line, one vertex of the other part above it and one below it, and join each of the two to the four with straight segments.
:::

::: answer chk:col-five-colors
1. The neighbours use the colors 1, 2, 3 and 4, so $v$ takes color 5.
2. The vertices $v_1$ and $v_3$ are not next to each other around $v$. So a cycle through $v$, $v_1$ and $v_3$ has $v_2$ on one side and $v_4$, $v_5$ on the other.
3. A vertex of degree 5 can have five neighbours with five different colors, and then none of five colors is free. The proof needs six colors so that one is always left.
:::

::: answer chk:col-edge
1. $\chi'(K_6) = 5$. With $m = 5$ and $\infty = 5$, the round 0 consists of $\{0, 5\}$ and the pairs with $i + j \equiv 0 \pmod 5$: $\{1, 4\}$ and $\{2, 3\}$.
2. $\chi'(C_7) = 3$ and $\chi'(K_7) = 7$, by @prop:col-round-robin.
3. By @eq:col-index-lower its chromatic index is at least 5. By @thm:col-vizing it is $\Delta$ or $\Delta + 1$, where $\Delta \ge 5$.
:::

## Exercises

::: solution exr:col-small-graphs
1. $\chi(K_{2,3}) = 2$: color one part 1 and the other 2. The graph has an edge.
2. $\chi(W_6) = 3$: color the rim $1, 2, 1, 2, 1, 2$ and the hub 3. The hub and a rim edge form a triangle.
3. $\chi = 3$. The colors $1, 2, 1, 2, 3$ on the outer vertices $0, \dots, 4$ and $2, 1, 3, 3, 2$ on the inner vertices $5, \dots, 9$ give a 3-coloring: check the five outer edges, the five inner edges and the five spokes. The outer cycle is a 5-cycle, so two colors are not enough.
4. In the complement of $C_5$, each vertex $i$ is joined to $i + 2$ and $i + 3$ modulo 5. So the complement is the cycle $0, 2, 4, 1, 3$, a $C_5$, and its chromatic number is 3.
:::

::: solution exr:col-greedy-run
1. In the order $1, \dots, 6$ the colors are $1, 2, 3, 1, 2, 3$: three colors. In the order $5, 6, 4, 1, 2, 3$ the vertex 5 gets 1, then 6 gets 2, 4 gets 3, 1 gets 1 and 2 gets 2. The vertex 3 sees the colors 1, 2 and 3 on 1, 2 and 4, so it gets 4: four colors.
2. $\chi(G) = 3$. The triangle $1, 2, 3$ needs three colors, and the first order gives a 3-coloring.
3. The degrees are $2, 2, 3, 3, 2, 2$, so the order is $3, 4, 1, 2, 5, 6$. The terms of @eq:col-welsh-powell are $1, 2, 3, 3, 3, 3$, and the bound is 3.
:::

::: solution exr:col-euler-check
1. The lengths of the faces add up to $3f = 2e$, and $v - e + f = 2$ with $v = 8$. So $8 - e + \frac{2e}{3} = 2$, which gives $e = 18$ and $f = 12$.
2. $v = 2 + e - f = 2 + 12 - 5 = 9$.
3. One answer: a square $1, 2, 3, 4$ with the diagonal $13$, and a vertex 5 outside joined to 1 and 2. The faces are the triangles $1, 2, 3$ and $1, 3, 4$ and $1, 2, 5$, and the outer face with the boundary $1, 5, 2, 3, 4$. The lengths are $3 + 3 + 3 + 5 = 14 = 2 \cdot 7$, and $5 - 7 + 4 = 2$.
:::

::: solution exr:col-edge-small
1. The path has $\Delta = 2$, and the colors $1, 2, 1, 2, 1$ on its five edges in turn give an edge coloring. So $\chi' = 2$.
2. $\chi'(K_4) = 3$: the three perfect matchings $\{12, 34\}$, $\{13, 24\}$ and $\{14, 23\}$ are the color classes. $\chi'(K_5) = 5$ by @prop:col-round-robin.
3. $\chi'(K_{2,3}) = 3$. The two vertices $a, b$ of the small part have degree 3, so $\chi' \ge 3$. With the other part $\{0, 1, 2\}$, give the edge $aj$ the color $j + 1$ and the edge $bj$ the color $(j + 1 \bmod 3) + 1$.
4. The hub has degree 4, so $\chi'(W_4) \ge 4$. Name the rim vertices $r_1, \dots, r_4$ in order. Give the spoke to $r_i$ the color $i$, and the rim edges $r_1 r_2$, $r_2 r_3$, $r_3 r_4$, $r_4 r_1$ the colors 3, 4, 1, 2. This is an edge coloring, so $\chi'(W_4) = 4$.
:::

::: solution exr:col-euler-components
1. We use induction on $e$. If $e = 0$, the graph is $v$ points, $k = v$ and $f = 1$, and $v - 0 + 1 = 1 + k$. Let $e \ge 1$. If $G$ has a cycle, remove an edge of a cycle as in the proof of @thm:euler-formula: $e$ and $f$ drop by 1, and $k$ stays, since the ends are still joined. If $G$ has no cycle, some component is a tree with an edge, and it has a leaf $x$. Remove the edge at $x$ but keep $x$ as a vertex. The faces do not change, by the argument in the proof of the theorem, and $x$ becomes a component of its own. So $e$ drops by 1 and $k$ grows by 1, and $v - (e - 1) + f = 1 + (k + 1)$ gives $v - e + f = 1 + k$. The change from the connected case is that removing a leaf edge now adds a component, where before we removed the leaf itself.
2. Let the components be $H_1, \dots, H_k$, with $v_i$ vertices and $e_i$ edges. Each is planar. If $v_i \ge 3$, then $e_i \le 3v_i - 6 \le 3v_i$ by @prop:planar-edge-bound. If $v_i \le 2$, then $e_i \le 1$, and $e_i \le 3v_i$ again. If some $H_i$ has $v_i \ge 3$, add up: $e \le (3v_i - 6) + \sum_{j \ne i} 3v_j = 3v - 6$. If all components have at most 2 vertices, then $e \le v/2$, and $v/2 \le 3v - 6$ for $v \ge 3$.
:::

::: solution exr:col-petersen-nonplanar
1. Draw $G$ and let it have $f$ faces. Since $G$ is connected and has a cycle, the boundary of each face contains a cycle, so each face has length at least $g$. The lengths add up to $2e$, so $gf \le 2e$. With $f = 2 - v + e$ from @thm:euler-formula we get $g(2 - v + e) \le 2e$, so $(g - 2)e \le g(v - 2)$, which is the claim.
2. For $g = 3$ the bound is $3(v - 2) = 3v - 6$. For $g = 4$ it is $2(v - 2) = 2v - 4$, and a graph without triangles that has a cycle has girth at least 4.
3. If the Petersen graph were planar, part 1 would give $15 \le \frac{5}{3} \cdot 8 = \frac{40}{3} < 14$. This is false, so it is not planar.
:::

::: solution exr:col-random-orders
A run with 10000 random orders, each from a seeded generator, gave the following counts; your numbers will differ a little.

1. For the crown graph with the vertices numbered $a_1, \dots, a_m, b_1, \dots, b_m$, the Welsh-Powell order is this numbering, since all degrees are equal, and it gives 2 colors at once. A random order gave 2 colors in about 75, 87 and 94 percent of the trials for $m = 4, 8, 16$. So 100 random orders find 2 colors.
2. A random order gave 3 colors on the Petersen graph in about 87 percent of the trials, and 4 colors on the Grötzsch graph in about 98 percent.
3. We tried three random graphs with 50 vertices. There $\Delta + 1$ was 32, 32 and 30, and the bound @eq:col-welsh-powell was 25 each time. The Welsh-Powell order used 12, 12 and 11 colors, and the best of 100 random orders used 11. The bounds from degrees are far above what greedy finds.
:::

::: solution exr:col-lean-cycle
1. Apply the theorem with `n = 7`; the side conditions `2 ≤ 7` and `Odd 7` are decided by computation:

```lean
example : (SimpleGraph.cycleGraph 7).chromaticNumber = 3 := by
  apply SimpleGraph.chromaticNumber_cycleGraph_of_odd <;> decide
```

2. The complete graph on `Fin 5` is 5-colorable by `SimpleGraph.colorable_of_fintype`, since `Fin 5` has 5 elements, and a subgraph inherits the coloring:

```lean
example (G : SimpleGraph (Fin 5)) (h : G ≤ SimpleGraph.completeGraph (Fin 5)) :
    G.Colorable 5 := by
  simpa using (SimpleGraph.colorable_of_fintype (SimpleGraph.completeGraph (Fin 5))).mono_left h
```

3. The remark says that a coloring of $G$ restricts to a coloring of each subgraph $H$, so $\chi(H) \le \chi(G)$. Part 2 is this fact for $G = K_5$ and $\chi(K_5) \le 5$.
:::

::: hint exr:col-lean-bipartite
For part 2, build the walk `0 → 1 → 2 → 0` with `SimpleGraph.Walk.cons` and `SimpleGraph.Walk.nil`, prove each adjacency by `decide`, and prove that its length 3 is odd by `⟨1, rfl⟩`. For part 3, use strong induction on the length: if a closed walk repeats a vertex other than at its ends, it splits into two shorter closed walks, and one of them has odd length.
:::

::: hint exr:col-degeneracy
For part 1, let $u_n$ be a vertex of smallest degree in $G$, $u_{n-1}$ one in $G - u_n$, and so on. Color greedily in the order $u_1, \dots, u_n$: when $u_i$ is colored, its colored neighbours are among $u_1, \dots, u_{i-1}$, and in the graph on these and $u_i$ its degree is at most $d$. For part 2, every subgraph of a planar graph is planar, so @cor:col-degree-five applies to it.
:::

::: hint exr:col-five-color
For part 3, the vertices of $C$ other than $v$ have the colors 1 and 3, while $v_2$ and $v_4$ have the colors 2 and 4. For part 5, each step of the induction finds a vertex of degree at most 5 and makes at most one search for a chain; the search costs a constant times $n + m$.
:::

::: hint exr:col-platonic
For part 3, $\frac1p + \frac1q > \frac12$ with $p, q \ge 3$ forces $\min(p, q) = 3$ and $\max(p, q) \le 5$. For part 4, let the football have $a$ pentagons and $b$ hexagons. Then $f = a + b$, $2e = 5a + 6b$ and $3v = 2e$; put these into Euler's formula.
:::

::: hint exr:col-konig-edge
For part 1, a set $S$ of vertices on one side sends $d\lvert S \rvert$ edges to its neighbours, and each neighbour receives at most $d$ of them, so $S$ has at least $\lvert S \rvert$ neighbours. Both sides have the same size, since both have $e/d$ vertices. For part 2, removing a perfect matching leaves a $(d - 1)$-regular bipartite graph.
:::

::: hint exr:col-mycielski
For part 2, a triangle cannot contain $z$ and a vertex $x_j$, since $z$ has only the neighbours $y_i$, and no two $y_i$ are joined. A triangle $y_i x_j x_k$ would give the triangle $x_i x_j x_k$ in $G$. For part 4, $y_i$ is joined to all neighbours $x_j$ of $x_i$ in $G$, so its color differs from theirs. Also no $y_i$ has color $k$, because $y_i$ is joined to $z$.
:::
