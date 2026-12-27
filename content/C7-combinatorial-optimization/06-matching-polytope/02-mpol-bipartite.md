---
title: Two sides again
---

Three cooks share three jobs on one day. Row $i$ of the matrix says which part of the day cook $i$ spends on each job:
$$ A = \frac16 \begin{pmatrix} 3 & 2 & 1 \\ 0 & 4 & 2 \\ 3 & 0 & 3 \end{pmatrix} . $$ {#eq:mpol-cooks}
Each row has the sum 1, so each cook works all day. Each column has the sum 1, so each job is worked on all day. Is there a plan in which, at each moment, each cook has one job and each job has one cook? Try to find it with sixths of a day before you read on.

At each moment the plan is a permutation: it gives cook $i$ the job $\pi(i)$. Cook 2 never does job 1, and cook 3 never does job 2. So only three permutations are possible, and their permutation matrices have the ones at the places
$$ P_1: \ 11, 22, 33, \qquad P_2: \ 12, 23, 31, \qquad P_3: \ 13, 22, 31 . $$
The entry $\frac36$ at the place 11 occurs only in $P_1$, the entry $\frac26$ at 12 only in $P_2$, and the entry $\frac16$ at 13 only in $P_3$. So the only candidate is
$$ A = \tfrac12 P_1 + \tfrac13 P_2 + \tfrac16 P_3 , $$
and it is right in all nine places. The cooks follow $P_1$ for half of the day, $P_2$ for a third and $P_3$ for a sixth. @fig:mpol-birkhoff shows the sum.

::: figure fig:mpol-birkhoff {fig=c7-mpol-birkhoff width=0.95}
The matrix of the cooks as a sum of three permutation matrices with the weights 1/2, 1/3 and 1/6. A filled square is an entry 1. On the left the squares have the size of the entries.
:::

## Doubly stochastic matrices

::: definition def:mpol-doubly-stochastic (Doubly stochastic matrix)
A square matrix with real entries is a **doubly stochastic matrix** if no entry is negative and each row and each column has the sum 1.
:::

A permutation matrix is a doubly stochastic matrix whose entries are 0 and 1. A mixture of doubly stochastic matrices is again one. D1 proves in @exr:match-birkhoff, with the theorem of Hall, that nothing else occurs. Here is a proof that only counts tight constraints.

::: theorem thm:mpol-birkhoff (Birkhoff and von Neumann) {lean="none: Mathlib has it as extremePoints_doublyStochastic; an exercise of this chapter uses it"}
Let $n \ge 1$. The set $D_n$ of the doubly stochastic $n \times n$ matrices is the convex hull of the $n!$ permutation matrices, and these are its corners.
:::

::: proof
The set $D_n$ is a polyhedron in $\mathbb{R}^{n \times n}$. It lies in the cube of all matrices with entries between 0 and 1, and its integer points are the permutation matrices. By @cor:pldy-right-system it is enough that each corner of $D_n$ is an integer matrix. We use induction on $n$. For $n = 1$ the only matrix is $(1)$.

Let $n \ge 2$, and let $A$ be a corner. By @prop:cvxs-extreme-active there are $n^2$ linearly independent constraints that are tight at $A$. The $2n$ equations of the rows and columns have the rank at most $2n - 1$, because the sum of the row equations is equal to the sum of the column equations. So at least $n^2 - 2n + 1$ of the tight constraints are of the form $a_{ij} = 0$. Hence $A$ has at most $2n - 1$ positive entries.

Each of the $n$ rows has a positive entry. If each row had two, there would be at least $2n$ of them. So some row $i$ has only one positive entry $a_{ij}$, and it is 1. The rest of the column $j$ is 0. Delete the row $i$ and the column $j$. This leaves a doubly stochastic matrix $A'$. It is a corner of $D_{n-1}$: if $A'$ were the midpoint of two other matrices of $D_{n-1}$, we could put the row and the column back into both and see that $A$ is no corner. By induction $A'$ is an integer matrix, and so is $A$.
:::

This is the **Birkhoff-von Neumann theorem**. In the language of plans it says that a table with the right sums always comes from a plan with one job at a time.

The theorem also gives an algorithm. The program finds a permutation $\pi$ whose places all have positive entries. It takes the smallest of these entries as the weight, subtracts the weighted permutation matrix, and repeats this with what is left.

```go file=examples/C7/matchpoly/birkhoff.go region=decompose
```

Why does it work? After some rounds all rows and columns of the matrix `left` have the same sum `rest`. If `rest` is positive, then `left` divided by `rest` is doubly stochastic. By the theorem it is a mixture of permutation matrices, and each one with a positive weight in this mixture has all its ones at positive entries. So `positive` finds a permutation. It is a perfect matching in a bipartite graph, and augmenting paths find it in $O(n^3)$ steps. Each round makes at least one entry 0. The last round makes $n$ entries 0 at the same time. So there are at most $n^2 - n + 1$ rounds, and $O(n^5)$ steps in all. In @exr:mpol-birkhoff-count you show that $(n-1)^2 + 1$ matrices are always enough.

::: pitfall pit:mpol-unique (The mixture is not unique)
The $3 \times 3$ matrix with all entries $\frac13$ is the mixture of the three rotations $\operatorname{id}$, $1 \to 2 \to 3 \to 1$ and $1 \to 3 \to 2 \to 1$ with the weights $\frac13$. It is also the mixture of the three permutations that exchange two numbers. So the sum for the cooks was unique only because the matrix has zeros. A plan is not determined by its table.
:::

## Matchings of a bipartite graph

A permutation matrix is a perfect matching of the complete bipartite graph with the rows on one side and the columns on the other side. So the theorem describes the perfect matching polytope of this graph. No odd cut occurs in the description. The same is true for each bipartite graph, and also for matchings that are not perfect.

::: definition def:mpol-matching (Matching polytope) {lean="none: Mathlib has matchings of simple graphs, but not the hull of their incidence vectors"}
The **matching polytope** of a graph $G = (V, E)$ is the convex hull of the incidence vectors of all matchings of $G$ in $\mathbb{R}^E$. We write $\operatorname{M}(G)$ for it.
:::

The empty set is a matching, so $\operatorname{M}(G)$ always contains the point 0.

::: theorem thm:mpol-bipartite (Matchings of a bipartite graph) {lean="none: Mathlib has the case of doubly stochastic matrices only"}
Let $G = (V, E)$ be a bipartite graph. Then
$$ \operatorname{M}(G) = \{ x \in \mathbb{R}^E : x \ge 0, \ x(\delta(v)) \le 1 \text{ for each } v \in V \} , $$
$$ \operatorname{PM}(G) = \{ x \in \mathbb{R}^E : x \ge 0, \ x(\delta(v)) = 1 \text{ for each } v \in V \} . $$
:::

::: proof
Let $Q$ be the first set on the right side. Each edge has an end, so $0 \le x_e \le 1$ on $Q$, and $Q$ is bounded. Its integer points are the incidence vectors of the matchings. We show that each corner $x$ of $Q$ is an integer point. Then @cor:pldy-right-system gives the first claim.

Let $F$ be the set of the edges with $0 < x_e < 1$, and suppose that $F$ is not empty.

*A cycle.* Suppose that $F$ contains a cycle. It has an even length, since $G$ is bipartite. (Two parallel edges are a cycle of length 2.) Add $\varepsilon$ and $-\varepsilon$ in turn to the values on the cycle. No sum $x(\delta(v))$ changes. For small $\varepsilon > 0$ the new point is in $Q$, and so is the point that we get with $-\varepsilon$. The point $x$ is the midpoint of the two, so it is no corner.

*A path.* If $F$ contains no cycle, take a longest path in $F$. Its end $u$ has only one edge of $F$, since otherwise the path could be longer or there would be a cycle. The other edges at $u$ have the value 0 or 1. The value 1 is impossible, because the sum at $u$ is at most 1. So $x(\delta(u)) < 1$. The same holds at the other end. Add $\varepsilon$ and $-\varepsilon$ in turn along the path. The sums at the inner vertices do not change, and the two ends have room. Again $x$ is a midpoint of two points of $Q$, and no corner.

So $F$ is empty, and $x$ is an integer point.

For the second claim let $x \ge 0$ satisfy the equations. By the first claim $x$ is a mixture of matchings. For each vertex $v$ the sum $x(\delta(v)) = 1$ is the average of the numbers $\lvert M \cap \delta(v) \rvert \le 1$. So each matching with a positive weight covers $v$, and it is perfect. The other inclusion is clear from the definition.
:::

In the words of @def:pldy-integral-polyhedron, both polyhedra are integral. Bipartite graphs do not need odd sets. An odd set $U$ has more vertices on one side than on the other, and the equations already force the difference to cross the cut.

::: pitfall pit:mpol-triangle (One odd cycle is enough to fail)
For a triangle the system $x \ge 0$, $x(\delta(v)) \le 1$ allows the point $(\frac12, \frac12, \frac12)$ with the sum $\frac32$. A matching of a triangle has at most one edge. The proof breaks at the cycle: with three edges the signs $+, -, +$ do not cancel at one vertex.
:::

## The theorem of Kőnig from duality

D1 proves that in a bipartite graph the largest size of a matching is the smallest size of a vertex cover (@thm:konig). Linear programming gives another proof. Let $\nu$ be the largest size of a matching. By @thm:mpol-bipartite and @prop:pldy-linear-over-hull it is the maximum of $\sum_e x_e$ over $x \ge 0$ with $x(\delta(v)) \le 1$. By @prop:pldy-duality it is also the minimum of the dual program
$$ \min \sum_{v \in V} y_v \quad \text{subject to} \quad y \ge 0, \quad y_u + y_v \ge 1 \text{ for each edge } uv . $$ {#eq:mpol-cover-program}
A vertex cover is a solution with entries 0 and 1. Is there an optimal one of this kind? Take an optimal $y$, and let $A$ and $B$ be the two sides of the graph. Choose a threshold $0 < \theta \le 1$ and put
$$ C_\theta = \{a \in A : y_a \ge \theta\} \cup \{b \in B : y_b > 1 - \theta\} . $$
This is a vertex cover: if $ab$ is an edge with $y_a < \theta$, then $y_b \ge 1 - y_a > 1 - \theta$. How large is it? Draw $\theta$ at random from the interval from 0 to 1. The vertex $a$ is in $C_\theta$ with the probability $\min(y_a, 1)$, and $b$ with the probability $\min(y_b, 1)$. So the expected size of $C_\theta$ is at most $\sum_v y_v = \nu$. Some $C_\theta$ has at most this size. No cover has fewer than $\nu$ vertices, since each edge of a largest matching needs its own vertex. So the two numbers are equal.

::: check chk:mpol-bipartite
1. The matrix with the rows $(\frac12, \frac12)$ and $(\frac12, \frac12)$ is a mixture of two matrices. Which ones? Is the mixture unique?
2. A $4 \times 4$ corner of $D_4$ has how many tight constraints of the form $a_{ij} = 0$ at least, by the count in the proof? How many does it have in fact?
3. A path has the three edges 12, 23, 34. Find all corners of its matching polytope.
4. Take $y = (\frac12, \frac12, \frac12, \frac12)$ on a cycle with four vertices. Which covers $C_\theta$ occur?
:::
