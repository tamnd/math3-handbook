---
title: Exercises
---

::: exercise exr:kur-cube-dual {level=1}
Draw the dual of the cube $Q_3$ and the dual of the octahedron. Which graphs are they? Check the numbers of vertices, edges and faces with @prop:kur-dual-faces.
:::

::: exercise exr:kur-dual-dual {level=2}
Let $G$ be a connected plane graph. Show that each face of $G^{*}$ contains exactly one vertex of $G$, and that $(G^{*})^{*}$ is $G$ again. Use @prop:kur-dual-faces.
:::

::: exercise exr:kur-dual-loops {level=2}
Let $G$ be a connected plane multigraph and $e$ an edge. Show that $e^{*}$ is a loop of $G^{*}$ if and only if $e$ is a bridge of $G$. Show also that $e^{*}$ is a bridge of $G^{*}$ if and only if $e$ is a loop of $G$.
:::

::: exercise exr:kur-petersen-two-ways {level=1}
Show in two ways that the Petersen graph is not planar. First use Euler's formula and the fact that it has no cycle shorter than 5. Then use a Kuratowski subgraph that differs from the one in @fig:kur-subdivision.
:::

::: exercise exr:kur-k44-matching {level=1}
Delete a perfect matching from $K_{4,4}$. Is the result planar? Delete a perfect matching from $K_6$. Is the result planar?
:::

::: exercise exr:kur-cubic-minor {level=2}
Let $H$ be a graph with maximum degree at most 3. Show that $H$ is a minor of $G$ if and only if $H$ is a topological minor of $G$.
:::

::: exercise exr:kur-outerplanar {level=3}
A graph is [outerplanar]{.idx} if it has a drawing with all vertices on the boundary of the outer face.

1. Show that $G$ is outerplanar if and only if the graph $G + v$, with a new vertex $v$ joined to all vertices of $G$, is planar.
2. Show that $G$ is outerplanar if and only if it has no subdivision of $K_4$ and no subdivision of $K_{2,3}$.
:::

::: exercise exr:kur-program-planarity {level=1 compute=true}
Use `Embed` and `Kuratowski` in `examples/D3/planarity` to decide which of these graphs are planar: $K_{3,3}$ with one more edge, $K_6$ without a perfect matching, the cube $Q_4$, and the Petersen graph without one vertex. For each nonplanar graph, give the type of the Kuratowski subgraph that the program finds.
:::

::: exercise exr:kur-tutte-prism {level=1 compute=true}
The triangular prism has an outer triangle $u_1 u_2 u_3$, an inner triangle $v_1 v_2 v_3$, and the edges $u_i v_i$. Put $u_1$, $u_2$, $u_3$ at $(0, 0)$, $(3, 0)$ and $(0, 3)$, and compute Tutte's drawing by hand. Then do the same with the corners $(0, 0)$, $(1, 1)$ and $(2, 4)$, which `Tutte` uses, and check the result with the program.
:::

::: exercise exr:kur-tutte-two-connected {level=2}
Give a 2-connected planar graph and a face cycle $C$ such that @eq:kur-barycentre puts an inner vertex on a side of the polygon. Give another one where two inner vertices go to the same point. Which step of the proof of @prop:kur-barycentre-solution fails in the first case?
:::

::: exercise exr:kur-dmp-k33 {level=2}
Run @alg:kur-dmp by hand on $K_{3,3}$, starting from a 6-cycle. Show that the algorithm reaches a fragment without an admissible face.
:::

::: exercise exr:kur-blocks {level=1}
Show that a graph is planar if and only if each of its blocks is planar.
:::

::: exercise exr:kur-degree-five-count {level=1}
Let $T$ be a plane triangulation with least degree 5, and let $n_d$ be the number of its vertices of degree $d$. Show that $n_5 = 12 + \sum_{d \ge 7} (d - 6)\, n_d$. Deduce that $T$ has at least 12 vertices, and give an example with exactly 12.
:::

::: exercise exr:kur-heawood-table {level=1 compute=true}
Compute $H(g)$ for $g = 0, 1, \dots, 10$ with `Heawood`. Check that $h = H(g)$ satisfies $(h - 3)(h - 4) \le 12 g < (h - 2)(h - 3)$ for each $g$.
:::

::: exercise exr:kur-k4-rotation {level=1 compute=true}
The graph $K_4$ has 16 rotation systems. Find the number of face walks of each with `Faces`, and the number of rotation systems of each genus. Explain why $f$ is always even.
:::

::: exercise exr:kur-genus-k5-k33 {level=2}
Show that $\gamma(K_5) = \gamma(K_{3,3}) = 1$. For a connected bipartite graph with $n \ge 3$ vertices and a rotation system of genus $g$, show that $m \le 2(n - 2 + 2g)$.
:::

::: exercise exr:kur-genus-kn-lower {level=2}
Use @eq:kur-genus-edges to show that $\gamma(K_n) \ge (n - 3)(n - 4)/12$ for $n \ge 3$. This is the easy half of @thm:kur-ringel-youngs. What does it give for $K_8$?
:::

::: exercise exr:kur-papers-kuratowski {level=4}
Read Kuratowski's paper [@kuratowski1930] and Thomassen's proof [@thomassen1981]. Kuratowski works with curves in the plane, and Thomassen with graphs. Which steps of Kuratowski's proof does Thomassen's lemma (@thm:kcon-contractible-edge) replace? Compare also Wagner's paper [@wagner1937].
:::

::: exercise exr:kur-papers-drawing {level=4}
Read Tutte's paper "How to draw a graph" [@tutte1963] and the paper of Hopcroft and Tarjan [@hopcroft1974]. Which property of 3-connected graphs makes Tutte's drawing free of crossings? Which data structure gives the linear running time of Hopcroft and Tarjan?
:::

::: exercise exr:kur-papers-four-color {level=4}
Read Gonthier's account [@gonthier2008] and the paper of Robertson, Sanders, Seymour and Thomas [@robertson1997]. List what a reader must trust for each proof. Then read how Ringel and Youngs settled the genus of $K_n$ [@ringel1968], and explain why no computer is needed for the surfaces of genus $g \ge 1$.
:::
