---
title: Limits, colimits, exponentials
---

This section builds limits, colimits and exponentials of sheaves from those of presheaves. Limits and exponentials need no change. Colimits need one application of $\mathbf{a}$, and they keep two exchange laws of sets.

::: proposition prop:shfs-limits-colimits (Limits and colimits of sheaves) {lean="none: Mathlib has these facts in the files Sites/Limits and Sites/LeftExact, and this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a site, and let all diagrams be small.

1. $\mathsf{Sh}(\mathcal{C}, J)$ has all limits, and they are formed at each stage, as in $\mathsf{PSh}(\mathcal{C})$.
2. $\mathsf{Sh}(\mathcal{C}, J)$ has all colimits. The colimit of a diagram $D$ of sheaves is $\mathbf{a}$ of its colimit in $\mathsf{PSh}(\mathcal{C})$.
3. Colimits are stable under pullback. Let $(\rho_k \colon F_k \to F)_k$ be a colimit cocone in $\mathsf{Sh}(\mathcal{C}, J)$, and let $u \colon G \to F$ be a map of sheaves. Then the projections $F_k \times_F G \to G$ form a colimit cocone.
4. Finite limits commute with filtered colimits. For a filtered category $I$, a finite category $K$ and a diagram $D \colon I \times K \to \mathsf{Sh}(\mathcal{C}, J)$, the canonical map $\operatorname{colim}_i \lim_k D(i, k) \to \lim_k \operatorname{colim}_i D(i, k)$ is an isomorphism.
:::

::: proof
1. This is part 3 of @thm:shfs-sheafification, with @thm:lim-pointwise, since a limit in $\mathsf{PSh}(\mathcal{C})$ that lies in the full subcategory is a limit there.

2. Colimits of presheaves exist and are formed at each stage, by the dual of @thm:lim-pointwise and part 2 of @prop:lim-set. Let $Q$ be the colimit of $i D$ in $\mathsf{PSh}(\mathcal{C})$. The left adjoint $\mathbf{a}$ preserves colimits (@thm:adj-preserves-limits), so $\mathbf{a} Q$ is a colimit of $\mathbf{a} i D$. The counit $\mathbf{a} i \to 1$ is an isomorphism by part 2 of @thm:shfs-sheafification, so $\mathbf{a} Q$ is a colimit of $D$.

3. First let all objects be sets. Let $X = \operatorname{colim}_k X_k$ with maps $\rho_k$, and let $u \colon Y \to X$ be a map. Then $Y \times_X X_k$ is the set of the pairs $(y, x)$ with $x \in X_k$ and $u(y) = \rho_k(x)$, and the map $\operatorname{colim}_k (Y \times_X X_k) \to Y$ sends the class of $(y, x)$ to $y$. It is surjective, since each $u(y)$ is some $\rho_k(x)$. For $(y, x)$ and $(y, x')$ we have $\rho_k(x) = \rho_l(x')$, so by part 2 of @prop:lim-set a chain of generating steps joins $x$ to $x'$. Each element of the chain has the image $u(y)$ in $X$, so pairing it with $y$ gives a chain from $(y, x)$ to $(y, x')$. Thus the map is injective. In $\mathsf{PSh}(\mathcal{C})$ the same holds, since pullbacks and colimits are formed at each stage.

   Now let $Q$ be the colimit of the $F_k$ in $\mathsf{PSh}(\mathcal{C})$, with the unit $\eta \colon Q \to \mathbf{a} Q = F$. Let $Q' = Q \times_F G$ in $\mathsf{PSh}(\mathcal{C})$. By the case of presheaves, $Q'$ is the colimit in $\mathsf{PSh}(\mathcal{C})$ of the presheaves $F_k \times_Q Q' = F_k \times_F G$. These are sheaves by part 1, so by part 2, $\mathbf{a} Q'$ is their colimit in sheaves. Since $\mathbf{a}$ preserves pullbacks, $\mathbf{a} Q' \cong \mathbf{a} Q \times_{\mathbf{a} F} \mathbf{a} G$. Here $\mathbf{a} \eta \colon \mathbf{a} Q \to \mathbf{a} F$ is an isomorphism, so $\mathbf{a} Q' \cong G$, and the colimit maps are the projections.

4. In $\mathsf{PSh}(\mathcal{C})$ the map is an isomorphism, since it is a bijection at each stage by @thm:lim-filtered-commute. Write $\operatorname{colim}^{\mathsf{Sh}}$ and $\operatorname{colim}^{\mathsf{PSh}}$ for the two colimits. By parts 1 and 2 and @thm:shfs-sheafification,
$$ \begin{aligned} \operatorname{colim}^{\mathsf{Sh}}_i \lim_k D(i, k) &= \mathbf{a} \operatorname{colim}^{\mathsf{PSh}}_i \lim_k D(i, k) \\ &\cong \mathbf{a} \lim_k \operatorname{colim}^{\mathsf{PSh}}_i D(i, k) \cong \lim_k \mathbf{a} \operatorname{colim}^{\mathsf{PSh}}_i D(i, k) . \end{aligned} $$
The last isomorphism holds since $\mathbf{a}$ preserves finite limits, and the right side is $\lim_k \operatorname{colim}^{\mathsf{Sh}}_i D(i, k)$. Each map in the chain commutes with the maps from $\lim_k D(i, k)$ and to $\operatorname{colim}_i D(i, k)$. So the composite is the canonical map.
:::

::: example ex:shfs-coproduct (A coproduct of sheaves)
On the discrete space $X = \{p, q\}$, take two copies of the terminal sheaf $1$. Their coproduct in presheaves has two elements at each stage, and it is the presheaf $P$ of @ex:shfs-two-points. So their coproduct in sheaves is $P^{++}$, with sizes $(1, 2, 2, 4)$ at $(\varnothing, \{p\}, \{q\}, X)$. @fig:shfs-colimit compares the two. The sheaf coproduct has fewer elements at $\varnothing$, and more at $X$, where an element is a choice of a copy on each point.
:::

::: figure fig:shfs-colimit {fig=f10-shfs-colimit width=0.95}
The coproduct $1 \sqcup 1$ on the discrete space $\{p, q\}$. Left: the coproduct by stages, with two elements at each of the four open sets. Right: the coproduct of sheaves. At the empty set the two elements become one. At $X$ two new elements appear, which take different copies on $p$ and on $q$. The program computes both columns of sizes.
:::

The initial sheaf comes from the empty presheaf $0$. An element of $0^+(c)$ is a class $[S, x]$ with a family $x$ for $0$, so $S$ is empty. Thus $0^+(c)$ has one element if $\varnothing$ covers $c$, and none otherwise. This presheaf is a sheaf. If $S$ covers $c$ and a matching family on $S$ exists, then $f^* \varnothing = \varnothing$ covers the domain of each $f \in S$, so $\varnothing$ covers $c$ by transitivity. On a space, the initial sheaf has one element at $\varnothing$ and none elsewhere.

## Exponentials

::: proposition prop:shfs-exponential (Exponentials of sheaves) {lean="none: Mathlib has this in the file Sites/CartesianClosed, and this chapter has no Lean ties"}
Let $F$ be a sheaf and $P$ a presheaf on a site $(\mathcal{C}, J)$. Then the exponential $F^P$ in $\mathsf{PSh}(\mathcal{C})$ is a sheaf. So $\mathsf{Sh}(\mathcal{C}, J)$ is cartesian closed, and its exponentials are those of presheaves.
:::

::: proof
Recall $F^P(c) = \operatorname{Nat}(\mathsf{y}(c) \times P, F)$ from @thm:mcc-presheaf-ccc. Let $S$ cover $c$. By @prop:gtop-matching-map, each map $S \to F^P$ must extend in exactly one way along $S \to \mathsf{y}(c)$. By the adjunction of @thm:mcc-presheaf-ccc, natural in the first variable, this says that composition with
$$ m \colon S \times P \to \mathsf{y}(c) \times P $$
is a bijection $\operatorname{Hom}(\mathsf{y}(c) \times P, F) \to \operatorname{Hom}(S \times P, F)$.

The map $m$ is injective at each stage. An element of $(\mathsf{y}(c) \times P)(d)$ is a pair $(g, z)$ with $g \colon d \to c$, and $(g, z) \cdot h = (gh, z \cdot h)$ lies in $S \times P$ if and only if $h \in g^* S$. This sieve covers $d$, so $m$ is locally surjective. By @lem:shfs-local-bijection, composition with $m$ is a bijection. For sheaves $G$ and $H$, the bijection $\operatorname{Hom}(H \times G, F) \cong \operatorname{Hom}(H, F^G)$ is then one of hom sets of sheaves, since products of sheaves are those of presheaves.
:::

::: check chk:shfs-structure
1. For the trivial topology, what does @prop:shfs-limits-colimits say?
2. Let all sieves cover. What is the coproduct of two sheaves, and what is $F^P$?
3. On a space, let $U$ be open and not empty. Is the coproduct of sheaves $1 \sqcup 1$ at $U$ the set of the locally constant maps $U \to \{0, 1\}$?
:::
