---
title: Cohomologically trivial modules
---

Induced modules have no Tate groups, over $G$ and over every subgroup. Class field theory meets more modules of this kind, such as the units of an unramified extension of local fields in Chapter 3. This section gives a test that uses only two degrees, $1$ and $2$. Chapter 2 uses this test for the theorem of Tate.

In this section $G$ is a finite group.

::: definition def:tcoh-cohom-trivial (Cohomologically trivial module) {lean="none: Mathlib has no Tate cohomology over subgroups with this definition"}
A $G$-module $M$ is **cohomologically trivial** when $\widehat{H}^q(H, M) = 0$ for all $q \in \mathbb{Z}$ and all subgroups $H$ of $G$.
:::

Induced modules are cohomologically trivial by @prop:tcoh-induced-trivial. The additive group of a finite Galois extension $L/K$ with group $G$ is cohomologically trivial by @cor:tcoh-additive. A submodule or a quotient of a cohomologically trivial module need not be one. The submodule $\mathbb{Z} \subseteq \mathbb{Z}[G]$ has $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/\lvert G \rvert$. The quotient $J_G = \mathbb{Z}[G]/\mathbb{Z}N_G$ has $\widehat{H}^{-1}(G, J_G) \cong \widehat{H}^0(G, \mathbb{Z})$ by @prop:tcoh-shift.

::: pitfall pit:tcoh-all-subgroups (All subgroups are needed)
The groups over $G$ do not decide by themselves. Let $G$ be cyclic of order $6$ with generator $\sigma$, and let $M = \mathbb{Z}/3$ with $\sigma m = -m$. Over $G$: if $-m = m$, then $2m = 0$ and $m = 0$, so $M^G = 0$ and $\widehat{H}^0(G, M) = 0$. The map $\sigma - 1$ is multiplication by $-2$, which is bijective on $\mathbb{Z}/3$, so $(\sigma - 1)M = M$ and $\widehat{H}^1(G, M) = 0$. By @thm:tcoh-periodic all Tate groups of $M$ over $G$ are $0$. But the subgroup $H = \langle \sigma^2 \rangle$ of order $3$ acts with the trivial action, so $\widehat{H}^0(H, M) = M/3M \cong \mathbb{Z}/3$. So $M$ is not cohomologically trivial.
:::

## The theorem with two degrees

::: theorem thm:tcoh-vanishing (Two degrees suffice) {lean="none: Mathlib has no Tate cohomology over subgroups and no such criterion"}
Let $M$ be a $G$-module such that $H^1(H, M) = 0$ and $H^2(H, M) = 0$ for all subgroups $H$ of $G$. Then $M$ is cohomologically trivial.
:::

::: proof
The plan in four lines:

1. For a $p$-group $G$ and $q \geq 1$: induction on $\lvert G \rvert$, with a normal subgroup $H$ of index $p$, inflation and restriction, and periodicity for $G/H$.
2. For a $p$-group $G$ and $q = 0$: an element of $M^G$ is a norm from $M^H$, and an element of $M^H$ is a norm from $M$.
3. For any $G$ and $q \geq 0$: restrict to the Sylow subgroups with @cor:tcoh-sylow.
4. For $q < 0$: the module $I_G \otimes M$ satisfies the same condition, and it moves each degree up by one.

We follow the route of [@milne2020, Chapter II, Theorem 3.10], which uses a solvable group in place of a $p$-group. The hypothesis on $M$ passes to each subgroup $K$ of $G$, since the subgroups of $K$ are subgroups of $G$. Recall that $\widehat{H}^q = H^q$ for $q \geq 1$ (@prop:tcoh-agree).

*Step 1.* Let $G$ be a $p$-group. We show $\widehat{H}^q(G, M) = 0$ for $q \geq 1$ and for $q = 0$, by induction on $\lvert G \rvert$. For $\lvert G \rvert = 1$ all Tate groups are $0$. Let $\lvert G \rvert > 1$. By @prop:jh-p-group-series, $G$ has a normal subgroup $H$ of index $p$. By induction, $\widehat{H}^q(H, M) = 0$ for $q \geq 0$. So @prop:tcoh-inf-res applies in every degree $q \geq 1$, and it gives exact sequences
$$ 0 \to H^q(G/H, M^H) \xrightarrow{\ \operatorname{inf}\ } H^q(G, M) \to H^q(H, M) = 0 . $$
So $H^q(G/H, M^H) \cong H^q(G, M)$ for $q \geq 1$. For $q = 1$ and $q = 2$ the right side is $0$ by the hypothesis. The group $G/H$ is cyclic, so by @thm:tcoh-periodic all its Tate groups with values in $M^H$ are $0$. Hence $H^q(G, M) = 0$ for all $q \geq 1$.

*Step 2.* Still for this $p$-group $G$, let $x \in M^G$. The group $G/H$ acts on $M^H$, and $\widehat{H}^0(G/H, M^H) = 0$ by Step 1. So there is $y \in M^H$ with $x = N_{G/H}y = \sum_{gH \in G/H} gy$. Since $\widehat{H}^0(H, M) = 0$ by induction, there is $z \in M$ with $y = N_Hz$. Then $N_Gz = N_{G/H}N_Hz = x$. So $\widehat{H}^0(G, M) = 0$. This completes the induction.

*Step 3.* Let $G$ be any finite group and $q \geq 0$. For each prime $p$ let $G_p$ be a Sylow $p$-subgroup. The pair $(G_p, M)$ satisfies the hypothesis, so $\widehat{H}^q(G_p, M) = 0$ by Steps 1 and 2. By @cor:tcoh-sylow, $\widehat{H}^q(G, M) = 0$. The same holds for every subgroup of $G$ in place of $G$.

*Step 4.* Let $M' = I_G \otimes M$. For each subgroup $K$ of $G$, @prop:tcoh-shift gives
$$ H^1(K, M') \cong \widehat{H}^0(K, M) = 0 , \qquad H^2(K, M') \cong H^1(K, M) = 0 , $$
where $\widehat{H}^0(K, M) = 0$ by Step 3 for $K$. So $M'$ satisfies the hypothesis of the theorem. We show by induction on $k \geq 0$ that $\widehat{H}^{-k}(K, M) = 0$ for every finite group $G$, every module $M$ with the hypothesis, and every subgroup $K$. For $k = 0$ this is Step 3. If it holds for $k$, then $\widehat{H}^{-k-1}(K, M) \cong \widehat{H}^{-k}(K, M') = 0$ by @prop:tcoh-shift and the case $k$ for $M'$.
:::

The proof shows where each degree comes from. The degrees $q \geq 1$ come from inflation and restriction. The degree $0$ comes from norms, in two steps. The negative degrees come from dimension shifting with $I_G \otimes M$. In each step only $H^1$ and $H^2$ of subgroups enter.

::: corollary cor:tcoh-vanishing-shift (A sequence with a cohomologically trivial middle) {lean="none: Mathlib has no Tate cohomology over subgroups"}
Let $0 \to A \to B \to C \to 0$ be an exact sequence of $G$-modules with $B$ cohomologically trivial. Then the connecting maps $\widehat{H}^q(H, C) \to \widehat{H}^{q+1}(H, A)$ are isomorphisms for all $q$ and all subgroups $H$. If $H^1(H, C) = H^2(H, C) = 0$ for all $H$, then $C$ is cohomologically trivial.
:::

::: proof
The first claim follows from the long exact sequence @thm:tcoh-long-exact over $H$, in which the groups of $B$ are $0$. The second claim is @thm:tcoh-vanishing for $C$.
:::

## A stronger form

::: remark rem:tcoh-nakayama-tate (Two neighbouring degrees)
The two degrees need not be $1$ and $2$. For each prime $p$ let $G_p$ be a Sylow $p$-subgroup of $G$. Then $M$ is cohomologically trivial if and only if, for each $p$, there is an $i \in \mathbb{Z}$ with $\widehat{H}^i(G_p, M) = \widehat{H}^{i+1}(G_p, M) = 0$ [@sharifi2026, Theorem 1.11.11]. We do not prove these statements, and no proof in this volume uses them.
:::

::: check chk:tcoh-cohomologically-trivial
1. Let $G$ be cyclic of order $p$. Show that $M$ is cohomologically trivial exactly when $\widehat{H}^0(G, M) = \widehat{H}^1(G, M) = 0$.
2. Let $M$ be cohomologically trivial. Show that $I_G \otimes M$ and $J_G \otimes M$ are cohomologically trivial.
3. Which step of the proof of @thm:tcoh-vanishing uses that $G/H$ is cyclic, and which step uses that $G$ is a $p$-group?
:::
