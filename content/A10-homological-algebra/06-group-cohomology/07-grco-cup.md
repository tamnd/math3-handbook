---
title: Products and limits
---

## The cup product

Let $A$ and $B$ be $G$-modules. In this section $A \otimes B$ is the tensor product over $\mathbb{Z}$, with the action $g(a \otimes b) = ga \otimes gb$. The product of an invariant of $A$ and an invariant of $B$ is an invariant of $A \otimes B$. The **cup product in group cohomology** extends this product to all degrees.

::: definition def:grco-cup (Cup product) {lean="none: Mathlib has no the cup product on group cohomology"}
Let $x \in C^p(G, A)$ and $y \in C^q(G, B)$. Their *cup product* $x \cup y \in C^{p+q}(G, A \otimes B)$ is
$$ (x \cup y)(g_1, \dots, g_{p+q}) = x(g_1, \dots, g_p) \otimes g_1 \cdots g_p \, y(g_{p+1}, \dots, g_{p+q}) . $$ {#eq:grco-cup}
:::

The formula is easier to use on the tuples of @eq:grco-bar-homogeneous. Let $X\colon F_p \to A$ be the homomorphism of $G$-modules with $X([g_1 | \cdots | g_p]) = x(g_1, \dots, g_p)$, and let $Y\colon F_q \to B$ belong to $y$. Then $x \cup y$ belongs to
$$ (X \cup Y)(g_0, \dots, g_{p+q}) = X(g_0, \dots, g_p) \otimes Y(g_p, \dots, g_{p+q}) . $$ {#eq:grco-cup-homogeneous}
So a path is cut at its corner $g_p$. The first piece goes to $X$, and the second one to $Y$.

::: proposition prop:grco-cup-rules (Rules for the cup product) {lean="none: the statement uses the cup product on group cohomology, which Mathlib does not have"}
1. $d(x \cup y) = dx \cup y + (-1)^p x \cup dy$. So there is a bilinear product $H^p(G, A) \times H^q(G, B) \to H^{p+q}(G, A \otimes B)$.
2. The product is associative, and $1 \in H^0(G, \mathbb{Z})$ is its identity.
3. Let $0 \to A' \to A \to A'' \to 0$ be exact, and let it stay exact after $\otimes B$. Then $\delta(x \cup y) = \delta(x) \cup y$ for $x \in H^p(G, A'')$. If the sequence stays exact after $B \otimes$, then $\delta(y \cup x) = (-1)^q y \cup \delta(x)$ for $y \in H^q(G, B)$.
4. Let $t\colon B \otimes A \to A \otimes B$ exchange the factors. Then $t(y \cup x) = (-1)^{pq} x \cup y$.
5. For a subgroup $H$ of $G$, $\operatorname{res}(x \cup y) = \operatorname{res}(x) \cup \operatorname{res}(y)$. If the index is finite, then $\operatorname{cor}(z \cup \operatorname{res}(y)) = \operatorname{cor}(z) \cup y$ for $z \in H^p(H, A)$.
:::

::: proof
*Part 1.* Leave out one entry at a time in @eq:grco-cup-homogeneous. In $dX \cup Y$, evaluated at $(g_0, \dots, g_{p+q+1})$, the entries $g_0, \dots, g_{p+1}$ are left out. The terms with $i \leq p$ occur in $d(X \cup Y)$. The term $i = p+1$ is $(-1)^{p+1} X(g_0, \dots, g_p) \otimes Y(g_{p+1}, \dots)$. In $(-1)^pX \cup dY$ the entries $g_p, \dots, g_{p+q+1}$ are left out. The first term is $(-1)^pX(g_0, \dots, g_p) \otimes Y(g_{p+1}, \dots)$, and the others occur in $d(X \cup Y)$ with the same signs. The two extra terms cancel. So a product of cocycles is a cocycle, and a product of a cocycle with a coboundary is a coboundary.

*Part 2.* It follows from @eq:grco-cup-homogeneous: three factors cut a path at two corners.

*Part 3.* Lift the cocycle $X$ to a cochain $\tilde X$ with values in $A$. By the rule for $\delta$ in Chapter 1, $d\tilde X$ is a cocycle for $\delta(x)$. The cochain $\tilde X \cup Y$ lifts $X \cup Y$, and $d(\tilde X \cup Y) = d\tilde X \cup Y$ by part 1. In the other order $d(Y \cup \tilde X) = (-1)^qY \cup d\tilde X$.

*Part 4.* Let $F$ be the bar resolution. The complex $F \otimes F$ over $\mathbb{Z}$, with the diagonal action of $G$, consists of free $G$-modules: $G$ acts freely on the set $G^{p+1} \times G^{q+1}$, which is a basis of $F_p \otimes F_q$. The morphism $F \to \mathbb{Z}$ is a homotopy equivalence of complexes of abelian groups, and so is $F \otimes F \to \mathbb{Z} \otimes \mathbb{Z} = \mathbb{Z}$. So $F \otimes F$ is a free resolution of $\mathbb{Z}$. The map
$$ \Delta(g_0, \dots, g_n) = \sum_{p=0}^{n} (g_0, \dots, g_p) \otimes (g_p, \dots, g_n) $$
is a morphism $F \to F \otimes F$ of complexes, by the calculation of part 1. So is the exchange $\tau(a \otimes b) = (-1)^{pq} b \otimes a$ for $a \in F_p$ and $b \in F_q$. The morphisms $\Delta$ and $\tau\Delta$ lift the identity of $\mathbb{Z}$, so they are homotopic (@thm:resl-comparison). Let $X$ and $Y$ be cocycles. Then $Y \otimes X$, which is $0$ outside $F_q \otimes F_p$, is a cocycle on $F \otimes F$, and $Y \cup X = (Y \otimes X)\Delta$. So $t(Y \cup X)$ has the same class as
$$ t(Y \otimes X)\tau\Delta = (-1)^{pq}(X \otimes Y)\Delta = (-1)^{pq} X \cup Y . $$

*Part 5.* The first rule holds for cochains. For the second one let $Z$ be $H$-linear and $Y$ $G$-linear. Then $g(Z \otimes Y)(g^{-1}c' \otimes g^{-1}c'') = gZ(g^{-1}c') \otimes Y(c'')$ for each term $c' \otimes c''$ of $\Delta(c)$ with $c \in F_{p+q}$. The sum over $g$ gives $\operatorname{Tr}(Z \cup Y) = \operatorname{Tr}(Z) \cup Y$.
:::

Let $R$ be a commutative ring on which $G$ acts by automorphisms of the ring. Then the multiplication $R \otimes R \to R$ makes $H^\ast(G, R) = \bigoplus_n H^n(G, R)$ a graded ring, and $yx = (-1)^{pq}xy$ in it.

::: proposition prop:grco-cyclic-ring (The cohomology ring of a cyclic group) {lean="none: the statement uses the cup product on group cohomology, which Mathlib does not have"}
$H^\ast(C_n, \mathbb{Z}) = \mathbb{Z}[t]/(nt)$ with a generator $t$ of degree $2$. For every $C_n$-module $A$ and $i \geq 1$, $x \mapsto t \cup x$ is an isomorphism $H^i(C_n, A) \to H^{i+2}(C_n, A)$.
:::

::: proof
Let $G = C_n$. The exact sequence $0 \to \mathbb{Z} \xrightarrow{N} \mathbb{Z}[G] \xrightarrow{s-1} \mathbb{Z}[G] \xrightarrow{\varepsilon} \mathbb{Z} \to 0$ from @thm:grco-cyclic consists of free abelian groups. It is made of two short exact sequences with the middle term $\mathbb{Z}[G]$, and they stay exact after $\otimes A$. The map $g \otimes a \mapsto g \otimes g^{-1}a$ is an isomorphism from $\mathbb{Z}[G] \otimes A$ to the same group with the action on the first factor only. As $G$ is finite, this module is $\operatorname{Coind}_1^GA$, and its cohomology is $0$ in positive degrees. So the two connecting maps
$$ H^i(G, A) \xrightarrow{\ \delta\ } H^{i+1}(G, I_G \otimes A) \xrightarrow{\ \delta\ } H^{i+2}(G, A) $$
are isomorphisms for $i \geq 1$, and they are onto for $i = 0$. Let $t = \delta\delta(1) \in H^2(G, \mathbb{Z})$. By part 3 of @prop:grco-cup-rules, $\delta\delta(x) = \delta\delta(1 \cup x) = t \cup x$. For $A = \mathbb{Z}$, the map $\mathbb{Z} = H^0 \to H^2 \cong \mathbb{Z}/n$ is onto, so $t$ generates $H^2$. Then $t^i$ generates $H^{2i} \cong \mathbb{Z}/n$ for all $i \geq 1$, and the odd degrees are $0$.
:::

## Profinite groups

A *profinite group* is a limit $G = \varprojlim G_i$ of finite groups. It has the topology in which the kernels of the maps $G \to G_i$ and their finite intersections are a base of neighborhoods of $1$. So the open normal subgroups $U$ form such a base, and each $G/U$ is finite. The group is compact, since it is a closed subset of a product of finite sets. Also $G = \varprojlim G/U$: the map from $G$ to this limit is injective, because the intersection of all $U$ is $1$. It is onto, because its image is compact and dense. Two examples are $\widehat{\mathbb{Z}} = \varprojlim \mathbb{Z}/n$ (@fig:grco-profinite) and the Galois group of an infinite Galois extension.

::: definition def:grco-discrete (Discrete module) {lean="none: the definition is left to a later pass, with the results that use it"}
Let $G$ be a profinite group. A **discrete $G$-module** is a $G$-module $A$ in which the stabilizer of each element is open. Let $C^n_c(G, A)$ be the group of the *continuous* functions $G^n \to A$, where $A$ has the discrete topology. The cohomology of the complex $C^\bullet_c(G, A)$ with the differential @eq:grco-cochain is $H^n(G, A)$. The action $G \times A \to A$ is continuous, since the stabilizers are open. So the differential of a continuous function is continuous.
:::

A module is discrete exactly when $A = \bigcup_U A^U$ over the open normal $U$. For a profinite group the symbol $H^n(G, A)$ always has this meaning. If $G$ is finite, it is the old one.

::: theorem thm:grco-profinite (Cohomology of a profinite group) {lean="none: the statement uses the cohomology of profinite groups with discrete modules, which Mathlib does not have"}
Let $G$ be a profinite group and $A$ a discrete $G$-module.

1. $H^n(G, A) = \varinjlim_U H^n(G/U, A^U)$ over the open normal subgroups $U$, with the maps that compose a cochain with $G/V \to G/U$ for $V \subseteq U$.
2. The functors $A \mapsto H^n(G, A)$ are the derived functors of $A \mapsto A^G$ on the category of discrete $G$-modules.
:::

::: proof
*Part 1.* A cochain of $G/U$ with values in $A^U$ gives a continuous function on $G^n$. We show that each continuous $f\colon G^n \to A$ arises like this. Around each point $x \in G^n$ there is an open normal $V$ such that $f$ is constant on $xV^n$. By compactness finitely many sets $x_iV_i^n$ cover $G^n$. So $f$ has finitely many values. Let $U$ be an open normal subgroup inside all $V_i$ and inside the stabilizers of these values. If $x \in x_iV_i^n$, then $xU^n \subseteq x_iV_i^n$, so $f$ is constant on $xU^n$, and its values lie in $A^U$. So $C^n_c(G, A)$ is the union of the groups $C^n(G/U, A^U)$, and it is a filtered colimit. Cohomology commutes with filtered colimits (@prop:lexh-filtered).

*Part 2.* Let $0 \to A \to B \to C \to 0$ be an exact sequence of discrete modules. The sequence $0 \to C^n_c(G, A) \to C^n_c(G, B) \to C^n_c(G, C) \to 0$ is exact: compose a continuous function to $C$ with any map of sets $C \to B$ that chooses preimages. So the $H^n(G, -)$ form a delta functor, and $H^0(G, A) = A^G$.

Let $C(G, A)$ be the module of the continuous functions $\varphi\colon G \to A$ with $(g\varphi)(x) = \varphi(xg)$. By part 1 for $n = 1$ each $\varphi$ is constant on the cosets of some open normal $U$, so $U$ fixes it, and the module is discrete. The map $a \mapsto (x \mapsto xa)$ embeds $A$ into $C(G, A)$. For $f \in C^n_c(G, C(G, A))$ with $n \geq 1$ put
$$ (\sigma f)(g_1, \dots, g_{n-1})(x) = f(x, g_1, \dots, g_{n-1})(1) . $$
By part 1 there is one open normal $U$ such that $f$ is constant on the cosets of $U^n$. So $\sigma f$ is a continuous function with values in $C(G, A)$. In $\sigma(df)(g_1, \dots, g_n)(x) = (df)(x, g_1, \dots, g_n)(1)$ the first term is $(xf(g_1, \dots, g_n))(1) = f(g_1, \dots, g_n)(x)$. The other terms are those of $-d(\sigma f)(g_1, \dots, g_n)(x)$. So $d\sigma + \sigma d = 1$ in positive degrees, and $H^n(G, C(G, A)) = 0$ for $n \geq 1$. So the delta functor is effaceable in positive degrees.

If $I$ is an injective $G$-module, then $\bigcup_U I^U$ is injective in the category of discrete modules, since $I \mapsto \bigcup_U I^U$ is right adjoint to the inclusion (@prop:resl-adjoint). So this category has enough injectives, and @cor:drvf-universal gives the claim.
:::

::: figure fig:grco-profinite {fig=a10-grco-profinite width=0.95}
Finite quotients of $\widehat{\mathbb{Z}}$: the groups $\mathbb{Z}/2$, $\mathbb{Z}/4$, $\mathbb{Z}/8$ as rings with $2$, $4$ and $8$ points. A continuous function on the limit takes its values already on one ring. The colored points show such a function on $\mathbb{Z}/4$ and its pullback to $\mathbb{Z}/8$.
:::

By @cor:grco-annihilate the groups $H^n(G, A)$ with $n \geq 1$ consist of elements of finite order. So $H^n(G, \mathbb{Q}) = 0$ for the trivial module $\mathbb{Q}$, and $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ gives
$$ H^2(G, \mathbb{Z}) \cong H^1(G, \mathbb{Q}/\mathbb{Z}) = \operatorname{Hom}_c(G, \mathbb{Q}/\mathbb{Z}) , $$ {#eq:grco-characters}
the group of the continuous homomorphisms. For $G = \widehat{\mathbb{Z}}$ this is $\mathbb{Q}/\mathbb{Z}$, since such a homomorphism is given by its value at $1$. The infinite group $\mathbb{Z}$ has $H^2(\mathbb{Z}, \mathbb{Z}) = 0$. So the cohomology of $\widehat{\mathbb{Z}}$ and of its dense subgroup $\mathbb{Z}$ differ.

::: check chk:grco-cup
1. Let $x \in H^1(G, \mathbb{Z})$. Why is $2(x \cup x) = 0$?
2. Is $x \mapsto t \cup x$ also an isomorphism $H^0(C_n, A) \to H^2(C_n, A)$?
3. Find $H^1(\widehat{\mathbb{Z}}, \mathbb{Z}/n)$ for the trivial action.
:::
