---
title: The polyhedron of the T-joins
---

A cycle has the vertices $s, a, t, b$ in this order. Let $T = \{s, t\}$. There are two $T$-joins, the path over $a$ and the path over $b$. Which inequalities do they satisfy? Both leave $s$, both arrive at $t$, and both leave each set that contains $s$ and not $t$. So
$$ x_{sa} + x_{sb} \ge 1, \quad x_{at} + x_{bt} \ge 1, \quad x_{sb} + x_{at} \ge 1, \quad x_{sa} + x_{bt} \ge 1 . $$
The four sets are $\{s\}$, $\{s, a, b\}$, $\{s, a\}$ and $\{s, b\}$. The point with $x_{sa} = x_{bt} = 1$ and $x_{at} = x_{sb} = 0$ satisfies the first two, but it has no way from $s$ to $t$. The third inequality excludes it.

## Cuts that split T oddly

Let $G = (V, E)$ be a graph without loops, and let $T \subseteq V$. A cut $\delta(U)$ is a *$T$-cut* if $\lvert U \cap T \rvert$ is odd. Each $T$-join $J$ (@def:wmat-t-join) has an edge in each $T$-cut. For add the degrees in $(V, J)$ over the vertices of $U$. The sum is odd, since exactly the vertices of $T$ have an odd degree. Each edge of $J$ inside $U$ counts twice. So
$$ \lvert J \cap \delta(U) \rvert \equiv \lvert U \cap T \rvert \pmod 2 , $$ {#eq:mpol-join-cut}
and the number is odd, hence at least 1. @fig:mpol-t-join shows a cut with three edges of $J$.

::: figure fig:mpol-t-join {fig=c7-mpol-t-join width=0.8}
A $T$-join in a grid, drawn thick. The filled squares are the vertices of $T$. The dashed line goes around a set $U$ with three vertices of $T$.
:::

For $T$-joins we ask for a cheapest one with costs $c \ge 0$. A larger set of edges does no harm, so we describe all points above mixtures of $T$-joins. The **T-join polyhedron** is the set
$$ \operatorname{conv} \{ \chi^J : J \text{ is a } T\text{-join} \} + \mathbb{R}^E_{\ge 0} . $$ {#eq:mpol-join-polyhedron}
It consists of all $x$ for which some mixture $p$ of $T$-joins has $p \le x$.

::: theorem thm:mpol-t-join (Edmonds and Johnson) {lean="none: Mathlib has no T-joins"}
Let $G = (V, E)$ be a graph without loops, and let $T \subseteq V$. The $T$-join polyhedron is the set of all $x \in \mathbb{R}^E$ with
$$ x \ge 0, \qquad x(\delta(U)) \ge 1 \text{ for each } U \subseteq V \text{ with } \lvert U \cap T \rvert \text{ odd} . $$ {#eq:mpol-join-system}
So if $x$ satisfies this system and $c \ge 0$, then some $T$-join $J$ has the cost $c(J) \le cx$.
:::

If a component of $G$ has the vertex set $K$ and $\lvert K \cap T \rvert$ is odd, there is no $T$-join. Then the system has no solution either, since it contains $0 = x(\delta(K)) \ge 1$. If $T$ is empty, the empty set is a $T$-join, and both sets are $\mathbb{R}^E_{\ge 0}$.

::: proof
Let $R(G, T)$ be the set of the solutions of @eq:mpol-join-system. By @eq:mpol-join-cut it contains the $T$-join polyhedron. For the other inclusion let $R(G, T)$ be nonempty. It is the sum of the hull of finitely many points and of a cone in $\mathbb{R}^E_{\ge 0}$ (@thm:lpsx-minkowski-weyl). Take as few points as possible. Then each of them is a corner: a point in the middle of two other points of $R(G, T)$ could be left out, since the cone contains no line. So it is enough to find for each corner $x$ a mixture $p \le x$ of $T$-joins. We use induction on $\lvert V \rvert + \lvert E \rvert$. Note that $\lvert T \rvert$ is even, because $x(\delta(V)) = 0$.

*Case 1: some $x_e = 0$.* Delete $e$, and use the induction hypothesis.

*Case 2: all $x_e$ are positive, and $x(\delta(U)) = 1$ for some $T$-cut with at least two vertices on each side.* Shrink $V \setminus U$ to a vertex $z$, and put $z$ into the new set $T_1 = (T \cap U) \cup \{z\}$. As in the proof of @thm:mpol-edmonds, the values on $E[U] \cup \delta(U)$ form a point of $R(G_1, T_1)$. By induction it is above a mixture $\sum_J \lambda_J \chi^J$ of $T_1$-joins. Each $J$ has an odd number of edges at $z$, so at least one, and $1 \le \sum_J \lambda_J \lvert J \cap \delta(U) \rvert \le x(\delta(U)) = 1$. So each $J$ with a positive weight has exactly one edge in $\delta(U)$, and the mixture has the value $x_f$ at each $f \in \delta(U)$. The same holds on the other side with sets $J'$ and weights $\mu_{J'}$. If $J$ and $J'$ share the edge $f \in \delta(U)$, then $J \cup J'$ is a $T$-join of $G$, because at each vertex it has the degree of $J$ or of $J'$. With the weights $\lambda_J \mu_{J'} / x_f$ these $T$-joins form a mixture below $x$, as in @eq:mpol-glue.

*Case 3: neither of the two.* Then each tight $T$-cut is the star of a vertex of $T$. Since $x$ is a corner, there are $\lvert E \rvert$ independent tight stars. Look at a component of $G$ with $k$ vertices and $l$ edges. It contains $l$ of these stars, so $k - 1 \le l \le k$.

Let $l = k$. Then all $k$ stars are tight and independent, and all vertices are in $T$. If a vertex had only one edge $uv$, then $x_{uv} = 1$, and the star of $u$ would have no other edge. The component would be a single edge with $l = k - 1$. So all vertices have two edges, and the component is a cycle. Its length is even, since it contains an even number of vertices of $T$. But then its equations are dependent, as in the proof of @thm:mpol-edmonds. So $l = k$ is impossible.

Hence each component is a tree. Let $J$ be the set of all edges $e$ whose removal splits its tree into two parts with odd numbers of vertices of $T$. The cut of such a part is $\{e\}$, and so $x_e \ge 1$. This gives $\chi^J \le x$. Moreover $J$ is a $T$-join. At a vertex $v$ the branches contain together all vertices of $T$ in the tree except perhaps $v$. This number is odd exactly if $v \in T$. So the number of branches with an odd number of vertices of $T$ is odd exactly if $v \in T$.

For the last claim, $cx \ge cp$ because $c \ge 0$, and $cp$ is an average of the costs $c(J)$. So some $J$ in the mixture costs at most $cx$.
:::

::: example ex:mpol-join-k4 (A bound from stars)
Let $G = K_4$, $T = V$, and let each edge cost 1. The point with $x_e = \frac13$ is in the polyhedron: the only $T$-cuts are the four stars, with the value 1. It costs 2. So some $T$-join has at most two edges, and a perfect matching is one. For a lower bound give each of the four stars the weight $\frac12$. Each edge is in two stars, so it carries 1. Each $T$-join meets each star, so it has at least $4 \cdot \frac12 = 2$ edges.
:::

The last sentence of the theorem is the form in which Chapter 12 uses it. There half of a point $x$ from a relaxation of the travelling salesman problem satisfies the system. So some $T$-join costs at most $\frac12 cx$, and nobody has to write down the mixture.

::: pitfall pit:mpol-join-hull (Two polyhedra)
The $T$-join polyhedron is not the hull of the $T$-joins. It contains also all larger points. For $c \ge 0$ the minimum is the same. If some $c_e$ is negative and the polyhedron is not empty, then $cx$ has no lower bound on it, but a cheapest $T$-join still exists. Section 5.8 shows how to remove the negative costs first.
:::

::: check chk:mpol-t-join
1. In the cycle $s, a, t, b$ take $x_{sa} = x_{at} = \frac23$ and $x_{sb} = x_{bt} = \frac13$. Write $x$ as a mixture of $T$-joins.
2. Let $T = \{s, t\}$. What does the theorem say about a cheapest path from $s$ to $t$?
3. A tree has $x_e = 1$ on each edge, and $T$ is the set of its leaves. When is $x$ in the polyhedron?
4. Let $T = V$. Which system arises if we also ask for $x(\delta(v)) = 1$ at each vertex?
:::
