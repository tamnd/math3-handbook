---
title: How large is the gap?
---

We have two numbers near each other, $\operatorname{sub} \le \operatorname{opt}$, and a tour that costs at most $\frac32 \operatorname{sub}$. Two questions are open to us. How far can $\operatorname{opt}$ be from $\operatorname{sub}$? And how bad can the tour of the algorithm be? For each question we draw a family of examples.

## Three long paths

Take the prism of @ex:trsp-prism and stretch it. Two triangles are joined by three paths with $k$ edges each. All edges have the length 1. For $k = 1$ this is the prism with 6 vertices, and for $k = 3$ there are 12 vertices, as in @fig:trsp-gap. Try to walk through all vertices of the second one and come back. You will need more than 12 steps.

::: proposition prop:trsp-gap-example (The gap is almost 4/3) {lean="none: Mathlib has no linear programs over graphs; checked by the Go tests for k = 1, 2, 3"}
Let $k \ge 1$. Let $G_k$ be the graph of two triangles $a_1 a_2 a_3$ and $b_1 b_2 b_3$ and three paths $P_i$ from $a_i$ to $b_i$ with $k$ edges each, without other common vertices. Let $c(uv)$ be the smallest number of edges on a path from $u$ to $v$ in $G_k$. Then the $n = 3k + 3$ vertices have
$$ \operatorname{sub} = 3k + 3 \qquad \text{and} \qquad \operatorname{opt} = 4k + 2 . $$
So the quotients $\operatorname{opt} / \operatorname{sub}$ tend to $\frac43$ for $k \to \infty$.
:::

::: proof
We show two bounds for each of the two values. *The relaxation is at least $3k + 3$.* Each pair costs at least 1, and $x(E) = n$ for each solution. So $cx \ge n = 3k + 3$.

*The relaxation is at most $3k + 3$.* Let $x_e = 1$ on the $3k$ edges of the paths, $x_e = \frac12$ on the six edges of the triangles, and 0 elsewhere. The cost is $3k + 3$. The degrees are 2: a vertex inside a path has $1 + 1$, and an end of a path has $1 + \frac12 + \frac12$. Let $\emptyset \neq U \subsetneq V$. If $\delta(U)$ contains two edges of paths, then $x(\delta(U)) \ge 2$.

Suppose that $\delta(U)$ contains exactly one edge of a path, say of $P_1$. Then $a_1$ and $b_1$ are on different sides, while $a_2, b_2$ are on one side and $a_3, b_3$ are on one side. So the three $a_i$ or the three $b_i$ are not all on one side. This triangle has two edges in the cut, with the sum 1. Together with the edge of the path this gives at least 2.

Suppose that $\delta(U)$ contains no edge of a path. Then each path lies on one side. Both sides are nonempty, so in each triangle two edges are in the cut. The sum is $1 + 1 = 2$. So $x$ is a solution of @eq:trsp-subtour.

*A tour with $4k + 2$.* Remove one edge $f$ of $P_3$, so that it falls into a piece at $a_3$ and a piece at $b_3$. Walk from $a_1$ along $P_1$ to $b_1$ and to $b_3$. Go along the piece at $b_3$ and back, to $b_2$, and along $P_2$ to $a_2$ and to $a_3$. Go along the piece at $a_3$ and back, and then to $a_1$. This uses $2k + 2(k - 1) + 4 = 4k + 2$ steps and visits all vertices. By @prop:gopt-metric-closure there is a tour of at most this cost.

*No tour is shorter.* By the same proposition a best tour gives a closed walk $W$ in $G_k$ through all vertices with $\operatorname{opt}$ steps. Let $m_e$ be the number of times that $W$ uses the edge $e$, and take $m_e$ copies of each edge. This multigraph $H$ is connected, contains all vertices, and has even degrees. If some $m_e \ge 3$, take two copies away. Then $H$ is still connected and even, and it became smaller. So we may assume that all $m_e$ are 0, 1 or 2. We show that $H$ has at least $4k + 2$ edges.

An inner vertex of a path has only two neighbors, so the numbers $m_e$ of its two edges have an even sum. So all $m_e$ on one path are odd or all are even. Call the path *odd* or *even*. One edge from each path gives together a cut of $G_k$, and $H$ has an even number of edges in each cut. So the number of odd paths is 0 or 2. An odd path costs $k$. An even path has $m_e \in \{0, 2\}$. At most one of its edges has $m_e = 0$, since otherwise the vertices between two such edges are cut off. So an even path costs at least $2k - 2$, and $2k$ if it has no edge with $m_e = 0$.

*Case 1: two odd paths,* say $P_1$ and $P_2$. In the triangle of the $a_i$, the vertex $a_1$ gets 1 edge from its path, so it has an odd number of triangle edges in $H$, at least one. The same is true for $a_2$, for $b_1$ and for $b_2$. If $P_3$ has no edge with $m_e = 0$, then $H$ has at least $2k + 2k + 1 + 1 = 4k + 2$ edges. If $P_3$ has such an edge, then $a_3$ and its piece of $P_3$ are connected with the rest only through the triangle. So $a_3$ has at least one triangle edge, and an even number of them, so at least two. The triangle degrees have the sum of at least $1 + 1 + 2 = 4$, so there are at least two triangle edges at the $a_i$, and also at the $b_i$. The sum is at least $2k + (2k - 2) + 4 = 4k + 2$.

*Case 2: all paths are even.* Let $z$ be the number of paths that have an edge with $m_e = 0$. For $z = 3$ these edges form a cut without edges of $H$, which is impossible. For $z = 0$ the sum is at least $6k \ge 4k + 2$. For $z = 1$ or $z = 2$, a path with such an edge needs triangle edges at both ends. All triangle degrees are even here, so each triangle has at least two edges in $H$. The sum is at least $6k - 2z + 4 \ge 6k \ge 4k + 2$.
:::

::: figure fig:trsp-gap {fig=c7-trsp-gap width=0.95}
The graph $G_3$ with 12 vertices. (a) The solution of the relaxation: 1 on the thick edges of the paths and $\frac12$ on the dashed edges of the triangles. The value is 12. (b) A shortest closed walk through all vertices with 14 steps. The pairs of parallel lines are edges that it uses twice. One edge of the middle path is not used.
:::

For $k = 1$ both values are 6: the prism has a tour in its graph. For $k = 2$ they are 9 and 10, and for $k = 3$ they are 12 and 14, with the quotient $\frac76$. The programs of the tests find the same values. The algorithm of Section 12.3 returns the lengths 7, 11 and 15 for these three graphs.

## The conjecture

So the integrality gap of the subtour relaxation is at least $\frac43$, and by @thm:trsp-milestone it is at most $\frac32$. Where is it? The *4/3 conjecture* says that it is $\frac43$. On December 27, 2026 it was open in the refereed literature. The best upper bound is only a tiny number below $\frac32$ (Section 12.9).

Some cases are known. For graphs with unit lengths in which each vertex has three edges and no edge is a bridge, there is a tour of at most $\frac43 n$ steps [@boydsitters2014; @momkesvensson2016]. You prove this in @exr:trsp-cubic. The conjecture is also true if some best solution of the relaxation has at most $n + 6$ entries that are not 0 [@villa2026]. For the graph $G_k$ the solution $x$ has $3k + 6 = n + 3$ such entries, so this case contains our example.

## The algorithm at its worst

In the three graphs above the answer of the algorithm is only one step longer than the best tour. Can it be as bad as $\frac32$? For this, the tree must be almost as expensive as a tour, and the matching must cost almost half a tour. The next instance does both. It is a road with trees on both sides, and $v_0, v_1, v_2, \dots$ are the trees, in turns on the left and on the right.

::: proposition prop:trsp-tight (The ratio 3/2 is reached in the limit) {lean="none: the statement is about an algorithm; checked by the Go tests for k from 2 to 12"}
Let $k \ge 2$, let $V = \{v_0, v_1, \dots, v_{2k}\}$, and let $c(v_i v_j) = \lceil \lvert i - j \rvert / 2 \rceil$.

1. These costs satisfy the triangle inequality, and $\operatorname{opt} = 2k + 1$. @alg:trsp-christofides can return a tour of cost $3k$, if it breaks a tie in step 1 in a bad way.
2. Let $0 < \varepsilon \le 1$, and add $\varepsilon$ to the cost of each pair with $\lvert i - j \rvert \ge 2$. The triangle inequality still holds, the algorithm returns a tour of cost $3k + \varepsilon$ in every run, and $\operatorname{opt} \le 2k + 1 + (2k - 1) \varepsilon$.
:::

::: proof
*The triangle inequality.* For whole numbers $a, b \ge 0$ we have $\lceil \frac{a + b}{2} \rceil \le \lceil \frac a2 \rceil + \lceil \frac b2 \rceil$. Let three vertices be given. The largest difference of their numbers is the sum of the two others. So the largest of the three costs is at most the sum of the two others, and this is the only inequality to check. With the $\varepsilon$, the left side grows by $\varepsilon$ if $a + b \ge 2$. If $a \ge 2$ or $b \ge 2$, the right side grows by at least $\varepsilon$ too. If $a = b = 1$, the inequality is $1 + \varepsilon \le 2$.

*The optimum.* The tour $v_0, v_2, v_4, \dots, v_{2k}, v_{2k-1}, v_{2k-3}, \dots, v_1$ goes over the even numbers and comes back over the odd ones. Its steps have the differences 2 and 1, so each of the $2k + 1$ steps costs 1. No step of a tour costs less. With the $\varepsilon$, this tour has two steps with the difference 1, from $v_{2k}$ to $v_{2k-1}$ and from $v_1$ to $v_0$. The other $2k - 1$ steps cost $1 + \varepsilon$.

*The algorithm.* A spanning tree has $2k$ edges and costs at least $2k$. The zigzag path $v_0, v_1, \dots, v_{2k}$ has this cost. With the $\varepsilon$ it is the only cheapest tree, since all other pairs cost at least $1 + \varepsilon$. Its vertices of odd degree are $v_0$ and $v_{2k}$. The matching has the one edge $v_0 v_{2k}$ of cost $k$, or $k + \varepsilon$. The path and this edge form one cycle through all vertices. So the Euler circuit is a tour already, and the shortcuts change nothing. The tour costs $3k$, or $3k + \varepsilon$.
:::

For $k = 4$ the optimum is 9 and the answer is 12. The quotient $3k / (2k + 1)$ tends to $\frac32$. Compare this with the bound of @thm:trsp-christofides for $n = 2k + 1$:
$$ \Bigl( \frac32 - \frac{1}{2k + 1} \Bigr)(2k + 1) = 3k + \frac12 . $$
So the promise is only half a unit too high for these $n$. No better analysis can give this algorithm a ratio below $\frac32$. A better ratio needs another algorithm.

In this family $\operatorname{sub} = \operatorname{opt}$, because each solution of the relaxation costs at least $n$. So the bound is perfect here, and the algorithm is bad. In the family $G_k$ it is the other way around: the tours are good, and the bound is weak.

::: pitfall pit:trsp-worst-case (A worst case is not a usual case)
The strip was built against the algorithm. For the 40 random points of Section 12.9 the tour is 8 percent longer than $\operatorname{sub}$, and small changes as in Section 12.3 make it better. A ratio is a promise for the worst input. It does not tell you what you will see on Monday morning.
:::

::: check chk:trsp-gap
1. Draw a closed walk with 10 steps through the 9 vertices of $G_2$.
2. Why has a connected graph in which all degrees are even an even number of edges in each cut?
3. For $k = 2$, write the five costs of the zigzag path with its matching edge, and the five costs of the best tour.
4. For which $k$ is $\operatorname{opt}/\operatorname{sub} \ge 1.3$ in the family $G_k$?
:::
