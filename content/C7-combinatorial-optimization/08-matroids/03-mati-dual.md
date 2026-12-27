---
title: Dual matroids and minors
---

The complete graph $K_4$ has six edges, and a spanning tree has three. So the complement of a spanning tree also has three edges. Take the path $12, 23, 34$. Its complement $13, 14, 24$ is the path $3, 1, 4, 2$, so it is a spanning tree again. Now take the star $12, 13, 14$. Its complement $23, 24, 34$ is a triangle. There are 20 sets of three edges. Four of them are triangles, and the other 16 are spanning trees. So the complements of the spanning trees are all sets of three edges except the four stars.

These complements are the bases of a matroid. This is a general fact, and it gives each matroid a partner.

## The dual matroid

::: theorem thm:mati-dual (The dual matroid) {lean="none: Mathlib has the dual matroid as Matroid.dual, with the operation M✶"}
Let $M$ be a matroid on $E$ with the rank function $r$. The sets $E \setminus B$, where $B$ is a base of $M$, are the bases of a matroid $M^*$ on $E$. It is called the **dual matroid** of $M$. Its rank function is
$$ r^*(S) = \lvert S \rvert + r(E \setminus S) - r(E) , $$ {#eq:mati-dual-rank}
and $(M^*)^* = M$.
:::

::: proof
Call $I \subseteq E$ *co-independent* if $E \setminus I$ contains a base of $M$. We show the three axioms for these sets. The empty set is co-independent, and so is each subset of a co-independent set.

For the exchange axiom let $I$ and $J$ be co-independent with $\lvert I \rvert < \lvert J \rvert$. Let $B'$ be a base in $E \setminus J$. The set $B' \setminus I$ is independent. Since $E \setminus I$ contains a base, we can extend $B' \setminus I$ inside $E \setminus I$ to a base $B$. Suppose that $J \setminus I \subseteq B$. The sets $J \setminus I$ and $B' \setminus I$ are disjoint, and $B' \cap I \subseteq I \setminus J$. So
$$ \lvert B \rvert \ge \lvert J \setminus I \rvert + \lvert B' \setminus I \rvert \ge \lvert J \setminus I \rvert + \lvert B' \rvert - \lvert I \setminus J \rvert > \lvert B' \rvert , $$
and this is impossible for two bases. So there is an element $e \in J \setminus I$ with $e \notin B$. Then $B \subseteq E \setminus (I + e)$, and $I + e$ is co-independent.

So the co-independent sets form a matroid $M^*$. A set is co-independent exactly if it lies in some $E \setminus B$, and all these sets have the same size. So they are the bases of $M^*$. If we take complements twice, we get the bases of $M$ again.

For the rank let $S \subseteq E$. The largest co-independent subsets of $S$ are the sets $S \setminus B$ for which $\lvert S \cap B \rvert$ is as small as possible. We have $\lvert S \cap B \rvert = r(E) - \lvert B \setminus S \rvert$, and $\lvert B \setminus S \rvert \le r(E \setminus S)$. Equality is possible: extend a maximal independent subset of $E \setminus S$ to a base. So the smallest value of $\lvert S \cap B \rvert$ is $r(E) - r(E \setminus S)$, and @eq:mati-dual-rank follows.
:::

::: example ex:mati-k4-dual (A matroid that is its own dual)
Give each edge of $K_4$ the name of the opposite edge: $12$ and $34$ change places, and so do $13$ and $24$, and $14$ and $23$. The star $12, 13, 14$ becomes $34, 24, 23$, and this is a triangle. The bases of the dual matroid are all sets of three edges except the stars. With the new names they are all sets of three edges except the triangles. So $M(K_4)^*$ is $M(K_4)$ with other names for the elements.

Check the rank formula for the star $S = \{12, 13, 14\}$. The rest is a triangle with the rank 2, so $r^*(S) = 3 + 2 - 3 = 2$. The star is a circuit of the dual matroid.
:::

An element that is in no base is a loop. An element that is in *each* base is a loop of $M^*$, and we call it a [coloop]{.idx}. In a graph the coloops are the bridges. The circuits of $M^*$ are the sets that meet each base of $M$ and have no proper subset of this kind. In a connected graph these are the minimal sets of edges whose removal disconnects it, as for the star above.

## Plane graphs

For a plane graph the partner can be drawn. Recall the dual graph $G^*$ of a connected plane graph $G$ (@def:kur-dual): it has a vertex in each face of $G$, and for each edge $e$ of $G$ an edge $e^*$ that crosses $e$. @fig:mati-dual shows an example.

::: figure fig:mati-dual {fig=c7-mati-dual width=0.75}
A plane graph (solid lines, round vertices) and its dual graph (dashed lines, square vertices, one of them outside). The thick solid edges are a spanning tree $T$. The thick dashed edges cross the edges that are not in $T$, and they form a spanning tree of the dual graph.
:::

The graph has 5 vertices, 7 edges and 4 faces. The spanning tree has 4 edges, and the 3 other edges are crossed by a spanning tree of the dual graph. No face is cut off, because $T$ has no cycle that could enclose it.

::: proposition prop:mati-planar-dual (The dual of a plane graph) {lean="none: needs the faces of plane drawings, which Mathlib does not have"}
Let $G$ be a connected plane graph with the dual graph $G^*$. A set $T$ of edges is a spanning tree of $G$ if and only if the edges $e^*$ with $e \notin T$ form a spanning tree of $G^*$. So $M(G)^*$ is the matroid $M(G^*)$, with the name $e$ for $e^*$.
:::

::: proof
Let $G$ have $n$ vertices, $m$ edges and $f$ faces, so $n - m + f = 2$ (@thm:euler-formula). For a set $T$ of edges let $T' = \{e^* : e \notin T\}$. We need two facts.

*If $T$ is a spanning tree, $T'$ has no cycle.* A cycle in $T'$ is a closed polygon in the plane. It crosses an edge $e$ of $G$ exactly once, so the two ends of $e$ are on different sides of it (@thm:col-jordan). The tree $T$ has a path between these ends. The path must cross the polygon, but the edges of $T'$ meet only edges of $G$ that are not in $T$.

*If $T'$ is a spanning tree of $G^*$, $T$ has no cycle.* This is the same argument with the roles exchanged. A cycle in $T$ is a closed polygon, and an edge $e^*$ that crosses it has its ends on different sides. The tree $T'$ joins them without crossing an edge of $T$.

Now count. If $T$ is a spanning tree, then $T'$ has $m - (n - 1) = f - 1$ edges and no cycle. The graph $G^*$ has $f$ vertices, so $T'$ is a spanning tree (@prop:tree-forest-edges). Conversely, if $T'$ is a spanning tree of $G^*$, then $T$ has $m - (f - 1) = n - 1$ edges and no cycle, so it is a spanning tree of $G$. So the bases of $M(G)^*$ are the bases of $M(G^*)$.
:::

A bridge of $G$ has the same face on both sides, so it becomes a loop of $G^*$, as it must. The graph $K_4$ has a plane drawing with a triangle outside and a vertex in the middle, and its dual graph is $K_4$ again. For a graph that is not planar the dual matroid still exists, but it is not the matroid of a graph. Whitney proved this, and we do not need it [@oxley2011].

## Minors

What happens to a matroid when we remove elements? There are two ways. In a graph we can delete an edge, or we can merge its two ends to one vertex.

::: definition def:mati-minor (Deletion and contraction)
Let $M$ be a matroid on $E$ with the rank function $r$, and let $S \subseteq E$.

1. The *deletion* $M \setminus S$ is the matroid on $E \setminus S$ whose independent sets are the independent sets of $M$ that do not meet $S$.
2. Choose a maximal independent subset $K$ of $S$. The *contraction* $M / S$ is the matroid on $E \setminus S$ in which $I$ is independent if and only if $I \cup K$ is independent in $M$.

A **minor of a matroid** is a matroid that we get from it by deletions and contractions.
:::

The axioms for the deletion are clear, and its rank function is $r$ on the subsets of $E \setminus S$. For the contraction we must show that the choice of $K$ does not matter.

::: lemma lem:mati-contraction (Contraction) {lean="none: Mathlib has the contraction as Matroid.contract"}
The contraction $M / S$ is a matroid, it does not depend on the choice of $K$, and its rank function is
$$ r_{M / S}(I) = r(I \cup S) - r(S) \qquad (I \subseteq E \setminus S) . $$ {#eq:mati-contraction-rank}
:::

::: proof
Let $I \subseteq E \setminus S$. Extend $K$ inside $I \cup S$ to an independent set $K \cup I'$ with $r(I \cup S)$ elements. Since $K$ is maximal in $S$, we have $I' \subseteq I$, and $\lvert I' \rvert = r(I \cup S) - r(S)$. The set $I'$ is independent in $M / S$. No larger subset $I''$ of $I$ is, since $K \cup I''$ would be an independent subset of $I \cup S$ with more than $r(I \cup S)$ elements. So the largest subset of $I$ that is independent in $M / S$ has $r(I \cup S) - r(S)$ elements. This number does not depend on $K$, and $I$ is independent if and only if it is equal to $\lvert I \rvert$.

For the exchange axiom let $I, J$ be independent in $M / S$ with $\lvert I \rvert < \lvert J \rvert$. Then $I \cup K$ and $J \cup K$ are independent in $M$, and some element $e$ of $J \cup K$ that is not in $I \cup K$ can be added to $I \cup K$. It is in $J \setminus I$. The other axioms are clear.
:::

If $e$ is not a loop, then $K = \{e\}$, and $r_{M/e}(I) = r(I + e) - 1$. We need this form in Section 8.5. If $e$ is a loop, then $K = \emptyset$, and $M / e = M \setminus e$. Here and later we write $e$ for $\{e\}$ after these signs.

Duality exchanges the two operations: $(M \setminus S)^* = M^* / S$. The proof is a computation with the two rank formulas (@exr:mati-dual-minors). For a plane graph we can see it: when we delete an edge, two faces become one.

::: check chk:mati-dual
1. What is the dual of the uniform matroid $U_{k,n}$?
2. Compute $r^*(\{b, h\})$ for the matroid of the opening graph. What does the answer say about the vertex 4?
3. Find the bases of $M / a$ for the matroid $M$ of a triangle with the edges $a, b, c$.
4. Show that $r(E) + r^*(E) = \lvert E \rvert$. Which formula do you get for a connected plane graph?
:::
