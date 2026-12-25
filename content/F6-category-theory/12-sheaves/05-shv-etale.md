---
title: The étalé space
---

This section glues the stalks of a presheaf into one space over $X$. Its continuous sections form a sheaf, and every sheaf arises in this way from a space that looks near each point like the base.

## Germs as points

::: definition def:shv-etale (Étalé space)
Let $F$ be a presheaf on $X$. Its **étalé space** $\operatorname{Et}(F)$ is the disjoint union of the stalks $F_x$ over $x \in X$, with the map $\pi \colon \operatorname{Et}(F) \to X$ that sends $F_x$ to $x$. Its topology has the basis of the sets $\{ [s]_x : x \in U \}$ for the open sets $U$ and the sections $s \in F(U)$.
:::

::: lean def:shv-etale
:::

These sets form a basis. If a germ $g$ lies in the sets of $s \in F(U)$ and $t \in F(V)$, then $g = [s]_x = [t]_x$, so $s$ and $t$ agree on an open set $W$ around $x$. The set of $s|_W$ contains $g$ and lies in both. Each section $s \in F(U)$ gives the map $\hat{s} \colon U \to \operatorname{Et}(F)$, $x \mapsto [s]_x$, with $\pi \circ \hat{s} = 1_U$. It is continuous, since the preimage of the set of $t \in F(V)$ is the set of the points where $s$ and $t$ have the same germ, which is open by @eq:shv-germ.

The map $\pi$ is continuous, and it is a *local homeomorphism*: each germ has an open neighbourhood, the set of some $s \in F(U)$, that $\pi$ maps bijectively onto the open set $U$. Since $\pi$ also maps basic open sets to open sets, this bijection is a [[homeomorphism|homeomorphism]], with the inverse $\hat{s}$.

## Sheaves and local homeomorphisms

For a local homeomorphism $p \colon E \to X$, the sections $\Gamma(-, p)$ form a sheaf by @prop:shv-continuous. The étalé space goes the other way, and the two constructions are inverse to each other on sheaves.

::: theorem thm:shv-etale-equivalence (Sheaves are local homeomorphisms) {lean="none: Mathlib has the étalé space as a type but no topology on it, no proof that the projection is a local homeomorphism and no equivalence between sheaves and local homeomorphisms"}
Let $X$ be a space.

1. For a presheaf $F$ on $X$, the maps $s \mapsto \hat{s}$ form a morphism $F \to \Gamma(-, \pi)$, and it is an isomorphism exactly when $F$ is a sheaf.
2. For a local homeomorphism $p \colon E \to X$, the map that sends $e \in E$ to the germ at $p(e)$ of a local section through $e$ is a homeomorphism $E \to \operatorname{Et}(\Gamma(-, p))$ over $X$.

So $\mathsf{Sh}(X)$ is equivalent to the category of the local homeomorphisms $E \to X$, with the continuous maps over $X$ as morphisms.
:::

::: proof
For 1, $\widehat{s|_V} = \hat{s}|_V$, so the maps form a morphism into a sheaf. If it is an isomorphism, $F$ is a sheaf. Let $F$ be a sheaf. Sections with the same germs are equal by @prop:shv-germs-equal, so $s \mapsto \hat{s}$ is injective. Let $\sigma \colon U \to \operatorname{Et}(F)$ be a continuous section and $x \in U$. Then $\sigma(x) = [s]_x$ for some $s \in F(V)$, and $W_x = \sigma^{-1}(\text{set of } s) \cap V$ is an open set around $x$ on which $\sigma = \hat{s}$. These local sections agree on the overlaps by @prop:shv-germs-equal, so they glue to $t \in F(U)$ with $\hat{t} = \sigma$.

For 2, each $e \in E$ has an open neighbourhood $V$ that $p$ maps homeomorphically onto an open set $U$, and $(p|_V)^{-1}$ is a section through $e$. Two sections through $e$ agree on the open set of the points where they meet, so the germ does not depend on the choice. A section $s$ over $U$ with $s(x) = e$ maps a small open set around $x$ into $V$, and there it equals $(p|_V)^{-1}$. So each germ comes from exactly one point of $E$. The basic open sets correspond to the sets $s(U)$, which are open in $E$. The two constructions are functorial, and parts 1 and 2 give the natural isomorphisms of the equivalence.
:::

The point of the theorem is that a sheaf is a space $\operatorname{Et}(F)$ over $X$ with the same local shape as $X$. Its sections over $U$ are the continuous sections of $\pi$ over $U$.

## Constant and locally constant sheaves

For a set $A$, the stalks of the constant presheaf $P_A$ are all $A$, and the germ of $a \in P_A(U)$ at each $x \in U$ is $a$. So $\operatorname{Et}(P_A) = X \times A$, with the basic open sets $U \times \{a\}$, the product topology for the discrete topology on $A$.

::: definition def:shv-constant (Constant and locally constant sheaves)
Let $A$ be a set. The **constant sheaf** $\underline{A}$ on $X$ has as its sections over $U$ the locally constant functions $U \to A$, the continuous maps for the discrete topology on $A$. A sheaf $F$ is a **locally constant sheaf** when each point has an open neighbourhood $U$ such that the restriction of $F$ to the open subsets of $U$ is isomorphic to a constant sheaf.
:::

::: lean def:shv-constant
:::

With $A$ discrete, $\underline{A} = C(-, A)$, so it is a sheaf by @prop:shv-continuous. When $U$ has the [[top-component|components]] $U_1, \dots, U_n$, each open, a locally constant function is a choice of one value on each component, and $\underline{A}(U) \cong A^n$. @fig:shv-etale draws the étalé space of $\underline{\{0, 1\}}$ on $\mathbb{R}$.

::: figure fig:shv-etale {fig=f6-shv-etale width=0.95}
The étalé space of the constant sheaf with the value $\{0, 1\}$ on $\mathbb{R}$. Left: the étalé space is two copies of $\mathbb{R}$, the sheets at the heights $0$ and $1$, with the projection to $\mathbb{R}$. A section over $U = (0, 1) \cup (2, 3)$ picks one sheet over each of the two intervals, so there are $2^2 = 4$ sections, and the figure draws one of them. Right: over the connected set $U = (0, 3)$, a section cannot jump from one sheet to the other, since the jump is not continuous. So there are $2$ sections, the two sheets.
:::

::: example ex:shv-etale (Three étalé spaces)
1. *A covering.* For $p \colon \mathbb{R} \to S^1$, $p(t) = (\cos 2 \pi t, \sin 2 \pi t)$, each open arc $A \ne S^1$ has as preimage a disjoint union of open intervals, each mapped homeomorphically onto $A$. So $p$ is a local homeomorphism, and by @thm:shv-etale-equivalence its étalé space is $\mathbb{R}$ again. Its sheaf $F$ of sections has $F(A) \cong \mathbb{Z}$ for each open arc $A \ne S^1$ and $F(S^1) = \varnothing$, as @fig:shv-covering shows. So $F$ is locally constant, and it is not constant, since $\underline{\mathbb{Z}}(S^1) = \mathbb{Z}$.
2. *Continuous functions.* The étalé space of the sheaf $C$ on $\mathbb{R}$ is not [[hausdorff-space|Hausdorff]]. The germs of $0$ and of $\max(0, x)$ at $0$ differ, but each pair of basic open sets around them meets over the points $x < 0$ near $0$.
3. *The span space.* On the span space, $\operatorname{Et}(P)$ for the constant presheaf $P$ with the value $\{0, 1\}$ has $6$ points, two over each point. Its continuous sections over $\{a, b\}$ are the $4$ pairs, as in @fig:shv-equalizer.
:::

::: figure fig:shv-covering {fig=f6-shv-covering width=0.95}
The sheaf of sections of the helix $p \colon \mathbb{R} \to S^1$, $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$. Left: the helix above the circle, and an arc $A$ of the circle with three of the lifts of $A$. Right: the circle cut open at the point $(1, 0)$, as the angles $\theta$ in $[0, 2 \pi)$. Over an arc that misses $(1, 0)$, the sections are the functions $s_n(\theta) = \theta / (2 \pi) + n$ with $n \in \mathbb{Z}$. So $F(A) \cong \mathbb{Z}$ for each open arc $A \ne S^1$. Following a section once around the circle adds $1$ to $n$, so $F(S^1) = \varnothing$.
:::

::: check chk:shv-etale
1. How many sections does $\underline{\{0, 1\}}$ have over $(0, 1) \cup (1, 2) \cup (3, 4)$?
2. Is the map $\mathbb{R} \to \mathbb{R}$, $t \mapsto t^2$, a local homeomorphism? Is $\mathbb{R} \setminus \{0\} \to \mathbb{R}$, $t \mapsto t^2$?
3. Why is $\pi \colon \operatorname{Et}(F) \to X$ open for every presheaf $F$?
:::
