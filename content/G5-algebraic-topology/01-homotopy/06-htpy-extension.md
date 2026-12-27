---
title: The homotopy extension property
---

This section proves that the collapse of one edge of a graph is a homotopy equivalence, by one property of the pair (graph, edge), and then collapses whole trees at once.

## The property

::: definition def:htpy-hep (Homotopy extension property)
Let $A \subseteq X$. The pair $(X, A)$ has the **homotopy extension property** when for each map $f \colon X \to Y$ and each homotopy $H \colon A \times I \to Y$ with $H_0 = f$ on $A$, there is a homotopy $F \colon X \times I \to Y$ with $F_0 = f$ and $F = H$ on $A \times I$.
:::

::: lean def:htpy-hep
:::

So a homotopy of the part $A$ can be extended to a homotopy of the whole, if its start already extends. When $A$ is closed, the sets $X \times \{ 0 \}$ and $A \times I$ are closed in $X \times I$, and $f$ and $H$ together form one map $h$ on their union, by the pasting lemma. The property then asks for an extension of $h$ to $X \times I$.

::: lemma lem:htpy-hep-retraction (The property by a retraction) {lean="none: this library has not stated it yet"}
Let $A$ be closed in $X$. Then $(X, A)$ has the homotopy extension property exactly when $X \times \{ 0 \} \cup A \times I$ is a retract of $X \times I$.
:::

::: proof
Write $R = X \times \{ 0 \} \cup A \times I$. If $\rho \colon X \times I \to R$ is a retraction, then $F = h \rho$ extends each map $h \colon R \to Y$. Conversely, apply the property with $Y = R$, to $f(x) = (x, 0)$ and to $H(a, t) = (a, t)$. The extension $F \colon X \times I \to R$ fixes each point of $R$, so it is a retraction.
:::

::: theorem thm:htpy-disc-hep (The disc and its boundary) {lean="none: the proof needs an explicit retraction of the cylinder over the disc onto its base and side, and it is long"}
For $n \ge 1$ the pair $(D^n, S^{n-1})$ has the homotopy extension property. A retraction $r$ of $D^n \times I$ onto $D^n \times \{ 0 \} \cup S^{n-1} \times I$ is the projection from the point $(0, 2)$ of $\mathbb{R}^n \times \mathbb{R}$:
$$ r(x, t) = \begin{cases} \Bigl( \dfrac{2x}{2 - t}, 0 \Bigr) & |x| \le 1 - t/2 , \\[2ex] \Bigl( \dfrac{x}{|x|}, 2 - \dfrac{2 - t}{|x|} \Bigr) & |x| \ge 1 - t/2 . \end{cases} $$
:::

::: proof
The point $r(x, t)$ is where the ray from $(0, 2)$ through $(x, t)$ meets the bottom or the side of the cylinder. @exr:htpy-disc-hep-proof asks you to check that the two formulas agree where $|x| = 1 - t/2$, that $r$ maps into the bottom and the side, and that $r$ fixes them. Then @lem:htpy-hep-retraction gives the property.
:::

For $n = 1$ the theorem says that $(I, \{ 0, 1 \})$ has the property, after the change of variable $s = (1 + x)/2$. This is the case that graphs need.

## Collapsing a contractible subspace

::: theorem thm:htpy-collapse (Collapsing a contractible subspace) {lean="none: the proof needs the homotopy extension property of the pair, and it is long"}
Let $(X, A)$ have the homotopy extension property, and let $A$ be contractible. Then the quotient map $q \colon X \to X/A$ is a homotopy equivalence.
:::

The proof has four steps.

1. Extend a contraction of $A$ to a homotopy $F$ of $X$ that maps $A$ into $A$ at each time.
2. Pass $F$ to the quotient, as a homotopy $\bar{F}$ of $X/A$.
3. Define a homotopy inverse $g$ of $q$ from $F_1$, which is constant on $A$.
4. Check that $g q \simeq \mathrm{id}_X$ by $F$ and $q g \simeq \mathrm{id}_{X/A}$ by $\bar{F}$.

::: proof
Step 1. Since $A$ is contractible, there is a homotopy $H \colon A \times I \to A$ from $\mathrm{id}_A$ to a constant map. Apply the homotopy extension property to $f = \mathrm{id}_X$ and to $H$, viewed as a homotopy into $X$. This gives $F \colon X \times I \to X$ with $F_0 = \mathrm{id}_X$ and $F = H$ on $A \times I$. So $F_t(A) \subseteq A$ for each $t$, and $F_1(A)$ is one point.

Step 2. For each $t$ the map $q F_t$ is constant on $A$, since $F_t(A) \subseteq A$. So @cor:htpy-quotient-homotopy, applied to $q \circ F$, gives a homotopy $\bar{F}$ of $X/A$ with $\bar{F}_t q = q F_t$. Then $\bar{F}_0 = \mathrm{id}_{X/A}$.

Step 3. The map $F_1$ is constant on $A$, so by @thm:spq-quotient-universal there is a map $g \colon X/A \to X$ with $g q = F_1$.

Step 4. We have $g q = F_1 \simeq F_0 = \mathrm{id}_X$ by $F$. Next, $q g q = q F_1 = \bar{F}_1 q$, and $q$ is onto, so $q g = \bar{F}_1 \simeq \bar{F}_0 = \mathrm{id}_{X/A}$ by $\bar{F}$.
:::

## Graphs

A finite graph is a space made from a finite set of vertices and finitely many copies of $I$, its edges, by gluing each end of each edge to a vertex. A subgraph is a union of vertices and edges with their ends. A tree is a connected graph in which no closed walk of positive length uses each of its edges once, and a maximal tree of $G$ is a tree that contains all vertices of $G$. Chapter 3 treats graphs in detail; here we need three facts.

::: lemma lem:htpy-graph-hep (Graphs and subgraphs) {lean="none: this library has no graphs as spaces yet"}
Let $G$ be a finite graph and $T$ a subgraph that contains all vertices of $G$. Then $(G, T)$ has the homotopy extension property.
:::

::: proof
We build a retraction $\rho$ of $G \times I$ onto $R = G \times \{ 0 \} \cup T \times I$, edge by edge. On $e \times I$ for an edge $e$ of $T$, and on $v \times I$ for a vertex $v$, let $\rho$ be the identity. On $e \times I$ for an edge $e$ not in $T$, let $\rho$ be the retraction of @thm:htpy-disc-hep for $n = 1$, with $e$ as $D^1$ and its ends as $S^0$. Its ends are vertices, so they lie in $T$, and $\rho$ maps $e \times I$ into $R$. Two pieces meet only in sets $v \times I$, where both are the identity. The space $G \times I$ is a quotient of the disjoint union of the pieces by @lem:htpy-quotient-product, so $\rho$ is continuous by @thm:spq-quotient-universal. Then @lem:htpy-hep-retraction applies.
:::

::: lemma lem:htpy-tree (Trees are contractible) {lean="none: this library has no graphs as spaces yet"}
A finite tree is contractible.
:::

::: proof
By induction on the number of edges. A tree with no edge is one vertex, since it is connected. Let $T$ have an edge. Take a walk $v_0, v_1, \dots, v_k$ in $T$ through distinct edges with $k$ as large as possible. Then $v_k$ lies on only one edge: another edge at $v_k$ would make the walk longer, or would give a closed walk of positive length through distinct edges. Let $e$ be the edge from $u = v_{k-1}$ to $v_k$, with $e(0) = u$, and let $T'$ be $T$ with $v_k$ and the inside of $e$ removed. The homotopy $H(e(s), t) = e((1 - t) s)$, with $H$ fixed on $T'$, is a deformation retraction of $T$ onto $T'$. So $T \simeq T'$, and $T'$ is a tree with one edge less.
:::

The proof also shows that a tree with $V$ vertices has $V - 1$ edges, since each step removes one vertex and one edge. A connected finite graph has a maximal tree: start with one vertex, and add an edge from the tree to a new vertex as long as there is one. Connectedness makes the process reach each vertex.

::: proposition prop:htpy-graph-wedge (A graph is a wedge of circles) {lean="none: this library has no graphs as spaces yet"}
Let $G$ be a connected finite graph with $V$ vertices and $E$ edges. Then $G$ has the homotopy type of a wedge of $E - V + 1$ circles.
:::

::: proof
Let $T$ be a maximal tree of $G$. By @lem:htpy-graph-hep, @lem:htpy-tree and @thm:htpy-collapse, $G \simeq G/T$. The tree has $V - 1$ edges, so $E - V + 1$ edges are not in $T$. In $G/T$ all vertices are one point, so $G/T$ is $E - V + 1$ copies of $I$ with all their ends glued to one point. Each copy becomes a circle (@prop:spq-circle), and the circles meet only at that point.
:::

In the theta graph the edge $c$ is a subgraph that contains all vertices, and it is contractible. The quotient $\Theta / c$ is the figure eight, so @lem:htpy-graph-hep and @thm:htpy-collapse prove @prop:htpy-theta. This also follows from $V = 2$ and $E = 3$. The letter B, drawn with vertices at the top, the middle and the bottom of its stem, has $V = 3$ and $E = 4$, and the letter A has $V = 5$ and $E = 5$, in agreement with @ex:htpy-letters. The edges of a tetrahedron form a graph with $V = 4$ and $E = 6$, so it has the homotopy type of a wedge of three circles.

## CW pairs, stated

The graphs are the first case of the CW complexes of Chapter 5, which are glued from discs of each dimension along their boundary spheres. Chapter 5 proves that a CW complex $X$ and a subcomplex $A$ form a pair $(X, A)$ with the homotopy extension property, by @thm:htpy-disc-hep cell by cell, as in @lem:htpy-graph-hep. Two more facts, which we state without proof, explain the role of the property. Hatcher proves both [@hatcher2002].

::: proposition prop:htpy-hep-retract (When an inclusion is a homotopy equivalence) {lean="none: the proof is long and is left to a later pass"}
Let $(X, A)$ have the homotopy extension property, and let the inclusion $A \to X$ be a homotopy equivalence. Then $A$ is a deformation retract of $X$.
:::

We also state without proof that for each map $f \colon X \to Y$ the bottom $X \times \{ 0 \}$ of the mapping cylinder is a closed copy of $X$ in $M_f$. The pair $(M_f, X)$ has the homotopy extension property, which we also state without proof [@hatcher2002, Chapter 0]. If $f$ is a homotopy equivalence, then so is the map $j$ of $X$ into $M_f$, since $f = r j$ with $r$ the homotopy equivalence of @thm:htpy-mapping-cylinder. So @prop:htpy-hep-retract makes $X$ a deformation retract of $M_f$, and $Y$ is one too. This gives the converse of @prop:htpy-common-retract.

::: proposition prop:htpy-retract-converse (Homotopy type by deformation retracts) {lean="none: the proof needs the mapping cylinder, which Mathlib does not have"}
Two spaces $X$ and $Y$ have the same homotopy type exactly when there is a space $Z$ that contains copies of both as deformation retracts.
:::

::: check chk:htpy-extension
1. Compute $r(x, t)$ of @thm:htpy-disc-hep for $n = 1$ at $(x, t) = (0, 1)$, $(\tfrac12, 1)$ and $(1, \tfrac12)$.
2. How many circles does @prop:htpy-graph-wedge give for the complete graph on $5$ vertices? For a cycle with $n$ vertices?
3. Let $A$ be a closed arc of $S^1$ that is not all of $S^1$. Which space is $S^1/A$, and what does @thm:htpy-collapse say about the quotient map?
:::
