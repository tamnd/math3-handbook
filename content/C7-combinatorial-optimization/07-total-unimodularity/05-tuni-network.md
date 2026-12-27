---
title: A tree behind the matrix
---

@fig:tuni-network shows a tree with five arcs, and one more arc $b$ from 3 to 6. To go from 3 to 6 in the tree, we use $a_2$ forward, $a_3$ forward and $a_5$ backward. Write $1$ for forward, $-1$ for backward and $0$ for the arcs that we do not use. This gives the column on the right. If we do the same for other arcs, we get a matrix.

::: figure fig:tuni-network {fig=c7-tuni-network width=0.95}
A directed tree with the arcs $a_1, \dots, a_5$ and an arc $b$ outside it. The path of the tree from the tail of $b$ to its head has thick arcs. The column of $b$ has $1$ for the arcs that the path uses forward and $-1$ for those that it uses backward.
:::

::: definition def:tuni-network-matrix (Network matrix) {lean="none: Mathlib has no network matrices"}
Let $V$ be a finite set, let $T$ be the arc set of a directed graph on $V$ that is a tree if we forget the directions, and let $A$ be a finite set of arcs on $V$. The **network matrix** of $T$ and $A$ has a row for each arc in $T$ and a column for each arc in $A$. For $b = (v, w)$ in $A$ and $a \in T$ its entry is $1$ if the path in $T$ from $v$ to $w$ goes through $a$ from tail to head, $-1$ if it goes through $a$ from head to tail, and $0$ if it does not use $a$.
:::

Parallel arcs in $A$ give equal columns, and a loop gives the column 0, since its path has no arc.

::: example ex:tuni-more-columns (Three more columns)
In the tree of @fig:tuni-network the arcs $(1, 5)$, $(5, 3)$ and $(6, 1)$ have the columns
$$ (1, 0, 1, 1, 0), \qquad (0, -1, -1, -1, 0), \qquad (-1, 0, -1, 0, 1) . $$
For $(6, 1)$ the path is $6, 4, 2, 1$. It uses $a_5$ forward, then $a_3$ and $a_1$ backward.
:::

## Network matrices are totally unimodular

::: theorem thm:tuni-network (Network matrices) {lean="none: Mathlib has no network matrices"}
Each network matrix is totally unimodular.
:::

::: proof
Let $M$ be the network matrix of $T$ and $A$ on the vertex set $V$ with $n$ vertices. So $M$ has $n - 1$ rows.

*Submatrices with all rows.* For a set $B$ of arcs on $V$ let $N_B$ be the matrix with a row for each vertex and a column for each arc of $B$, with $-1$ at the tail, $1$ at the head, and a zero column for each loop. Take an arc $b = (v, w)$. Go along the path of $T$ from $v$ to $w$, and add up the columns of $N_T$ of its arcs, with a minus sign for the arcs that we use backward. Each step from $p$ to $q$ adds $1$ in the row $q$ and $-1$ in the row $p$. Everything cancels except for $1$ in the row $w$ and $-1$ in the row $v$. This is the column of $b$ in $N_A$. In matrices this says
$$ N_T M = N_A . $$ {#eq:tuni-basis}
Let $B \subseteq A$ have $n - 1$ arcs, let $M_B$ be the submatrix of $M$ with these columns and all rows, and choose a vertex $r$. Delete the row of $r$ on both sides of @eq:tuni-basis. We get $N_T' M_B = N_B'$ with three square matrices. By @prop:gmx-incidence-minors we have $\det N_T' = \pm 1$, and $\det N_B'$ is $\pm 1$ or $0$. If $B$ has a loop, it is 0 because of the zero column. By @thm:det-product the determinant of $M_B$ is $0$, $1$ or $-1$.

*All other submatrices.* Let $C$ be the square submatrix with the rows $I \subseteq T$ and the columns $B \subseteq A$. Contract each arc of $T \setminus I$, that is, make one vertex out of its two ends. This turns $T$ into a tree with the arc set $I$. An arc $b \in B$ becomes an arc between the new vertices. Its old path in $T$, without the contracted arcs, is a walk in the new tree between the ends of the new arc, and it uses each arc at most once. In a tree such a walk is the path. So $C$ is the network matrix of the new tree and the arcs of $B$, and it has all rows of this matrix. By the first part its determinant is $0$, $1$ or $-1$.
:::

The equation @eq:tuni-basis has a meaning for the simplex method. The matrix $N_T'$ of a spanning tree is a basis matrix of a flow program, and the columns of $M$ are the columns of the tableau. So for flow problems all tableaus have only the entries $0$, $1$, $-1$. A pivot needs additions, but no divisions.

## Familiar cases

Many matrices are network matrices when we choose the tree well.

::: example ex:tuni-star-path (A star and a path)
*Directed graphs.* Let $D = (V, A)$ be a digraph. Add a new vertex $r$, and let $T$ have the arcs $(r, v)$ for $v \in V$. The path from $v$ to $w$ goes backward through $(r, v)$ and forward through $(r, w)$. So the network matrix is the incidence matrix of $D$, with $-1$ at the tail and $1$ at the head.

*Interval matrices.* Let $T$ be the path $0, 1, \dots, m$ with the arcs $(i - 1, i)$ as rows. The arc $(p, q)$ with $p < q$ has ones in the rows $p + 1, \dots, q$ and zeros elsewhere. So each 0/1 matrix in which the ones of each column are in consecutive rows is a network matrix. A zero column belongs to a loop. In the shop, a shift that covers the hours $p + 1$ to $q$ is an arc from the time $p$ to the time $q$.

*Two chains of sets.* Let $S_1 \subseteq \dots \subseteq S_p$ and $U_1 \subseteq \dots \subseteq U_q$ be subsets of a finite set $E$. Take a row for each of these sets and a column for each $e \in E$, with a 1 if $e$ is in the set. Order the rows as $S_1, \dots, S_p, U_q, \dots, U_1$. An element $e$ is in all $S_i$ from some index on, and in all $U_j$ from some index on. So its ones are in consecutive rows, and we have an interval matrix again. We shall meet it when Chapter 8 puts two matroids together.
:::

The first case gives the flow programs of Chapter 4: for whole excesses, capacities and lower bounds there is a whole optimal flow, for any real costs. For undirected graphs the answer depends on odd cycles.

::: proposition prop:tuni-bipartite (Bipartite graphs) {lean="none: Mathlib has no theorem on the incidence matrix of a bipartite graph"}
Let $G$ be a graph without loops. The matrix with a row for each vertex, a column for each edge and ones at the two ends of the edge is totally unimodular if and only if $G$ is bipartite.
:::

::: proof
Let $G$ be bipartite with the sides $X$ and $Y$. Multiply the rows of $X$ by $-1$. Now each column has one $-1$ and one $1$, so we have the incidence matrix of a digraph with arcs from $X$ to $Y$. It is totally unimodular by @thm:tuni-network, and by @lem:tuni-operations so is the matrix that we started with.

If $G$ is not bipartite, it has an odd cycle with the vertices $v_1, \dots, v_k$ and the edges $e_i = v_i v_{i+1}$ and $e_k = v_k v_1$. Consider the submatrix of these rows and columns. In the formula of @thm:det-formula a product is not 0 only if each edge chooses one of its ends and all choices are different. If $e_1$ chooses $v_1$, then $e_k$ must choose $v_k$, and so on, and each $e_i$ chooses $v_i$. If $e_1$ chooses $v_2$, then each edge chooses its second end. The first permutation is the identity. The second one is a cycle of length $k$ with the sign $(-1)^{k-1}$. So the determinant is $1 + (-1)^{k-1} = 2$, because $k$ is odd.
:::

For an even cycle the same formula gives 0. For $k = 3$ and this order of the edges we get 2; the order in @ex:tuni-triangle-matrix is another one, and the sign changes.

## Three min-max theorems from one source

A *chain* in a finite partially ordered set $(X, \le)$ is a subset in which any two elements are comparable. An *antichain* is a subset in which no two different elements are comparable. In the set $\{1, \dots, 6\}$, ordered by divisibility, $\{1, 2, 4\}$ is a chain and $\{4, 5, 6\}$ is an antichain. Three chains cover everything: $\{1, 2, 4\}$, $\{3, 6\}$, $\{5\}$. Fewer cannot, because each chain has at most one element of the antichain.

::: corollary cor:tuni-minmax (Max-flow min-cut, Kőnig, Dilworth) {lean="none: the proofs need linear programming duality for these systems"}
1. Let $D = (V, E)$ be a digraph with capacities $u \ge 0$ and $s \ne t$. The largest value of an $s$-$t$ flow is the smallest capacity of an $s$-$t$ cut. If $u$ is integral, there is a largest flow that is integral.
2. In a bipartite graph, the largest number of edges in a matching is the smallest number of vertices in a vertex cover.
3. In a finite partially ordered set, the largest number of elements in an antichain is the smallest number of chains whose union is the whole set.
:::

::: proof
In each case the larger side is never below the smaller one, by counting. We show that equality occurs.

*Part 1.* Add an arc $a_0 = (t, s)$ without a capacity. With the incidence matrix $N$ of the new digraph, a flow of value $x_{a_0}$ is a solution of
$$ \max x_{a_0} \quad \text{subject to} \quad Nx = 0, \quad x \ge 0, \quad x_a \le u_a \ (a \in E) . $$
The zero flow is feasible, and the sum of all capacities is a bound. By @cor:tuni-both-integer there is an integral optimal flow if $u$ is integral. The costs are integers, so for each real $u$ the dual program has an integral optimal solution. It has a free unknown $\pi_v$ for each vertex and an unknown $y_a \ge 0$ for each $a \in E$, with
$$ y_a \ge \pi_v - \pi_w \ \text{ for } a = (v, w) \in E, \qquad \pi_s - \pi_t \ge 1, $$
and it minimizes $\sum_a u_a y_a$. (We changed the signs of the unknowns $\pi_v$, which are free.) Let $U = \{v : \pi_v \ge \pi_s\}$. Then $s \in U$ and $t \notin U$. If $a = (v, w)$ leaves $U$, then $\pi_w < \pi_s \le \pi_v$. These are integers, so $y_a \ge 1$. Hence the capacity of the cut $U$ is at most $\sum_a u_a y_a$, and this is the largest value of a flow.

*Part 2.* Let $B$ be the matrix of @prop:tuni-bipartite. The program $\max \sum_e x_e$ with $Bx \le 1$ and $x \ge 0$ has an integral optimal solution $x$. Its entries are 0 or 1, since each edge has an end, so $x$ is the incidence vector of a matching. The dual program is $\min \sum_v z_v$ with $z_v + z_w \ge 1$ for each edge $vw$ and $z \ge 0$. Take an integral optimal solution. An entry larger than 1 could be replaced by 1, and this would be better. So all entries are 0 or 1, and $\{v : z_v = 1\}$ is a vertex cover of the same size as the matching.

*Part 3.* Let $X$ be the set. We build a digraph with $s$, $t$ and two vertices $v'$, $v''$ for each $v \in X$. Its arcs are $(s, v')$, $(v', v'')$ and $(v'', t)$ for each $v$, the arcs $(v'', w')$ for all $v < w$, and the arc $(t, s)$. Look for a circulation $x \ge 0$ with $x \ge 1$ on each arc $(v', v'')$ and with the smallest $x_{(t, s)}$. One unit through each $v$ on the way $s, v', v'', t$ is feasible, and 0 is a lower bound. So there is an integral optimal solution $x$, with a value $k$. Without the arc $(t, s)$ the digraph has no cycle, because no cycle exists in the order. So by @thm:fcut-decomposition the flow $x$ is a sum of $k$ paths from $s$ to $t$. The vertices $v'$ on a path belong to a chain. Each $v$ is on at least one path, since $x \ge 1$ on $(v', v'')$. So $k$ chains cover $X$.

The dual program has free unknowns $\pi$ at the vertices and an unknown $z_v \ge 0$ for each $v \in X$. It maximizes $\sum_v z_v$ subject to
$$ \pi_{v'} - \pi_{v''} \ge z_v, \qquad \pi_p \ge \pi_q \ \text{ for the other arcs } (p, q) \ne (t, s), \qquad \pi_s - \pi_t \le 1 . $$
Take an integral optimal solution. On each way from $s$ to $t$ the numbers $\pi$ never go up, and they go down by at most 1 in total. So the sum of $z_v$ over the elements of a path is at most 1. Hence $z_v \in \{0, 1\}$. For $v < w$ there is a path through $v'$, $v''$, $w'$, $w''$, so $z_v$ and $z_w$ are not both 1. So $\{v : z_v = 1\}$ is an antichain with $\sum_v z_v = k$ elements.
:::

The first part is @thm:fcut-lp-duality again, with another rounding: whole potentials replace the random height. The second one is @thm:konig. The third one is the theorem of Dilworth [@dilworth1950]. All three have the same reason. The matrix is a network matrix or its transpose, so both programs have whole solutions, and these solutions can be read as sets.

## Are there others?

There are totally unimodular matrices that are neither network matrices nor transposes of network matrices. Two of them are
$$ \begin{pmatrix} 1 & -1 & 0 & 0 & -1 \\ -1 & 1 & -1 & 0 & 0 \\ 0 & -1 & 1 & -1 & 0 \\ 0 & 0 & -1 & 1 & -1 \\ -1 & 0 & 0 & -1 & 1 \end{pmatrix}, \qquad \begin{pmatrix} 1 & 1 & 1 & 1 & 1 \\ 1 & 1 & 1 & 0 & 0 \\ 1 & 0 & 1 & 1 & 0 \\ 1 & 0 & 0 & 1 & 1 \\ 1 & 1 & 0 & 0 & 1 \end{pmatrix} . $$ {#eq:tuni-sporadic}
A theorem of Seymour says that nothing else is needed [@seymour1980; @schrijver1986, Chapter 19]. Each totally unimodular matrix can be built from network matrices, their transposes and these two matrices. The building steps are the operations of @lem:tuni-operations, pivots, and three ways to glue two matrices together. We state this without proof. It gives a polynomial algorithm that decides if a matrix is totally unimodular. A faster one is due to Truemper [@truemper1990].

::: pitfall pit:tuni-network (The rows are arcs of the tree)
In a network matrix the *rows* belong to the tree. An incidence matrix has vertices as rows, and it becomes a network matrix through the star of @ex:tuni-star-path. Do not look for the tree inside the graph $D$ itself.
:::

::: check chk:tuni-network
1. What is the column of the arc $(6, 5)$ in the tree of @fig:tuni-network?
2. Which arc has the column $(-1, 1, 0, 0, 0)$?
3. What is the determinant of the matrix of a cycle with five edges, as in the proof of @prop:tuni-bipartite?
4. What do the three parts of @cor:tuni-minmax say if the graph has no arcs or edges, or if the ordered set is empty?
:::
