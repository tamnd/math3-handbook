---
title: Trees that cross each cut
---

Six towns lie on a ring road, and each of the six pieces costs 1. A network that connects them must have a road out of each group of towns. Let us ask for this only: each group $U$ gets at least one unit of roads across its border, and fractions of roads are allowed. Then half of each piece is enough. A closed curve around some towns, but not all, cuts the ring at least twice, so it meets $\tfrac12 + \tfrac12 = 1$ unit. The price is 3. A real network needs five pieces and costs 5. @fig:spst-cut-gap shows both.

::: figure fig:spst-cut-gap {fig=c7-spst-cut-gap width=0.85}
A ring of six towns with unit costs. Left: each edge has the value $\tfrac12$, and the sum is 3. The dashed line separates a group of towns from the rest. It crosses two edges, so the group has one unit across its border. Right: a spanning tree has five edges.
:::

## The cut relaxation

For a set $U$ of vertices of a graph let $\delta(U)$ be the set of the edges with exactly one end in $U$. In this section $G = (V, E)$ is a connected graph with $n \ge 2$ vertices and costs $c \ge 0$. The program
$$ \min cx \quad \text{subject to} \quad x \ge 0, \quad x(\delta(U)) \ge 1 \ \ (\emptyset \ne U \subsetneq V) $$ {#eq:spst-cut-relaxation}
is the **cut relaxation** of the problem of a cheapest spanning tree. A spanning tree has an edge in each cut, so this is a relaxation (@def:gopt-relaxation), and its value $r$ is at most the cost of a cheapest tree. The ring shows that $r$ can be smaller. How much smaller?

We answer with a picture of time. Start a clock at $\tau = 0$. At the time $\tau$ all edges with $c_e \le \tau$ are open. Let $\kappa(\tau)$ be the number of the components of the graph with the open edges. A cheapest tree $T$ from Kruskal's algorithm connects these components with $\kappa(\tau) - 1$ edges that cost more than $\tau$. Each edge $e \in T$ is counted for the times $\tau$ from 0 to $c_e$, so
$$ c(T) = \int_0^\infty (\kappa(\tau) - 1) \, d\tau . $$ {#eq:spst-clock}
On the map there are 8 components for the time 4, then the components BDEGH, A, C and F for the time 1, and then one component. Indeed $7 \cdot 4 + 3 \cdot 1 = 31$.

::: proposition prop:spst-cut-gap (The gap of the cut relaxation) {lean="none: Mathlib has no linear programs over graphs; checked by the Go tests"}
Let $G$ be a connected graph with $n \ge 2$ vertices and costs $c \ge 0$. Let $T$ be a cheapest spanning tree and $r$ the value of @eq:spst-cut-relaxation. Then
$$ r \le c(T) \le 2 \Bigl( 1 - \frac1n \Bigr) r . $$
For the cycle with $n$ edges and unit costs the second inequality is an equality.
:::

::: proof
The first inequality is clear from the relaxation. The dual program has a number $y_U \ge 0$ for each $U$ with $\emptyset \ne U \subsetneq V$. The numbers of the cuts through an edge $e$ have a sum of at most $c_e$, and $\sum_U y_U$ is maximal. Let $y_U$ be *half of the time* during which $U$ is a component. At a time $\tau \ge c_e$ the ends of $e$ are in the same component, and $e$ is in no cut. At a time $\tau < c_e$ the edge $e$ is in the cuts $\delta(U)$ of at most two components $U$. So the sum for $e$ is at most $2 \cdot \tfrac12 c_e = c_e$, and $y$ is feasible. While $\kappa(\tau) \ge 2$, we have $\kappa(\tau) \le n$ and thus $\kappa(\tau) - 1 \le (1 - \tfrac1n) \kappa(\tau)$. Hence
$$ c(T) = \int_0^\infty (\kappa(\tau) - 1) \, d\tau \le \Bigl( 1 - \frac1n \Bigr) \int_{\kappa(\tau) \ge 2} \kappa(\tau) \, d\tau = 2 \Bigl( 1 - \frac1n \Bigr) \sum_U y_U \le 2 \Bigl( 1 - \frac1n \Bigr) r . $$
The last step is weak duality (@prop:pldy-duality). For the cycle, $x = \tfrac12$ on each edge is feasible, and $y_{\{v\}} = \tfrac12$ for each vertex is feasible in the dual program. Both have the value $\tfrac n2$, so $r = \tfrac n2$. And $2 (1 - \tfrac1n) \tfrac n2 = n - 1 = c(T)$.
:::

Components that grow while a clock runs, and pay for the edges: this is a method that works for other problems too. Chapter 10 uses it for networks that connect only some pairs of vertices.

::: example ex:spst-map-relaxation (The map, and a debt from Chapter 1)
On the map the clock gives $y$ with the sum $\tfrac12 (8 \cdot 4 + 4 \cdot 1) = 18$. So $r \ge 18$. In fact $r = 19$. For the upper bound, take half of each road of the tour A, B, C, F, G, D, E, H. Each cut has at least two roads of the tour, and the tour has 38 km. For the lower bound, take $y_{\{A\}} = y_{\{F\}} = 3$, $y_{\{v\}} = 2$ for the six other towns, and $y_{\{C, F\}} = 1$. The sum is $6 + 12 + 1 = 19$. The road AC pays $3 + 2 + 1 = 6$, the road FG pays $3 + 2 + 1 = 6$, the road CF pays $2 + 3 = 5$, and you can check the other nine.

@sec:gopt-opening had no short proof that no tour is shorter than 38 km. Here it is. A tour crosses each cut at least twice, also if it goes from town to town along shortest ways. So half of it is feasible in @eq:spst-cut-relaxation, and half of its length is at least 19.
:::

## Partitions

The half in the proof was lost because each edge has two ends. We get it back if we count each edge once. For a partition $\mathcal{P}$ of $V$ into $\lvert \mathcal{P} \rvert \ge 2$ nonempty classes let $\delta(\mathcal{P})$ be the set of the edges between different classes. A spanning tree connects the classes, so it has at least $\lvert \mathcal{P} \rvert - 1$ edges in $\delta(\mathcal{P})$. For the ring and its six single vertices this says $x(E) \ge 5$, and the vector with the halves is excluded.

::: theorem thm:spst-partition (Partitions are enough) {lean="none: Mathlib has no polyhedra of spanning trees; checked by the Go tests"}
Let $G$ be a connected graph with $n \ge 2$ vertices, and let $R$ be the set of the solutions of
$$ x \ge 0, \qquad x(\delta(\mathcal{P})) \ge \lvert \mathcal{P} \rvert - 1 \ \text{ for each partition } \mathcal{P} \text{ with } \lvert \mathcal{P} \rvert \ge 2 . $$ {#eq:spst-partition-system}
Then $\min \{cx : x \in R\}$ is the cost of a cheapest spanning tree for each $c \ge 0$. Moreover, $R$ is the set of all vectors $p + q$ where $p$ is in the spanning tree polytope and $q \in \mathbb{R}^E$, $q \ge 0$. The corners of $R$ are the incidence vectors of the spanning trees.
:::

::: proof
Let $c \ge 0$ and let $T$ be a cheapest spanning tree. Then $\chi^T \in R$. The dual program has a number $y_{\mathcal{P}} \ge 0$ for each partition. Let it be the time during which $\mathcal{P}$ is the partition into components. An edge $e$ is between two components only at times $\tau < c_e$, so the sum for $e$ is at most $c_e$. The value is $\sum_{\mathcal{P}} (\lvert \mathcal{P} \rvert - 1) y_{\mathcal{P}} = \int_0^\infty (\kappa(\tau) - 1) \, d\tau = c(T)$ by @eq:spst-clock. So $\chi^T$ is optimal by weak duality.

Let $P$ be the spanning tree polytope and $D$ the set of the vectors $p + q$. Each $\chi^T$ is in $R$, and larger coordinates do no harm, so $D \subseteq R$. By @thm:lpsx-minkowski-weyl, $D$ is the solution set of finitely many inequalities $ax \ge \beta$. If $x \in D$, we can raise each coordinate as much as we like and stay in $D$, so $a \ge 0$. By the first part the minimum of $ax$ over $R$ is attained by a spanning tree. Its vector is in $D$, so the minimum is at least $\beta$. Hence $R \subseteq D$.

If $x = p + q$ with $q \ne 0$, then $x$ is the middle of $p$ and $p + 2q$, so it is no corner. A corner of $D$ is therefore in $P$, and it is a corner of $P$, which is a vector $\chi^T$. Conversely, all $x \in D$ satisfy $x(E) \ge n - 1$, with equality exactly for the points of $P$. So $P$ is a face of $D$, and the corners of $P$ are corners of $D$.
:::

::: pitfall pit:spst-negative-edge (Negative costs)
Both programs of this section have the solution $x + \lambda \chi^{\{e\}}$ for each solution $x$ and $\lambda \ge 0$. If one edge has a negative cost, they are unbounded, though a cheapest spanning tree exists. The system @eq:spst-tree-system has the equation $x(E) = n - 1$ and works for all costs. To use the partitions with negative costs, add the same number to all costs first. This changes the cost of each spanning tree by the same amount.
:::

::: check chk:spst-cut-relaxation
1. What is the value of the cut relaxation for the complete graph on $n$ vertices with unit costs?
2. Let $G$ be a tree, with any costs $c \ge 0$. Show that the cut relaxation loses nothing. How much does it lose for a triangle with unit costs?
3. Verify the bound of @prop:spst-cut-gap for the map with $r = 19$.
:::
