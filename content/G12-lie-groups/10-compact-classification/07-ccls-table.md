---
title: The simple compact groups
---

The root system of a semisimple group is a union of irreducible parts. So the classification has two steps: list the simple parts, and then divide products of them by finite central subgroups. This section makes the list.

::: definition def:ccls-simple (Simple compact Lie group)
A **simple compact Lie group** is a compact connected Lie group whose Lie algebra is not abelian and has no ideals except $0$ and itself.
:::

::: lean def:ccls-simple
:::

Such a group can have normal subgroups. For example $SU(n)$ has the center $\mathbb{Z}/n$. But they are all small.

::: proposition prop:ccls-simple (Simple groups and their roots) {lean="none: the statement uses the roots of a compact Lie group, which this library has not defined yet"}
For a compact connected Lie group $G \ne \{e\}$ the following are equivalent:

1. $G$ is a simple compact Lie group;
2. $G$ is semisimple, and $\Phi$ is irreducible;
3. $G$ is not abelian, and each closed normal subgroup $N \ne G$ is finite.

In this case each such $N$ lies in $Z(G)$.
:::

::: proof
*From 2 to 1.* If $\Phi$ is irreducible, then $\mathfrak{g}_{\mathbb{C}}$ is simple (@thm:rsys-simple-irreducible). An ideal $\mathfrak{a}$ of $\mathfrak{g}$ gives the ideal $\mathfrak{a}_{\mathbb{C}}$, so $\mathfrak{a}$ is $0$ or $\mathfrak{g}$.

*From 1 to 3.* The Lie algebra of $N$ is an ideal of $\mathfrak{g}$ (@cor:gsub-quotient-group). If it is $\mathfrak{g}$, then $N$ is open and $N = G$. If it is $0$, then $N$ is discrete and compact, so finite, and it is central by @prop:gliea-components.

*From 3 to 2.* The center of $G$ is finite, so $G$ is semisimple by @cor:ccls-semisimple. Suppose that $\Phi$ is not irreducible. Then $\mathfrak{g}_{\mathbb{C}}$ is a sum of two nonzero ideals, each spanned by the $\alpha^\vee$ and $\mathfrak{g}_\alpha$ for a part of $\Phi$. As $\sigma\mathfrak{g}_\alpha = \mathfrak{g}_{-\alpha}$, they are the complexifications of two ideals $\mathfrak{a}$ and $\mathfrak{b}$ with $\mathfrak{g} = \mathfrak{a} \oplus \mathfrak{b}$. The simply connected group with the algebra $\mathfrak{a}$ is compact. Its image in $G$ is a closed normal subgroup that is neither finite nor $G$. This is a contradiction.
:::

::: proposition prop:ccls-table (Table of the simple compact groups) {lean="none: the proof needs the classification by root data, which this library has not stated yet"}
Each simple compact Lie group is isomorphic to $\widetilde S/\Gamma$, where $\widetilde S$ is exactly one group of the following table and $\Gamma$ is a subgroup of $Z(\widetilde S)$. The last column gives the number of these quotients up to isomorphism.

| Type | $\widetilde S$ | $\dim$ | $\lvert W\rvert$ | $Z(\widetilde S)$ | Quotients |
|---|---|---|---|---|---|
| $A_n$, $n \ge 1$ | $SU(n + 1)$ | $n(n + 2)$ | $(n + 1)!$ | $\mathbb{Z}/(n + 1)$ | one for each divisor of $n + 1$ |
| $B_n$, $n \ge 2$ | $\mathrm{Spin}(2n + 1)$ | $n(2n + 1)$ | $2^nn!$ | $\mathbb{Z}/2$ | $2$ |
| $C_n$, $n \ge 3$ | $Sp(n)$ | $n(2n + 1)$ | $2^nn!$ | $\mathbb{Z}/2$ | $2$ |
| $D_n$, $n \ge 5$ odd | $\mathrm{Spin}(2n)$ | $n(2n - 1)$ | $2^{n-1}n!$ | $\mathbb{Z}/4$ | $3$ |
| $D_n$, $n \ge 4$ even | $\mathrm{Spin}(2n)$ | $n(2n - 1)$ | $2^{n-1}n!$ | $(\mathbb{Z}/2)^2$ | $3$ for $n = 4$, $4$ for $n \ge 6$ |
| $G_2$ | $G_2$ | $14$ | $12$ | $0$ | $1$ |
| $F_4$ | $F_4$ | $52$ | $1152$ | $0$ | $1$ |
| $E_6$ | $E_6$ | $78$ | $51840$ | $\mathbb{Z}/3$ | $2$ |
| $E_7$ | $E_7$ | $133$ | $2903040$ | $\mathbb{Z}/2$ | $2$ |
| $E_8$ | $E_8$ | $248$ | $696729600$ | $0$ | $1$ |

For an exceptional type the name of the type denotes also the simply connected group.
:::

::: proof
By @prop:ccls-simple and @thm:ccls-classification the simply connected simple groups correspond to the irreducible root systems, and these are the types of @thm:dynk-root-systems. The groups $SU(n + 1)$ and $Sp(n)$ are simply connected (@thm:gsub-pi1-classical), and $\mathrm{Spin}(m)$ is so by definition. Their root systems are in @prop:mtor-classical. The dimension is the rank plus $|\Phi|$, and for the exceptional types it is in @thm:dynk-classification. The orders of the Weyl groups are those of @prop:wgrp-classical and @sec:wgrp-orders. The centers are in @prop:ccls-centers.

*The number of quotients.* Two quotients $\widetilde S/\Gamma$ and $\widetilde S/\Gamma'$ are isomorphic exactly if an automorphism of $\widetilde S$ takes $\Gamma$ to $\Gamma'$ (@cor:lcor-equivalence). Inner automorphisms fix the center. A cyclic group has one subgroup for each divisor of its order, and each automorphism keeps it. This settles all types except $D_n$ with an even $n$. There the center has five subgroups, and three of them have the order $2$. The center is $\operatorname{Hom}(P/\mathbb{Z}\Phi, U(1))$ (@thm:ccls-center). So a subgroup of order $2$ belongs to the nonzero class of $P/\mathbb{Z}\Phi$ on which it is trivial, and an automorphism moves both in the same way. The nonzero classes of $P/\mathbb{Z}\Phi$ are $\mathbf{e}_1$, $\mathbf{s}$ and $\mathbf{s} + \mathbf{e}_1$ from the proof of @prop:ccls-centers. By @cor:ccls-automorphisms the outer automorphisms come from the symmetries of the Dynkin diagram.

For $n \ge 6$ the diagram has only one nontrivial symmetry, which exchanges the two short ends. It is the change of the sign of the last coordinate. It fixes the class of $\mathbf{e}_1$ and exchanges the other two. So there are four classes of subgroups. For $n = 4$ the diagram has three equal arms, with the fundamental weights $\mathbf{e}_1$, $\mathbf{s}$ and $\mathbf{s} - \mathbf{e}_4$ at the ends. A symmetry of order $3$ permutes them, and so the three nonzero classes. So there are three classes of subgroups.
:::

The dimensions are in @fig:ccls-table.

::: figure fig:ccls-table {fig=g12-ccls-table width=1.0}
The simple types with rank at most $8$, by rank and dimension, with a logarithmic scale for the dimension. The four classical families lie on the curves $n(n + 2)$, $n(2n + 1)$ and $n(2n - 1)$. The types $B_n$ and $C_n$ have the same dimension. The five exceptional types are marked with squares.
:::

The bounds for $n$ avoid double entries. In low rank there are the isomorphisms of @thm:lcor-low-rank: $\mathrm{Spin}(3) \cong SU(2) = Sp(1)$, $\mathrm{Spin}(4) \cong SU(2) \times SU(2)$, $\mathrm{Spin}(5) \cong Sp(2)$ and $\mathrm{Spin}(6) \cong SU(4)$. So $B_2 = C_2$ and $D_3 = A_3$, and $SO(4)$ is not simple.

::: example ex:ccls-so8 (The three groups of $\mathfrak{so}(8)$)
The center of $\mathrm{Spin}(8)$ has five subgroups, but there are only three groups: $\mathrm{Spin}(8)$, $SO(8)$ and $PSO(8) = SO(8)/\{\pm I\}$. The quotients of $\mathrm{Spin}(8)$ by the three subgroups of order $2$ are all isomorphic to $SO(8)$. For $\mathfrak{so}(12)$ this fails. There the quotient by a subgroup of order $2$ that belongs to $\mathbf{s}$ is a fourth group. It is called the half-spin group, and it is not isomorphic to $SO(12)$.
:::

A general compact connected group is now a quotient of a product.

::: corollary cor:ccls-product (All compact connected groups) {lean="none: the proof needs the classification by root data, which this library has not stated yet"}
Each compact connected Lie group is isomorphic to $(A \times S_1 \times \dots \times S_m)/\Gamma$ with a torus $A$, groups $S_j$ from the table, and a finite central subgroup $\Gamma$.
:::

::: proof
Let $\Phi_1, \dots, \Phi_m$ be the irreducible parts of $\Phi$, and let $S_j$ be the simply connected group with the root system $\Phi_j$. The product of the $S_j$ is simply connected with the root system $\Phi$. So it is isomorphic to the group $\widetilde S$ of @thm:ccls-structure by @cor:ccls-isomorphic, because the datum of a simply connected group is determined by $\Phi$.
:::

::: check chk:ccls-table
1. How many simple compact groups have the Lie algebra $\mathfrak{su}(12)$?
2. Which types have the dimension $78$? Compare their numbers of quotients.
3. Is $SO(4)$ a simple compact Lie group? Is $SO(3)$ one?
4. Why does the table have no line for $B_1$ and for $D_2$?
:::
