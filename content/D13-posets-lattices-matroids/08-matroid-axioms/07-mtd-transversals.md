---
title: Transversals
---

Five workers apply for three tasks, and each worker can do some of the tasks. Which groups of workers can be given different tasks? This section proves that these groups are the independent sets of a matroid. So the greedy algorithm picks a best group of workers by their value, with no search over assignments.

## Partial transversals

Let $E$ be a finite set and let $A_1, \dots, A_m$ be subsets of $E$; the same set may appear more than once in the list. Make a [[bipartite-graph|bipartite graph]] $\Delta$ with the parts $E$ and $\{1, \dots, m\}$, and an edge between $e \in E$ and $i$ when $e \in A_i$. Recall from D1 that a [[matching|matching]] *covers* a vertex when the vertex is an end of one of its edges, and that the vertex is *free* otherwise (@def:matching).

::: definition def:mtd-transversal (Partial transversal and transversal matroid) {lean="none: Mathlib has no transversal matroids at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
A set $T \subseteq E$ is a *partial transversal* of $(A_1, \dots, A_m)$ if some injective map $\tau : T \to \{1, \dots, m\}$ has $t \in A_{\tau(t)}$ for each $t \in T$. Equivalently, some matching of $\Delta$ covers each vertex of $T$. A partial transversal with $m$ elements is a *transversal*. A **transversal matroid** is a matroid whose independent sets are the partial transversals of some family of subsets of its ground set, or a matroid isomorphic to one.
:::

The two forms agree: a map $\tau$ gives the matching of the edges $t\,\tau(t)$, and a matching that covers $T$ gives the map that sends $t$ to the other end of its edge. We may take the matching with exactly $\lvert T \rvert$ edges, one at each vertex of $T$.

::: theorem thm:mtd-transversal (Edmonds and Fulkerson) {lean="none: Mathlib has no transversal matroids at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $A_1, \dots, A_m$ be subsets of a finite set $E$. The partial transversals of $(A_1, \dots, A_m)$ are the independent sets of a matroid on $E$.
:::

::: proof
The empty set is a partial transversal, with the empty matching. A matching that covers $T$ covers each subset of $T$, so (I2) holds. For (I3), let $I$ and $J$ be partial transversals with $\lvert I \rvert < \lvert J \rvert$. Take a matching $M_I$ with $\lvert I \rvert$ edges that covers $I$, and a matching $M_J$ with $\lvert J \rvert$ edges that covers $J$. In the part $E$, the vertices that $M_I$ covers are exactly the elements of $I$, and the same holds for $M_J$ and $J$.

Let $H$ be the graph with the edge set $M_I \mathbin{\triangle} M_J$. As in the proof of Berge's theorem (@thm:berge), each vertex has degree at most 2 in $H$. So each component of $H$ is a path or a cycle, and along a component the edges are in turn from $M_I$ and from $M_J$. Since $\lvert M_J \rvert > \lvert M_I \rvert$, the set $M_J \setminus M_I$ has more edges than $M_I \setminus M_J$. A cycle has as many edges of each kind, and a path has as many, or one more of one kind. So some component of $H$ is a path $P$ whose first and last edges are in $M_J \setminus M_I$, with one more edge of $M_J$ than of $M_I$.

The two ends of $P$ are free for $M_I$. Indeed, an end $u$ of $P$ has an edge of $M_J \setminus M_I$ in $P$ and no edge of $M_I \setminus M_J$. An edge of $M_I \cap M_J$ at $u$ would be a second edge of $M_J$ at $u$, which is impossible. So $P$ is an [[augmenting-path|augmenting path]] for $M_I$ (@def:augmenting-path). It has an odd number of edges, so its two ends lie in different parts of $\Delta$. Let $x$ be the end in $E$. It is covered by $M_J$ and free for $M_I$, so $x \in J \setminus I$. By @prop:match-switch, $M_I \mathbin{\triangle} E(P)$ is a matching. It covers each vertex that $M_I$ covers, and also the two ends of $P$. So it covers $I \cup \{x\}$, and $I \cup \{x\}$ is a partial transversal.
:::

The theorem is due to Edmonds and Fulkerson [@edmondsfulkerson1965]. They proved in the same paper that the sets of vertices which a matching of any graph covers, not only of a bipartite graph, form a matroid; @exr:mtd-matching-matroid asks for a proof. The bases of the transversal matroid are the sets that a maximum matching of $\Delta$ covers in the part $E$, so its rank is the size $\nu(\Delta)$ of a maximum matching.

## An example with three sets

::: example ex:mtd-three-sets (A transversal matroid from three sets)
Let $E = \{1, 2, 3, 4, 5\}$ and
$$ A_1 = \{1, 2\}, \qquad A_2 = \{2, 3, 4\}, \qquad A_3 = \{4, 5\} . $$
A set of three elements is a partial transversal exactly when its elements can be sent to $1, 2, 3$ in some order. The set $\{1, 3, 5\}$ is one, with $1 \in A_1$, $3 \in A_2$, $5 \in A_3$. The set $\{1, 2, 3\}$ is not: its elements lie only in $A_1$ and $A_2$, and three elements need three sets. In the same way the elements of $\{3, 4, 5\}$ lie only in $A_2$ and $A_3$, so this set is dependent. Each set of four elements is dependent, since there are only three sets $A_i$. Each set of two elements is independent: one checks the ten pairs, for example $1 \in A_1$, $2 \in A_2$ for $\{1, 2\}$. So the rank is 3, there are eight bases
$$ 124, \ 134, \ 234, \ 125, \ 135, \ 235, \ 145, \ 245 , $$
and the circuits are $123$, $345$ and $1245$. The map $a \mapsto 1$, $b \mapsto 2$, $c \mapsto 3$, $d \mapsto 4$, $e \mapsto 5$ sends the circuits $abc$, $cde$, $abde$ of @sec:mtd-opening to these circuits. So the matroid of the five vectors and of the five edges is a transversal matroid as well.
:::

Now read $A_i$ as the set of the workers who can do task $i$. The workers $1, \dots, 5$ have the values $w_1 = 6$, $w_2 = 5$, $w_3 = 9$, $w_4 = 8$, $w_5 = 7$, and we want a group of workers with different tasks and the largest total value. By @thm:mtd-greedy the greedy algorithm finds it. It takes worker 3, then worker 4. It rejects worker 5, since $\{3, 4, 5\}$ is a circuit. It takes worker 1, and then the group $\{1, 3, 4\}$ is a base, so worker 2 is rejected. The value is $6 + 9 + 8 = 23$. The eight bases have the values $19, 23, 22, 18, 22, 21, 21, 20$ in the order above, so no group does better. The greedy algorithm only tests whether a group can be matched to the tasks. The assignment itself, $1 \mapsto 1$, $3 \mapsto 2$, $4 \mapsto 3$, comes from a search for a matching, as in D1.

::: pitfall pit:mtd-transversal-sides (Which side carries the matroid)
The matroid of @thm:mtd-transversal lives on the part $E$ of $\Delta$, the elements, not on the sets $A_i$. The sets of indices that a matching can cover also form a matroid, the transversal matroid of the family $(\{ i : e \in A_i \})_{e \in E}$ on $\{1, \dots, m\}$. These are two different matroids on two different ground sets. And the matchings of $\Delta$ themselves, as sets of edges, do not form a matroid in general (@ex:mtd-matchings-not).
:::

Not every matroid is transversal. @exr:mtd-k4-not-transversal shows that the cycle matroid of $K_4$ is not. In the other direction, @exr:mtd-uniform-transversal and @exr:mtd-partition-transversal show that the uniform matroids of @sec:mtd-small and the partition matroids are transversal.

::: check chk:mtd-transversals

1. For $A_1 = \{1, 2\}$, $A_2 = \{1, 2\}$, $A_3 = \{3\}$ on $E = \{1, 2, 3, 4\}$, find the rank, the loops and the parallel elements of the transversal matroid.
2. In @ex:mtd-three-sets, replace $A_3$ by $\{5\}$. Find the new circuits.
3. Run the greedy algorithm for the workers with the values $w_1 = 9$, $w_2 = 8$, $w_3 = 1$, $w_4 = 2$, $w_5 = 3$.
:::
