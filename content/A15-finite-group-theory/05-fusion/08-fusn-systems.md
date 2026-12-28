---
title: Fusion systems
---

The groups $S_4$ and $S_5$ have the same fusion in $D_4$. So do $\mathrm{GL}_3(2)$ and $A_6$. In all theorems of this chapter only the subgroups of $P$ and the maps between them were important. We now make them an object of its own. Then one can ask which systems of maps come from a group.

## The category

::: definition def:fusn-system (Fusion system) {lean="none: not in Mathlib"}
Let $P$ be a finite $p$-group. A **fusion system** $\mathcal{F}$ on $P$ is a category. Its objects are the subgroups of $P$, and its morphisms $\operatorname{Hom}_{\mathcal{F}}(A, B)$ are injective homomorphisms $A \to B$, composed as maps. Two conditions hold.

1. If $u \in P$ and $uAu^{-1} \le B$, then $c_u : A \to B$ lies in $\operatorname{Hom}_{\mathcal{F}}(A, B)$.
2. If $\varphi \in \operatorname{Hom}_{\mathcal{F}}(A, B)$, then the bijection $A \to \varphi(A)$ and its inverse are morphisms of $\mathcal{F}$.

Two subgroups are *$\mathcal{F}$-conjugate* if there is an isomorphism between them in $\mathcal{F}$.
:::

By 1 with $u = 1$ all inclusions are morphisms. So a morphism can be restricted to a smaller subgroup.

Let $G$ be a finite group with the Sylow $p$-subgroup $P$. The fusion system $\mathcal{F}_P(G)$ has as morphisms $A \to B$ all maps $c_g$ with $g \in G$ and $gAg^{-1} \le B$. This is the collection in @eq:fusn-maps, now with the composition. We write $\operatorname{Aut}_{\mathcal{F}}(A)$ for the group $\operatorname{Hom}_{\mathcal{F}}(A, A)$. For $\mathcal{F} = \mathcal{F}_P(G)$ it is isomorphic to $N_G(A)/C_G(A)$. Let $\operatorname{Aut}_P(A)$ be the group of the maps $c_u$ on $A$ with $u \in N_P(A)$. @fig:fusn-category shows an example.

::: figure fig:fusn-category {fig=a15-fusn-category width=0.9}
The fusion system of $S_4$ on $P = D_4$. Each box is a class of $\mathcal{F}$-conjugate subgroups $A$, with the order of $\operatorname{Aut}_{\mathcal{F}}(A)$ on the right. Lines are inclusions up to conjugation. The number 3 divides only the order at $V$.
:::

::: example ex:fusn-system-s4 (The fusion system of $S_4$)
The group $D_4$ has ten subgroups. In $\mathcal{F}_P(S_4)$ they form seven classes, see @fig:fusn-category. The three subgroups $\langle r^2 \rangle, \langle rs \rangle, \langle r^3s \rangle$ of order 2 are one class, and $\langle s \rangle, \langle r^2s \rangle$ are another. The other five subgroups are $1$, $V$, $U$, $\langle r \rangle$ and $P$. The groups $\operatorname{Aut}_{\mathcal{F}}(A)$ have order 1 for $|A| \le 2$, order 6 for $V$, order 2 for $U$ and $\langle r \rangle$, and order 4 for $P$. By Alperin's theorem all morphisms are products of restrictions of automorphisms of $V$ and $P$.
:::

## Saturation

A fusion system need not come from a group. On $P = V_4$ we can take all restrictions of the six automorphisms of $P$. No finite group $G$ with Sylow 2-subgroup $P$ gives this system. Indeed $P$ is abelian and lies in $C_G(P)$, so $N_G(P)/C_G(P)$ has odd order. The next definition has two conditions. They are the parts of Sylow's theorem that can be said without $G$.

::: definition def:fusn-saturated (Saturated fusion system) {lean="none: not in Mathlib"}
A fusion system $\mathcal{F}$ on $P$ is *saturated* if each subgroup of $P$ is $\mathcal{F}$-conjugate to a subgroup $B$ with these properties.

1. $\operatorname{Aut}_P(B)$ is a Sylow $p$-subgroup of $\operatorname{Aut}_{\mathcal{F}}(B)$.
2. Let $\varphi : A \to B$ be an isomorphism in $\mathcal{F}$, and let
$$
N_\varphi = \{ u \in N_P(A) : \varphi c_u \varphi^{-1} \in \operatorname{Aut}_P(B) \} .
$$ {#eq:fusn-extension}
Then $\varphi$ is the restriction of a morphism $N_\varphi \to P$ of $\mathcal{F}$.
:::

The group $N_\varphi$ contains $A$. It is the largest subgroup of $N_P(A)$ to which $\varphi$ can extend. For if $\psi : D \to P$ extends $\varphi$ and $u \in D \cap N_P(A)$, then $\varphi c_u\varphi^{-1}$ is conjugation with $\psi(u)$. So 2 says that each extension that is not excluded for this reason exists. Broto, Levi and Oliver use a longer definition [@broto2003], and the two are equivalent [@aschbacher2011, Part I].

::: theorem thm:fusn-saturated (Groups give saturated systems) {lean="none: not in Mathlib"}
If $P$ is a Sylow $p$-subgroup of a finite group $G$, then $\mathcal{F}_P(G)$ is saturated.
:::

::: proof
Let $\mathcal{F} = \mathcal{F}_P(G)$. By @lem:fusn-fully-normalized each subgroup of $P$ is $\mathcal{F}$-conjugate to a fully normalized subgroup $B$. We show that $B$ has both properties. Put $N = N_G(B)$ and $C = C_G(B)$. Then $N_P(B)$ is a Sylow $p$-subgroup of $N$.

1. The group $\operatorname{Aut}_{\mathcal{F}}(B)$ is the image of $N$ under $g \mapsto c_g$, and $\operatorname{Aut}_P(B)$ is the image of $N_P(B)$. The image of a Sylow subgroup under a surjective homomorphism is a Sylow subgroup.

2. Let $\varphi = c_g : A \to B$ with $gAg^{-1} = B$. Let $u \in N_\varphi$. Then $gug^{-1} \in N$, and on $B$ it acts like $\varphi c_u\varphi^{-1}$. By the definition of $N_\varphi$ there is a $t \in N_P(B)$ with the same action on $B$, so $gug^{-1} \in tC$. Hence $gN_\varphi g^{-1}$ lies in the subgroup $M = N_P(B)C$ of $N$. The group $N_P(B)$ is a Sylow $p$-subgroup of $M$. So there is an $m \in M$ with $m(gN_\varphi g^{-1})m^{-1} \le N_P(B)$. Write $m = tc$ with $t \in N_P(B)$ and $c \in C$. Conjugation with $t^{-1}$ maps $N_P(B)$ to itself, so $c(gN_\varphi g^{-1})c^{-1} \le N_P(B)$. The map $c_{cg} : N_\varphi \to P$ is a morphism of $\mathcal{F}$. On $A$ it is equal to $c_g = \varphi$, because $c$ centralizes $B$.
:::

Many theorems hold for saturated systems without a group. Definitions of fully normalized and essential subgroups can be made with $\operatorname{Aut}_{\mathcal{F}}$ in place of $N_G/C_G$, and Alperin's theorem remains true [@aschbacher2011, Part I]. For $P = D_4$ this gives three saturated systems up to isomorphism, and @cor:fusn-dihedral shows a group for each. So on $D_4$ each saturated system comes from a finite group.

## Systems without a group

A saturated fusion system is called *exotic* if it is not $\mathcal{F}_P(G)$ for any finite group $G$ with Sylow $p$-subgroup $P$. Exotic systems exist. We state some results and prove none of them.

In 1974 Solomon studied the groups with the Sylow 2-subgroup of the Conway group $\mathrm{Co}_3$. One fusion pattern looked possible, and he showed that no finite group has it [@solomon1974]. In 2002 Levi and Oliver constructed a saturated fusion system of this kind for each odd prime power $q$, on a Sylow 2-subgroup of $\mathrm{Spin}_7(q)$ [@levioliver2002]. They are called Benson-Solomon systems. For $p = 7$ Ruiz and Viruel found three exotic systems on the nonabelian group of order $7^3$ and exponent 7 [@ruizviruel2004].

For odd $p$ many families are known. For $p = 2$ the Benson-Solomon systems are the only simple exotic systems that are known. Solomon conjectured that there are no others, and a paper of Henke and Lynd from 2022 gives evidence for it [@henkelynd2022]. A preprint of 8 December 2026 by Burrell, Gautam, Lynd and van Beek claims the following. On 2-groups of order at most $2^{10}$ there is only one exotic system, the smallest one of the Benson-Solomon systems [@burrell2026].

Why do topologists study these objects? A finite group $G$ has a classifying space, and its $p$-part can be built from the fusion system and one more structure, a *centric linking system*. Broto, Levi and Oliver used this in 2003 to attach a space to an abstract system [@broto2003]. Chermak proved that each saturated fusion system has exactly one centric linking system, up to isomorphism [@chermak2013]. So each saturated system, exotic or not, has a classifying space.

## Two theorems of Glauberman

Both theorems are used in the classification of the finite simple groups. We state them without proof, and later chapters say so when they use them.

*Control by one normalizer.* Thompson's theorem uses $J(P)$ and $Z(P)$. For odd $p$ Glauberman showed in 1968 that one characteristic subgroup, the center of $J(P)$, is often enough. Let no quotient of a subgroup of $G$ be isomorphic to $\mathbb{F}_p^2 \rtimes \mathrm{SL}_2(p)$. Then $N_G(Z(J(P)))$ controls fusion in $P$ [@glauberman1968]. The excluded group is itself a counterexample. For $p = 3$ let $G = \mathbb{F}_3^2 \rtimes \mathrm{SL}_2(3)$, of order 216. Here $P$ has order 27, $J(P) = P$, and $Z(P)$ has order 3. The normal subgroup $\mathbb{F}_3^2$ is essential, and its eight elements of order 3 are fused. Only two of them lie in $Z(P)$. The group $N_G(Z(P))$ maps $Z(P)$ to itself, so it does not control the fusion.

*A central involution.* An element of order 2 is called an involution. Let $z \in P$ be an involution that is not fused to any other element of $P$, where $p = 2$. Glauberman proved in 1966 that $z$ is then central modulo the largest normal subgroup $O(G)$ of odd order: $zO(G) \in Z(G/O(G))$ [@glauberman1966]. In particular a nonabelian simple group has no such involution. The proof uses modular characters (Chapter 11 of A8) and their blocks, a subject of A26. For a cyclic $P$ the statement follows from the normal 2-complement (@cor:tnsf-smallest-prime).

::: check chk:fusn-systems
1. Let $P$ be cyclic of order 4. How many saturated fusion systems are there on $P$?
2. Which condition of @def:fusn-saturated fails for $V_4$ with all six automorphisms?
3. Let $K$ be a normal subgroup of $G$ of order prime to $p$. Compare $\mathcal{F}_P(G)$ and the fusion system of $G/K$.
:::
