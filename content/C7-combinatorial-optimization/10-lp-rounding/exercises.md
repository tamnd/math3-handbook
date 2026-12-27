---
title: Exercises
---

::: exercise exr:lpro-complete {level=1}
Find the value of @eq:lpro-cover-program for the complete graph $K_n$ with $n \ge 2$ and all weights 1. How large is a smallest vertex cover? What does this say about a proof that compares a cover with the program?
:::

::: exercise exr:lpro-five-sets {level=1}
The elements are $1, \dots, 6$. The sets $\{1,2,3\}$, $\{4,5,6\}$, $\{1,2,4,5\}$ and $\{3,6\}$ cost 3 each, and $\{6\}$ costs 1. Run the greedy algorithm and find the prices. Find a cheapest cover, and prove with a dual solution that it is one.
:::

::: exercise exr:lpro-three-literals {level=1}
All clauses have exactly three literals.

1. Which ratio does the fair coin have?
2. Show that fewer than eight clauses can always be true together. Find eight clauses for which only seven can be true.
:::

::: exercise exr:lpro-steiner-cheaper {level=1}
A star has a center and $n \ge 2$ leaves, and each edge costs 1. The leaves must be connected. Compare a cheapest Steiner tree with a cheapest spanning tree of the leaves in the metric closure, where two leaves have the distance 2.
:::

::: exercise exr:lpro-set-round {level=2}
Let $x$ be an optimal solution of @eq:lpro-set-program, and let each element be in at most $f$ sets. Show that the sets with $x_i \ge \frac1f$ are a cover with a cost of at most $f L$. For which step do you need an optimal solution? Find for each $f \ge 1$ an instance in which this rounding costs exactly $f L$.
:::

::: exercise exr:lpro-set-coins {level=2}
Let $x$ be an optimal solution of @eq:lpro-set-program with $x \le 1$, and let $n \ge 2$ be the number of elements. In one round take each set $S_i$ with the probability $x_i$, independently.

1. Show that an element is not covered in one round with a probability of at most $\frac1e$.
2. Do $t = \lceil \ln n \rceil$ independent rounds, and take all chosen sets. Then for each element that is still not covered add a cheapest set that contains it. Show that the result is a cover with an expected cost of at most $(\lceil \ln n \rceil + 1) L$.
:::

::: exercise exr:lpro-minimal-cover {level=2}
Let $C$ be the cover of @thm:lpro-vertex-cover. Go through its vertices from the last one to the first one, and remove a vertex if the rest is still a cover.

1. Show that the result $C'$ is a cover from which no vertex can be removed, and $w(C') \le 2 \sum_e y_e$.
2. Show with $K_n$ that no factor below 2 is right for all graphs, also after this step.
:::

::: exercise exr:lpro-double-tree {level=2}
Let $R$ be a set of $k \ge 2$ vertices in a connected graph with costs $c \ge 0$. Take a cheapest spanning tree of $R$ in the metric closure and replace its edges by shortest paths. Show that this gives a connected set of edges with at most $2 - \frac2k$ times the cost of a cheapest Steiner tree. Begin with a walk around the Steiner tree that uses each edge twice.
:::

::: exercise exr:lpro-tight-forest {level=2}
Let $k \ge 3$ and $m \ge 3$ be integers. The ends $1, \dots, k$ form a cycle with the cost $2m$ for each edge. A center is joined to each end with the cost $m + 1$. All ends must be connected. Find the result of @alg:lpro-steiner-forest, its dual value and the optimum. What do you conclude about the ratio $2 - \frac2k$?
:::

::: exercise exr:lpro-nonmetric {level=2}
Show that each instance of set cover can be written as a facility location problem that is not metric, with the same optimum. The elements are the clients. Conclude with the limit for set cover in Section 10.9: if P $\neq$ NP and $\varepsilon > 0$, then no polynomial algorithm for all facility location problems has the ratio $(1 - \varepsilon) \ln n$ for $n$ clients.
:::

::: exercise exr:lpro-dicut {level=2}
The arcs of a digraph without loops have weights $w_a \ge 0$. We look for a set $U$ of vertices for which the arcs from $U$ to $V \setminus U$ have the largest total weight. Write a linear program with $x_v$ for each vertex and $z_a$ for each arc. Then put $v$ into $U$ with the probability $\frac14 + \frac{x_v}{2}$, independently. Show that the expected weight is at least $\frac12$ of the value of the program.
:::

::: exercise exr:lpro-deletion {level=2}
A star has the center $s$. One edge goes to $t$ and costs 3, and $q$ other edges cost 1. The only pair is $(s, t)$. What does @alg:lpro-steiner-forest buy and keep, and what is the dual value? Which quotients of cost and dual value are possible without the last step? Which sentence in the proof of @lem:lpro-degrees fails for $F$ in the place of $F'$?
:::

::: exercise exr:lpro-bad-family {level=3}
Let $k \ge 2$ and $0 < \varepsilon \le 1 - \frac1k$. The set $\{i\}$ costs $\frac1i$ for $i = 1, \dots, k$, and the set $\{1, \dots, k\}$ costs $1 + \varepsilon$. Find the greedy cover, the optimum and the value $L$, all with proof. Conclude that $H_k$ in @thm:lpro-greedy-set-cover cannot be replaced by a smaller number.
:::

::: exercise exr:lpro-routing {level=3}
A digraph has $m \ge 2$ arcs. For each of $r$ calls a nonempty list of paths is given. We choose one path for each call, and we want the largest number of chosen paths on an arc to be small.

1. Let $X$ be a sum of independent random variables with values 0 and 1, let $\mathbb{E}[X] \le \mu$ and $0 < \delta \le 1$. Show that $X \ge (1 + \delta) \mu$ has a probability of at most $e^{-\delta^2 \mu / 3}$.
2. Write the linear program, and let $W$ be its value. Choose a path for each call at random. Show for $W \ge 6 \ln m$: with a probability of at least $1 - \frac1m$, no arc has more than $W + \sqrt{6 W \ln m}$ paths.
:::

::: exercise exr:lpro-k-center {level=3 source=gonzalez1985}
Given are $n$ points with distances that satisfy the triangle inequality, and a number $k \le n$. Choose $k$ centers such that the largest distance of a point to its nearest center is minimal.

1. Start with any point as the first center. Again and again take the point that is farthest from all chosen centers as the next one. Show that this has the ratio 2.
2. Show that no polynomial algorithm has a ratio below 2 if P $\neq$ NP. Use the vertices and the edges of a graph as points, and the distances 1 and 2 only.
:::

::: exercise exr:lpro-facility-coins {level=4 source=chudakshmoys2003}
This exercise proves the ratio $1 + \frac2e$ for metric facility location. Let $(x, z)$ and $(\alpha, \beta)$ be optimal solutions of @eq:lpro-facility-program and @eq:lpro-facility-dual. Let $C_j = \sum_i d_{ij} x_{ij}$, and assume $\sum_i x_{ij} = 1$ for each $j$.

1. Show that a place can be split into several places at the same point with the parts of $z_i$, such that $x_{ij} \in \{0, z_i\}$ for all pairs. The value does not change. Show that $x_{ij} > 0$ implies $d_{ij} \le \alpha_j$. Let $N(j)$ be the set of the $i$ with $x_{ij} > 0$.
2. Choose *leaders*: take the client $j$ with the smallest $\alpha_j + C_j$, delete all clients $j'$ with $N(j') \cap N(j) \neq \emptyset$, and repeat. Open exactly one place in $N(j)$ for each leader $j$, the place $i$ with the probability $x_{ij}$. Open each place outside of these sets with the probability $z_i$. All these choices are independent. What is the expected opening cost?
3. Let $k$ be a client. Show that no place of $N(k)$ is open with a probability of at most $\frac1e$, and that in this case the expected distance of $k$ to an open place is at most $2 \alpha_k + C_k$.
4. Show that the expected distance of $k$ to the nearest open place is at most $C_k + \frac2e \alpha_k$, and add over all clients.
:::

::: exercise exr:lpro-mean-ratios {level=2 compute=true}
Take random families of $2n$ sets on $n$ elements as in Section 10.9. Compute the mean of the greedy cost and of the rounded cost, both divided by $L$, for $n = 5, 10, 20$. Then remove sets that are not needed from both covers, and compare again.
:::

::: exercise exr:lpro-lean-cover {level=2 lean=true}
State and prove in Lean the main step of @thm:lpro-vertex-cover for a finite simple graph. If each vertex of $C$ is paid completely by $y \ge 0$, and no vertex gets more than its weight, then $w(C) \le 2 w(D)$ for each vertex cover $D$.
:::

## Talk about it

- *Teach it.* Draw the ring with the weights 3, 4, 2 and 5 for a friend, and let the roads pay. Ask your friend why no plan can cost less than 5.
- A ratio of 2 sounds bad to a manager. Which numbers from one run would you show, and what do they prove?
- When is it fair to let a coin decide? Would you tell people that a plan comes from a coin?
- Project: Draw a map of the places that you visit in a week, choose three pairs that must be connected, and grow moats by hand. Compare your forest with the best one that you can find.
