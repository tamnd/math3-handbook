---
title: All matchings
---

A triangle has four matchings: the empty set and its three single edges. With the coordinates $x_1, x_2, x_3$ for the edges, they are the points 0, $(1, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$. The conditions at the vertices are $x_i + x_j \le 1$ for each pair. Which corner do these conditions add?

Set all three to equality. This gives $(\frac12, \frac12, \frac12)$. The left part of @fig:mpol-triangle shows the polytope with this fifth corner. The inequality $x_1 + x_2 + x_3 \le 1$ says that a triangle has at most one edge of a matching. It cuts the fifth corner off, and the rest is the matching polytope.

::: figure fig:mpol-triangle {fig=c7-mpol-triangle width=0.95}
Left: the points $x \ge 0$ with $x_i + x_j \le 1$ for a triangle. The corner with the three halves is a filled square. Right: the plane $x_1 + x_2 + x_3 = 1$, shaded, has cut this corner off. What remains is the hull of the four matchings.
:::

## Blossom inequalities

Let $U$ be a set with an odd number of vertices. A matching has at most $(\lvert U \rvert - 1)/2$ edges with both ends in $U$. So each matching satisfies
$$ x(E[U]) \le \frac{\lvert U \rvert - 1}{2} \qquad \text{for each odd set } U \subseteq V . $$ {#eq:mpol-blossom}
This is the **blossom inequality** of $U$. For a set with one vertex it says $0 \le 0$. Half of the sum of the inequalities $x(\delta(v)) \le 1$ over $U$ gives only $x(E[U]) \le \lvert U \rvert / 2$. For an even set this is already the best bound. For an odd set the blossom inequality rounds the right side down. Chapter 7 makes a method of this step.

::: theorem thm:mpol-matching-polytope (Edmonds: the matching polytope) {lean="none: Mathlib has no polytopes of matchings in general graphs"}
Let $G = (V, E)$ be a graph without loops. Then $\operatorname{M}(G)$ is the set of all $x \in \mathbb{R}^E$ with
$$ x \ge 0, \qquad x(\delta(v)) \le 1 \ (v \in V), \qquad x(E[U]) \le \tfrac12 (\lvert U \rvert - 1) \ (U \subseteq V \text{ odd}) . $$ {#eq:mpol-matching-system}
:::

The idea is to give each free vertex a partner. Take a second copy of the graph, and join each vertex to its copy. A matching of $G$, the same matching in the copy and the edges between the free vertices and their copies form a perfect matching of the large graph.

::: figure fig:mpol-two-copies {fig=c7-mpol-two-copies width=0.8}
Two copies of a graph with five vertices, and a dashed edge between each vertex and its copy. The thick edges are a matching of the graph, its copy, and the edge between the two copies of the free vertex. They form a perfect matching.
:::

::: proof
Each matching satisfies the system, and so does each mixture of matchings. Now let $x$ satisfy the system. Let $\widehat G$ consist of $G$, a copy $G'$ with a vertex $v'$ for each $v$ and an edge $e'$ for each $e$, and the edges $vv'$ for all $v \in V$. Put
$$ \widehat x_e = \widehat x_{e'} = x_e, \qquad \widehat x_{vv'} = 1 - x(\delta(v)) . $$
No value is negative, and the sum at each vertex of $\widehat G$ is 1. We check the odd cuts. An odd set of $\widehat G$ has the form $W = A \cup B'$ with $A, B \subseteq V$, where $\lvert A \rvert + \lvert B \rvert$ is odd. The edge $vv'$ is in its cut if $v$ is in exactly one of $A$ and $B$. So
$$ \widehat x(\delta(W)) = x(\delta(A)) + x(\delta(B)) + \sum_{v \in A \mathbin{\triangle} B} \bigl( 1 - x(\delta(v)) \bigr) . $$ {#eq:mpol-two-cuts}
One of the sets $A \setminus B$ and $B \setminus A$ is odd, since their sizes have an odd sum. Call it $C$. Each edge in $\delta(C)$ is in $\delta(A)$ or in $\delta(B)$. To see this, let $C = A \setminus B$, and let $pq$ be an edge with $p \in C$ and $q \notin C$. If $q \notin A$, the edge is in $\delta(A)$. If $q \in A$, then $q \in B$ and $p \notin B$, so the edge is in $\delta(B)$. The other case is the same with $A$ and $B$ exchanged. In @eq:mpol-two-cuts we keep only the terms of $C$ in the sum. This gives
$$ \widehat x(\delta(W)) \ge x(\delta(C)) + \lvert C \rvert - \sum_{v \in C} x(\delta(v)) = \lvert C \rvert - 2 x(E[C]) \ge 1 . $$
Here the sum over $C$ counts each edge inside $C$ twice and each edge of $\delta(C)$ once, and the last step is the blossom inequality of $C$.

So $\widehat x$ satisfies the system of @thm:mpol-edmonds for $\widehat G$, and it is a mixture of perfect matchings of $\widehat G$. The edges of a perfect matching of $\widehat G$ that lie in $G$ form a matching of $G$. So $x$ is a mixture of matchings of $G$.
:::

For a triangle the graph $\widehat G$ is the prism of @sec:mpol-opening. The point with the three halves becomes the point $h$, and the blossom inequality of the triangle becomes the cut between the two triangles.

## Whole numbers in the dual

By the theorem the largest weight of a matching is the optimum of a linear program. Its dual has a number $y_v \ge 0$ for each vertex and a number $z_U \ge 0$ for each odd set with $\lvert U \rvert \ge 3$. It is the minimum of
$$ \sum_{v \in V} y_v + \sum_U \frac{\lvert U \rvert - 1}{2}\, z_U \quad \text{subject to} \quad y_u + y_v + \sum_{U \ni u, v} z_U \ge w_e \ \text{ for each edge } e = uv . $$ {#eq:mpol-matching-dual}
@cor:wmat-max-weight has found an optimal solution for integer weights in which each $y_v$ is a multiple of $\frac12$. We can do better.

::: theorem thm:mpol-cunningham-marsh (Cunningham and Marsh) {lean="none: Mathlib has no totally dual integral systems"}
Let $G$ be a graph without loops. The system @eq:mpol-matching-system is totally dual integral: for each integer row $w$ the program @eq:mpol-matching-dual has an optimal solution in integers.
:::

::: proof
Let $\nu(w)$ be the largest weight of a matching. The minimum in @eq:mpol-matching-dual is at least $\nu(w)$ by weak duality. So we need an integer solution with the value $\nu(w)$. Suppose that some pair $(G, w)$ has none, and take one with the smallest $\lvert V \rvert + \lvert E \rvert + \sum_e \lvert w_e \rvert$. An edge with $w_e \le 0$ does not change $\nu(w)$, and its constraint always holds. So $w_e \ge 1$ for each edge. Also $G$ is connected and has an edge.

*Case 1: some vertex $v$ is covered by each heaviest matching.* Lower the weight of each edge at $v$ by 1, and call the result $w'$. The heaviest matchings lose exactly 1, and all others had at most $\nu(w) - 1$ before. So $\nu(w') = \nu(w) - 1$. The pair $(G, w')$ is smaller, and it has an integer solution with the value $\nu(w')$. Add 1 to $y_v$. This is an integer solution for $w$ with the value $\nu(w)$, a contradiction.

*Case 2: for each vertex some heaviest matching does not cover it.* Now let $w'_e = w_e - 1 \ge 0$ for *all* edges. Among all matchings with the largest weight $w'(M)$, consider those with the largest number of edges, and call them *good*. A good matching $M$ satisfies, for each matching $N$ with $\lvert N \rvert \le \lvert M \rvert$,
$$ w(N) = w'(N) + \lvert N \rvert \le w'(M) + \lvert M \rvert = w(M) . $$ {#eq:mpol-good}
It is not perfect: otherwise @eq:mpol-good is strict for each $N$ that is not perfect, and each heaviest matching would be perfect, against the assumption of Case 2.

Suppose that some good $M$ leaves exactly one vertex free. Then $n$ is odd, no matching has more than $\lvert M \rvert = (n-1)/2$ edges, and @eq:mpol-good gives $\nu(w) = \nu(w') + (n-1)/2$. Take an integer solution for $w'$ and add 1 to $z_V$. Again we have an integer solution for $w$ with the value $\nu(w)$.

So each good matching leaves at least two vertices free. Choose a good $M$ and two free vertices $u, v$ with the smallest possible distance in $G$. The distance is at least 2. For an edge $uv$ could be added to $M$; the weight $w'$ would not fall, and there would be one more edge. Let $t$ be an inner vertex of a shortest path from $u$ to $v$. It is nearer to $u$ and to $v$ than these are to each other, so $M$ covers $t$. By assumption some heaviest matching $N$ for $w$ does not cover $t$.

Let $P$ be the component of $t$ in the graph with the edge set $M \mathbin{\triangle} N$. It is a path that begins at $t$ with an edge of $M$, and its edges are in $M$ and in $N$ in turn. Let $M_P$ and $N_P$ be the edges of $P$ in $M$ and in $N$. If we exchange the two sets on $P$ in both matchings, $N$ cannot get heavier for $w$, and $M$ cannot get heavier for $w'$:
$$ w(M_P) \le w(N_P), \qquad w'(N_P) \le w'(M_P) . $$
Add the two lines. Since $w = w' + 1$ on each edge, this gives $\lvert M_P \rvert \le \lvert N_P \rvert$. But $P$ begins with an edge of $M$, so $\lvert M_P \rvert \ge \lvert N_P \rvert$. Hence the numbers are equal, and then the first line says $w'(M_P) \le w'(N_P)$, so these are equal too. So the matching $M' = M \mathbin{\triangle} P$ is good. It leaves $t$ free. The vertices $u$ and $v$ are free in $M$, so each of them can only be an end of $P$. The path has one end besides $t$, so $M'$ also leaves $u$ or $v$ free. This pair is nearer than $u, v$, a contradiction.
:::

By @thm:pldy-tdi a totally dual integral system with an integer right side has only integer corners. So this proof gives @thm:mpol-matching-polytope a second time, without the two copies.

::: pitfall pit:mpol-which-system (The theorem is about one form)
A different system for the same polytope can lack this property. For *perfect* matchings with the odd cuts of @eq:mpol-system integer costs can force halves in the dual. For the players the three edges of a triangle are all tight in an optimal dual solution, so each vertex has the number $\frac12$. Also not each optimal solution of @eq:mpol-matching-dual is an integer one. For a single edge with the weight 1 the algorithm of @cor:wmat-max-weight ends with $y = (\frac12, \frac12)$. The solutions $(1, 0)$ and $(0, 1)$ are optimal too.
:::

## The formula of Tutte and Berge

Give all edges the weight 1. Then $\nu(w)$ is the largest size $\nu(G)$ of a matching. What does an integer solution look like? Let $A$ be the set of the vertices with $y_v \ge 1$, and let $\mathcal{U}$ be the family of the sets with $z_U \ge 1$. Each edge without an end in $A$ lies inside a set of $\mathcal{U}$. The value is
$$ \nu(G) \ge \lvert A \rvert + \sum_{U \in \mathcal{U}} \Bigl\lfloor \frac{\lvert U \rvert}{2} \Bigr\rfloor . $$ {#eq:mpol-berge-dual}
Now replace two sets $X, Y$ of the family with a common vertex by their union, as often as possible. The union has at most $\lvert X \rvert + \lvert Y \rvert - 1$ vertices, and for all integers $a, b$
$$ \Bigl\lfloor \frac{a + b - 1}{2} \Bigr\rfloor \le \Bigl\lfloor \frac a2 \Bigr\rfloor + \Bigl\lfloor \frac b2 \Bigr\rfloor . $$
So the sum does not grow. In the end the sets have no common vertices, and each component $K$ of $G - A$ with an edge lies inside one of them. So the sum is at least $\sum_K \lfloor \lvert K \rvert / 2 \rfloor$ over all components of $G - A$. Let $\operatorname{odd}(G - A)$ be the number of the components with an odd number of vertices. Then
$$ \nu(G) \ge \lvert A \rvert + \sum_K \Bigl\lfloor \frac{\lvert K \rvert}{2} \Bigr\rfloor = \frac{n + \lvert A \rvert - \operatorname{odd}(G - A)}{2} . $$
On the other hand, a matching has at most $\lvert A \rvert$ edges with an end in $A$ and at most $\lfloor \lvert K \rvert / 2 \rfloor$ edges in $K$. So the right side is also an upper bound, for each set $A$. This is the Tutte-Berge formula (@thm:gmat-tutte-berge). In D3 the set comes from the structure of the graph. Here it comes from the vertices with $y_v \ge 1$.

::: check chk:mpol-matching
1. Write the blossom inequality of a triangle with a fourth vertex that hangs on one of its vertices. Take $U$ as the triangle.
2. A cycle with five vertices has the weight 1 on each edge. Find an integer optimal solution of the dual.
3. In the proof with the two copies, take $A = B$. Is $A \cup B'$ an odd set?
4. Two triangles share one vertex. Find an integer optimal dual solution for the weights 1, and the set $A$.
:::
