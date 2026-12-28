---
title: Fusion
---

In this chapter all groups are finite, $p$ is a prime, and $P$ is a Sylow $p$-subgroup of $G$. For $g \in G$ let $c_g$ be the conjugation $x \mapsto gxg^{-1}$. If $A$ is a subgroup of $P$, we often restrict $c_g$ to $A$. Then two different elements $g$ and $h$ can give the same map on $A$. This happens exactly when $h^{-1}g \in C_G(A)$.

## The definition

::: definition def:fusn-fusion (Fusion) {lean="none: Mathlib has the focal subgroup but no name for fused elements"}
Two elements $x, y$ of $P$ are *fused* in $G$ if $y = gxg^{-1}$ for some $g \in G$. Two subgroups $A, B$ of $P$ are fused in $G$ if $B = gAg^{-1}$ for some $g \in G$. The **fusion** of $G$ in $P$ is the collection of all maps
$$
c_g : A \to P, \quad a \mapsto gag^{-1}, \qquad A \le P, \ g \in G, \ gAg^{-1} \le P .
$$ {#eq:fusn-maps}
The classes of fused elements of $P$ are the *fused classes*.
:::

By the second Sylow theorem (@thm:syl-second) another Sylow $p$-subgroup $hPh^{-1}$ has the same fusion, up to the isomorphism $c_h$. So the fusion depends on $G$ and $p$ only.

The definition uses maps and not only pairs of elements, and a map contains more information. Take $p = 3$ and $P = \langle (1\ 2\ 3), (4\ 5\ 6) \rangle$ in $A_7$ and in $S_7$. Both groups have the same fused classes. In $S_7$ the transposition $(4\ 5)$ gives a map $P \to P$ that fixes $(1\ 2\ 3)$ and inverts $(4\ 5\ 6)$. In $A_7$ no element gives this map: the elements of $S_7$ that do so are $u(4\ 5)$ with $u \in P$, and they are odd.

::: definition def:fusn-control (Control of fusion) {lean="none: not in Mathlib"}
Let $P \le H \le G$. The subgroup $H$ has **control of fusion** in $P$, or *controls fusion* in $P$, if for each map $c_g : A \to P$ in @eq:fusn-maps there is an $h \in H$ with $hah^{-1} = gag^{-1}$ for all $a \in A$.
:::

If $H$ controls fusion, then two elements of $P$ that are fused in $G$ are conjugate in $H$: take $A = \langle x \rangle$. The group $G$ always controls fusion. The question is how small $H$ can be. In Section 5.1, $S_4$ controls the fusion in the group $S_5$ that contains it.

## An abelian Sylow subgroup

Burnside's lemma (@lem:tnsf-burnside-fusion) treats elements of the center $Z(P)$. If $P$ is abelian, this is all of $P$. The same proof works for subgroups.

::: theorem thm:fusn-abelian (Burnside) {lean="none: a step in the Mathlib proof of the transfer theorem, not stated in this form"}
If $P$ is abelian, then $N_G(P)$ controls fusion in $P$.
:::

::: proof
Let $A \le P$ and $B = gAg^{-1} \le P$. Since $P$ is abelian, $P$ lies in $C_G(B)$. The group $gPg^{-1}$ is abelian and contains $B$, so it lies in $C_G(B)$ too. Both are Sylow $p$-subgroups of $C_G(B)$. By @thm:syl-second there is a $c \in C_G(B)$ with $c\,gPg^{-1}c^{-1} = P$. Put $n = cg$. Then $n \in N_G(P)$. For $a \in A$ we have $nan^{-1} = c(gag^{-1})c^{-1} = gag^{-1}$, because $gag^{-1} \in B$.
:::

@fig:fusn-control shows the groups of the proof in an example.

::: figure fig:fusn-control {fig=a15-fusn-control width=0.85}
The proof for $G = A_7$ and $p = 3$, with $A = \langle x \rangle$, $x = (1\ 2\ 3)$ and $y = (4\ 5\ 6)$. The element $g$ sends $x$ to $y$, but it moves $P$. Both $P$ and $gPg^{-1}$ lie in $C_G(y)$, and $c$ brings $gPg^{-1}$ back to $P$.
:::

::: example ex:fusn-a7 (The group $A_7$ at the prime 3)
The group $P = \langle (1\ 2\ 3), (4\ 5\ 6) \rangle$ of order 9 is a Sylow 3-subgroup of $A_7$, since $|A_7| = 2520 = 9 \cdot 280$. The 7-cycle $g = (1\ 4\ 7\ 3\ 6\ 2\ 5)$ sends $x = (1\ 2\ 3)$ to $y = (4\ 5\ 6)$. It does not normalize $P$, because $gyg^{-1} = (7\ 1\ 2)$. Now $c = (1\ 3\ 7)$ commutes with $y$, and $c(7\ 1\ 2)c^{-1} = (1\ 3\ 2)$ lies in $P$. So $n = cg = (1\ 4)(2\ 5\ 3\ 6)$ normalizes $P$ and sends $x$ to $y$, see @fig:fusn-control.

The group $N_G(P)$ has order 36. It fuses the eight elements of order 3 of $P$ in two classes: the four 3-cycles and the four products of two 3-cycles. By @thm:fusn-abelian the 2520 elements of $A_7$ do not fuse more.
:::

::: example ex:fusn-s3s3 (The group $S_3 \times S_3$ at the prime 3)
Here $P = A_3 \times A_3$ is normal and abelian of order 9. Conjugation by a transposition in one factor inverts that factor, and conjugation by a pair of transpositions inverts both. So $(x, y)$ is fused to $(x^{\pm 1}, y^{\pm 1})$. The classes of the elements other than 1 have the sizes 2, 2 and 4. The same group $P$ of order 9 has classes of sizes 4 and 4 in $A_7$. There an element of order 4 exchanges the two factors.
:::

The assumption on $P$ is needed. In $S_4$ the Sylow 2-subgroup $P$ is its own normalizer, and $S_4$ has more fusion than $P$.

## Weakly closed subgroups

What can we do if $P$ is not abelian? In the proof, $P$ centralizes $B$, and this makes $P$ and $gPg^{-1}$ Sylow subgroups of $C_G(B)$. In general only the center of $P$ centralizes $B$. The proof can use $Z(P)$ in place of $P$, if conjugates of $Z(P)$ in $P$ cause no trouble.

::: definition def:fusn-weakly-closed (Weakly closed subgroup) {lean="none: not in Mathlib"}
A **weakly closed subgroup** of $P$ (with respect to $G$) is a subgroup $W \le P$ such that no other conjugate of $W$ in $G$ lies in $P$. We also say that $W$ is weakly closed in $P$. In a formula: if $g \in G$ and $gWg^{-1} \le P$, then $gWg^{-1} = W$.
:::

A weakly closed subgroup is normal in $P$, and even in $N_G(P)$: take $g \in N_G(P)$. The converse is false. In $S_4$ the center $\langle r^2 \rangle$ of $P$ is normal in $P$ but not weakly closed, because $rs$ is conjugate to $r^2$. Being weakly closed is a statement about $G$, not about $P$. Some subgroups are weakly closed in every $G$.

::: example ex:fusn-thompson-closed (The Thompson subgroup)
The [[thompson-subgroup|Thompson subgroup]] $J(P)$ is weakly closed in $P$ for every group $G$. Let $gJ(P)g^{-1} \le P$. This group is generated by the subgroups $gAg^{-1}$ with $A \in \mathcal{A}(P)$. They are abelian subgroups of $P$ of the largest order, so they lie in $J(P)$. Hence $gJ(P)g^{-1} \le J(P)$, and both have the same order.
:::

::: theorem thm:fusn-grun (Grün) {lean="none: not in Mathlib"}
Let $W \le Z(P)$ be weakly closed in $P$ with respect to $G$. Then $N_G(W)$ controls fusion in $P$. In particular, if the center $Z(P)$ is weakly closed in $P$, then $N_G(Z(P))$ controls fusion.
:::

::: proof
The group $P$ centralizes $W$, so $P \le N_G(W)$. Let $A \le P$ and $B = gAg^{-1} \le P$, and put $C = C_G(B)$. Since $W$ is central in $P$, it centralizes $B$. It also centralizes $A$, so $gWg^{-1}$ centralizes $B$. Thus $W$ and $gWg^{-1}$ are $p$-subgroups of $C$.

Let $S$ be a Sylow $p$-subgroup of $C$ that contains $W$. By @thm:syl-second there is a $c \in C$ with $cgWg^{-1}c^{-1} \le S$. Put $n = cg$. As before, $nan^{-1} = gag^{-1}$ for all $a \in A$. It remains to show $n \in N_G(W)$.

The $p$-group $S$ lies in $hPh^{-1}$ for some $h \in G$. So $h^{-1}Wh$ and $h^{-1}nWn^{-1}h$ are conjugates of $W$ that lie in $P$. Since $W$ is weakly closed, both are equal to $W$. Hence $nWn^{-1} = hWh^{-1} = W$.
:::

For an abelian $P$ and $W = P$ this is @thm:fusn-abelian. For $W = 1$ it says nothing.

::: example ex:fusn-quaternion (A quaternion Sylow subgroup)
Let $P$ be a generalized quaternion group. It has a single element $z$ of order 2 (@prop:pgrp-two-groups). So $\langle z \rangle = Z(P)$ is weakly closed in $P$ in every group $G$, and $N_G(\langle z \rangle) = C_G(z)$ controls fusion in $P$.

For example, let $G = \mathbb{F}_5^2 \rtimes \mathrm{SL}_2(3)$, where a copy of $\mathrm{SL}_2(3)$ in $\mathrm{SL}_2(5)$ acts on the plane. Such a copy is generated by
$$
i = \begin{pmatrix} 0 & 1 \\ 4 & 0 \end{pmatrix}, \qquad j = \begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}, \qquad w = \begin{pmatrix} 1 & 3 \\ 4 & 3 \end{pmatrix} .
$$
Here $i$ and $j$ generate a Sylow subgroup $P \cong Q_8$, and $w$ has order 3. The element $z = i^2$ is $-I$. It fixes only the zero vector, so $C_G(z)$ is the copy of $\mathrm{SL}_2(3)$, with 24 of the 600 elements of $G$. All the fusion in $P$ comes from these elements. In particular the three subgroups of order 4 of $P$ are conjugate, because $w$ permutes them in a cycle.
:::

If $Z(P)$ is not weakly closed, one normalizer is often not enough. For $\mathrm{GL}_3(2)$ and $P = D_4$ a subgroup that controls fusion contains elements of order 3 for $U$ and for $V$. In Section 5.5 we see that it is then the whole group.

::: check chk:fusn-fusion
1. Let $P$ be a Sylow 2-subgroup of $A_5$. Which subgroup of order 12 controls fusion in $P$?
2. Is the subgroup $V$ in @eq:fusn-two-four-groups weakly closed in $P$ with respect to $S_4$? Is $U$?
3. Let $P \le H \le K \le G$. If $H$ controls the fusion of $G$ in $P$, does $K$ control it?
:::
