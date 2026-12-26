---
title: More reductions to flows
---

Many problems that do not mention flows become flow problems after a small construction. The pattern is the same each time. Build a network, prove that its integral flows or its cuts are the objects of the problem, and apply @thm:flw-max-flow-min-cut and @thm:flw-integrality. This section gives four examples. The exercises add capacities on vertices, several sources and sinks, and lower bounds on arcs.

## Disjoint paths and Menger's theorem

How many paths from $s$ to $t$ in a directed graph share no arc? And how many arcs must fail before no path is left? K. Menger proved in 1927 that the two numbers are equal, in the form for vertices [@menger1927]. D3, Chapter 1 proves the theorem by induction on the number of edges. Here it follows from flows with unit capacities.

::: theorem thm:flw-menger-arcs (Menger's theorem for arcs) {lean="none: the proof needs integral flows and their decomposition into paths, which this library has not stated yet"}
Let $s$ and $t$ be two different vertices of a directed graph $G$. The largest number of paths from $s$ to $t$ that pairwise share no arc equals the least number of arcs whose removal leaves no path from $s$ to $t$.
:::

::: proof
Let $k$ be the largest number of such paths, and let $F$ be a set of arcs that meets each path from $s$ to $t$. Each of the $k$ paths contains an arc of $F$, and these arcs are different. So $|F| \ge k$.

Give each arc the capacity 1, and let $f$ be an integral maximum flow, by @thm:flw-integrality. Each arc carries 0 or 1. We take $|f|$ paths out of $f$. If the arcs with flow 1 contain a cycle, set the flow on the cycle to 0. Each vertex of the cycle loses 1 of inflow and 1 of outflow, so this is still a flow with the same value, and it has fewer arcs with flow. Repeat until the arcs with flow 1 have no cycle. If $|f| > 0$, start at $s$, which sends out more than it receives, and follow arcs with flow 1. Each vertex $v \ne s, t$ that the walk enters has an outflow equal to its inflow, so the walk can leave it. The walk never repeats a vertex, as there are no cycles, so it ends at $t$. This gives a path $P$. Setting the flow on $P$ to 0 gives a flow of value $|f| - 1$, still with no cycle. Repeat. The $|f|$ paths found share no arc, since each arc carries one unit. So $k \ge |f|$.

By @thm:flw-max-flow-min-cut, some cut $(S, T)$ has $c(S, T) = |f|$. Its forward arcs form a set $F$ of $|f|$ arcs, and each path from $s$ to $t$ leaves $S$ along one of them. So the least size of such a set is at most $|f| \le k$. With the first part, both numbers equal $k$.
:::

The proof is an algorithm in $O(nm)$ steps, since $|f| \le n - 1$ and each augmentation raises the value by 1. Each flow splits into paths and cycles in the same way (@exr:flw-decomposition). The form of Menger's theorem for vertices comes from a construction that splits each vertex into two (@exr:flw-vertex-capacities).

## Circulations with demands

Some problems have many sources and many sinks, each with a fixed supply or demand.

::: definition def:flw-circulation (Circulation with demands)
Let $G = (V, E)$ be a directed graph with capacities $c$, and give each vertex $v$ a demand $d(v)$, a real number. A **circulation with demands** is a function $f$ on the pairs of vertices with $0 \le f(u, v) \le c(u, v)$ for all pairs and
$$f(V, v) - f(v, V) = d(v) \quad \text{for each } v \in V.$$
:::

::: lean def:flw-circulation
:::

A vertex with $d(v) > 0$ consumes $d(v)$ units, and a vertex with $d(v) < 0$ supplies $-d(v)$ units. Summing the condition over all $v$ gives $0 = \sum_v d(v)$, as in @sec:flw-networks. So the total supply must equal the total demand $D = \sum_{d(v) > 0} d(v)$, and we assume this from now on. The graph has no source or sink here. Add them.

::: proposition prop:flw-circulation (Circulations by a flow) {lean="none: this library has only one direction, not the existence of a circulation from the condition on the cuts"}
Let $\sum_v d(v) = 0$. Add to $G$ a source $s^*$ with an arc $(s^*, v)$ of capacity $-d(v)$ for each $v$ with $d(v) < 0$, and a sink $t^*$ with an arc $(v, t^*)$ of capacity $d(v)$ for each $v$ with $d(v) > 0$. Then a circulation with demands exists exactly when the maximum flow from $s^*$ to $t^*$ has the value $D$. This happens exactly when
$$\sum_{v \in A} d(v) \le c(V \setminus A, A) \quad \text{for each set } A \subseteq V.$$
If all capacities and demands are integers and a circulation exists, then an integral circulation exists.
:::

::: proof
A circulation $f$ gives a flow of value $D$: put $-d(v)$ on each arc $(s^*, v)$ and $d(v)$ on each arc $(v, t^*)$. Each vertex then has inflow equal to outflow. Conversely, a flow of value $D$ fills all arcs at $s^*$ and at $t^*$, since their capacities sum to $D$ on each side. Its restriction to $G$ is a circulation.

The cut of the new network with $S = \{s^*\} \cup (V \setminus A)$ has the capacity
$$\sum_{v \in A,\, d(v) < 0} \bigl( -d(v) \bigr) + \sum_{v \notin A,\, d(v) > 0} d(v) + c(V \setminus A, A).$$
It is at least $D$ exactly when $c(V \setminus A, A) \ge \sum_{v \in A} d(v)$. Each cut of the new network has this form for some $A$. The cut with $T = \{t^*\}$ has capacity $D$, so the maximum flow is at most $D$. By @thm:flw-max-flow-min-cut it equals $D$ exactly when all cuts have capacity at least $D$. The last claim is @thm:flw-integrality.
:::

The condition says that the demand of each set $A$ is at most what can flow into $A$. For $A = V$ and $A = \emptyset$ it gives $0 \le 0$. Lower bounds on the flow of arcs reduce to demands too (@exr:flw-lower-bounds).

## Project selection

A firm can run four projects $P_1, \dots, P_4$ with the profits $10, 7, 1, 3$. The projects need tools $T_1, T_2, T_3$ that cost $4, 8, 5$, and one tool serves all projects that need it. Which projects should the firm run? The choice of a set $A$ of projects forces the purchase of each tool that a project of $A$ needs. The net profit is the profit of $A$ minus the cost of these tools.

Build a network with the source $s$, a vertex for each project and each tool, and the sink $t$. It has an arc $(s, P_i)$ with capacity the profit $p_i$, an arc $(T_j, t)$ with capacity the cost $c_j$, and an arc $(P_i, T_j)$ of capacity $\infty$ when $P_i$ needs $T_j$. In practice $\infty$ is any number above $\sum_i p_i$.

::: proposition prop:flw-project-selection (Project selection by a minimum cut) {lean="none: the statement uses the network of a project selection problem, which this library has not stated yet"}
Let $P = \sum_i p_i$. The largest net profit of a set of projects equals $P - c(S, T)$ for a minimum cut $(S, T)$, and the projects in $S$ form a best set.
:::

::: proof
Let $A$ be a set of projects and $R(A)$ the set of tools that they need. The cut with $S = \{s\} \cup A \cup R(A)$ has no forward arc of capacity $\infty$, since each tool needed by $A$ lies in $S$. Its capacity is
$$\sum_{P_i \notin A} p_i + \sum_{T_j \in R(A)} c_j = P - \Bigl( \sum_{P_i \in A} p_i - \sum_{T_j \in R(A)} c_j \Bigr),$$
which is $P$ minus the net profit of $A$. Conversely, a cut of finite capacity has no arc $(P_i, T_j)$ from $S$ to $T$. So the set $A$ of projects in $S$ has $R(A) \subseteq S$, and the capacity is at least $P$ minus the net profit of $A$. So the least capacity of a cut is $P$ minus the largest net profit.
:::

@fig:flw-project-selection shows the example. The minimum cut has capacity $1 + 3 + 4 + 8 = 16$, and $P = 21$. The best plan runs $P_1$ and $P_2$, buys $T_1$ and $T_2$, and earns $17 - 12 = 5$. J.-C. Picard solved the general form of this problem, a closed set of largest weight in a directed graph, by a minimum cut [@picard1976].

::: figure fig:flw-project-selection {fig=d12-flw-project-selection width=0.95}
Projects with the profits $10, 7, 1, 3$ and tools with the costs $4, 8, 5$ as a network. The grey arcs from a project to the tools it needs have infinite capacity. The minimum cut, with the shaded side, cuts the four arcs in the accent colour, of total capacity 16. The best plan runs $P_1$ and $P_2$ and earns $21 - 16 = 5$.
:::

## The elimination of a team

In a league each game gives one win to one of two teams. Team $i$ has $w_i$ wins so far, and $g_{ij}$ games against team $j$ are left. Can team $k$ still finish with at least as many wins as each other team? Let $W = w_k + \sum_j g_{kj}$, the wins of $k$ if it wins all its games. If $w_i > W$ for some $i$, then $k$ is out. Otherwise build a network with the source $s$, a vertex for each pair $\{i, j\}$ of teams other than $k$, a vertex for each team $i \ne k$, and the sink $t$. It has the arcs

- $(s, \{i, j\})$ of capacity $g_{ij}$, the games left between $i$ and $j$;
- $(\{i, j\}, i)$ and $(\{i, j\}, j)$ of capacity $\infty$, for the winner of each such game;
- $(i, t)$ of capacity $W - w_i$, the wins that team $i$ may still add.

An integral flow that fills all arcs at $s$ assigns a winner to each game left, and keeps each team $i$ at most at $W$ wins. Conversely, such results of the games give such a flow. So team $k$ can still finish first, or tied for first, exactly when the maximum flow has the value $\sum_{\{i, j\}} g_{ij}$. B. L. Schwartz gave this method in 1966 [@schwartz1966]. A minimum cut also explains why a team is out. Its side $S$ shows a set $R$ of teams whose games among themselves give them more wins on average than $W$ (@exr:flw-elimination).

::: check chk:flw-applications
1. A directed graph has the arcs $sa$, $sb$, $ab$, $at$, $bt$. Find the largest number of arc-disjoint paths from $s$ to $t$, and a set of arcs of the same size that cuts all paths.
2. In the network of @prop:flw-circulation, why does a flow of value $D$ fill each arc at $s^*$?
3. In @fig:flw-project-selection, give the net profit of the plan that runs all four projects.
:::
