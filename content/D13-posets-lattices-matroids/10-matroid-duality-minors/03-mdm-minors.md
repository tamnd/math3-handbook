---
title: Deletion and contraction
---

A graph gives smaller graphs in two ways: take an edge out, or shrink it to a point. This section does the same for a matroid. The two operations are dual to each other, and the order in which we apply them does not matter.

## The two operations

::: definition def:mdm-minor (Deletion, contraction and minors) {lean="none: Mathlib has `Matroid.delete`, `Matroid.contract` and `Matroid.IsMinor`; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $M$ be a matroid on $E$ with rank function $r$, and let $T \subseteq E$.

1. The *deletion* $M \setminus T$ is the restriction $M | (E \setminus T)$. Its rank function is $r(A)$ for $A \subseteq E \setminus T$.
2. The *contraction* $M / T$ is the matroid on $E \setminus T$ with the rank function
$$ r_{M/T}(A) = r(A \cup T) - r(T) \qquad (A \subseteq E \setminus T) . $$ {#eq:mdm-contraction-rank}
3. A *minor* of $M$ is a matroid that we get from $M$ by a finite sequence of deletions and contractions.

For one element we write $M \setminus e$ and $M / e$.
:::

The restriction is a matroid by @sec:mtd-rank. The map @eq:mdm-contraction-rank obeys the laws of @thm:mtd-rank. (R1): $r(A \cup T) \ge r(T)$ by (R2), and $r(A \cup T) \le r(T) + \lvert A \rvert$ by @eq:mtd-unit, applied once for each element of $A$. (R2) follows from (R2) for $r$. (R3): we have $(A \cup T) \cup (B \cup T) = (A \cup B) \cup T$ and $(A \cup T) \cap (B \cup T) = (A \cap B) \cup T$, so (R3) for $r$ gives (R3) for $r_{M/T}$ after we subtract $2 r(T)$. So $M / T$ is a matroid. Each minor is a matroid on a subset of $E$, and $M$ is a minor of itself.

The independent sets of $M / T$ have a simple form. Let $J$ be a base of $T$ in $M$. Then $T \subseteq \operatorname{cl}(J)$, so $r(I \cup T) = r(I \cup J)$ for $I \subseteq E \setminus T$. Hence $r_{M/T}(I) = \lvert I \rvert$ exactly when $r(I \cup J) = \lvert I \rvert + \lvert J \rvert$. That is, $I$ is independent in $M / T$ exactly when $I \cup J$ is independent in $M$.

If $e$ is a loop, then $r(\{e\}) = 0$ and $r(A \cup \{e\}) = r(A)$ for all $A$. So $M / e = M \setminus e$. If $e$ is a coloop, then $r(A \cup \{e\}) = r(A) + 1$ for each $A \subseteq E \setminus \{e\}$. Indeed, $r(E \setminus \{e\}) = r(E) - 1$, since $E \setminus \{e\}$ contains no base. If $r(A \cup \{e\}) = r(A)$, then (R3) for the sets $A \cup \{e\}$ and $E \setminus \{e\}$ would give $r(E) + r(A) \le r(A) + r(E) - 1$. Since also $r(\{e\}) = 1$, again $M / e = M \setminus e$.

::: proposition prop:mdm-minors (Laws of minors) {lean="none: Mathlib has `Matroid.dual_delete`, `Matroid.contract_contract` and `Matroid.contract_delete_comm`; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $M$ be a matroid on $E$, and let $S$ and $T$ be disjoint subsets of $E$.

1. $(M \setminus T)^{*} = M^{*} / T$ and $(M / T)^{*} = M^{*} \setminus T$.
2. $(M / S) / T = M / (S \cup T)$, $(M \setminus S) \setminus T = M \setminus (S \cup T)$ and $(M / S) \setminus T = (M \setminus T) / S$.
3. Each minor of $M$ is equal to $M / C \setminus D$ for some disjoint sets $C, D \subseteq E$.
:::

::: proof
Part 1. Let $A \subseteq E \setminus T$. The ground set of $M \setminus T$ is $E \setminus T$, so @eq:mdm-dual-rank gives
$$ r_{(M \setminus T)^{*}}(A) = \lvert A \rvert - r(E \setminus T) + r(E \setminus (A \cup T)) . $$
By @eq:mdm-contraction-rank and @eq:mdm-dual-rank for $M$,
$$ \begin{aligned} r_{M^{*}/T}(A) &= r^{*}(A \cup T) - r^{*}(T) \\ &= \bigl( \lvert A \cup T \rvert - r(E) + r(E \setminus (A \cup T)) \bigr) - \bigl( \lvert T \rvert - r(E) + r(E \setminus T) \bigr) . \end{aligned} $$
Since $A \cap T = \emptyset$, the two values agree. For the second claim, apply the first to $M^{*}$. Then $(M^{*} \setminus T)^{*} = M^{**} / T = M / T$ by part 3 of @thm:mdm-dual. Take duals on both sides.

Part 2. For $A \subseteq E \setminus (S \cup T)$,
$$ r_{(M/S)/T}(A) = \bigl( r(A \cup T \cup S) - r(S) \bigr) - \bigl( r(T \cup S) - r(S) \bigr) = r(A \cup S \cup T) - r(S \cup T) , $$
which is $r_{M / (S \cup T)}(A)$. The claim on deletions is clear. Both $(M / S) \setminus T$ and $(M \setminus T) / S$ have the rank $r(A \cup S) - r(S)$ on $A \subseteq E \setminus (S \cup T)$.

Part 3. By part 2 we may move each contraction in a sequence in front of each deletion, and then join the contractions into one and the deletions into one. The sets that we contract and delete are disjoint, since each step removes its elements.
:::

By part 1, a minor of $M^{*}$ is the dual of a minor of $M$: $(M / C \setminus D)^{*} = M^{*} \setminus C / D$.

## Graphs

For a graph $G$ and an edge $e$, the deletion $G \setminus e$ takes $e$ out; D3 writes $G - e$. The contraction $G / e$ of a matroid needs a version of the contraction of graphs that keeps all other edges. Let $e = uv$ with $u \neq v$. Then $G / e$ removes $e$, joins $u$ and $v$ into one new vertex, and keeps all other edges with the same names. An edge between $u$ and $v$ parallel to $e$ becomes a loop, and two edges $uw$ and $vw$ become parallel. If $e$ is a loop, $G / e = G \setminus e$. The contraction of @def:kcon-contraction removes these loops and parallel edges, so it is not the same graph.

The cycle matroid follows the graph: $M(G) \setminus e = M(G \setminus e)$ and $M(G) / e = M(G / e)$. The first holds since the cycles of $G \setminus e$ are the cycles of $G$ that avoid $e$. For the second, let $e = uv$ with $u \neq v$, and let $A \subseteq E \setminus \{e\}$. Joining $u$ and $v$ into one vertex has the same effect on the components as adding the edge $e$. So the graph $(V, A)$ of $G / e$ has $c(A \cup \{e\})$ components, and $G / e$ has $n - 1$ vertices. By @eq:mtd-graph-rank,
$$ r_{G/e}(A) = (n - 1) - c(A \cup \{e\}) = r(A \cup \{e\}) - 1 = r(A \cup \{e\}) - r(\{e\}) . $$
For a loop $e$ both sides are $M(G) \setminus e$. With part 2 of @prop:mdm-minors, each minor of $M(G)$ is the matroid of a graph that we get from $G$ by deleting and contracting edges. In particular, a minor of a cycle matroid is again a cycle matroid.

::: example ex:mdm-k4-minors (Two minors of $K_4$)
Name the edges of $K_4$ by their ends, $12, 13, 14, 23, 24, 34$, as in @fig:mdm-minors. Delete the edge $14$. The result is the graph of @sec:mdm-opening, with $a = 12$, $b = 13$, $c = 23$, $d = 24$, $e = 34$. Its matroid has rank 3, eight bases and the three circuits $abc$, $cde$ and $abde$. Now contract $14$ instead. The vertices $1$ and $4$ become one vertex $w$. The edges $12$ and $24$ become parallel edges between $w$ and $2$, and $13$ and $34$ become parallel edges between $w$ and $3$. The matroid $M(K_4) / 14$ has rank 2. Its circuits are the two parallel pairs $\{12, 24\}$ and $\{13, 34\}$ and the four triangles $\{x, y, 23\}$ with $x \in \{12, 24\}$ and $y \in \{13, 34\}$. Its bases are the $\binom{5}{2} - 2 = 8$ pairs that are not parallel.
:::

::: figure fig:mdm-minors {fig=d13-mdm-minors width=0.85}
Left: $K_4$ with the edge $14$ drawn thick. Middle: the deletion $K_4 \setminus 14$, the graph of @sec:mdm-opening. Right: the contraction $K_4 / 14$, where the vertices $1$ and $4$ became one vertex $w$. It has two pairs of parallel edges.
:::

## Flats of a contraction

Chapter 9 noted that an interval $[F, E]$ of the lattice of flats is again a lattice of flats (@prop:glt-intervals). Contraction gives the matroid.

::: proposition prop:mdm-contraction-flats (Flats of a contraction) {lean="none: Mathlib has `Matroid.contract` and `Matroid.IsFlat`, but not this statement; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $M$ be a matroid on $E$ and let $T \subseteq E$.

1. For $A \subseteq E \setminus T$, the closure of $A$ in $M / T$ is $\operatorname{cl}(A \cup T) \setminus T$.
2. The flats of $M / T$ are the sets $F \setminus T$ for the flats $F$ of $M$ with $T \subseteq F$. The map $F \mapsto F \setminus T$ is an isomorphism from the interval $[\operatorname{cl}(T), E]$ of $L(M)$ onto $L(M / T)$.
3. For $e \in E$, $L(M / e)$ is isomorphic to the interval $[\operatorname{cl}(\{e\}), E]$ of $L(M)$. If $e$ is a loop, this interval is all of $L(M)$.
:::

::: proof
Part 1. Let $x \in E \setminus (A \cup T)$. By @eq:mdm-contraction-rank, $r_{M/T}(A \cup \{x\}) = r_{M/T}(A)$ exactly when $r(A \cup T \cup \{x\}) = r(A \cup T)$, that is, when $x \in \operatorname{cl}(A \cup T)$.

Part 2. By part 1, $A \subseteq E \setminus T$ is a flat of $M / T$ exactly when $\operatorname{cl}(A \cup T) \setminus T = A$. Since $A \cup T \subseteq \operatorname{cl}(A \cup T)$, this holds exactly when $\operatorname{cl}(A \cup T) = A \cup T$, that is, when $A \cup T$ is a flat of $M$. So the flats of $M / T$ are the sets $F \setminus T$ for the flats $F \supseteq T$. A flat $F$ contains $T$ exactly when it contains $\operatorname{cl}(T)$, since the closure is a closure operator (@thm:mtd-closure) and $\operatorname{cl}(F) = F$. The map $F \mapsto F \setminus T$ has the inverse $A \mapsto A \cup T$, and both maps keep inclusions. So it is an isomorphism of posets.

Part 3 is part 2 with $T = \{e\}$. If $e$ is a loop, then $\operatorname{cl}(\{e\}) = \operatorname{cl}(\emptyset)$, the least flat of $M$.
:::

::: example ex:mdm-k4-interval (An interval in the flats of $K_4$)
The lattice $L(M(K_4))$ has $1 + 6 + 7 + 1$ flats. The seven flats of rank 2 are the four triangles and the three pairs of edges with no common end. The flats that contain $14$ are $\{14\}$, the triangles $\{12, 14, 24\}$ and $\{13, 14, 34\}$, the pair $\{14, 23\}$ and $E$. @fig:mdm-interval shows this interval. Remove $14$ from each of them. We get $\emptyset$, $\{12, 24\}$, $\{13, 34\}$, $\{23\}$ and $E \setminus \{14\}$, the five flats of the matroid $M(K_4) / 14$ of @ex:mdm-k4-minors.
:::

::: figure fig:mdm-interval {fig=d13-mdm-interval width=0.8}
The lattice of flats of $M(K_4)$. Each flat is named by its edges, and a bar separates two edges with no common end. The five thick flats form the interval above $\{14\}$. It is isomorphic to the lattice of flats of $M(K_4) / 14$.
:::

::: check chk:mdm-minors

1. Compute $U_{2,4} \setminus e$ and $U_{2,4} / e$ for an element $e$.
2. A coloop $e$ of $M$ is a loop of $M^{*}$. Check part 1 of @prop:mdm-minors in this case: why is $(M \setminus e)^{*} = M^{*} \setminus e$?
3. Find the flats of $M(K_4)$ above the flat $\{12, 34\}$. Which matroid is $M(K_4) / \{12, 34\}$?
:::
