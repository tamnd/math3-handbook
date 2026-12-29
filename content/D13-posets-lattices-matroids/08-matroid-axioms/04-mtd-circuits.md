---
title: Circuits
---

A dependent set of vectors contains a minimal dependent set, the support of a relation with no zero coefficient. A set of edges with a cycle contains the cycle. This section calls such minimal dependent sets circuits, proves their three laws, and shows that the laws again define matroids.

## Circuits, loops and parallel elements

::: definition def:mtd-circuit (Circuit) {lean="none: Mathlib has `Matroid.IsCircuit`, defined as a minimal dependent set; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $M$ be a matroid on $E$. A circuit of $M$ is a dependent set $C \subseteq E$ such that each proper subset of $C$ is independent. We write $\mathcal{C}(M)$ for the family of circuits of $M$.
:::

The circuit has its home, as a concept, in C7, Chapter 8. Since $E$ is finite, each dependent set contains a circuit: remove elements as long as the set stays dependent. So a set is independent exactly when it contains no circuit, and the circuits determine the matroid.

::: definition def:mtd-loop (Loops and parallel elements) {lean="none: Mathlib has `Matroid.IsLoop`; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $M$ be a matroid on $E$. An element $e$ is a **loop of a matroid** $M$ if $\{e\}$ is a circuit, that is, if $\{e\}$ is dependent. Two different elements $e$ and $f$ are *parallel* if $\{e, f\}$ is a circuit.
:::

In a vector matroid a loop is an element with the zero vector, and two elements are parallel exactly when their vectors are nonzero and one is a multiple of the other. In the cycle matroid of a graph the circuits are the edge sets of the cycles. A cycle is dependent, and when we remove one edge of a cycle, a path remains, which is a forest. Conversely, a minimal dependent set contains a cycle and so is equal to it. The loops of $M(G)$ are the loops of $G$, and two edges are parallel in $M(G)$ exactly when they are parallel edges of $G$. This is the source of the words.

In the matroid of @sec:mtd-opening the circuits are $abc$, $cde$ and $abde$. There are no loops and no parallel elements.

## The three laws of circuits

::: theorem thm:mtd-circuits (The laws of circuits) {lean="none: Mathlib has `Matroid.IsCircuit.elimination`; the converse is planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $E$ be a finite set.

1. The family $\mathcal{C}$ of circuits of a matroid on $E$ has three laws:
   - (C1) $\emptyset \notin \mathcal{C}$;
   - (C2) if $C_1, C_2 \in \mathcal{C}$ and $C_1 \subseteq C_2$, then $C_1 = C_2$;
   - (C3) if $C_1, C_2 \in \mathcal{C}$, $C_1 \neq C_2$ and $e \in C_1 \cap C_2$, then some $C_3 \in \mathcal{C}$ has $C_3 \subseteq (C_1 \cup C_2) \setminus \{e\}$.
2. Conversely, let $\mathcal{C}$ be a family of subsets of $E$ with (C1), (C2) and (C3). Then the sets that contain no member of $\mathcal{C}$ are the independent sets of a matroid on $E$, and $\mathcal{C}$ is its family of circuits.
:::

Law (C3) is the *elimination law*: two circuits through $e$ have a circuit in their union that avoids $e$.

::: proof
Part 1. (C1) holds since $\emptyset$ is independent. (C2) holds since each proper subset of $C_2$ is independent. For (C3) we use the rank function. Since $C_1 \neq C_2$ and $C_1 \not\subseteq C_2$ by (C2), the set $C_1 \cap C_2$ is a proper subset of $C_1$, so it is independent. A circuit $C$ has $r(C) = \lvert C \rvert - 1$, since $C$ minus one element is a base of $C$. By (R3),
$$ r(C_1 \cup C_2) \le r(C_1) + r(C_2) - r(C_1 \cap C_2) = \lvert C_1 \rvert + \lvert C_2 \rvert - 2 - \lvert C_1 \cap C_2 \rvert = \lvert C_1 \cup C_2 \rvert - 2 . $$
If $(C_1 \cup C_2) \setminus \{e\}$ were independent, its rank $\lvert C_1 \cup C_2 \rvert - 1$ would exceed $r(C_1 \cup C_2)$, against (R2). So it is dependent, and it contains a circuit $C_3$.

Part 2. Let $\mathcal{I}$ be the family of the sets that contain no member of $\mathcal{C}$. (I1) holds by (C1), and (I2) is clear. First a lemma. *If $I \in \mathcal{I}$, $e \notin I$ and $I \cup \{e\} \notin \mathcal{I}$, then $I \cup \{e\}$ contains exactly one member of $\mathcal{C}$, and this member contains $e$.* Each member of $\mathcal{C}$ inside $I \cup \{e\}$ contains $e$, since $I$ contains none. If two different members $C$ and $C'$ lay in $I \cup \{e\}$, then (C3) would give a member of $\mathcal{C}$ inside $(C \cup C') \setminus \{e\} \subseteq I$, which is false.

Now we prove (I3) by induction on $k = \lvert I \setminus J \rvert$, for all pairs $I, J \in \mathcal{I}$ with $\lvert I \rvert < \lvert J \rvert$. If $k = 0$, then $I \subsetneq J$, and each $e \in J \setminus I$ has $I \cup \{e\} \subseteq J$, so $I \cup \{e\} \in \mathcal{I}$. Let $k \ge 1$, and suppose that $I \cup \{e\} \notin \mathcal{I}$ for each $e \in J \setminus I$. Let $C_e$ be the member of $\mathcal{C}$ in $I \cup \{e\}$ given by the lemma. Take one $f \in J \setminus I$. The set $C_f$ does not lie in $J$, since $J \in \mathcal{I}$, so it holds an element $x \in I \setminus J$. Put $I' = (I \cup \{f\}) \setminus \{x\}$. The only member of $\mathcal{C}$ in $I \cup \{f\}$ is $C_f$, and it contains $x$, so $I' \in \mathcal{I}$. Also $\lvert I' \rvert = \lvert I \rvert < \lvert J \rvert$ and $\lvert I' \setminus J \rvert = k - 1$. By induction some $g \in J \setminus I'$ has $I' \cup \{g\} \in \mathcal{I}$. Here $g \neq f$, and $g \notin I$, since $I \cap J \subseteq I'$. So $C_g$ exists. If $x \notin C_g$, then $C_g \subseteq I' \cup \{g\}$, which is false. So $x \in C_g$. The sets $C_f$ and $C_g$ are different, since $g \in C_g$ and $g \notin I \cup \{f\}$. Both contain $x$. By (C3) a member of $\mathcal{C}$ lies in
$$ (C_f \cup C_g) \setminus \{x\} \subseteq (I \setminus \{x\}) \cup \{f, g\} = I' \cup \{g\} , $$
which is false. This proves (I3).

The circuits of the matroid $(E, \mathcal{I})$ are the minimal sets that contain a member of $\mathcal{C}$. These are the minimal members of $\mathcal{C}$, and by (C2) each member of $\mathcal{C}$ is minimal. So the circuits are exactly the members of $\mathcal{C}$.
:::

## The fundamental circuit

::: proposition prop:mtd-fundamental (Fundamental circuit) {lean="none: Mathlib has `Matroid.fundCircuit`; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $M$ be a matroid, let $I$ be independent, and let $e \notin I$ with $I \cup \{e\}$ dependent. Then $I \cup \{e\}$ contains exactly one circuit $C(e, I)$, and $e \in C(e, I)$. For $f \in I \cup \{e\}$, the set $(I \cup \{e\}) \setminus \{f\}$ is independent exactly when $f \in C(e, I)$. In particular, if $B$ is a base and $e \notin B$, then $(B \cup \{e\}) \setminus \{f\}$ is a base exactly when $f \in C(e, B)$.
:::

::: proof
The set $I \cup \{e\}$ is dependent, so it contains a circuit. Each circuit in it contains $e$, since $I$ is independent. If it contained two different circuits, (C3) would give a circuit inside $I$. So the circuit $C(e, I)$ is unique. If $f \in C(e, I)$, then $(I \cup \{e\}) \setminus \{f\}$ contains no circuit, since the only circuit of $I \cup \{e\}$ contains $f$; so it is independent. If $f \notin C(e, I)$, then $(I \cup \{e\}) \setminus \{f\}$ contains $C(e, I)$ and is dependent. For a base $B$ and $e \notin B$, the set $B \cup \{e\}$ is dependent by maximality, and $(B \cup \{e\}) \setminus \{f\}$ has $\lvert B \rvert$ elements, so it is a base exactly when it is independent (@prop:mtd-bases).
:::

The circuit $C(e, B)$ is the **fundamental circuit** of $e$ with respect to the base $B$. For a spanning tree $T$ of a connected graph and an edge $e \notin T$, it is the unique cycle of $T \cup \{e\}$ (@prop:tree-exchange). For a vector matroid with base $B$, write $\varphi(e) = \sum_{b \in B} \lambda_b \varphi(b)$. Then $C(e, B) = \{e\} \cup \{ b : \lambda_b \neq 0 \}$, the support of the relation.

::: example ex:mtd-k4-circuits (The circuits of $K_4$)
Let the vertices of $K_4$ be $1, 2, 3, 4$, and name each edge by its ends. The cycle matroid $M(K_4)$ has rank $3$ and seven circuits: the four triangles
$$ \{12, 13, 23\}, \quad \{12, 14, 24\}, \quad \{13, 14, 34\}, \quad \{23, 24, 34\} , $$
and the three cycles of length 4, $\{12, 23, 34, 14\}$, $\{12, 24, 34, 13\}$ and $\{13, 23, 24, 14\}$. Take the star $T = \{12, 13, 14\}$ as base. The fundamental circuits of the three other edges are the triangles $C(23, T) = \{12, 13, 23\}$, $C(24, T) = \{12, 14, 24\}$ and $C(34, T) = \{13, 14, 34\}$. Eliminate $12$ from the first two: the union minus $12$ is $\{13, 23, 14, 24\}$, which is a cycle of length 4. Eliminate $13$ from this cycle and the triangle $\{13, 14, 34\}$: the union minus $13$ is $\{14, 23, 24, 34\}$. The edge $14$ lies on no cycle inside this set, so the only circuit in it is the triangle $\{23, 24, 34\}$.
:::

## Strong elimination

Law (C3) gives a circuit that avoids $e$, but says nothing about which other elements it contains. A stronger form puts a chosen element into it. @fig:mtd-circuits shows it in a graph.

::: proposition prop:mtd-strong-elimination (Strong elimination) {lean="none: Mathlib has `Matroid.IsCircuit.strong_elimination`; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $C_1$ and $C_2$ be different circuits of a matroid, let $e \in C_1 \cap C_2$, and let $f \in C_1 \setminus C_2$. Then some circuit $C_3$ has $f \in C_3 \subseteq (C_1 \cup C_2) \setminus \{e\}$.
:::

::: proof
Suppose that the statement fails, and among all failing choices of $C_1, C_2, e, f$ take one with $\lvert C_1 \cup C_2 \rvert$ smallest. By (C3) there is a circuit $C_3 \subseteq (C_1 \cup C_2) \setminus \{e\}$, and $f \notin C_3$ since the choice fails. The circuit $C_3$ does not lie in $C_1$: it would then be a proper subset of $C_1$, since $e \notin C_3$, against (C2). So $C_3$ holds an element $g \in C_2 \setminus C_1$.

Now look at $C_2$ and $C_3$, with $g \in C_2 \cap C_3$ and $e \in C_2 \setminus C_3$. Their union lies in $C_1 \cup C_2$ and misses $f$, so $\lvert C_2 \cup C_3 \rvert < \lvert C_1 \cup C_2 \rvert$. By the choice of the smallest failure, some circuit $C_4$ has $e \in C_4 \subseteq (C_2 \cup C_3) \setminus \{g\}$.

Last, look at $C_1$ and $C_4$, with $e \in C_1 \cap C_4$ and $f \in C_1 \setminus C_4$, since $f \notin C_2 \cup C_3$. Their union lies in $C_1 \cup C_2$ and misses $g$, since $g \notin C_1$ and $g \notin C_4$. So $\lvert C_1 \cup C_4 \rvert < \lvert C_1 \cup C_2 \rvert$, and some circuit $C_5$ has $f \in C_5 \subseteq (C_1 \cup C_4) \setminus \{e\} \subseteq (C_1 \cup C_2) \setminus \{e\}$. This contradicts the failure of $C_1, C_2, e, f$.
:::

::: figure fig:mtd-circuits {fig=d13-mtd-circuits width=0.9}
Elimination in a graph made of two vertices $u$, $v$ and three paths between them: the edge $e = uv$, a path through the left and a path through the right. Left: the cycle $C_1$ through $e$ and the left path. Middle: the cycle $C_2$ through $e$ and the right path. Right: the cycle $C_3$ in $(C_1 \cup C_2) \setminus \{e\}$. Each edge $f$ of the left path lies in $C_1 \setminus C_2$ and in $C_3$, as strong elimination promises.
:::

::: check chk:mtd-circuits

1. Find all circuits of the cycle matroid of the graph with three vertices, the edges $12$, $23$, $13$, and a loop at the vertex $1$.
2. In the matroid of @sec:mtd-opening, find the fundamental circuits of $c$ and of $e$ with respect to the base $abd$.
3. Show that in a vector matroid two different circuits $C_1$, $C_2$ through $e$ give a relation that is zero on $e$, and use it to explain (C3) for vectors.
:::
