---
title: Exercises
---

::: exercise exr:spst-one-negative {level=1}
A digraph has the arcs $s \to a$ of cost 2, $s \to b$ of cost 6, $a \to b$ of cost 3, $b \to a$ of cost $-2$, $b \to t$ of cost 2 and $a \to t$ of cost 7. Find a shortest path from $s$ to $t$, and a feasible potential that proves it. Which arcs are tight?
:::

::: exercise exr:spst-mean-shift {level=1}
All arcs of a digraph with a cycle become more expensive by 1. What happens to $\mu^*$ and to the minimum mean cycles? Do the shortest paths from $s$ to $t$ stay the same?
:::

::: exercise exr:spst-two-guesses {level=1}
On the grid of all integer points each point has arcs of cost 1 to its four neighbors. A search goes from $s = (0, 0)$ to $t = (10, 10)$. One guess is the horizontal plus the vertical distance to $t$, the other one is the distance along the straight line. Are both allowed? For each guess, decide if the point $(-1, 0)$ is finished.
:::

::: exercise exr:spst-k4 {level=1}
How many corners has the spanning tree polytope of the complete graph on four vertices? For each corner, count the inequalities for sets with three vertices that are tight.
:::

::: exercise exr:spst-max-potential {level=2}
1. Show that the maximum and the minimum of two feasible potentials, taken at each vertex, are feasible potentials.
2. Let each vertex be reachable from $s$ and let $t$ be reachable from each vertex, without a negative cycle. Among all feasible potentials with $\pi(s) = 0$ and $\pi(t) = \delta(s, t)$, find the largest and the smallest one.
:::

::: exercise exr:spst-ratio {level=2}
Let $C$ and $T$ be positive integers. Let a digraph with $n$ vertices have a cycle. Each arc $a$ has an integer cost with $\lvert c(a) \rvert \le C$ and an integer time $\tau(a)$ with $1 \le \tau(a) \le T$. The quotient of a cycle is its cost divided by its time. Find a cycle with the smallest quotient by $O(1 + \log(nCT))$ tests for a negative cycle.
:::

::: exercise exr:spst-uniform {level=2}
Let $n \ge 2$. Show that the vector with $x_e = 2/n$ for each edge is in the spanning tree polytope of $K_n$. Which inequalities for sets with at least two vertices are tight? Write $x$ as a mixture of spanning trees.
:::

::: exercise exr:spst-ring-corners {level=2}
Let $G$ be a cycle with $n \ge 3$ edges. Show that the constraints of the cut relaxation @eq:spst-cut-relaxation say $x \ge 0$ and $x_e + x_f \ge 1$ for each two edges $e \ne f$. Find all corners of this polyhedron.
:::

::: exercise exr:spst-dimension {level=2}
Let $G$ be a connected graph without loops, with $n \ge 2$ vertices, $m$ edges and $b$ blocks (@def:kcon-block). Show that the spanning tree polytope has the dimension $m - b$. Begin with one block. You may use that any two of its edges lie on a common cycle, where two parallel edges form a cycle too.
:::

::: exercise exr:spst-free-root {level=2}
Find a cheapest arborescence of a digraph when the root is free, with one run of @alg:spst-edmonds-arborescence and not with $n$ runs. How do you notice that no root is possible?
:::

::: exercise exr:spst-acyclic {level=2}
Let $D$ be a digraph without cycles, and let at least one arc enter each vertex $v \ne r$. Show that $D$ has an arborescence with the root $r$, that the cheapest entering arcs form a cheapest one, and count all cheapest arborescences.
:::

::: exercise exr:spst-menger {level=2}
Let $r \ne t$ be vertices of a digraph. Derive from @thm:spst-disjoint-arborescences: there are $k$ paths from $r$ to $t$ without a common arc if and only if at least $k$ arcs enter each set $U$ with $t \in U$ and $r \notin U$. Add arcs that start in $t$.
:::

::: exercise exr:spst-path-polyhedron {level=2}
Let $t \ne s$ be reachable from $s$, and let $H$ be the convex hull of the incidence vectors of the paths from $s$ to $t$ without repeated vertices. Show that the constraints in @eq:spst-cut-program describe the set of all vectors $p + q$ with $p \in H$ and $q \ge 0$. What are its corners?
:::

::: exercise exr:spst-few-cuts {level=3}
Show that the proof of @thm:spst-arborescence needs at most $2n - 3$ sets with $y_U \ne 0$, for $n \ge 2$. Find for each $n \ge 2$ a digraph where the algorithm uses exactly $2n - 3$ sets.
:::

::: exercise exr:spst-forest-system {level=3}
Let $G = (V, E)$ be a graph, connected or not. Show that the system $x \ge 0$, $x(E[U]) \le \lvert U \rvert - 1$ for all nonempty $U \subseteq V$ is totally dual integral, and that it describes the convex hull of the incidence vectors of the forests of $G$. Start with Kruskal's algorithm for a largest cost.
:::

::: exercise exr:spst-tree-facets {level=3}
Let $G = (V, E)$ be a connected graph with $n \ge 3$ vertices, without loops, parallel edges and cut vertices. Let $2 \le \lvert U \rvert < n$. Show that the inequality $x(E[U]) \le \lvert U \rvert - 1$ defines a facet of the spanning tree polytope if and only if the graph $(U, E[U])$ is connected without a cut vertex and $G - U$ is connected. Use @exr:spst-dimension.
:::

::: exercise exr:spst-frank {level=4 source=frank1979}
A *branching* of a digraph is a set of arcs without a cycle that has at most one arc into each vertex. Let $k \ge 1$. Show that the arcs of $D = (V, A)$ can be covered by $k$ branchings if and only if

- at most $k$ arcs enter each vertex, and
- at most $k(\lvert U \rvert - 1)$ arcs have both ends in $U$, for each nonempty $U \subseteq V$.

Add a root $r$ to $D$, with the right number of arcs from $r$ to each vertex.
:::

::: exercise exr:spst-random-potentials {level=2 compute=true}
Make random guesses for the search from A to G on the map. Choose a random integer $q(u)$ from 0 to 39 for each town, and put $\pi(v) = \min_u (q(u) + \delta(u, v))$. Why is $\pi$ a feasible potential, and which guess belongs to it? Run the search for many of them and count the finished towns. Why are there never fewer than four?
:::

::: exercise exr:spst-lean-potential {level=2 lean=true}
Prove in Lean for a walk $p$ from $s$ to $t$ in a simple graph: if $\pi(w) - \pi(v) \le c(v, w)$ for all neighbors $v$ and $w$, then $\pi(t) - \pi(s)$ is at most the cost of $p$. Define the cost of a walk by recursion.
:::

## Talk about it

- *Teach it.* Build the net of the map from string, or draw both pictures of @fig:spst-opening. Explain why the slack strings are on no shortest way.
- A navigation program knows the straight distance to the goal. Which roads make this guess bad, and what else could a program store to guess better?
- When would you prefer a certificate that you can check by hand to a program that has been tested a million times?
- Project: Find the roads and travel times between ten places that you know. Compute the distances from your home and a cheapest network, and write a page with a proof for each of the two numbers.
