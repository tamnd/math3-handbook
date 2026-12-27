---
title: Exercises
---

::: exercise exr:trsp-neighbor {level=1}
Use the table of distances in Section 12.1 and the rule of the nearest neighbor.

1. Start in F and take always the nearest new town. In a tie take the first one in the alphabet. Which tour do you get, and how long is it?
2. Start in H. Compare the result with the best tours of Section 12.1.
:::

::: exercise exr:trsp-walk {level=1}
A closed walk on the map visits the towns A, C, F, G, D, E, B, H, B, A.

1. How long is it on the roads?
2. Which tour do the shortcuts give, and how long is it?
3. Start the same closed walk at the second visit of B and take the shortcuts again.
:::

::: exercise exr:trsp-one-tree-bound {level=1}
Find a cheapest one-tree of the eight towns with the special town D, without prices. What are the bound and the degrees? For which towns would you raise the price?
:::

::: exercise exr:trsp-two-triangles {level=1}
Six towns form two groups of three. The cost inside a group is 1, and between the groups it is 10. Find a vector with nonnegative whole entries that satisfies all degree equations and has the smallest cost. Find the best tour. Which cut inequality is violated by your vector?
:::

::: exercise exr:trsp-crossing {level=2}
The towns are points of the plane that do not all lie on one line, and the costs are the straight distances.

1. Two edges $ab$ and $cd$ of a tour have no common end, and the segments $ab$ and $cd$ meet in a point. The four points are not all on one line. Show that the tour is not a shortest one.
2. Show that the same is true if the four points are on one line. *Hint:* Then some town lies inside the segment of another edge. Where are its two neighbors in the tour?
3. Now all towns lie on one line. Give a shortest tour with two segments that overlap and have no common end.
:::

::: exercise exr:trsp-double-tight {level=2}
Let $n \ge 6$. The town 0 is the hub, and the towns $1, \dots, n - 1$ lie on a circle around it. The cost is 1 between the hub and each other town and between two neighbors on the circle, and it is 2 for all other pairs. Show that the method of @thm:trsp-double-tree can return a tour of cost $2n - 2$, while $\operatorname{opt} = n$.
:::

::: exercise exr:trsp-upper-bound {level=2}
Let $n \ge 3$, and let $x$ be a solution of the subtour relaxation. Show that $x_e \le 1$ for each edge $e$. Then let $n = 5$. Show that the degree equations and $0 \le x_e \le 1$ imply all cut inequalities.
:::

::: exercise exr:trsp-half-matching {level=2}
Let $S$ be a set with an even number of vertices of a metric instance, and let $M$ be a cheapest perfect matching on $S$.

1. Show that $c(M) \le \frac12 \operatorname{sub}$, for every such set and not only for the odd vertices of a tree.
2. Give an instance for each even $n \ge 4$ in which $c(M) = \frac12 \operatorname{opt}$.
3. Show with four vertices that part 1 can fail without the triangle inequality.
:::

::: exercise exr:trsp-prices {level=2}
Let $c$ be any symmetric costs, let $p$ be prices, and let $c^p(uv) = c(uv) + p_u + p_v$.

1. Show that $c$ and $c^p$ have the same best tours.
2. Show that for some $p$ the costs $c^p$ satisfy the triangle inequality and are nonnegative.
3. By part 2 we can make each instance metric. Why does this not contradict @prop:trsp-no-ratio?
:::

::: exercise exr:trsp-five {level=2}
Let $x$ be a corner of the subtour polytope for $n = 5$. Show that $x$ is the incidence vector of a tour. So $\operatorname{sub} = \operatorname{opt}$ for five vertices. *Hint:* Use @exr:trsp-upper-bound, and look at the graph of the edges with $0 < x_e < 1$.
:::

::: exercise exr:trsp-bottleneck {level=2}
Now the goal is a tour whose *most expensive edge* is as cheap as possible. The costs satisfy the triangle inequality.

1. Find such a tour for the eight towns, with a proof.
2. Show that no polynomial algorithm for this problem has a ratio below 2 if P $\neq$ NP.
3. Let $T$ be a tree with at least two vertices, and let $uv$ be an edge of $T$. Show that there is a path from $u$ to $v$ through all vertices of $T$ in which each step goes over at most three edges of $T$. Conclude that there is an algorithm with the ratio 3.
:::

::: exercise exr:trsp-insertion {level=2 source=rosenkrantzstearnslewis1977}
Show that the tour of nearest insertion costs at most $2 c(T)$, where $T$ is a cheapest spanning tree. So the rule has the ratio 2. *Hint:* Compare the towns that the rule takes with the steps of the algorithm of Prim.
:::

::: exercise exr:trsp-comb {level=3}
A *comb* has a set $H \subset V$, the handle, and an odd number $s \ge 3$ of disjoint sets $T_1, \dots, T_s \subset V$, the teeth. Each tooth has vertices inside $H$ and vertices outside $H$.

1. Show that each tour satisfies the comb inequality
$$ x(\delta(H)) + \sum_{i=1}^{s} x(\delta(T_i)) \ \ge \ 3s + 1 . $$
2. Find a comb in the graph $G_k$ of @prop:trsp-gap-example whose inequality is violated by the solution $x$ of the relaxation.
:::

::: exercise exr:trsp-one-end {level=3 source=hoogeveen1991}
Look for a cheap path through all vertices of a metric instance.

1. Only the start $s$ is given, and the end is free. Change the algorithm of @thm:trsp-path so that it has the ratio $\frac32$, and prove this. *Hint:* The number of vertices to repair is now odd, and one of them can stay without a partner.
2. No end is given. Find an algorithm with the ratio $\frac32$.
:::

::: exercise exr:trsp-assignment {level=3}
Let $c \ge 0$ be symmetric costs for $n \ge 3$ vertices, and look at cheapest cycle covers as in Section 12.8.

1. Show that some cheapest cycle cover has only cycles with two vertices and cycles with an odd number of vertices.
2. Show that a cheapest cycle cover costs two times the minimum of $cx$ over all $x \ge 0$ with $x(\delta(v)) = 1$ for each vertex $v$.
3. Prove with part 2 that no cover of the eight towns costs less than 36.
4. Give a metric instance in which each cheapest cycle cover has a cycle with three vertices.
:::

::: exercise exr:trsp-cubic {level=4 source=momkesvensson2016}
Let $G$ be a connected simple graph with $n$ vertices in which each vertex has three edges and no edge is a bridge. The cost of two vertices is the smallest number of edges between them. This exercise gives a tour of cost at most $\frac43 n - \frac23$.

1. Let $x_e = \frac13$ for each edge. Show that $x$ is in the perfect matching polytope of $G$. So there is a random perfect matching $M$ that contains each edge with the probability $\frac13$.
2. Let $T$ be a tree of a depth-first search with the root $r$. The other edges are *back edges*, and each one joins a vertex with one of its ancestors. Show that $r$ has one child and two back edges. Show that every other vertex is the upper end of at most one back edge, and that it has exactly one child if it is the upper end of one.
3. Let $u$ be the upper end of a back edge, and let $e_u$ be the edge from $u$ to its child. Let $R$ be the set of all back edges and all these edges $e_u$. Show that $\lvert R \rvert = n + 1$.
4. Remove the edges of $M \cap R$ from $G$, and take each edge of $M \setminus R$ twice. Show that the result is connected and has only even degrees.
5. Compute the expected number of edges, and finish the proof.
:::

::: exercise exr:trsp-random {level=2 compute=true}
Take 60 random points in a square with the side 1000. Compute three lower bounds for the best tour: the cheapest spanning tree, the ascent with one-trees, and the subtour relaxation. Compare them with the tour of @alg:trsp-christofides before and after changes of two pairs. What can you say about the best tour without finding it?
:::

::: exercise exr:trsp-lean-shortcut {level=2 lean=true}
In Lean, define the length of a walk that is given by a list of points in a pseudometric space. Show that a sublist never gives a longer walk. Then conclude the same for closed walks with a fixed start. This is the main step of @lem:trsp-shortcut.
:::

## Talk about it

- *Teach it.* Put eight coins on a table and ask a friend for a short round trip. Then draw disks around the coins and show how short no trip can be.
- A delivery company says that its routes are optimal. What would you ask to see?
- The step from $\frac32$ to $\frac32 - 10^{-36}$ changes no route on earth. Is it an important result? Which arguments do you find on each side?
- Project: Choose ten places in your city and measure the times between them, on foot or by bus. Are the costs symmetric? Do they satisfy the triangle inequality? Find a good round trip and a lower bound for it.
