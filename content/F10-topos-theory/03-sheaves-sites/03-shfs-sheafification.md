---
title: Sheafification
---

This section applies the plus construction twice. The result $\mathbf{a} P = P^{++}$ is a sheaf, and $P \to \mathbf{a} P$ is the best map from $P$ to a sheaf. We then find the maps that $\mathbf{a}$ inverts: those that are injective and surjective locally.

## The associated sheaf

::: lemma lem:shfs-plus-universal (Maps into a sheaf factor through the plus construction) {lean="none: Mathlib has this as CategoryTheory.GrothendieckTopology.plusLift, and this chapter has no Lean ties"}
Let $P$ be a presheaf and $F$ a sheaf on a site. For each map $\varphi \colon P \to F$ there is exactly one map $\psi \colon P^+ \to F$ with $\psi \eta_P = \varphi$.
:::

::: proof
By @thm:shfs-plus, $\eta_F \colon F \to F^+$ is an isomorphism. Let $\psi = \eta_F^{-1} \varphi^+$. By part 4 of @lem:shfs-plus-presheaf, $\psi \eta_P = \eta_F^{-1} \varphi^+ \eta_P = \eta_F^{-1} \eta_F \varphi = \varphi$.

Let $\psi'$ be a second map with $\psi' \eta_P = \varphi$, and let $z = [S, x] \in P^+(c)$. For $f \in S$, part 3 of @lem:shfs-plus-presheaf gives $\psi'(z) \cdot f = \psi'(z \cdot f) = \psi'(\eta_P(x_f)) = \varphi(x_f)$. The same holds for $\psi$. So $\psi(z)$ and $\psi'(z)$ agree on the covering sieve $S$, and they are equal since $F$ is separated.
:::

::: theorem thm:shfs-sheafification (Sheafification) {lean="none: Mathlib has the functor as CategoryTheory.presheafToSheaf and its adjunction as CategoryTheory.sheafificationAdjunction, and this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a site. For a presheaf $P$ let $\mathbf{a} P = P^{++}$, and let $\eta = \eta_{P^+} \eta_P \colon P \to \mathbf{a} P$.

1. $\mathbf{a} P$ is a sheaf. For each sheaf $F$ and each map $\varphi \colon P \to F$ there is exactly one map $\psi \colon \mathbf{a} P \to F$ with $\psi \eta = \varphi$.
2. $\mathbf{a}$ is a functor $\mathsf{PSh}(\mathcal{C}) \to \mathsf{Sh}(\mathcal{C}, J)$ and a left adjoint of the inclusion $i$. For each sheaf $F$, the unit $F \to \mathbf{a} F$ is an isomorphism, so $\mathsf{Sh}(\mathcal{C}, J)$ is a reflective subcategory.
3. The limit in $\mathsf{PSh}(\mathcal{C})$ of a diagram of sheaves is a sheaf.
4. $\mathbf{a}$ preserves finite limits.
:::

The sheaf $\mathbf{a} P$ is the **associated sheaf** of $P$, and $\mathbf{a}$ is *sheafification*. F6 builds the associated sheaf of a presheaf on a space with germs (@thm:shv-sheafification). On the open sets of a space both have the property of part 1, so they agree up to a unique isomorphism.

::: proof
The plan is to get part 1 from two plus steps and part 2 from universal arrows. For part 4, $P \mapsto P^+$ preserves finite limits, since $P^+(c)$ is a filtered colimit.

1. By @thm:shfs-plus, $P^+$ is separated, so $P^{++}$ is a sheaf. Let $\varphi \colon P \to F$. By @lem:shfs-plus-universal there is exactly one $\varphi_1 \colon P^+ \to F$ with $\varphi_1 \eta_P = \varphi$, and exactly one $\psi \colon P^{++} \to F$ with $\psi \eta_{P^+} = \varphi_1$. Then $\psi \eta = \varphi$. If $\psi' \eta = \varphi$, then $\psi' \eta_{P^+}$ is a map $\varphi_1'$ with $\varphi_1' \eta_P = \varphi$. So $\varphi_1' = \varphi_1$, and then $\psi' = \psi$.

2. Part 1 says that $\eta \colon P \to i \mathbf{a} P$ is a universal arrow from $P$ to $i$. By @thm:adj-universal-arrows, $P \mapsto \mathbf{a} P$ extends in exactly one way to a functor that is left adjoint to $i$, with unit $\eta$. For a sheaf $F$, the maps $\eta_F$ and $\eta_{F^+}$ are isomorphisms by @thm:shfs-plus, since $F^+ \cong F$ is a sheaf. As $i$ is full and faithful, the subcategory is reflective (@def:adj-reflective).

3. Let $D$ be a diagram of sheaves $F_k$, and let $L$ be its limit in $\mathsf{PSh}(\mathcal{C})$. It is formed at each stage (@thm:lim-pointwise), so we can take $L(d)$ to be the set of the compatible tuples $(u_k)_k$ with $u_k \in F_k(d)$ (@prop:lim-set). Let $S$ cover $c$. A family $(x_f)_{f \in S}$ for $L$ is a tuple of families $x^k$ for the $F_k$. It is matching if and only if each $x^k$ is matching. So
$$ \operatorname{Match}(S, L) \cong \lim_k \operatorname{Match}(S, F_k) , $$
and this bijection is natural in $S$ and in the diagram. Each restriction $F_k(c) \to \operatorname{Match}(S, F_k)$ is a bijection, and their limit is the restriction $L(c) \to \operatorname{Match}(S, L)$. So $L$ is a sheaf.

4. Let $D \colon K \to \mathsf{PSh}(\mathcal{C})$ be a finite diagram with limit $L$. The display in part 3 holds for all presheaves, with the same proof. So at each stage $c$,
$$ \begin{aligned} L^+(c) &= \operatorname*{colim}_{S \in J(c)} \operatorname{Match}(S, L) \cong \operatorname*{colim}_{S \in J(c)} \lim_{k \in K} \operatorname{Match}(S, D_k) \\ &\to \lim_{k \in K} \operatorname*{colim}_{S \in J(c)} \operatorname{Match}(S, D_k) = \lim_{k \in K} D_k^+(c) . \end{aligned} $$
The arrow is the comparison map of @thm:lim-filtered-commute. It is a bijection, since $J(c)$ is small and filtered and $K$ is finite. It is the component at $c$ of the canonical map $L^+ \to \lim_k D_k^+$, so this map is an isomorphism (@thm:fnt-componentwise-iso). Thus $(-)^+$ and $(-)^{++}$ preserve finite limits. By part 3 the limit of the sheaves $\mathbf{a} D_k$ in $\mathsf{PSh}(\mathcal{C})$ is a sheaf, so it is also their limit in the full subcategory $\mathsf{Sh}(\mathcal{C}, J)$.
:::

Part 4 uses the smallness of the site for the colimit and for @thm:lim-filtered-commute. It needs finite limits: @exr:shfs-products shows that $\mathbf{a}$ does not preserve infinite products.

::: example ex:shfs-five (A poset with five stages)
Let $\mathcal{C}$ be the poset with the elements $y < d < x_1, x_2 < c$, where $x_1$ and $x_2$ are not comparable. Give it the topology $J_X$ of @thm:gtop-finite-poset for $X = \{y, x_1, x_2\}$: a sieve on $p$ covers if it contains $X \cap {\downarrow} p$. So the covering sieves besides the maximal ones are $\{y\}$ on $d$ and $\{y, d, x_1, x_2\}$ on $c$.

Let $P(y)$ have one element and let the other stages have two elements, $0$ and $1$, with identities between $d$, $x_1$, $x_2$ and $c$. The least covering sieve at $d$ is $\{y\}$, and $P(y)$ has one element, so $P^+(d)$ has one element. A family on $M_c = \{y, d, x_1, x_2\}$ has $x_{x_1} = x_d = x_{x_2}$. So $P^+(c)$ has two elements. In the second step, $P^+(d)$ has one element, so a family for $P^+$ on $M_c$ is any pair of values at $x_1$ and $x_2$. @fig:shfs-two-steps shows the three presheaves.

The stage $d$ plays the part of the empty set in @ex:shfs-two-points: its two elements agree on $\{y\}$, and this fault hides the missing sections at $c$. So two steps are needed even with no empty covering sieve.
:::

::: figure fig:shfs-two-steps {fig=f10-shfs-two-steps width=0.95}
The presheaf of @ex:shfs-five on the poset $y < d < x_1, x_2 < c$, with the number of elements at each stage. Left: $P$, with sizes $1, 2, 2, 2, 2$ at $y, d, x_1, x_2, c$. Middle: $P^+$, where the two elements at $d$ become one. Right: $P^{++}$, where $c$ gets four elements, one for each pair of values at $x_1$ and $x_2$. The stages of $X$ are filled. The program computes the sizes from the families on the covering sieves.
:::

::: example ex:shfs-graphs (The associated sheaf of a graph)
Let $G$ be the graph with the vertices $u$ and $v$ and the three edges $u \to v$, $u \to v$ and $v \to v$. It is a presheaf on the category $\mathbb{G}$ of Section 2.6, with sizes $(2, 3)$ at $(V, E)$. The package computes $\mathbf{a} G$ for the four topologies of the table there.

1. *Topology 1.* Each graph is a sheaf, and $\mathbf{a} G = G$, with sizes $(2, 3)$.
2. *Topology 2.* A sheaf has one edge for each pair of vertices. $G^+(V) = G(V)$, and $G^+(E)$ is the set of the pairs of vertices, since the least covering sieve on $E$ is $\{s, t\}$. So $\mathbf{a} G$ has the vertices $u$ and $v$ and the four edges $u \to u$, $u \to v$, $v \to u$ and $v \to v$. One step joins the two edges from $u$ to $v$ and adds two edges.
3. *Topology 3.* The empty sieve covers $V$, and only the maximal sieve covers $E$. So $\mathbf{a} G$ is one vertex with three loops, with sizes $(1, 3)$.
4. *Topology 4.* All sieves cover, and $\mathbf{a} G$ is the graph with one vertex and one loop.
:::

## Local isomorphisms

::: definition def:shfs-local (Locally injective and locally surjective maps) {lean="none: Mathlib has these as CategoryTheory.Presheaf.IsLocallyInjective and CategoryTheory.Presheaf.IsLocallySurjective, and this chapter has no Lean ties"}
Let $\varphi \colon P \to Q$ be a map of presheaves on a site $(\mathcal{C}, J)$.

1. $\varphi$ is **locally surjective** if for each $c$ and each $y \in Q(c)$, the sieve $\{ f \colon y \cdot f \in \varphi(P) \}$ covers $c$.
2. $\varphi$ is *locally injective* if for each $c$ and all $x, x' \in P(c)$ with $\varphi(x) = \varphi(x')$, the sieve $\{ f \colon x \cdot f = x' \cdot f \}$ covers $c$.
:::

Both sets are sieves, since $y \cdot f = \varphi(x)$ gives $y \cdot fg = \varphi(x \cdot g)$, and $x \cdot f = x' \cdot f$ gives $x \cdot fg = x' \cdot fg$. A map that is surjective, or injective, at each stage is locally surjective, or locally injective.

::: lemma lem:shfs-unit-local (The unit is locally bijective) {lean="none: Mathlib has part 2 as instances for CategoryTheory.toSheafify in the file Sites/LocallyBijective, and this chapter has no Lean ties"}
1. If $\varphi \colon P \to Q$ and $\psi \colon Q \to R$ are locally injective and locally surjective, then so is $\psi \varphi$.
2. For each presheaf $P$, the maps $\eta_P \colon P \to P^+$ and $\eta \colon P \to \mathbf{a} P$ are locally injective and locally surjective.
:::

::: proof
1. Let $z \in R(c)$. The sieve $S = \{ f \colon z \cdot f \in \psi(Q) \}$ covers $c$. For $f \in S$ choose $y_f$ with $\psi(y_f) = z \cdot f$. The sieve $T_f = \{ g \colon y_f \cdot g \in \varphi(P) \}$ covers. For $g \in T_f$ we have $z \cdot fg = \psi(y_f \cdot g) \in \psi \varphi(P)$. The sieve $\{ fg : f \in S, \ g \in T_f \}$ covers by @prop:gtop-saturation, so $\psi \varphi$ is locally surjective.

Let $\psi \varphi(x) = \psi \varphi(x')$. Since $\psi$ is locally injective, $S = \{ f \colon \varphi(x) \cdot f = \varphi(x') \cdot f \}$ covers. For $f \in S$ we have $\varphi(x \cdot f) = \varphi(x' \cdot f)$, so $T_f = \{ g \colon x \cdot fg = x' \cdot fg \}$ covers. As before, $\{ h \colon x \cdot h = x' \cdot h \}$ covers $c$.

2. By part 2 of @lem:shfs-plus-presheaf, $\eta_P(x) = \eta_P(x')$ if and only if the families $(x \cdot f)_f$ and $(x' \cdot f)_f$ agree on a covering sieve. So $\eta_P$ is locally injective. For $z = [S, x]$ and $f \in S$, part 3 gives $z \cdot f = \eta_P(x_f)$. So the sieve of the $f$ with $z \cdot f$ in the image contains $S$, and it covers. Part 1 applies to $\eta = \eta_{P^+} \eta_P$.
:::

::: lemma lem:shfs-local-bijection (Locally bijective maps and sheaves) {lean="none: Mathlib has a form of this in the file Sites/LocallyBijective, and this chapter has no Lean ties"}
Let $\varphi \colon P \to Q$ be locally injective and locally surjective, and let $F$ be a sheaf. Then each map $\gamma \colon P \to F$ is $\alpha \varphi$ for exactly one map $\alpha \colon Q \to F$.
:::

::: proof
For $y \in Q(c)$ let $S_y = \{ f \colon y \cdot f \in \varphi(P) \}$, which covers $c$.

*Uniqueness.* Let $\alpha \varphi = \beta \varphi$. For $f \in S_y$ write $y \cdot f = \varphi(x)$. Then $\alpha(y) \cdot f = \alpha \varphi(x) = \beta \varphi(x) = \beta(y) \cdot f$. Since $F$ is separated, $\alpha(y) = \beta(y)$.

*Existence.* First, $\varphi(x) = \varphi(x')$ implies $\gamma(x) = \gamma(x')$: then $x$ and $x'$ agree on a covering sieve, so $\gamma(x)$ and $\gamma(x')$ do, and $F$ is separated. Now let $y \in Q(c)$. For $f \in S_y$ let $z_f = \gamma(x)$ for any $x$ with $\varphi(x) = y \cdot f$, which does not depend on $x$ by the first step. If $\varphi(x) = y \cdot f$, then $\varphi(x \cdot g) = y \cdot fg$, so $z_f \cdot g = \gamma(x \cdot g) = z_{fg}$. So $(z_f)$ is a matching family on $S_y$. Let $\alpha(y)$ be its amalgamation.

For $h \colon d \to c$, the sieve $h^* S_y$ covers $d$ and lies in $S_{y \cdot h}$. For $g \in h^* S_y$, both $\alpha(y) \cdot h \cdot g$ and $\alpha(y \cdot h) \cdot g$ equal $\gamma(x)$ for an $x$ with $\varphi(x) = y \cdot hg$. So $\alpha(y) \cdot h = \alpha(y \cdot h)$, and $\alpha$ is a map. If $y = \varphi(x)$, then $1_c \in S_y$ and $\alpha(y) = z_{1_c} = \gamma(x)$. So $\alpha \varphi = \gamma$.
:::

::: proposition prop:shfs-local-iso (Maps that sheafification inverts) {lean="none: Mathlib has related facts, isLocallyInjective_presheafToSheaf_map_iff and isLocallySurjective_presheafToSheaf_map_iff, in the file Sites/LocallyBijective, and this chapter has no Lean ties"}
Let $\varphi \colon P \to Q$ be a map of presheaves on a site $(\mathcal{C}, J)$.

1. $\mathbf{a} \varphi$ is an isomorphism if and only if $\varphi$ is locally injective and locally surjective.
2. A sieve $S$ on $c$ covers $c$ if and only if $\mathbf{a}$ sends the inclusion $S \to \mathsf{y}(c)$ to an isomorphism.
:::

::: proof
1. The unit is natural, so $\eta_Q \varphi = \mathbf{a} \varphi \, \eta_P$.

Let $\varphi$ be locally injective and locally surjective, so that $\eta_Q \varphi$ is too (@lem:shfs-unit-local). By @lem:shfs-local-bijection with $F = \mathbf{a} P$, there is a map $\beta \colon \mathbf{a} Q \to \mathbf{a} P$ with $\beta \eta_Q \varphi = \eta_P$. Then $\beta \, \mathbf{a} \varphi \, \eta_P = \beta \eta_Q \varphi = \eta_P$, so $\beta \, \mathbf{a} \varphi = 1$ by the uniqueness in @thm:shfs-sheafification. Also $\mathbf{a} \varphi \, \beta \, \eta_Q \varphi = \mathbf{a} \varphi \, \eta_P = \eta_Q \varphi$, as for the identity of $\mathbf{a} Q$. So $\mathbf{a} \varphi \, \beta = 1$ by the uniqueness in @lem:shfs-local-bijection for $F = \mathbf{a} Q$.

Conversely, let $\mathbf{a} \varphi$ be an isomorphism. Then $\eta_Q \varphi = \mathbf{a} \varphi \, \eta_P$ is locally injective and locally surjective, since $\eta_P$ is. If $\varphi(x) = \varphi(x')$, then $\eta_Q \varphi(x) = \eta_Q \varphi(x')$, so $x$ and $x'$ agree on a covering sieve. Let $y \in Q(c)$. The sieve $S$ of the $f$ with $\eta_Q(y) \cdot f = \eta_Q \varphi(x_f)$ for some $x_f$ covers $c$. For $f \in S$ we have $\eta_Q(y \cdot f) = \eta_Q(\varphi(x_f))$. Since $\eta_Q$ is locally injective, $T_f = \{ g \colon y \cdot fg = \varphi(x_f \cdot g) \}$ covers. So $\{ fg : f \in S, \ g \in T_f \}$ covers, and $y \cdot h \in \varphi(P)$ for each $h$ in it. Thus $\varphi$ is locally surjective.

2. The inclusion is injective at each stage. An element of $\mathsf{y}(c)(d)$ is an arrow $g \colon d \to c$, and $g \cdot h = gh$ lies in $S$ if and only if $h \in g^* S$. So the inclusion is locally surjective if and only if $g^* S$ covers for each $g$, that is, by stability and the case $g = 1_c$, if and only if $S$ covers. Part 1 ends the proof.
:::

Part 2 says that the sheaves determine the topology. By part 1 of @thm:shfs-sheafification and @prop:gtop-matching-map, $\mathbf{a}$ inverts $S \to \mathsf{y}(c)$ exactly when each sheaf is a sheaf for $S$. So two topologies with the same sheaves are equal.

::: check chk:shfs-sheafification
1. Let every sieve cover. What is $\mathbf{a} P$?
2. In @ex:shfs-graphs, find a map of graphs that is locally injective and locally surjective for topology 2 and is not an isomorphism.
3. Is the inclusion of the bounded functions $B$ into the continuous functions $C$ on the line locally surjective? What is $\mathbf{a} B$?
4. Why does the proof of @lem:shfs-local-bijection need $F$ to be separated in the existence step?
:::
