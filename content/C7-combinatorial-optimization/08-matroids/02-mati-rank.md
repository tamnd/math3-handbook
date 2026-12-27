---
title: Rank and circuits
---

Take the edges $c, f, g, i, h$ of the opening graph. How many of them can we keep without a cycle? The edges $f, g, i$ form the triangle 3, 5, 6, and the other two hang on it. So we can keep four. In general a set $S$ of edges leaves some number of components on the $n$ vertices, and a largest forest in $S$ has $n$ minus this number of edges (@prop:tree-forest-edges). For $S = \{c, f, g, h, i\}$ the components are $\{1, 3, 4, 5, 6\}$ and $\{2\}$, and $6 - 2 = 4$. Such a number exists in each matroid.

## The rank function

Let $M = (E, \mathcal{I})$ be a matroid. We write $S + e$ for $S \cup \{e\}$ and $S - e$ for $S \setminus \{e\}$. D12 proved that all maximal independent subsets of a set $S$ have the same size (after @def:grd-matroid-base). This number gets a name as a function of $S$.

::: definition def:mati-rank (Rank function)
The **rank function of a matroid** $M$ on $E$ assigns to each set $S \subseteq E$ the largest size $r(S)$ of an independent subset of $S$. With several matroids we write $r_M$, or $r_1$ and $r_2$. The rank of $M$ is $r(E)$.
:::

So a set $S$ is independent exactly if $r(S) = \lvert S \rvert$. In the matroid of a graph with $n$ vertices, $r(S) = n - c(S)$, where $c(S)$ is the number of components of the graph $(V, S)$. In the matroid of the columns of a matrix, $r(S)$ is the rank of the matrix with these columns.

We use one consequence of the equal sizes again and again: *each independent subset of $S$ can be extended inside $S$ to an independent set with $r(S)$ elements*. Add elements of $S$ until no more fits.

::: lemma lem:mati-no-gain (No gain) {lean="none: not in Mathlib in this form"}
Let $S, T \subseteq E$ with $r(S + e) = r(S)$ for each $e \in T$. Then $r(S \cup T) = r(S)$.
:::

::: proof
Let $K$ be a maximal independent subset of $S$. For $e \in T \setminus S$ the set $K + e$ is dependent, because $r(S + e) = \lvert K \rvert$. So $K$ is also maximal in $S \cup T$.
:::

::: theorem thm:mati-rank-axioms (The axioms of the rank) {lean="none: Mathlib has the third axiom as Matroid.eRk_inter_add_eRk_union_le"}
Let $E$ be a finite set, and let $r$ be a function from the subsets of $E$ to the integers. Then $r$ is the rank function of a matroid on $E$ if and only if for all $S, T \subseteq E$:

1. $0 \le r(S) \le \lvert S \rvert$;
2. if $S \subseteq T$, then $r(S) \le r(T)$;
3. $r(S \cup T) + r(S \cap T) \le r(S) + r(T)$.

The matroid is unique. Its independent sets are the sets $S$ with $r(S) = \lvert S \rvert$.
:::

::: proof
Let $r$ be the rank function of a matroid. The first two properties are clear from the definition. For the third one let $K$ be a maximal independent subset of $S \cap T$, and extend it to an independent subset $B$ of $S \cup T$ with $r(S \cup T)$ elements. Then $B \cap S \cap T = K$, because $K$ is maximal. The sets $B \cap S$ and $B \cap T$ are independent, and their union is $B$. So
$$ r(S) + r(T) \ge \lvert B \cap S \rvert + \lvert B \cap T \rvert = \lvert B \rvert + \lvert B \cap S \cap T \rvert = r(S \cup T) + r(S \cap T) . $$
We also saw that the independent sets are the sets with $r(S) = \lvert S \rvert$. So a matroid with this rank function is unique. The converse, that the three properties give a matroid, is @exr:mati-rank-to-independent. Until then we use only the direction that is proved here.
:::

A function with the third property is called *submodular*. Equality is possible, and strict inequality too. In the opening graph let $S = \{b, c\}$ and $T = \{b, h\}$. Then $r(S \cup T) + r(S \cap T) = 2 + 1$ and $r(S) + r(T) = 2 + 2$, because $b, c, h$ form a cycle. The two sets help each other to nothing new.

::: pitfall pit:mati-maximal (Maximal is not largest for two matroids)
In one matroid each maximal independent subset of $S$ is a largest one. For two matroids this is false. The set $\{a, b, c, d\}$ of Section 8.1 is a maximal common independent set, and $\{c, e, f, g, h\}$ is larger.
:::

## Circuits

::: definition def:mati-circuit (Circuit)
A **circuit of a matroid** is a dependent set $C$ such that $C - e$ is independent for each $e \in C$. An element $e$ is a *loop* if $\{e\}$ is a circuit. Two elements $e \neq f$ that are not loops are *parallel* if $\{e, f\}$ is a circuit.
:::

Each dependent set contains a circuit: take out elements as long as the set stays dependent. In the matroid of a graph the circuits are the edge sets of the cycles. A loop of the graph is a cycle with one edge, and two parallel edges form a cycle with two edges. This is where the words come from.

A tree plus one edge has exactly one cycle, and we may remove any edge of this cycle (@prop:tree-exchange). The same holds in each matroid. The algorithm for two matroids is built on this lemma.

::: lemma lem:mati-unique-circuit (One new circuit) {lean="none: Mathlib has the unique circuit as Matroid.fundCircuit"}
Let $I$ be independent and $I + e$ dependent. Then $I + e$ contains exactly one circuit $C$. It contains $e$. For $y \in I$ the set $I - y + e$ is independent if and only if $y \in C$.
:::

::: proof
Since $I + e$ is dependent, it contains a circuit. Let $C$ be any circuit in $I + e$. It is not a subset of $I$, so $e \in C$.

Let $y \in I$, and let $I - y + e$ be independent. Then $C \not\subseteq I - y + e$, so $y \in C$. Conversely let $y \in C$ and $y \neq e$. The set $C - y$ is independent. Extend it inside $I + e$ to an independent set $J$ with $r(I + e) = \lvert I \rvert$ elements. The element $y$ is not in $J$, since otherwise $C \subseteq J$. So $J = I + e - y$, and this set is independent.

So $C$ consists of $e$ and of all $y \in I$ for which $I - y + e$ is independent. This description does not depend on the choice of $C$, so there is only one circuit.
:::

If $e$ is a loop, then $C = \{e\}$, and no exchange is possible.

## Four kinds of matroids

@fig:mati-rank shows a matroid of each kind that we use, with one circuit.

::: figure fig:mati-rank {fig=c7-mati-rank width=0.98}
Four matroids, and in each one a circuit in color. (a) The edges of a graph: a cycle. (b) Vectors in the plane: three vectors of which no two are parallel. (c) A partition of five elements in two classes with the limits 2 and 1: three elements of the first class. (d) A bipartite graph: the vertices 1, 2, 3 have only two neighbors, and any two of them can be matched.
:::

*Graphs* and *vectors* are known from D12. For the vectors the exchange axiom is the exchange lemma of A1 (@thm:exchange). The colors of Section 8.1 give the third kind.

::: definition def:mati-partition (Partition matroid)
Let $E$ be the union of disjoint sets $E_1, \dots, E_k$, and let $d_1, \dots, d_k \ge 0$ be integers. The **partition matroid** with these classes and limits has the independent sets
$$ \mathcal{I} = \{ I \subseteq E : \lvert I \cap E_i \rvert \le d_i \ \text{ for } i = 1, \dots, k \} . $$
:::

This is a matroid. The first two axioms are clear. If $I, J \in \mathcal{I}$ and $\lvert I \rvert < \lvert J \rvert$, then some class has $\lvert I \cap E_i \rvert < \lvert J \cap E_i \rvert \le d_i$, and an element of $J \setminus I$ in this class can be added to $I$. The rank is
$$ r(S) = \sum_{i=1}^{k} \min \{ \lvert S \cap E_i \rvert, \, d_i \} . $$ {#eq:mati-partition-rank}
The circuits are the sets of $d_i + 1$ elements of one class $E_i$. With all limits equal to 1, $r(S)$ is the number of classes that $S$ meets. For the edges with colors this is the number of colors in $S$.

*Matchings.* Let $G$ be a bipartite graph with the sides $X$ and $Y$. Call a set $I \subseteq X$ independent if some matching covers all vertices of $I$. These sets are a matroid on $X$, the [transversal matroid]{.idx} of $G$. The exchange axiom is not evident here. We prove it in @exr:mati-transversal with the unions of Section 8.7, and we do not use it before. By the theorem of Hall (@thm:hall), a circuit is a set $C \subseteq X$ with fewer than $\lvert C \rvert$ neighbors that has no proper subset of this kind.

::: example ex:mati-ranks (Two ranks of the same sets)
Take the opening graph with the edges $d, f, g, i$ in the color 4, and let $r_1$ be the rank for the graph and $r_2$ for the colors. For $S = \{a, b, c, e, h\}$ the graph has the components $\{1, 2, 4, 5\}$, $\{3\}$, $\{6\}$, so $r_1(S) = 6 - 3 = 3$. The colors in $S$ are 1, 2, 3, 5, so $r_2(S) = 4$. For the rest $T = \{d, f, g, i\}$ we get $r_1(T) = 3$, since $f, g, i$ form a cycle, and $r_2(T) = 1$. The set $T$ has the circuit $\{f, g, i\}$ in the first matroid. In the second one each pair of its elements is a circuit.
:::

::: check chk:mati-rank
1. What is the rank function of the uniform matroid $U_{k,n}$, and what are its circuits?
2. In the opening graph, let $I = \{a, b, c, d\}$. Find the circuit in $I + f$, and all sets $I - y + f$ that are forests.
3. Let $r(S + e) = r(S)$. Show that $r(T + e) = r(T)$ for each $T \supseteq S$.
4. A matroid on $E$ has no circuits. Which matroid is it?
:::
