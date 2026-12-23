---
title: Exercises
---

::: exercise exr:tstb-turan-plus-edge {level=1}
Add one edge to $T_2(8)$. How many triangles does the new graph have? Compare this number with @thm:tstb-rademacher and with @eq:tstb-moon-moser. Then add one edge to $T_3(9)$ and count the complete subgraphs on 4 vertices.
:::

::: exercise exr:tstb-five-vertices {level=1}
Find all graphs with 5 vertices, 5 edges and no triangle, up to isomorphism. How many edges must be deleted from each of them to make it bipartite?
:::

::: exercise exr:tstb-prism {level=1}
The prism has two triangles $1, 2, 3$ and $1', 2', 3'$ and the edges $11'$, $22'$, $33'$. Find the distance from the prism to $T_2(6) = K_{3,3}$ in the sense of @def:tstb-edit-distance.
:::

::: exercise exr:tstb-23-edges {level=1}
A graph with 10 vertices and 23 edges has no triangle. Which number of deletions makes it bipartite by @thm:tstb-furedi? Which number does @thm:tstb-efps give? What does @prop:tstb-nonbipartite say?
:::

::: exercise exr:tstb-dense-conjecture {level=1}
Use @thm:tstb-efps to prove the conjecture of @rem:tstb-conjecture for graphs with $m \ge \frac{n^2}{5}$ edges. For which $m$ in this range does the proof give the full number $\frac{n^2}{25}$?
:::

::: exercise exr:tstb-rademacher-sharp {level=2}
Let $n \ge 3$ and $0 \le q \le \lceil n/2 \rceil - 1$.

1. Find a graph with $n$ vertices, $\lfloor n^2/4 \rfloor + q$ edges and exactly $q \lfloor n/2 \rfloor$ triangles. Conclude that the bound of @thm:tstb-rademacher is met for each $n \ge 3$.
2. Let $n \ge 5$ be odd. Add one edge to the smaller part of $T_2(n)$. How many triangles does this graph have?
3. For larger $q$ fewer triangles are possible. Find a graph with 6 vertices, $9 + 3$ edges and fewer than $3 \cdot 3$ triangles.
:::

::: exercise exr:tstb-moon-moser-edges {level=2}
Let $G$ be a graph with $n$ vertices and $m \ge 1$ edges.

1. Show that @eq:tstb-moon-moser for $s = 2$ is the bound of @prop:tur-triangle-count.
2. Go through the proof of @thm:tstb-moon-moser for $s = 2$. Show that there is equality exactly when all degrees are equal and each vertex outside an edge is adjacent to at least one of its ends.
3. Prove that these graphs are the complete multipartite graphs with at least 2 parts and with parts of equal size.
:::

::: exercise exr:tstb-majorizing-graphs {level=2}
The majorizing graph $H$ of @thm:tstb-degree-majorization depends on choices, and other graphs can majorize $G$ too.

1. Let $G$ be the 5-cycle and $r = 2$. Find all graphs $H$ that the construction can give. How many are there on the fixed vertex set $\{1, 2, 3, 4, 5\}$?
2. Let $G$ consist of two disjoint edges $ab$ and $cd$, and let $r = 2$. Show that a copy of $K_{1,3}$ and a copy of $K_{2,2}$ majorize $G$. Which of them can the construction give?
3. Let $G$ be the disjoint union of a triangle and a path with 3 vertices, and let $r = 3$. Show that two choices of $x_1$ lead to graphs $H$ with different numbers of edges.
:::

::: exercise exr:tstb-best-nonbipartite {level=2}
1. For each $n \ge 5$ find a graph with $n$ vertices, $\lfloor \frac{(n-1)^2}{4} \rfloor + 1$ edges and no triangle that is not bipartite.
2. Replace the vertices of a 5-cycle, in this order, by independent sets of 1, 2, 2, 2 and 1 vertices, and join consecutive sets completely. Show that this graph on 8 vertices has the number of edges of part 1 and is not isomorphic to your graph for $n = 8$.
:::

::: exercise exr:tstb-pentagon-clique {level=2}
Let $r \ge 2$, and let $G$ be the join of the 5-cycle and $K_{r-2}$.

1. Show that $G$ has no $K_{r+1}$ and is not $r$-partite. Find $\delta(G)/n$ and compare it with $\frac{3r - 4}{3r - 1}$.
2. Let $r \ge 3$, $a \ge 1$ and $b \ge 1$. Join the blow-up of the pentagon with parts of size $a$ and $r - 2$ independent sets of size $b$, any two of them completely. Show that $\delta(G)/n \le \frac{3r - 4}{3r - 1}$, with equality only for $b = 3a$.
3. Explain with part 2 why @ex:tstb-join uses independent sets and not single vertices.
:::

::: exercise exr:tstb-large-cut {level=2}
Every graph has a bipartite subgraph with at least half of its edges (@prop:large-cut). Let $G$ be a connected graph with $n \ge 1$ vertices and $m$ edges. In this exercise you add about $\frac{n}{4}$ to this bound.

1. Let $V$ be the disjoint union of nonempty sets $W_1, \dots, W_k$ such that each induced graph $G[W_i]$ is a star or a single vertex. Let $f$ be the number of edges inside the sets $W_i$. Show that $G$ has a bipartite subgraph with at least $\frac{m}{2} + \frac{f}{2}$ edges. (Choose at random, for each $i$, which side of the star goes to the left.)
2. Show that $V$ has such a partition with at most one single vertex. (Take a spanning tree with a root and a leaf as far from the root as possible.)
3. Conclude that $G$ has a bipartite subgraph with at least $\frac{m}{2} + \frac{n-1}{4}$ edges, and show that there is equality for $K_n$ with odd $n$.
:::

::: exercise exr:tstb-compute-distance {level=2 compute=true}
Use `TriangleFree` and `Distance` of `examples/D7/stability`. For each $n \le 9$ find the largest number of deletions that a triangle-free graph with $n$ vertices needs to become bipartite, and the numbers of edges for which this maximum occurs. Compare with $\lfloor n^2/25 \rfloor$. For which $n$ is the conjecture of Erdős not reached?
:::

::: exercise exr:tstb-lean-five {level=2 lean=true}
In Mathlib, `G.CliqueFree 3` says that a graph `G` has no triangle, `G.edgeFinset` is its set of edges, and `SimpleGraph.turanNumber n r` is the number $t_r(n)$.

1. Prove that `turanNumber 5 2 = 6`.
2. Prove that a triangle-free graph on 5 vertices has at most 6 edges. Use `SimpleGraph.CliqueFree.card_edgeFinset_le`, the theorem of Turán.
:::

::: exercise exr:tstb-majorization-equality {level=3}
Let $r \ge 1$, and let $G$ be a graph with $n \ge 1$ vertices and no $K_{r+1}$. Call $G$ *tight* if every $r$-partite graph $H$ on the same vertex set that majorizes $G$ in degree has the same degrees as $G$.

1. Show that a tight graph is complete multipartite. Show that it has exactly $r$ nonempty parts, or it is $K_n$ with $n < r$.
2. Let $G$ be complete multipartite with exactly $r$ nonempty parts. Show that $G$ is tight. (If $W(v)$ is the independent set of $H$ that contains $v$, what is $\sum_v \frac{1}{\lvert W(v) \rvert}$?)
3. Find a tight graph $G$ and a graph $H \ne G$ that is $2$-partite and majorizes $G$.
:::

::: exercise exr:tstb-stability-k4 {level=3}
This exercise is about @thm:tstb-stability for graphs with no $K_4$.

1. Show that $\delta = \frac{\varepsilon^2}{6}$ works for $0 < \varepsilon \le 1$. How many edges below $t_3(n)$ does it allow for $\varepsilon = 0.1$ and $n = 600$?
2. Let $0 \le a < k$ and $n = 3k$, and let $H$ be the complete 3-partite graph with parts of $k + a$, $k$ and $k - a$ vertices. Show that $H$ has $t_3(n) - a^2$ edges, and that its distance from $T_3(n)$ is exactly $2ak - a^2$.
3. Let $0 < \varepsilon < \frac{1}{9}$, and let $\delta$ be any number for which the theorem holds with $r = 3$ and this $\varepsilon$. Show that $\delta \le 9 \varepsilon^2$. So the square in part 1 is necessary.
:::

::: exercise exr:tstb-turan-plus-one {level=3}
Let $r \ge 2$, let $n \ge 2r$ be divisible by $r$, and let $G$ have $n$ vertices and $t_r(n) + 1$ edges.

1. Show that $T_r(n)$ with one more edge has exactly $\left( \frac{n}{r} \right)^{r-1}$ complete subgraphs on $r + 1$ vertices.
2. Let $x$ be the real number with $t_r(n) + 1 = \left( 1 - \frac{1}{x} \right) \frac{n^2}{2}$. Show that $\frac{1}{x} = \frac{1}{r} - \frac{2}{n^2}$, and that $x > r$.
3. Use @cor:tstb-many-cliques to prove that $G$ has at least $\frac{2}{r + 1} \left( \frac{n}{r} \right)^{r-1}$ complete subgraphs on $r + 1$ vertices. So the graph of part 1 is best up to the factor $\frac{r+1}{2}$. What does this say for $r = 2$?
:::

::: exercise exr:tstb-pentagon-map {level=3}
A *homomorphism* from $G$ to the 5-cycle on $\{1, 2, 3, 4, 5\}$ is a map $f$ from $V$ to $\{1, 2, 3, 4, 5\}$ such that $f(u)$ and $f(v)$ are consecutive on the cycle for each edge $uv$ of $G$. Let $G$ be a graph with $n \ge 1$ vertices, no triangle and $\delta(G) > \frac{3n}{8}$. You prove that $G$ has a homomorphism to the 5-cycle. Indices are taken modulo 5.

1. Show that $G$ is bipartite or has a 5-cycle $v_1 v_2 v_3 v_4 v_5$.
2. Let $A_i$ be the set of the vertices that are adjacent to $v_{i-1}$ and $v_{i+1}$, and let $B$ be the set of the vertices in no $A_i$. Show that $\lvert B \rvert < \frac{n}{8}$ and $\lvert A_i \rvert < \frac{n}{4}$. Show that every edge between vertices of $A_1 \cup \dots \cup A_5$ joins some $A_i$ and $A_{i+1}$.
3. Let $b$ be adjacent to $a_1 \in A_1$ and $a_2 \in A_2$. Show that every vertex of $G$ is adjacent to at most 3 of the 8 entries of the list $b, a_1, a_2, v_1, \dots, v_5$. Deduce a contradiction.
4. Show that for each $b \in B$ there is exactly one $i$ such that $b$ has neighbors in $A_{i-1}$ and in $A_{i+1}$ and in no other set $A_j$. Finish the proof. For an edge $bb'$ with both ends in $B$ a list of 8 entries helps again.
5. Show that the graph with 8 vertices of @ex:tstb-run has smallest degree $\frac{3n}{8}$ and no homomorphism to the 5-cycle.
:::

::: exercise exr:tstb-book {level=4 source=bollobasnikiforov2005}
Let $G$ have $n$ vertices and $m > \frac{n^2}{4}$ edges. By @thm:tur-mantel it has a triangle. You prove that some edge lies in more than $\frac{n}{6}$ triangles; see [@bollobasnikiforov2005] for this and stronger results. For an edge $e$ let $t_e$ be the number of triangles that contain $e$, and let $b$ be the largest $t_e$. Let $T$ be the number of triangles, and let $t(v)$ be the number of triangles that contain $v$.

1. Show that $\sum_e t_e = 3T$, and that $\sum_{e = uv} t_e (d(u) + d(v)) = 2 S$ with $S = \sum_v t(v) d(v)$.
2. Let $x, y, z$ form a triangle. Show that $d(x) + d(y) + d(z) \le n + t_{xy} + t_{yz} + t_{xz}$. Deduce that $S \le nT + \sum_e t_e^2$.
3. Explain why $\sum_{e = uv} (b - t_e)(n + t_e - d(u) - d(v)) \ge 0$.
4. Expand the sum and show that $b \left( nm - \sum_v d(v)^2 \right) + (6b - n) T \ge 0$.
5. Show that $\sum_v d(v)^2 > nm$, and finish.
:::

## Talk about it

- Tell a friend what stability means with $K_{5,5}$ as the example. Which graphs on 10 vertices with no triangle are close to it, and which one with 20 edges is not?
- The proof of Rademacher deletes a vertex, the inequality of Moon and Moser counts pairs, and the theorem of Füredi builds parts. For which questions is each of these methods the best one?
- Is the edit distance a good way to say that two graphs are similar? Find two graphs that look similar to you and have a large distance.
- *Teach it.* Explain the proof of @thm:tstb-furedi at a blackboard with the blow-up of the pentagon. Draw the parts, and show that the inequality @eq:tstb-greedy is an equality at every vertex. The theorem allows 5 deletions, and the construction makes 4. Where does the proof lose one?
- Project: Look for triangle-free graphs with 11 or 12 vertices that need many deletions. Start from the blow-up of the pentagon with parts of unequal size, or change a graph by small steps and keep the good changes. Compare your best numbers with $\frac{n^2}{25}$ and with the bound of @thm:tstb-efps.
