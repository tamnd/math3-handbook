---
title: Halves
---

A vertex cover of a graph is a set of vertices that contains an end of each edge. Now each vertex $v$ has a weight $w_v \ge 0$, the price of a guard at $v$, and we look for a [[vertex-cover|vertex cover]] with the smallest total weight. The linear program is
$$ \min \sum_{v \in V} w_v x_v \quad \text{subject to} \quad x_u + x_v \ge 1 \ \text{ for each edge } uv, \qquad x \ge 0 . $$ {#eq:lpro-cover-program}
In this section graphs have no loops. This is no loss: a vertex with a loop is in every cover, so we take it first and delete it. Parallel edges give the same inequality twice, and a vertex without edges gets the value 0 or costs nothing.

## A cycle with five vertices

Take the cycle with five vertices and the weights 1. Put $\frac12$ on each vertex. Each edge has the sum 1, and the value is $\frac52$. No solution is cheaper: add the inequalities of the five edges, and each vertex is counted twice, so $2 \sum x_v \ge 5$. A real cover needs three vertices, since two vertices meet at most four edges.

Is $\frac12$ a special property of this cycle? Try to find a graph where a corner of the program has an entry $\frac13$. You will not succeed.

## Every corner is half-integral

::: theorem thm:lpro-half-integral (Halves) {lean="none: Mathlib has no corners of linear programs over graphs; checked by the Go tests"}
Let $G = (V, E)$ be a finite graph without loops, and let $P$ be the set of the solutions of @eq:lpro-cover-program.

1. Each corner of $P$ has only entries from $\{0, \frac12, 1\}$. This property is called **half-integrality**.
2. Let $w \ge 0$. The program has an optimal solution with entries from $\{0, \frac12, 1\}$. For each such solution $x$, the set $S = \{v : x_v \ge \frac12\}$ is a vertex cover with $w(S) \le 2L$, where $L$ is the value of the program.
:::

::: proof
*Large entries.* Let $x \in P$ have an entry $x_v > 1$. Each edge at $v$ has a sum above 1, because the other entry is at least 0. So we can add a small $\varepsilon > 0$ to $x_v$ or subtract it, and we stay in $P$. Then $x$ is the middle of two other points of $P$, and it is no corner.

*Entries between the halves.* Let all entries be at most 1, and let some entry be not in $\{0, \frac12, 1\}$. We push the entries away from $\frac12$ or towards it, all at the same time. Let $z_v = 1$ if $\frac12 < x_v < 1$, let $z_v = -1$ if $0 < x_v < \frac12$, and $z_v = 0$ otherwise. We claim that $x + \varepsilon z$ and $x - \varepsilon z$ are in $P$ for a small $\varepsilon > 0$.

An entry with $z_v \ne 0$ is positive, so it stays positive if $\varepsilon$ is small. An edge with $x_u + x_v > 1$ stays satisfied if $\varepsilon$ is small. Now let $x_u + x_v = 1$. If one of the two entries is in $\{0, \frac12, 1\}$, then the other one is too, and nothing changes. If not, one entry is above $\frac12$ and the other one is below. Then $z_u + z_v = 0$, and the sum stays 1. There are finitely many conditions, so one $\varepsilon$ is good for all of them. Since $z \ne 0$, the point $x$ is the middle of two other points of $P$, and it is no corner.

*The second part.* The set $P$ is not empty, because it contains the vector with all entries 1. It contains no line, because of $x \ge 0$, so it has a corner (@prop:cvxs-pointed). The value is at least 0, so the program has a finite minimum. Then the minimum is attained at a corner (@thm:lpsx-fundamental). If $x_u + x_v \ge 1$, then one of the two entries is at least $\frac12$. So $S$ is a cover. For $v \in S$ we have $1 \le 2 x_v$, hence $w(S) \le \sum_{v \in S} 2 w_v x_v \le 2 L$.
:::

The set $S$ needs only an optimal solution, not a corner. For every optimal $x$ the last two sentences are true. A linear program of this size is solved in polynomial time by the ellipsoid method (Section 2.8), and in practice by the simplex method. So we have an algorithm with the ratio 2 for all weights (@def:gopt-ratio). In Section 1.6 the pairs of guards had this ratio for equal weights only.

For the cycle with five vertices $S$ has all five vertices, and $5 = 2L$. For the complete graph $K_n$ the program has the value $\frac n2$, and each cover needs $n - 1$ vertices (@exr:lpro-complete). So $\operatorname{opt} / L$ comes near to 2, and no proof against $L$ gives a smaller ratio.

::: remark rem:lpro-by-flow (Halves from a minimum cut)
For this program we need no solver. Take two copies $v'$ and $v''$ of each vertex, both with the weight $w_v$, and join $u'$ with $v''$ and $v'$ with $u''$ for each edge $uv$. Find a cheapest vertex cover $C$ of this bipartite graph. This is a minimum cut problem: the arcs from a source to $v'$ and from $v''$ to a sink have the capacity $w_v$, and the arcs between the copies have no limit. Let $x_v$ be half of the number of copies of $v$ in $C$. The edges $u'v''$ and $v'u''$ are both covered, so $x_u + x_v \ge 1$.

This $x$ is optimal. Let $z$ be any solution of @eq:lpro-cover-program. If both copies of $v$ get the number $z_v$, we have a solution of the program for the bipartite graph, with the value $2wz$. By Chapter 7 the program of a bipartite graph has an optimal solution with integers, so $w(C) \le 2wz$, and $wx = \frac12 w(C) \le wz$.
:::

## The ones and the zeros stay

The entries 1 and 0 of a solution with halves are more than a hint. In @fig:lpro-halves the vertex s has the value 1, its neighbors p and q have the value 0, and the cycle a, b, c, d, e has the value $\frac12$ everywhere. The value of the program is $\frac72$. A smallest cover consists of s and three vertices of the cycle. It contains the vertex with 1, and it does not contain the vertices with 0. This is always possible.

::: figure fig:lpro-halves {fig=c7-lpro-halves width=0.95}
(a) An optimal solution of the vertex cover program with the weights 1. The filled vertex s has the value 1, the half-filled vertices have the value $\frac12$, and the empty vertices p and q have the value 0. (b) The part that stays when s, p and q are gone. The three filled vertices and s are a smallest cover of the whole graph.
:::

::: theorem thm:lpro-nemhauser-trotter (Nemhauser and Trotter) {lean="none: Mathlib has no linear programs over graphs; checked by the Go tests"}
Let $w \ge 0$, and let $x$ be an optimal solution of @eq:lpro-cover-program with entries from $\{0, \frac12, 1\}$. Let $V_0$, $V_{1/2}$, $V_1$ be the sets of the vertices with these entries.

1. Some vertex cover of the smallest weight contains all of $V_1$ and nothing of $V_0$.
2. Let $H$ be the graph on $V_{1/2}$ with all edges of $G$ inside this set. If $D$ is a cheapest vertex cover of $H$, then $V_1 \cup D$ is a cheapest vertex cover of $G$. If all weights are 1, then $H$ has at most $2 \operatorname{opt}(H)$ vertices, where $\operatorname{opt}(H)$ is the size of $D$.
:::

::: proof
*Part 1.* Let $C$ be a cheapest vertex cover of $G$, and let $C' = (C \setminus V_0) \cup V_1$. We show first that $C'$ is a cover. If an edge has an end in $V_0$, its other end has the value 1, so it is in $V_1 \subseteq C'$. If an edge has no end in $V_0$, then the end that lies in $C$ is still in $C'$.

Now we compare the weights. Let $A = C \cap V_0$ be the vertices that went out, and $B = V_1 \setminus C$ the vertices that came in. We must show that $w(B) \le w(A)$. Change the solution of the program: let $x'$ be $x$ with $\frac12$ added on $A$ and $\frac12$ subtracted on $B$. So on $A$ and on $B$ the value of $x'$ is $\frac12$. Is $x'$ feasible? Only an edge $uv$ with $u \in B$ can be in danger. Since $u \notin C$, the other end $v$ is in $C$. If $v \in V_0$, then $v \in A$ and $x'_v = \frac12$. If $v \in V_{1/2}$, then $x'_v = \frac12$ too. If $v \in V_1$, then $v \notin B$ and $x'_v = 1$. In all cases $x'_u + x'_v \ge 1$. Since $x$ is optimal, $0 \le wx' - wx = \frac12 w(A) - \frac12 w(B)$. So $w(C') = w(C) - w(A) + w(B) \le w(C)$, and $C'$ is a cheapest cover.

*Part 2.* A vertex of $V_{1/2}$ has no neighbor in $V_0$, because $\frac12 + 0 < 1$. So each edge of $G$ has an end in $V_1$, or it is an edge of $H$, and $V_1 \cup D$ is a cover. The cover $C'$ of part 1 consists of $V_1$ and a cover of $H$. Hence $w(V_1 \cup D) \le w(C')$.

Now let the weights be 1. If the program for $H$ had a solution $z$ with a value below $\frac12 \lvert V_{1/2} \rvert$, we could put $z$ into $x$ on $V_{1/2}$. The edges between $V_{1/2}$ and $V_1$ stay satisfied, and the new solution is cheaper than $x$. This is impossible. So the program for $H$ has the value $\frac12 \lvert V_{1/2} \rvert$, and this is at most $\operatorname{opt}(H)$.
:::

So we may take $V_1$, throw away $V_0$, and work on $H$. The part with halves is the hard core of the problem. In the second part with weights 1, a large core tells us that every cover is large. If we ask for a cover with at most $k$ vertices, then $H$ has at most $2(k - \lvert V_1 \rvert)$ vertices, or the answer is no. The size of $G$ does not matter after this step. With general weights the bound for the number of vertices fails, because many vertices of the weight 0 can be in $H$.

For different optimal solutions the sets $V_0$ and $V_1$ can be different. In a graph with one edge and the weights 1 the solutions $(1, 0)$, $(0, 1)$ and $(\frac12, \frac12)$ are all optimal. The theorem holds for each of them.

::: pitfall pit:lpro-three (Halves are special)
The theorem is false for inequalities with three unknowns. If the rows have the form $x_u + x_v + x_w \ge 1$, thirds occur, as in Section 10.1. The halves come from the two ends of an edge.
:::

::: check chk:lpro-half-integral
1. Give an optimal solution with halves and the set $S$ for a path with three vertices and the weights 1.
2. A star has a center of weight 5 and three leaves of the weights 1, 1, 2. Find the value $L$ and a cheapest cover.
3. The triangle has the weights 1, 1, 5. Find $L$ and $S$. How far is $S$ from the best cover?
4. Where does the proof of @thm:lpro-half-integral use that an inequality has only two unknowns?
:::
