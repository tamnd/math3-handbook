---
title: Exercises
---

::: exercise exr:fcut-dual-four {level=1}
A network has the arcs $sa$ with capacity 3, $sb$ with 1, $ab$ with 1, $at$ with 2 and $bt$ with 3. Write down the dual @eq:fcut-dual. Find a flow and a cut with the same value. Then find an optimal solution of the dual that is not a cut.
:::

::: exercise exr:fcut-preflow-not-flow {level=1}
1. Run @alg:fcut-push-relabel on the network with the arcs $sa$ of capacity 2 and $at$ of capacity 1. After which step is a smallest cut known? Is the preflow a flow then?
2. Let $f$ be a preflow with a height function, and let no active vertex reach $t$ in $D_f$. Show that the vertices that cannot reach $t$ in $D_f$ form a smallest $s$-$t$ cut.
:::

::: exercise exr:fcut-tree-cut {level=1}
Let $G$ be a tree with positive capacities and at least two vertices. Find $\lambda(G)$ and the number of its global minimum cuts.
:::

::: exercise exr:fcut-two-decompositions {level=1}
A network has the arcs $sa$, $sb$, $ac$, $bc$, $cd$, $ce$, $dt$, $et$, and each one carries the flow 1. Find all its decompositions into paths. Which ones have only integers?
:::

::: exercise exr:fcut-lower-bounds {level=2}
In a problem with costs each arc also has a lower bound: $\ell(a) \le f(a) \le u(a)$ with $0 \le \ell(a) < \infty$. Reduce it to @def:fcut-min-cost. What does @eq:fcut-slack become?
:::

::: exercise exr:fcut-shortest-path {level=2}
Let $D$ have costs without a negative cycle, let all capacities be infinite, and let $t \ne s$ be reachable from $s$. Show that the smallest cost of a flow of value 1 from $s$ to $t$ is the distance $\delta(s, t)$. What happens if $D$ has a negative cycle?
:::

::: exercise exr:fcut-vertex-capacities {level=2}
Each vertex $v \ne s, t$ has a capacity $w(v)$, and each unit that runs through $v$ costs $q(v)$. Find a cheapest flow of value $k$ from $s$ to $t$ with @def:fcut-min-cost. Show that it can be chosen integral if $k$ and all capacities are integers.
:::

::: exercise exr:fcut-three-numbers {level=2}
Let $\lambda(x, y) = \lambda(y, x) \ge 0$ be numbers for the pairs of $n \ge 3$ vertices. Show that they are the capacities of the smallest cuts of some graph if and only if among each three vertices the two smallest of the three numbers are equal. Show that a tree is enough.
:::

::: exercise exr:fcut-star {level=2}
Let $n \ge 3$. Find all Gomory-Hu trees of the complete graph $K_n$ with all capacities 1.
:::

::: exercise exr:fcut-machines {level=2}
The job $i$ starts at the time $a_i$ and ends at $b_i > a_i$. After the job $i$ a machine needs the time $r_{ij} \ge 0$ before it can start the job $j$. Find the smallest number of machines for all jobs with a flow with costs. Use @exr:fcut-lower-bounds. What is the number for the jobs from 8 to 10, 9 to 11, 10 to 12 and 11 to 13, if all $r_{ij}$ are 1?
:::

::: exercise exr:fcut-planar {level=2}
Let $G$ be a connected plane graph with capacities $u \ge 0$, and let $s \ne t$ be on its outer face. Draw a new edge $e_0 = st$ in the outer face. Let $F_1$ and $F_2$ be the two faces at $e_0$. Give each other edge $e^*$ of the dual graph (@def:kur-dual) the length $u(e)$, and delete $e_0^*$. Show that $\lambda(s, t)$ is the distance from $F_1^*$ to $F_2^*$.
:::

::: exercise exr:fcut-random-st {level=2}
A graph has the vertices $s$, $t$ and $v_1, \dots, v_{n-2}$ with $n \ge 7$. Each $v_i$ has an edge to $s$ of capacity 3 and an edge to $t$ of capacity 1. Find the smallest cut between $s$ and $t$, and show that @alg:fcut-contraction returns it with a probability of at most $(3/4)^{n-2}$. Why is this no contradiction to @thm:fcut-karger?
:::

::: exercise exr:fcut-random-trees {level=2 compute=true}
Make random graphs with ten vertices, where each pair has an edge with the probability $p$ and a random capacity from 1 to 9. Compute the Gomory-Hu trees of 1000 connected ones, for $p = 0.2, 0.3, 0.5$. How many different labels has a tree on average? How often is some single vertex a global minimum cut?
:::

::: exercise exr:fcut-lean-cut {level=2 lean=true}
Let $w(v, x) \ge 0$ be a weight for each ordered pair of vertices, and let the cut of $U$ be the sum of $w(v, x)$ over $v \in U$ and $x \notin U$. Prove in Lean that this number satisfies @eq:fcut-submodular.
:::

::: exercise exr:fcut-fifo {level=3}
In @alg:fcut-push-relabel keep the active vertices in a queue. Take the first one, push and relabel at it until its excess is 0, and put new active vertices at the end. The first pass handles the vertices that are active at the start, and each further pass handles those that came into the queue during the pass before. Show that there are at most $4n^2$ passes. Conclude that $O(nm + n^3)$ steps are enough. Follow the largest height of an active vertex.
:::

::: exercise exr:fcut-tree-separation {level=3}
Let $G = (V, E)$ be a graph without loops, and let $x \in \mathbb{Q}^E$ with $x \ge 0$ and $x(E) = n - 1$. Solve the separation problem (@def:pldy-separation-problem) for the spanning tree polytope (@thm:spst-tree-polytope) with $n$ computations of a smallest cut. Begin with $2x(E[U]) = \sum_{v \in U} x(\delta(v)) - x(\delta(U))$.
:::

::: exercise exr:fcut-alpha-cuts {level=3}
Let $G$ be as in @thm:fcut-karger, and let $r = 2\alpha$ be an integer with $2 \le r \le n$. Show that $G$ has at most $(2^{r-1} - 1) \binom{n}{r} \le n^{2\alpha}$ cuts with a capacity of at most $\alpha \lambda(G)$. Stop the contraction at $r$ vertices.
:::

::: exercise exr:fcut-hu {level=4 source=hu1963}
Two goods share an undirected graph $G$ with finite capacities $u \ge 0$. The first one goes from $s_1$ to $t_1 \ne s_1$, the second one from $s_2$ to $t_2 \ne s_2$. Give each edge a direction. The goods have flows $f_1, f_2$ with any signs and $\lvert f_1(e) \rvert + \lvert f_2(e) \rvert \le u(e)$. Let $M$ be the smallest $u(\delta(U))$ of a set $U$ that separates both pairs. Prove the theorem of Hu [@hu1963]: the largest sum of the two values is $M$.

1. Show that the sum is at most $M$.
2. Let $k_1 = \min(\lambda(s_1, t_1), M)$ and $k_2 = M - k_1$. Show that $k_2 \le \lambda(s_2, t_2)$.
3. Show that there is a flow $f$ within the capacities that sends out $k_1$ at $s_1$ and $k_2$ at $s_2$ and brings $k_1$ to $t_1$ and $k_2$ to $t_2$. We do not ask which unit goes where. Show that there is a flow $g$ of this kind with $s_2$ and $t_2$ exchanged.
4. Look at $\frac12(f + g)$ and $\frac12(f - g)$. What follows for integral capacities? Find a graph with integral capacities where integral flows do not reach $M$.
:::

## Talk about it

- *Teach it.* Draw the map with its capacities, and let somebody find the weakest group of towns. Then explain with the tree why seven numbers answer all 28 questions.
- Where in your town is the narrowest cut for the traffic between two districts? Which measurement would test your answer?
- An algorithm with random choices errs once in a million runs. When is this good enough, and when do you want a certificate?
- Project: Take a network that you can observe, such as pipes, cables or bus lines. Estimate the capacities, compute the tree of cuts, and write a page on the two weakest places.
