---
title: Exercises
---

::: exercise exr:gra-classify-hand {level=1}
Run @alg:gra-dfs-times on the vertices $1, \dots, 6$ with the arcs $13, 14, 16, 21, 26, 32, 42, 45, 65$, with the lists in increasing order. Give the interval of each vertex, classify the nine arcs, and find the strong components.
:::

::: exercise exr:gra-topo-hand {level=1}
The graph has the vertices $a, \dots, g$ and the arcs $ac, bc, bd, ce, de, df, eg, fg$. Find a topological order by finish times, with the lists and the vertices in alphabetical order, and another one by @alg:gra-kahn.
:::

::: exercise exr:gra-bellman-ford-hand {level=1}
Run @alg:gra-bellman-ford from $s$ on the arcs $sa, sb, ba, ac, bc, cb$ of weights $4, 2, -3, 2, 5, 1$, with the lists of $s, a, b, c$ in this order. Give the estimates after each pass and the tree of parents. For which weights of $cb$ is there a negative cycle?
:::

::: exercise exr:gra-count-orders {level=2}
1. Count the topological orders of the graph with the arcs $ab, ac, bd, cd, de, df$.
2. Count the topological orders of two disjoint paths with $k$ and $\ell$ vertices.
3. Show that the graph of @exr:gra-topo-hand has 14 orders.
:::

::: exercise exr:gra-acyclic-induction {level=2}
Prove without depth-first search that a directed graph is acyclic exactly when it has a topological order. Show first that an acyclic graph has a sink, a vertex of out-degree 0, and use induction on $n$.
:::

::: exercise exr:gra-one-source {level=2}
Show that some vertex of a directed graph reaches all vertices exactly when its component graph (@prop:gra-component-graph) has exactly one source. Show that the vertex with the largest finish time of a depth-first search is then such a vertex, and give a test in $O(n + m)$ steps.
:::

::: exercise exr:gra-fw-negative {level=2}
Run @alg:gra-floyd-warshall on the cycle $1, 2, 3, 1$ with the weights $1, 1, -3$, and give the table after each round. Why can the final entries be smaller than the weight of every path? Show that a closed walk of negative weight contains a negative cycle.
:::

::: exercise exr:gra-longest-path {level=2}
A project has the tasks $A, B, C, D, E$ of $3, 2, 4, 1, 2$ days. $C$ needs $A$ and $B$, $D$ needs $B$, and $E$ needs $C$ and $D$. Tasks without such a rule may run at the same time. Turn the least length of the project into a longest path of an acyclic graph, solve it with @alg:gra-dag-paths, and name the tasks whose delay delays the project.
:::

::: exercise exr:gra-shortest-cycle {level=2}
Let the weights be at least 0. Find the least weight of a cycle through a given vertex $v$ in $O((n + m) \log n)$ steps. Find the least weight of any cycle, and a faster method when all weights are 1.
:::

::: exercise exr:gra-white-path {level=3}
1. Prove that at every moment of @alg:gra-dfs-times the grey vertices form a path of the search forest from a root to the current vertex.
2. Show that @thm:gra-white-path fails if "white" is replaced by "not black". (Try the arcs $wu, uw, wv$ and a search from $w$.)
:::

::: exercise exr:gra-kosaraju-variants {level=3}
1. Show by an example that the second pass of @alg:gra-kosaraju fails on $G$ instead of $G^R$.
2. Show by an example that a second pass on $G$ in increasing order of finish times fails too.
3. Prove that the first pass may run on $G^R$ and the second on $G$.
:::

::: exercise exr:gra-tarjan-correct {level=3}
Prove that @alg:gra-tarjan-scc finds the strong components. Show the invariant of @sec:gra-strong, and show that a vertex stays on the stack after its call ends exactly when it reaches a grey vertex with a smaller number.
:::

::: exercise exr:gra-two-sat {level=3}
Let a 2-satisfiability formula have the implication graph $H$.

1. Show that $H$ has a path from $a$ to $b$ exactly when it has one from $\lnot b$ to $\lnot a$.
2. Show that the formula has no solution if $x_i$ and $\lnot x_i$ lie in one strong component.
3. Otherwise, show that the rule of @sec:gra-strong gives a solution.
:::

::: exercise exr:gra-johnson-potential {level=3}
A potential of a weighted graph is a function $h$ with $w(u, v) + h(u) - h(v) \ge 0$ for every arc. Show with @prop:gra-difference-constraints that a potential exists exactly when there is no negative cycle. Show that a tree of shortest paths for $w_h$ is one for $w$, so that Johnson's reweighting keeps the shortest paths.
:::

::: exercise exr:gra-tarjan-paper {level=4 source=tarjan1972}
Tarjan [@tarjan1972] also finds the biconnected components of a graph without directions by depth-first search, with a number LOWPT. Read the method, and run it on two triangles that share one vertex. Compare LOWPT with LOWLINK, his name for $\mathrm{low}$ of @alg:gra-tarjan-scc.
:::

::: exercise exr:gra-sharir-paper {level=4 source=sharir1981}
Sharir [@sharir1981] gives the two-pass algorithm for programs. Read it and compare it with @alg:gra-kosaraju. In the flow graph of a program, the vertices are blocks of code and the arcs are jumps. Show that every loop lies inside one strong component. Find the components of a program with two nested loops.
:::

::: exercise exr:gra-bellman-routing {level=4 source=bellman1958}
Bellman [@bellman1958] writes the times $f_i$ from city $i$ to city $N$ as the solution of $f_i = \min_{j \ne i} (t_{ij} + f_j)$, $f_N = 0$, with $t_{ij} \ge 0$. Read his method of successive approximations. Show that the $k$-th approximation is the least time with at most $k + 1$ arcs, and that the solution is unique if every cycle has positive time.
:::

::: exercise exr:gra-floyd-warshall-paper {level=4 source=floyd1962}
Floyd's procedure [@floyd1962] has a few lines, and Warshall's theorem [@warshall1962] gives the Boolean version. Translate the procedure into the notation of @alg:gra-floyd-warshall. Then put the loop over $k$ innermost and show that the result is wrong for the arcs $12, 24, 43$ of weight 1.
:::

::: exercise exr:gra-aspvall-paper {level=4 source=aspvall1979}
Aspvall, Plass and Tarjan [@aspvall1979] decide 2-satisfiability in linear time. Solve $(x_1 \lor x_2) \land (\lnot x_1 \lor x_3) \land (\lnot x_2 \lor \lnot x_3) \land (x_1 \lor \lnot x_3)$ by their method. Then read how they treat formulas with quantifiers.
:::

::: exercise exr:gra-giant-compute {level=2 compute=true}
Build a random directed graph on $n = 10^4$ vertices, with each arc $(u, v)$, $u \ne v$, present with the probability $c/(n - 1)$, for $c = 0.5, 0.8, 1, 1.2, 1.5, 2, 3$. Find the size of the largest strong component with `TarjanSCC` or `Kosaraju`. Compare it with $\theta^2 n$, where $\theta > 0$ solves $\theta = 1 - e^{-c\theta}$ for $c > 1$ [@karp1990].
:::
