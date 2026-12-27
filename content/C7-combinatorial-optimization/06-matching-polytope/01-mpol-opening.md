---
title: Halves on two triangles
---

Take the six players once more. The graph has the triangles $abc$ and $def$ and the edges $ad$, $be$, $cf$. Before you read on, write down all its perfect matchings, and find the cheapest one if an edge in a triangle costs 1 and an edge between the triangles costs 10.

A perfect matching contains at least one edge between the triangles. If it contains $ad$, then $b$ is joined to $c$ or to $e$. In the first case $e$ goes with $f$, in the second case $c$ goes with $f$. So there are four perfect matchings:
$$ \{ad, be, cf\}, \qquad \{ad, bc, ef\}, \qquad \{be, ac, df\}, \qquad \{cf, ab, de\} . $$
The first one costs 30, the three others cost 12. In Chapter 5 the same numbers belonged to six villages in two valleys.

## The equations are not enough

Now let a linear program choose. It has an unknown $x_e \ge 0$ for each of the nine edges, and the equation $x(\delta(v)) = 1$ for each vertex $v$. The point $h$ with $h_e = \frac12$ on the six edges of the triangles and $h_e = 0$ on the other three edges satisfies all this. It costs 3.

What do the equations allow? There are six equations for nine unknowns. Choose $p = x_{ad}$, $q = x_{be}$ and $r = x_{cf}$ freely. The equations at $a$, $b$, $c$ say
$$ x_{ab} + x_{ac} = 1 - p, \qquad x_{ab} + x_{bc} = 1 - q, \qquad x_{ac} + x_{bc} = 1 - r . $$
Add the first two and subtract the third. This gives $x_{ab} = \frac12 (1 - p - q + r)$, and in the same way we get $x_{ac}$ and $x_{bc}$. The triangle $def$ has the same three equations, so $x_{de} = x_{ab}$, $x_{df} = x_{ac}$ and $x_{ef} = x_{bc}$. The nine conditions $x_e \ge 0$ become six conditions for three numbers:
$$ p, q, r \ge 0, \qquad p + q \le 1 + r, \qquad p + r \le 1 + q, \qquad q + r \le 1 + p . $$ {#eq:mpol-double-pyramid}

These six planes bound a double pyramid. Its corners $(p, q, r)$ are
$$ (1, 1, 1), \qquad (1, 0, 0), \qquad (0, 1, 0), \qquad (0, 0, 1), \qquad (0, 0, 0) . $$
Four of them are the four perfect matchings, in the order of the list above. The fifth corner is $h$. It is not a mixture of the others, since a corner is never a mixture of other points.

## One cut removes the corner

A single inequality separates $h$ from the matchings. Let $U = \{a, b, c\}$. The cut $\delta(U)$ consists of $ad$, $be$ and $cf$. Each perfect matching has an edge in it, because $U$ has an odd number of vertices. So each perfect matching satisfies
$$ x(\delta(U)) = p + q + r \ge 1 . $$
But $h(\delta(U)) = 0$. The plane $p + q + r = 1$ goes through the corners $(1, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$. It cuts the double pyramid into two pyramids, and it removes the one with the corner $h$. What remains is the pyramid with the four matchings as corners. So for this graph the new system describes the perfect matchings, and nothing else is missing.

With the new inequality the best cost is 12. In fact the cost of $x$ is $10(p + q + r)$ plus the values on the six other edges. These have the sum $3 - (p + q + r)$, since all nine values together have half of the sum of the six equations. So the cost is $3 + 9(p + q + r) \ge 12$.

## The polytope and the system

The rest of the chapter does for all graphs what we did here for one.

::: definition def:mpol-perfect (Perfect matching polytope) {lean="none: Mathlib has perfect matchings of simple graphs, but not the hull of their incidence vectors"}
Let $G = (V, E)$ be a graph. The **perfect matching polytope** of $G$ is the convex hull of the incidence vectors of the perfect matchings of $G$ in $\mathbb{R}^E$. We write $\operatorname{PM}(G)$ for it.
:::

It is the polytope of a problem in the sense of @def:pldy-polytope-of-problem. So a cheapest perfect matching has the cost $\min \{cx : x \in \operatorname{PM}(G)\}$, and the corners of the polytope are the vectors $\chi^M$ of the perfect matchings $M$ (@prop:pldy-linear-over-hull). If $G$ has no perfect matching, the polytope is empty. In this chapter a graph may have parallel edges, but no loops: a loop is in no matching.

A set $U \subseteq V$ is *odd* if it has an odd number of vertices. Each perfect matching gives a solution of the system
$$ x_e \ge 0 \ (e \in E), \qquad x(\delta(v)) = 1 \ (v \in V), \qquad x(\delta(U)) \ge 1 \ (U \subseteq V \text{ odd}) . $$ {#eq:mpol-system}
The third part has one inequality for each [[odd-cut|odd cut]] $\delta(U)$. We call it the *odd cut inequality* of $U$.

Some of the inequalities say nothing new:

- If $U = \{v\}$, the inequality follows from the equation of $v$.
- If $n$ is even, then $U$ and $V \setminus U$ are both odd and have the same cut. So for $n = 4$ each odd cut is the star of one vertex, and there is nothing new.
- If $n$ is odd, then $U = V$ is odd and has the empty cut. The inequality says $0 \ge 1$. So the system has no solution, and this is right: the graph has no perfect matching.

::: example ex:mpol-k4 (Four vertices)
The complete graph $K_4$ on 1, 2, 3, 4 has three perfect matchings, $\{12, 34\}$, $\{13, 24\}$ and $\{14, 23\}$. The three points $\chi^M$ do not lie on a line. So $\operatorname{PM}(K_4)$ is a triangle in the space $\mathbb{R}^6$, which @ex:pldy-k4 found too. Subtract the equations at 3 and 4 from those at 1 and 2. This gives $2 x_{12} = 2 x_{34}$. In the same way $x_{13} = x_{24}$ and $x_{14} = x_{23}$. With $x \ge 0$ and the equation $x_{12} + x_{13} + x_{14} = 1$ this is the triangle, without any help of an odd cut.
:::

::: pitfall pit:mpol-convex (A mixture is not a choice)
The point $h$ gives each player one partner "on average". It is still no plan for the evening, and it is no lottery either. A lottery that draws one perfect matching has for each edge $e$ a probability $x_e$, and this $x$ lies in $\operatorname{PM}(G)$. No lottery has the probabilities $h$. In each evening some pair crosses between the towns, so the three crossing pairs have at least the sum 1 of probabilities.
:::

::: check chk:mpol-opening
1. Find the point of the double pyramid with $p = q = r = \frac13$. What are the other six values? Is it a mixture of the four matchings?
2. The edges in the triangles cost 1 and the edges between them cost 0. What is the smallest cost of the equations with $x \ge 0$, and of the perfect matchings?
3. Join two triangles by one edge only. What does the odd cut inequality say about this edge?
4. A graph has the vertices $a, b, c, d, e, f, g$ and some edges. Why has the system @eq:mpol-system no solution?
:::
