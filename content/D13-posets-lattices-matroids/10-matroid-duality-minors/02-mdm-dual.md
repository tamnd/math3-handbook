---
title: The dual
---

@sec:mdm-opening found that the complements of the bases of one cycle matroid are the bases of another. This section proves the same for every matroid. Then it finds the circuits of the new matroid and explains them in graphs and in plane graphs. The dual matroid has its home, as a concept, in C7, Chapter 8. Here we build it from the laws of rank of Chapter 8.

## The dual matroid

::: theorem thm:mdm-dual (The dual matroid) {lean="none: Mathlib has `Matroid.dual`, `Matroid.dual_isBase_iff` and `Matroid.dual_dual`; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $M$ be a matroid on $E$ with rank function $r$. For $A \subseteq E$ put
$$ r^{*}(A) = \lvert A \rvert - r(E) + r(E \setminus A) . $$ {#eq:mdm-dual-rank}

1. The map $r^{*}$ obeys (R1), (R2) and (R3) of @thm:mtd-rank. So it is the rank function of a matroid $M^{*}$ on $E$, the *dual* of $M$.
2. A set $A \subseteq E$ is independent in $M^{*}$ exactly when $E \setminus A$ contains a base of $M$. The bases of $M^{*}$ are the sets $E \setminus B$ for the bases $B$ of $M$.
3. $r(M^{*}) = \lvert E \rvert - r(M)$, and $(M^{*})^{*} = M$.
:::

::: proof
Part 1. (R1): apply (R3) to the sets $A$ and $E \setminus A$. Their union is $E$ and their intersection is empty, so $r(E) \le r(A) + r(E \setminus A)$. Hence $r^{*}(A) \ge \lvert A \rvert - r(A) \ge 0$. Also $r(E \setminus A) \le r(E)$ by (R2), so $r^{*}(A) \le \lvert A \rvert$.

(R2): let $e \notin A$. Then
$$ r^{*}(A \cup \{e\}) - r^{*}(A) = 1 + r(E \setminus (A \cup \{e\})) - r(E \setminus A) \ge 0 , $$
since $r(E \setminus A) \le r(E \setminus (A \cup \{e\})) + 1$ by @eq:mtd-unit. If $A \subseteq B$, we add the elements of $B \setminus A$ one at a time, and $r^{*}$ does not decrease at any step.

(R3): let $A, B \subseteq E$. The complements obey $E \setminus (A \cup B) = (E \setminus A) \cap (E \setminus B)$ and $E \setminus (A \cap B) = (E \setminus A) \cup (E \setminus B)$. So (R3) for $r$, applied to $E \setminus A$ and $E \setminus B$, gives
$$ r(E \setminus (A \cup B)) + r(E \setminus (A \cap B)) \le r(E \setminus A) + r(E \setminus B) . $$
Add $\lvert A \cup B \rvert + \lvert A \cap B \rvert = \lvert A \rvert + \lvert B \rvert$ and subtract $2 r(E)$ on both sides. The result is (R3) for $r^{*}$. Now part 2 of @thm:mtd-rank gives the matroid $M^{*}$.

Part 2. By part 2 of @thm:mtd-rank, $A$ is independent in $M^{*}$ exactly when $r^{*}(A) = \lvert A \rvert$, that is, when $r(E \setminus A) = r(E)$. A base of the set $E \setminus A$ is an independent set. When its size is $r(E)$, it is a base of $M$ by part 1 of @prop:mtd-bases. Conversely, if $E \setminus A$ contains a base of $M$, then $r(E \setminus A) = r(E)$. This proves the first claim. For the second claim, let $A$ be independent in $M^{*}$ and let $B \subseteq E \setminus A$ be a base of $M$. Then $A \subseteq E \setminus B$, and $E \setminus B$ is independent in $M^{*}$. So the maximal independent sets of $M^{*}$ are among the sets $E \setminus B$. Each of them is maximal: they all have the size $\lvert E \rvert - r(M)$, and an independent set of $M^{*}$ lies in one of them.

Part 3. The first claim is part 2. For the second, use @eq:mdm-dual-rank twice, with $r^{*}(E) = \lvert E \rvert - r(E)$:
$$ \begin{aligned} (r^{*})^{*}(A) &= \lvert A \rvert - r^{*}(E) + r^{*}(E \setminus A) \\ &= \lvert A \rvert - \lvert E \rvert + r(E) + \lvert E \setminus A \rvert - r(E) + r(A) = r(A) . \end{aligned} $$
A matroid is determined by its rank function, so $(M^{*})^{*} = M$.
:::

The proof uses only the laws of rank, so it gives the dual of every matroid, also with no drawing. Here are the extreme cases.

- If $E = \emptyset$, the only base is $\emptyset$, and $M^{*} = M$.
- The bases of the uniform matroid $U_{k,n}$ of @def:mtd-uniform are the sets of size $k$. Their complements are the sets of size $n - k$, so $U_{k,n}^{*} = U_{n-k,n}$. In particular $U_{2,4}^{*} = U_{2,4}$.
- In $U_{0,n}$ each element is a loop, and the only base is $\emptyset$. Its dual is $U_{n,n}$, where $E$ itself is the only base.

For the matroid $M(G)$ of @sec:mdm-opening, the bases of $M(G)^{*}$ are the eight complements of spanning trees, such as $\{b, d\}$. @sec:mdm-opening saw them as the spanning trees of $G^{*}$.

::: definition def:mdm-cocircuit (Cocircuit and coloop) {lean="none: Mathlib has `Matroid.IsCocircuit` and `Matroid.IsColoop`; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $M$ be a matroid on $E$. A **cocircuit** of $M$ is a circuit of $M^{*}$. A **coloop** of $M$ is a loop of $M^{*}$.
:::

By part 2 of @thm:mdm-dual, $e$ is a coloop when $E \setminus \{e\}$ contains no base of $M$, that is, when $e$ lies in every base of $M$. A loop lies in no base. Each matroid has a base, so no element is both a loop and a coloop. By part 3, the coloops of $M^{*}$ are the loops of $M$.

## Cocircuits and hyperplanes

::: proposition prop:mdm-cocircuits (Cocircuits) {lean="none: Mathlib has `Matroid.isCocircuit_iff_minimal_compl_nonspanning`; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $M$ be a matroid on $E$ and let $D \subseteq E$. These three conditions are equivalent.

1. $D$ is a cocircuit of $M$.
2. $D$ meets every base of $M$, and no proper subset of $D$ meets every base of $M$.
3. $E \setminus D$ is a hyperplane of $M$.
:::

::: proof
A set $X$ meets every base of $M$ exactly when $E \setminus X$ contains no base, that is, when $r(E \setminus X) < r(E)$. By part 2 of @thm:mdm-dual, these are the sets that are dependent in $M^{*}$. The cocircuits are the minimal dependent sets of $M^{*}$, so 1 and 2 are equivalent.

Now we show that 2 and 3 are equivalent. If $X \subseteq Y$ and $X$ meets every base, then $Y$ meets every base. So condition 2 says that $r(E \setminus D) < r(E)$ and that $r((E \setminus D) \cup \{e\}) = r(E)$ for each $e \in D$. Suppose that 2 holds and put $H = E \setminus D$. The set $D$ is not empty, since $\emptyset$ meets no base. By @eq:mtd-unit, $r(H \cup \{e\}) \le r(H) + 1$ for $e \in D$, so $r(H) = r(E) - 1$. No element outside $H$ keeps the rank of $H$, so $\operatorname{cl}(H) = H$ by @def:mtd-closure. Thus $H$ is a hyperplane. Conversely, let $H = E \setminus D$ be a hyperplane. Then $r(H) = r(E) - 1 < r(E)$. For $e \in D$ we have $e \notin \operatorname{cl}(H)$, so $r(H \cup \{e\}) = r(H) + 1 = r(E)$. This is condition 2.
:::

Take again the graph $G$ of @sec:mdm-opening, with $a = 12$, $b = 13$, $c = 23$, $d = 24$, $e = 34$. Its hyperplanes are the flats of rank 2: $cde$, $abc$, $be$, $ad$, $bd$ and $ae$. So $M(G)$ has the six cocircuits
$$ ab, \quad de, \quad acd, \quad bce, \quad ace, \quad bcd . $$
Each of them is the set of edges that leave a set of vertices: $ab$ leaves $\{1\}$, $de$ leaves $\{4\}$, $acd$ leaves $\{2\}$, $bce$ leaves $\{3\}$, $ace$ leaves $\{1, 3\}$ and $bcd$ leaves $\{1, 2\}$. Each of them is also the edge set of a cycle of $G^{*}$ in @fig:mdm-trees. The next two propositions explain both facts.

## Bonds in graphs

In this chapter a graph may have loops and parallel edges, and it need not be connected. As in @eq:mtd-graph-rank, $c(A)$ is the number of components of the graph $(V, A)$, for a set $A$ of edges.

::: definition def:mdm-bond (Bond) {lean="none: Mathlib has no bonds of graphs; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $G$ be a graph with edge set $E$. A **bond** of $G$ is a set $D \subseteq E$ with $c(E \setminus D) > c(E)$ such that no proper subset of $D$ has this property.
:::

So a bond is a minimal set of edges whose removal raises the number of components. An edge $e$ forms a bond $\{e\}$ exactly when it is a [[bridge|bridge]]. A loop lies in no bond, since removing a loop never changes the components. In a connected graph a bond is a [[graph-cut|cut]], the set of edges between a set $S$ of vertices and $V \setminus S$, as in the example above.

::: proposition prop:mdm-bonds (Bonds are cocircuits) {lean="none: Mathlib has no bonds of graphs; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $G$ be a graph with edge set $E$. The bonds of $G$ are the cocircuits of $M(G)$. For each bond $D$, $c(E \setminus D) = c(E) + 1$.
:::

::: proof
Let $n$ be the number of vertices. By @eq:mtd-graph-rank, $r(A) = n - c(A)$. So $c(E \setminus D) > c(E)$ holds exactly when $r(E \setminus D) < r(E)$, that is, when $D$ meets every base of $M(G)$. The minimal such sets are the bonds by @def:mdm-bond and the cocircuits by @prop:mdm-cocircuits. For a bond $D$ the set $E \setminus D$ is a hyperplane, so $r(E \setminus D) = r(E) - 1$ and $c(E \setminus D) = c(E) + 1$.
:::

The coloops of $M(G)$ are the bridges of $G$: they lie in every spanning forest. In the example, $ace$ is a bond. Removing it leaves the edges $b$ and $d$, two components $\{1, 3\}$ and $\{2, 4\}$.

::: pitfall pit:mdm-two-duals
This volume has a dual for posets and a dual for matroids, and they do not match. For a poset $P$, the dual poset $P^{*}$ of @exr:lnx-dual has the order reversed, and Chapter 6 writes $L^{*}$ for the dual lattice. For a matroid $M$, $M^{*}$ is the dual matroid. The lattice of flats $L(M^{*})$ of @def:glt-lattice-of-flats is in general not the dual lattice $L(M)^{*}$. For $U_{2,3}$ the lattice of flats has five elements: $\emptyset$, the three sets with one element and $E$. The dual $U_{1,3}$ has only the two flats $\emptyset$ and $E$. For a graph, $G^{*}$ is the dual graph, and it needs a drawing.
:::

## Plane graphs

D3 defines the dual graph $G^{*}$ of a connected plane graph $G$ (@def:kur-dual). D3 draws graphs with no loops and no parallel edges, but the construction uses only the drawing. So we use it for plane multigraphs too. A loop is drawn as a closed polygonal arc through its vertex. For each face of $G$ there is one vertex of $G^{*}$ inside the face. For each edge $e$ there is one edge $e^{*}$, whose arc crosses the arc of $e$ once and meets no other part of $G$. The arcs of $G^{*}$ meet each other only at common ends. We need three facts about drawings.

- Euler's formula $n - m + f = 2$ holds for a connected plane multigraph with $n$ vertices, $m$ edges and $f$ faces. Indeed, put two new vertices on the arc of each edge. The result is a plane graph with no loops and no parallel edges, with $n + 2m$ vertices, $3m$ edges and the same faces. Now apply @thm:euler-formula to it.
- $G^{*}$ is connected. The proof in @prop:kur-dual-faces uses only the drawing.
- Let $C$ be a cycle of a plane multigraph, and let an arc cross one edge of $C$ once and meet no other point of $C$. Then the two ends of the arc lie on different sides of $C$. Indeed, $C$ is drawn as a closed polygon, and by the remark after @thm:col-jordan, the two sides of an edge of $C$ lie in the two different regions. Each end of the arc is joined to one side of the crossing edge by a piece of the arc that avoids $C$.

::: proposition prop:mdm-plane-dual (The dual of a plane graph) {lean="none: needs the faces of plane drawings, which Mathlib does not have"}
Let $G$ be a connected plane multigraph with edge set $E$, and let $G^{*}$ be its dual graph. Then the map $e \mapsto e^{*}$ is an isomorphism from $M(G)^{*}$ onto $M(G^{*})$. That is, a set $S \subseteq E$ is a base of $M(G)^{*}$ exactly when $\{ e^{*} : e \in S \}$ is a base of $M(G^{*})$.
:::

::: proof
Let $G$ have $n$ vertices, $m$ edges and $f$ faces. We write $S^{*} = \{ e^{*} : e \in S \}$. Both $G$ and $G^{*}$ are connected, so the bases of their cycle matroids are their spanning trees. By Euler's formula, $m - (n - 1) = f - 1$.

Let $T$ be a spanning tree of $G$. We show that $(E \setminus T)^{*}$ contains no cycle of $G^{*}$. Suppose that it contains a cycle $C^{*}$, with $C \subseteq E \setminus T$. The cycle $C^{*}$ is a closed polygon. It meets $G$ only where an edge $e^{*}$ of $C^{*}$ crosses its edge $e \in C$. So no vertex of $G$ lies on $C^{*}$, and no arc of an edge of $T$ meets $C^{*}$. The tree $T$ joins all vertices of $G$ by arcs that avoid $C^{*}$, so by @thm:col-jordan all vertices of $G$ lie on one side of $C^{*}$. But take $e \in C$. Its arc crosses the edge $e^{*}$ of $C^{*}$ once and meets no other point of $C^{*}$. By the third fact, the ends of $e$ lie on different sides of $C^{*}$. If $e$ is a loop, its one end would lie on both sides. In each case we have a contradiction. So $(E \setminus T)^{*}$ is a forest in $G^{*}$ with $m - n + 1 = f - 1$ edges. The graph $G^{*}$ is connected and has $f$ vertices, so this forest has one component by @prop:tree-forest-edges. Thus it is a spanning tree of $G^{*}$.

Conversely, let $S^{*}$ be a spanning tree of $G^{*}$. We show that $E \setminus S$ contains no cycle of $G$. Suppose that $C \subseteq E \setminus S$ is a cycle. The arcs of $S^{*}$ avoid $C$, since the arc of $s^{*}$ meets $G$ only on the arc of $s$, and the vertices of $G^{*}$ lie in faces of $G$. So all vertices of $G^{*}$ lie on one side of $C$. But for $e \in C$, the arc of $e^{*}$ crosses $e$ once and meets no other point of $C$, so its ends lie on different sides of $C$. This is a contradiction. So $E \setminus S$ is a forest with $m - f + 1 = n - 1$ edges, a spanning tree of $G$.

The first part sends each base $T$ of $M(G)$ to the base $(E \setminus T)^{*}$ of $M(G^{*})$. The second part shows that each base of $M(G^{*})$ has this form. By part 2 of @thm:mdm-dual, the bases of $M(G)^{*}$ are the sets $E \setminus T$, so the claim follows.
:::

So $M(G^{*})$ depends only on $M(G)$, not on the drawing. Two drawings of one graph can give dual graphs that are not isomorphic, and @exr:mdm-two-drawings shows a case. Their cycle matroids are isomorphic. With @prop:mdm-bonds we get the second fact of the example above: the cycles of $G^{*}$ are the sets $D^{*}$ for the bonds $D$ of $G$.

::: check chk:mdm-dual

1. Find the coloops of the matroid of a tree with $n$ vertices, and find its dual.
2. Use @eq:mdm-dual-rank to compute $r^{*}(\{c\})$ and $r^{*}(\{a, b\})$ for the graph $G$ above.
3. Why does the cycle matroid of a graph with a loop have a dual with a coloop? Which edge of $G^{*}$ belongs to a loop of a plane graph $G$?
:::
