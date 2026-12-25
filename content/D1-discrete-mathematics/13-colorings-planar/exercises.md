---
title: Exercises
---

::: exercise exr:col-small-graphs {level=1}
Find the chromatic number of each graph. In each case give a coloring and an argument for the lower bound.

1. The complete bipartite graph $K_{2,3}$.
2. The wheel $W_6$: a hub joined to the six vertices of a cycle $C_6$.
3. The Petersen graph. (It has the outer vertices $0, \dots, 4$ with the edges $\{i, i+1 \bmod 5\}$, the inner vertices $5, \dots, 9$ with the edges $\{5 + i, 5 + (i + 2 \bmod 5)\}$, and the spokes $\{i, 5 + i\}$.)
4. The complement of $C_5$, in which two vertices are joined when they are not neighbours on the cycle.
:::

::: exercise exr:col-greedy-run {level=1}
The graph $G$ has the vertices $1, \dots, 6$ and the edges $12, 13, 23, 34, 45, 46, 56$.

1. Run @alg:greedy-coloring in the order $1, 2, 3, 4, 5, 6$ and in the order $5, 6, 4, 1, 2, 3$. How many colors does each order use?
2. Find $\chi(G)$.
3. Order the vertices as Welsh and Powell do, and compute the bound @eq:col-welsh-powell.
:::

::: exercise exr:col-euler-check {level=1}
1. A connected plane graph has 8 vertices and every face has length 3. How many edges and faces does it have?
2. A connected plane graph has 12 edges and 5 faces. How many vertices does it have?
3. Draw a plane graph with 5 vertices and 7 edges, list its faces with their lengths, and check that the lengths add up to $2e$ and that $v - e + f = 2$.
:::

::: exercise exr:col-edge-small {level=1}
Find the chromatic index of each graph, with an edge coloring and a lower bound.

1. The path with 6 vertices.
2. The complete graph $K_4$ and the complete graph $K_5$.
3. The complete bipartite graph $K_{2,3}$.
4. The wheel $W_4$: a hub joined to the four vertices of a cycle $C_4$.
:::

::: exercise exr:col-euler-components {level=2}
Let $G$ be a plane graph with $v$ vertices, $e$ edges, $f$ faces and $k$ connected components.

1. Prove that $v - e + f = 1 + k$. (Hint: use induction on $e$ as in @thm:euler-formula, and note where the proof changes.)
2. Prove that the bound $e \le 3v - 6$ of @prop:planar-edge-bound holds for all planar graphs with $v \ge 3$, connected or not. (Hint: apply it to each component with at least 3 vertices, and treat the graphs whose components all have at most 2 vertices on their own.)
:::

::: exercise exr:col-petersen-nonplanar {level=2}
The girth of a graph with a cycle is the length of its shortest cycle.

1. Let $G$ be a connected planar graph with a cycle, of girth $g \ge 3$. Prove that $e \le \frac{g}{g - 2}(v - 2)$.
2. Check that the cases $g = 3$ and $g = 4$ give the two bounds of @prop:planar-edge-bound.
3. The Petersen graph has $v = 10$, $e = 15$ and girth 5. Prove that it is not planar.
:::

::: exercise exr:col-random-orders {level=2 compute=true}
Write a program that runs @alg:greedy-coloring on a graph in the Welsh-Powell order and in $T$ random orders from a seeded generator, and reports the least number of colors found, as `BestOfRandomOrders` in `examples/D1/coloring` does.

1. Run it on the crown graph with $2m$ vertices for $m = 4, 8, 16$ and $T = 100$. Does it find 2 colors?
2. Run it on the Petersen graph and on the Mycielski graph of $C_5$ (see @exr:col-mycielski), whose chromatic numbers are 3 and 4. How often does a random order find the chromatic number?
3. For random graphs with 50 vertices, in which each pair is an edge with chance $1/2$, compare the best count with $\Delta + 1$ and with the bound @eq:col-welsh-powell.
:::

::: exercise exr:col-lean-cycle {level=2 lean=true}
In Lean with Mathlib, `SimpleGraph.cycleGraph n` is the cycle on `Fin n`, and `G.chromaticNumber` is the chromatic number in `ℕ∞`. The theorem `SimpleGraph.chromaticNumber_cycleGraph_of_odd` says that `(cycleGraph n).chromaticNumber = 3` when `2 ≤ n` and `Odd n`.

1. State and prove in Lean that `(SimpleGraph.cycleGraph 7).chromaticNumber = 3`.
2. The theorem `SimpleGraph.Colorable.mono_left` says that a subgraph `G ≤ G'` of an `n`-colorable graph `G'` is `n`-colorable. Use it to prove that a graph `G ≤ completeGraph (Fin 5)` on `Fin 5` is 5-colorable.
3. Explain how part 2 matches the remark after @ex:col-wheel.
:::

::: lean exr:col-lean-cycle
:::

::: exercise exr:col-lean-bipartite {level=3 lean=true}
The theorem `SimpleGraph.Walk.three_le_chromaticNumber_of_odd_loop` says that a graph with a closed walk of odd length has chromatic number at least 3.

1. Find this theorem and the definition of `SimpleGraph.Walk` in Mathlib, and write in words what a closed walk of odd length is.
2. Prove in Lean that the complete graph on `Fin 3` has chromatic number at least 3, with a closed walk of length 3.
3. A closed walk of odd length need not be a cycle. Prove on paper that every closed walk of odd length contains a cycle of odd length, so that the theorem agrees with @cor:col-three-odd-cycle.
:::

::: lean exr:col-lean-bipartite
:::

::: exercise exr:col-degeneracy {level=3}
A graph $G$ is $d$-degenerate if each of its subgraphs with at least one vertex has a vertex of degree at most $d$.

1. Prove that a $d$-degenerate graph has $\chi(G) \le d + 1$. (Hint: remove a vertex of smallest degree, again and again, and color in the reverse order.)
2. Prove that planar graphs are 5-degenerate, and deduce @prop:col-six-colors again.
3. Prove that trees are 1-degenerate, and that a $d$-degenerate graph with $n$ vertices has at most $dn$ edges.
4. Show that the bound of part 1 is at least as good as @thm:greedy-bound for every graph.
:::

::: exercise exr:col-five-color {level=3}
Write out the proof of @thm:five-color in full detail.

1. Explain why $G - v$ is planar and why the clockwise order of the neighbours of $v$ is well defined.
2. In the case $v_3 \in K$, prove that the path $P$ and the edges $v v_1$ and $v v_3$ form a cycle.
3. Explain why $v_2$ and $v_4$ do not lie on $C$, and why every path from $v_2$ to $v_4$ in $G - v$ meets $C$.
4. Where does the proof use that the chain $K$ is in the colors 1 and 3, and not 1 and 2?
5. Turn the proof into an algorithm that 5-colors a plane graph, and estimate the number of its steps.
:::

::: exercise exr:col-platonic {level=3}
A Platonic solid has faces that are regular polygons with $p \ge 3$ sides, and $q \ge 3$ faces meet at each corner. Its graph is a connected plane graph that is $q$-regular, with every face of length $p$.

1. Prove that $qv = 2e = pf$.
2. Use @thm:euler-formula to prove that $\frac{1}{p} + \frac{1}{q} = \frac12 + \frac1e$.
3. Deduce that $(p, q)$ is one of $(3, 3)$, $(3, 4)$, $(4, 3)$, $(3, 5)$ and $(5, 3)$, and find $v$, $e$ and $f$ in each case. Compare with @fig:platonic-graphs.
4. A football is sewn from pentagons and hexagons, with three faces at each corner. Prove that it has exactly 12 pentagons.
:::

::: exercise exr:col-konig-edge {level=3}
Let $G$ be a bipartite graph in which every vertex has degree $d \ge 1$.

1. Use Hall's theorem (@thm:hall) to prove that $G$ has a perfect matching.
2. Remove the perfect matching and use induction on $d$ to prove that $\chi'(G) = d$.
3. Use part 2 to find an edge coloring of the cube graph $Q_3$ with 3 colors.
:::

::: exercise exr:col-mycielski {level=4 source=mycielski1955}
Let $G$ be a graph with the vertices $x_1, \dots, x_n$. The Mycielski graph $M(G)$ has the vertices $x_1, \dots, x_n$, new vertices $y_1, \dots, y_n$, and one more vertex $z$. Its edges are the edges of $G$, an edge $y_i x_j$ for each edge $x_i x_j$ of $G$, and the edges $y_i z$ for all $i$.

1. Draw $M(K_2)$ and show that it is the cycle $C_5$. The graph $M(C_5)$ has 11 vertices and is called the Grötzsch graph.
2. Prove that if $G$ has no triangle, then $M(G)$ has no triangle.
3. Prove that $\chi(M(G)) \le \chi(G) + 1$.
4. Prove that $\chi(M(G)) \ge \chi(G) + 1$. (Hint: suppose $M(G)$ has a coloring with $k = \chi(G)$ colors, and let $z$ have color $k$. Recolor each $x_i$ of color $k$ with the color of $y_i$, and show that this gives a coloring of $G$ with $k - 1$ colors.)
5. Deduce that for each $k \ge 2$ there is a graph with no triangle and chromatic number $k$.
:::

## Talk about it

- The greedy algorithm uses each vertex once and never changes a color. Discuss what you gain and what you lose by this rule, with the crown graph of @fig:greedy-order as an example.
- The four color theorem was first proved with the help of a computer. Some mathematicians did not accept the proof at the time. Discuss what makes a proof convincing to you, and whether a check in a proof assistant changes the answer.
- A school timetable is a coloring problem. Find another task of planning that is a coloring problem, and say what the vertices, the edges and the colors are.
