---
title: Exercises
---

::: exercise exr:wmat-two-assignments {level=1}
Three persons need 2, 3, 5 hours (person 1), 1, 2, 4 hours (person 2) and 4, 6, 2 hours (person 3) for the jobs a, b, c. Run the Hungarian method. Then find all cheapest assignments with the prices that you have.
:::

::: exercise exr:wmat-four-towns {level=1}
Take only the towns A, B, C and D of the map, with their distances. Find a cheapest pairing and circles that prove it. Do the same for A, B, E and H.
:::

::: exercise exr:wmat-blocks {level=1}
The streets of a small quarter form a grid of $2 \times 3$ square blocks. Each side of a block is one street of length 1, so there are 17 streets and 12 crossings. How long is a shortest walk of the postman? Prove that it is not shorter.
:::

::: exercise exr:wmat-no-join {level=1}
Let $G$ have the vertices $a, b, c, d$ and the two edges $ab$ and $cd$. Show that there is no $T$-join for $T = \{a, c\}$, although $\lvert T \rvert$ is even. For which sets $T$ is there one, and how many?
:::

::: exercise exr:wmat-price-change {level=2}
1. Show that a change of the prices in the Hungarian method keeps the sum $u_i + v_j$ for each pair $ij$ in the tree.
2. By how much does the sum of all prices change in a round? What is the sum of all numbers $\varepsilon$ of a run, if you know the least cost and the smallest entry of each row? Check your answer with the table of Section 5.2.
:::

::: exercise exr:wmat-bottleneck {level=2}
Person $i$ does job $j$ with the quality $s_{ij}$. We look for an assignment whose *smallest* quality is as large as possible. Find one with $O(\log n)$ searches for a largest matching in a bipartite graph.
:::

::: exercise exr:wmat-greedy-half {level=2}
Let all weights be nonnegative. The greedy method takes the heaviest edge that has no common vertex with the edges taken before, as long as there is one. Show that its matching has at least half of the largest weight. Show that no factor larger than $\frac12$ is correct.
:::

::: exercise exr:wmat-concave {level=2}
Let $f(k)$ be the largest weight of a matching with exactly $k$ edges. Show that $f(k-1) + f(k+1) \le 2 f(k)$ if there is a matching with $k + 1$ edges. Is it important that the graph is bipartite?
:::

::: exercise exr:wmat-undirected-path {level=2}
An undirected graph has edges of negative cost, but no cycle of negative cost. Let $s \ne t$ be in the same component. Show that each cheapest $\{s, t\}$-join contains a cheapest path from $s$ to $t$. How do you compute it?
:::

::: exercise exr:wmat-join-exists {level=2}
Show that $G$ has a $T$-join if and only if $\lvert T \rvert$ is even in each component of $G$. Show that a tree has at most one $T$-join, and describe its edges.
:::

::: exercise exr:wmat-directed-postman {level=2}
All streets of a town are one-way streets, and one can drive from each crossing to each other one. The lengths are nonnegative. Show that a shortest closed walk that uses each street at least once can be found with one assignment problem. Can such a walk use a street three times?
:::

::: exercise exr:wmat-town-cover {level=2}
Use @prop:wmat-edge-cover to find a cheapest edge cover of the map with all eight towns. Compare it with @ex:wmat-towns.
:::

::: exercise exr:wmat-laminar {level=3}
1. Let $G$ be the complete graph on $1, \dots, 6$. The cost of an edge is the number of the sets $\{1,2,3\}$ and $\{3,4,5\}$ that contain exactly one of its ends. Find an optimal dual solution where these two sets have positive variables.
2. Let $G$ be any graph with a perfect matching. Show that some optimal dual solution has this property: of two sets with $y_S > 0$, one contains the other or they have no common vertex. Do not use the algorithm. Choose sets that all miss one fixed vertex, and then make $\sum_S y_S \lvert S \rvert \lvert V \setminus S \rvert$ as small as possible.
:::

::: exercise exr:wmat-negative-join {level=3}
The costs can have any sign.

1. Prove @eq:wmat-join-negative and that the method in the text finds a cheapest $T$-join.
2. Show that a $T$-join $J$ is a cheapest one if and only if $c(C \cap J) \le c(C \setminus J)$ for each cycle $C$.
:::

::: exercise exr:wmat-triangle-inequality {level=3}
Let $G$ be a complete graph with an even number $n \ge 4$ of vertices and with costs $c_{uv} \le c_{uw} + c_{wv}$ for all $u, v, w$. Show that all costs are nonnegative. Then show that @alg:wmat-weighted-blossom never makes a variable $y_v$ negative. So circles in the usual sense and moats are enough.
:::

::: exercise exr:wmat-planar-cut {level=4 source=hadlock1975}
Let $G = (V, E)$ be a connected plane graph with weights $w$ of any sign. A cut is a set $\delta(U)$ with $U \subseteq V$. In the dual graph $G^*$ the vertices are the faces of $G$, and each edge $e$ of $G$ gives an edge $e^*$ between the two faces at its sides. It is a loop if both sides are the same face.

1. Show that $F \subseteq E$ is a cut if and only if each cycle of $G$ has an even number of edges in $F$.
2. Show that this holds if and only if $\{ e^* : e \in F \}$ has an even degree at each face, where a loop counts twice.
3. Let $T$ be the set of the faces of odd degree in $G^*$. Show that $\max_U w(\delta(U)) = w(E) - \min \{ w(J) : J^* \text{ is a } T\text{-join of } G^* \}$. So a cut of the largest weight can be found in polynomial time.
4. Find a cut of the largest total length in the map.
:::

::: exercise exr:wmat-thirty-points {level=2 compute=true}
Choose 30 random points in a square with the side 1000, and use the distances rounded up to integers as costs. Find a cheapest perfect matching and an optimal dual solution, and check both. How many moats are there? Draw the points with their circles and moats. Do the tests with other points, and look at the smallest radius.
:::

::: exercise exr:wmat-lean-duality {level=3 lean=true}
A perfect matching on a finite set $V$ is a map $f : V \to V$ with $f(f(v)) = v$ and $f(v) \ne v$ for each $v$. Let numbers $y_v$ and $z_S \ge 0$ for some odd sets $S$ satisfy the constraint of @eq:wmat-dual for each edge of the matching. Prove in Lean that $2\bigl(\sum_v y_v + \sum_S z_S\bigr) \le \sum_v c(v, f(v))$.
:::

## Talk about it

- *Teach it.* Draw six points on paper, three near each other on each side. Let a friend look for circles that prove the best pairing. Then show the moat.
- Prices, circles and moats are all certificates. In which situations in your life would you like to have such a proof with an answer?
- The Hungarian method treats all hours as equal. What would you change if it is unfair when one person gets all the long jobs?
- Project: Take a map of the streets near your home. Find the crossings with an odd number of streets, and plan a shortest walk through all streets.
