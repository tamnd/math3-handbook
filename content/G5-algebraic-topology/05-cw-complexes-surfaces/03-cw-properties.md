---
title: Properties of CW complexes
---

This section proves the facts about CW complexes that the rest of the volume uses. Compact sets meet only finitely many cells. Finite complexes are compact and Hausdorff. CW pairs have the homotopy extension property, as Chapter 1 promised, and so a contractible subcomplex can be collapsed to a point. The section ends with the contractible space $S^\infty$.

## Compact sets and finite complexes

::: theorem thm:cw-compact-finite (Compact sets meet finitely many cells) {lean="none: this library has not stated it yet"}
Let $X$ be a CW complex.

1. Each compact subset $C$ of $X$ meets only finitely many open cells. In particular $C$ lies in some skeleton $X^n$.
2. Each closed cell meets only finitely many open cells.
3. $X$ is compact exactly when it is finite.
:::

::: proof
For part 1, choose one point $x_\alpha \in C \cap e_\alpha$ for each open cell $e_\alpha$ that meets $C$, and let $P$ be the set of these points. We show that each subset $T \subseteq P$ is closed in $X$. By condition 3 of @def:cw-complex it is enough to show that $T \cap X^n$ is closed in $X^n$, by induction on $n$. For $n = 0$ this holds, since $X^0$ is discrete. Let $n \ge 1$, and let $\alpha \in J_n$. The set $T$ has at most one point in $e_\alpha$. So the preimage of $T \cap X^n$ in $D^n_\alpha$ is $\varphi_\alpha^{-1}(T \cap X^{n-1})$, together with at most one point of $\operatorname{int} D^n_\alpha$. The first set is closed by the induction, since $\varphi_\alpha$ is continuous. By part 3 of @lem:cw-attach, $T \cap X^n$ is closed.

Hence $P$ is closed in $X$, and each subset of $P$ is closed in $P$, so $P$ is a discrete space. As a closed subset of the compact space $C$, it is compact (@thm:tcpt-closed-subset). A compact discrete space is finite. So $C$ meets finitely many open cells, and $C$ lies in $X^n$ for the largest dimension $n$ of these cells.

For part 2, a closed cell is compact, as the image of $D^n$. For part 3, a finite complex is the union of its finitely many closed cells, by part 2 of @lem:cw-topology. Each closed cell is compact, so their union is compact. Conversely, if $X$ is compact, part 1 with $C = X$ shows that $X$ has finitely many cells.
:::

Part 2 is the property "closure finite". Some partitions of a space into open cells fail it. The closed disc $D^2$ is the union of the open disc and of the points of $S^1$. This is not a CW structure, since the closed $2$-cell meets infinitely many $0$-cells. In a CW complex the attaching map of each cell runs through only finitely many cells of lower dimension.

The cell structure of a compact space can be large. The torus has the structure with $1$, $2$ and $1$ cells, and the finer structure of @fig:cw-skeleta with $4$, $8$ and $4$ cells. But by part 3, each structure on the torus is finite.

::: proposition prop:cw-finite-hausdorff (Finite complexes are Hausdorff) {lean="none: the statement uses a CW complex as a space of its own, which Mathlib does not have"}
A finite CW complex is a compact Hausdorff space.
:::

::: proof
Compactness is part 3 of @thm:cw-compact-finite. We show by induction on $n$ that $X^n$ is Hausdorff. The discrete space $X^0$ is Hausdorff. Let $n \ge 1$, and let $X^{n-1}$ be Hausdorff. Let $Y$ be the disjoint union of $X^{n-1}$ and the finitely many balls $D^n_\alpha$, and let $q \colon Y \to X^n$ be the quotient map. The space $Y$ is compact Hausdorff, since $X^{n-1}$ is a finite complex, compact by part 3 of @thm:cw-compact-finite and Hausdorff by the induction.

First, $q$ is a closed map. Let $C \subseteq Y$ be closed, and let $C_0 = C \cap X^{n-1}$ and $C_\alpha = C \cap D^n_\alpha$. Each set $\varphi_\alpha(C_\alpha \cap S^{n-1})$ is compact, so it is closed in the Hausdorff space $X^{n-1}$ (@thm:tcpt-compact-closed). Let $B$ be the union of $C_0$ and these finitely many sets, a closed subset of $X^{n-1}$. The set $q^{-1}(q(C))$ meets $X^{n-1}$ in $B$, and it meets $D^n_\alpha$ in $C_\alpha \cup \varphi_\alpha^{-1}(B)$. Both sets are closed, so $q(C)$ is closed. In particular each point of $X^n$ is closed, as the image of a point.

Now let $u \neq w$ be points of $X^n$. Their fibres $q^{-1}(u)$ and $q^{-1}(w)$ are disjoint closed subsets of $Y$. A compact Hausdorff space is normal (@thm:sax-compact-normal), so there are disjoint open sets $U \supseteq q^{-1}(u)$ and $W \supseteq q^{-1}(w)$. The sets $U' = X^n \setminus q(Y \setminus U)$ and $W' = X^n \setminus q(Y \setminus W)$ are open, since $q$ is closed. They contain $u$ and $w$. A point $z$ in both would have its fibre inside $U \cap W = \emptyset$, which is impossible for a point of the image. So $U'$ and $W'$ separate $u$ and $w$.
:::

Every CW complex is Hausdorff, and even normal. We do not need this, and we refer to Hatcher for the proof [@hatcher2002, Proposition A.3]. All surfaces of this chapter are finite complexes, so for them @prop:cw-finite-hausdorff is enough.

## The homotopy extension property

Section 1.6 proved the homotopy extension property for a disc and its boundary (@thm:htpy-disc-hep), and for a graph and a subgraph that contains all vertices (@lem:htpy-graph-hep). It promised the same for all CW pairs. The proof below builds the retraction of @lem:htpy-hep-retraction one dimension at a time, with the formula of @thm:htpy-disc-hep on each cell.

::: theorem thm:cw-hep (CW pairs have the homotopy extension property) {lean="none: the proof needs the homotopy extension property of a disc and its boundary sphere, which this library has not stated yet"}
Let $A$ be a subcomplex of a CW complex $X$. Then $X \times \{ 0 \} \cup A \times I$ is a retract of $X \times I$, so the pair $(X, A)$ has the homotopy extension property.
:::

::: proof
Write $A^n = A \cap X^n$, and let $R_n = X^n \times \{ 0 \} \cup A^n \times I$. We build retractions $\rho_n \colon X^n \times I \to R_n$ such that $\rho_n$ agrees with $\rho_{n-1}$ on $X^{n-1} \times I$.

For $n = 0$, let $\rho_0(x, t) = (x, t)$ for $x \in A^0$, and $\rho_0(x, t) = (x, 0)$ for $x \notin A^0$. It is continuous, since $X^0$ is discrete.

Let $n \ge 1$, and let $\rho_{n-1}$ be given. On $X^{n-1} \times I$ let $\rho_n = \rho_{n-1}$. On the closed cell of an $n$-cell $\alpha$ of $A$, let $\rho_n$ be the identity. For an $n$-cell $\alpha$ not in $A$, let $r$ be the retraction of $D^n \times I$ onto $D^n \times \{ 0 \} \cup S^{n-1} \times I$ from @thm:htpy-disc-hep. Define $\sigma_\alpha$ on $D^n \times \{ 0 \} \cup S^{n-1} \times I$ by
$$ \sigma_\alpha(y, 0) = (\Phi_\alpha(y), 0) , \qquad \sigma_\alpha(y, s) = \rho_{n-1}(\varphi_\alpha(y), s) \quad (y \in S^{n-1}) . $$
The two formulas agree on $S^{n-1} \times \{ 0 \}$, since $\rho_{n-1}$ fixes $X^{n-1} \times \{ 0 \}$. So $\sigma_\alpha$ is continuous, by the pasting lemma for two closed sets (@thm:tmap-pasting). Let $\rho_n(\Phi_\alpha(x), t) = \sigma_\alpha(r(x, t))$ for $x \in \operatorname{int} D^n$.

Each point of $X^n \times I$ lies in exactly one of the sets $X^{n-1} \times I$ and $e_\alpha \times I$, so $\rho_n$ is well defined. For $x \in S^{n-1}$ we have $r(x, t) = (x, t)$, so $\sigma_\alpha r$ agrees with $\rho_{n-1} (\Phi_\alpha \times \mathrm{id})$ on $S^{n-1} \times I$. Hence $\rho_n (\Phi_\alpha \times \mathrm{id}) = \sigma_\alpha r$ on all of $D^n \times I$, which is continuous. The quotient map $X^{n-1} \sqcup \bigsqcup_\alpha D^n_\alpha \to X^n$ stays a quotient map after the product with $I$ (@lem:htpy-quotient-product). So $\rho_n$ is continuous (@thm:spq-quotient-universal).

The values of $\rho_n$ lie in $R_n$. On a cell of $A$ this is clear. On a cell not in $A$, the map $\sigma_\alpha$ takes values in $X^n \times \{ 0 \}$ and in the image of $\rho_{n-1}$, which is $R_{n-1} \subseteq R_n$. The map $\rho_n$ fixes $R_n$. A point $(\Phi_\alpha(x), 0)$ is fixed, since $r(x, 0) = (x, 0)$. A point of $A^n \times I$ lies in the closed cell of a cell of $A$, where $\rho_n$ is the identity, or in $A^{n-1} \times I$, which $\rho_{n-1}$ fixes.

Now define $\rho \colon X \times I \to X \times I$ by $\rho = \rho_n$ on $X^n \times I$. This is well defined, since the maps agree. For each cell $\alpha$ of dimension $n$, the map $\rho (\Phi_\alpha \times \mathrm{id}) = \rho_n (\Phi_\alpha \times \mathrm{id})$ is continuous. So $\rho$ is continuous, by part 3 of @lem:cw-topology and @lem:htpy-quotient-product. Its image is $X \times \{ 0 \} \cup A \times I$, and it fixes this set. Since $A$ is closed, @lem:htpy-hep-retraction gives the homotopy extension property.
:::

The proof never composes infinitely many maps. Each point of $X \times I$ lies in some $X^n \times I$, and there $\rho$ is the finite construction $\rho_n$. For a graph and a subgraph that contains all vertices, $\rho_0$ is the identity and $\rho_1$ is the retraction of @lem:htpy-graph-hep. @exr:cw-hep-deformation asks you to make $\rho$ into a deformation retraction.

## Collapsing a contractible subcomplex

::: proposition prop:cw-quotient-contractible (Collapsing a contractible subcomplex) {lean="none: the proof needs the homotopy extension property of a CW pair, which this library has not stated yet"}
Let $A$ be a contractible subcomplex of a CW complex $X$. Then the quotient map $q \colon X \to X/A$ is a homotopy equivalence.
:::

::: proof
The pair $(X, A)$ has the homotopy extension property by @thm:cw-hep. Then @thm:htpy-collapse applies.
:::

The quotient $X/A$ is again a CW complex. Its cells are the cells of $X$ outside $A$, together with one $0$-cell, the image of $A$. The attaching maps are those of $X$, followed by $q$ [@hatcher2002, Chapter 0]. For a connected graph and a maximal tree, the result is the bouquet of @prop:htpy-graph-wedge.

A second example uses the structure of @fig:cw-skeleta on the torus. Its $1$-skeleton has $4$ vertices and $8$ edges. Three edges that form a path through the $4$ vertices form a tree $A$, which is contractible by @lem:htpy-tree. The quotient $T^2/A$ has $1$ vertex, $5$ edges and $4$ squares, and it has the homotopy type of the torus. The alternating count stays $1 - 5 + 4 = 0$. A collapse of a tree with $k$ edges removes $k$ vertices and $k$ edges, so it never changes this count.

## The infinite sphere

The circle is not contractible, since its group is $\mathbb{Z}$ (@thm:fgrp-circle). No sphere $S^n$ is contractible, a fact that needs homology for $n \ge 2$. The union $S^\infty$ of all spheres is different.

::: proposition prop:cw-s-infinity (The infinite sphere is contractible) {lean="none: Mathlib has no infinite sphere"}
The space $S^\infty$ is contractible.
:::

::: proof
Recall from @sec:cw-complexes that $S^\infty$ is the set of unit vectors $x = (x_1, x_2, \ldots)$ with finitely many nonzero terms. Let $s(x) = (0, x_1, x_2, \ldots)$ be the shift, and let $e_1 = (1, 0, 0, \ldots)$. For $t \in I$ let
$$ F(x, t) = \frac{(1 - t) x + t s(x)}{|(1 - t) x + t s(x)|} , \qquad G(x, t) = \frac{(1 - t) s(x) + t e_1}{|(1 - t) s(x) + t e_1|} . $$
The denominators are never $0$. Let $x_k$ be the first nonzero term of $x$. The $k$-th term of $s(x)$ is $x_{k-1} = 0$, or $0$ if $k = 1$. So the $k$-th term of $(1 - t) x + t s(x)$ is $(1 - t) x_k$, which is nonzero for $t < 1$, and for $t = 1$ the vector is $s(x) \neq 0$. In the second formula, the first term is $t$ and the rest is $(1 - t) s(x)$, so the vector is nonzero.

Both maps are continuous. By condition 3 of @def:cw-complex, the map from the disjoint union of the spheres $S^n$ onto $S^\infty$ is a quotient map, and so is its product with $I$, by @lem:htpy-quotient-product. On $S^n \times I$ both formulas are continuous maps into $S^{n+1}$, followed by the inclusion of $S^{n+1}$, which is continuous by part 1 of @lem:cw-topology. So $F$ is a homotopy from the identity to $s$, and $G$ is a homotopy from $s$ to the constant map at $e_1$. Joined, they contract $S^\infty$.
:::

The proof uses room that no finite sphere has: the shift moves $S^n$ into the larger sphere $S^{n+1}$, away from the point $e_1$. The space $\mathbb{R}P^\infty$ is the quotient of $S^\infty$ by $x \mapsto -x$, and @sec:cw-fundamental-group shows that its group is $\mathbb{Z}/2$. So $\mathbb{R}P^\infty$ is not contractible.

::: check chk:cw-properties
1. The real line with the vertices $\mathbb{Z}$ and the edges $[k, k+1]$ is a CW complex. Which open cells meet the compact set $[-\frac12, \frac52]$?
2. Let $X$ be the circle with two vertices and two edges, and let $A$ be one closed edge. Is $A$ contractible? Which space is $X/A$, and which map does @prop:cw-quotient-contractible make a homotopy equivalence?
3. Compute $F(x, \frac12)$ in the proof of @prop:cw-s-infinity for $x = e_1$.
:::
