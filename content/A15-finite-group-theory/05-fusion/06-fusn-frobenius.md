---
title: The theorem of Frobenius
---

The group $S_4$ has no normal 2-complement, and neither has $\mathrm{SL}_2(3)$: in both groups the elements of order 3 do not form a subgroup together with 1. Burnside's theorem gives only a sufficient condition for a normal complement. Now we can characterize the groups that have one. We use Alperin's theorem in one direction and the focal subgroup in the other.

## Definition and first properties

::: definition def:fusn-p-nilpotent (p-nilpotent group) {lean="none: not in Mathlib"}
A **p-nilpotent group** is a finite group that has a [[normal-p-complement|normal p-complement]].
:::

A normal $p$-complement $K$ is the set of all elements of an order prime to $p$. So there is at most one. If $P$ is a Sylow $p$-subgroup, then $G = K \rtimes P$. Each $p$-group is $p$-nilpotent with $K = 1$, and each group of order prime to $p$ with $K = G$. The group $S_3$ is 2-nilpotent, but it is not 3-nilpotent. The word fits, because a finite group is nilpotent if and only if it is $p$-nilpotent for all $p$ (@exr:fusn-nilpotent).

::: lemma lem:fusn-inherit (Subgroups and quotients) {lean="none: not in Mathlib"}
Let $K$ be a normal $p$-complement of $G$. If $H \le G$, then $H \cap K$ is a normal $p$-complement of $H$. If $N \trianglelefteq G$, then $KN/N$ is a normal $p$-complement of $G/N$.
:::

::: proof
The group $H \cap K$ is normal in $H$, and its order divides $|K|$. The quotient $H/(H \cap K)$ is isomorphic to the subgroup $HK/K$ of the $p$-group $G/K$. For the second claim, $KN/N \cong K/(K \cap N)$ has an order prime to $p$. Its index $|G : KN|$ divides $|G : K|$.
:::

## The theorem

::: theorem thm:fusn-frobenius (Frobenius) {lean="none: not in Mathlib"}
Let $P$ be a Sylow $p$-subgroup of a finite group $G$. The following are equivalent.

1. $G$ is $p$-nilpotent.
2. $N_G(Q)$ is $p$-nilpotent for each $p$-subgroup $Q \ne 1$ of $G$.
3. $N_G(Q)/C_G(Q)$ is a $p$-group for each $p$-subgroup $Q$ of $G$.
4. $P$ controls fusion in $P$.
5. Two elements of $P$ that are conjugate in $G$ are conjugate in $P$.
:::

The plan: we go around in a circle, as in @fig:fusn-frobenius. The steps from 1 to 3 are short. From 3 to 4 we use Alperin's theorem. The step from 5 to 1 looks at the smallest normal subgroup whose quotient is a $p$-group, and compares its focal subgroup with its Sylow subgroup.

::: figure fig:fusn-frobenius {fig=a15-fusn-frobenius width=0.95}
The five statements of @thm:fusn-frobenius and the steps of the proof. The arrow from 5 back to 1 is the long one: there a condition on elements gives a normal subgroup.
:::

::: proof
*1 implies 2.* This is @lem:fusn-inherit for the subgroup $N_G(Q)$.

*2 implies 3.* For $Q = 1$ the quotient is 1. Let $Q \ne 1$, and let $K$ be the normal $p$-complement of $N_G(Q)$. Both $K$ and $Q$ are normal in $N_G(Q)$. So $[K, Q] \le K \cap Q = 1$, and $K \le C_G(Q)$. Thus $N_G(Q)/C_G(Q)$ is a quotient of the $p$-group $N_G(Q)/K$.

*3 implies 4.* Let $c_g : A \to P$ be a map with $A \le P$ and $gAg^{-1} \le P$. By @thm:fusn-alperin it is a product of maps $c_{g_i}$ with $g_i \in N_G(Q_i)$ and $Q_i$ fully normalized. Then $N_P(Q_i)$ is a Sylow $p$-subgroup of $N_G(Q_i)$. Its image in the $p$-group $N_G(Q_i)/C_G(Q_i)$ is a Sylow $p$-subgroup, so it is the whole quotient. Hence $N_G(Q_i) = N_P(Q_i)C_G(Q_i)$. Write $g_i = u_ic_i$ with $u_i \in P$ and $c_i \in C_G(Q_i)$. On $Q_i$ the maps of $g_i$ and $u_i$ are equal. So $c_g$ is on $A$ the conjugation with $u_m \cdots u_1 \in P$.

*4 implies 5.* Take $A = \langle x \rangle$ in @def:fusn-control.

*5 implies 1.* Let $K = O^p(G)$ be the smallest normal subgroup of $G$ such that $G/K$ is a $p$-group (@exr:tnsf-kernel). Then $R = P \cap K$ is a Sylow $p$-subgroup of $K$. We show $R = 1$. Then $p$ does not divide $|K|$, and $K$ is a normal $p$-complement.

First, $K$ has no normal subgroup of index $p$. If it had one, then $O^p(K) < K$. The group $O^p(K)$ is characteristic in $K$, so it is normal in $G$ (@lem:prim-characteristic). The index $|G : O^p(K)|$ is a power of $p$, and this contradicts the choice of $K$. By @cor:fusn-abelian-quotient for the group $K$ and its Sylow subgroup $R$ we get $\operatorname{Foc}_K(R) = R$.

Now let $x$ and $y = kxk^{-1}$ be elements of $R$ with $k \in K$. By 5 there is a $u \in P$ with $y = uxu^{-1}$. So $x^{-1}y = [x^{-1}, u] \in [R, P]$. These elements generate $\operatorname{Foc}_K(R)$. Thus $R \le [R, P]$.

The group $R$ is normal in $P$. If $R \ne 1$, then by @lem:pgrp-basic there is a normal subgroup $R_1 < R$ of $P$ such that $P$ acts as the identity on $R/R_1$. So $[R, P] \le R_1 < R$, a contradiction. Hence $R = 1$.
:::

Compare the last step with the proof of Burnside's theorem. There $P$ was central in $N_G(P)$, and one transfer to $P$ gave the complement. Here one transfer gives only an abelian quotient. The group $O^p(G)$ collects all steps of a chain of such quotients at once.

::: example ex:fusn-not-nilpotent (Where the condition fails)
In $S_4$ the subgroup $V$ is normal, and $N_G(V)/C_G(V) \cong S_3$ is not a 2-group. In $\mathrm{SL}_2(3)$ the Sylow subgroup $Q_8$ is normal. The centralizer of $Q_8$ is $\{I, -I\}$, and the quotient has order 12. So neither group is 2-nilpotent. In both cases one subgroup violates 3, and all other subgroups satisfy it. In $S_4$ each other 2-subgroup $Q \ne 1$ has a normalizer that is a 2-group, a conjugate of $P$ or of $U$. For $\mathrm{SL}_2(3)$ a cyclic subgroup of order 4 has the normalizer $Q_8$. So the subgroups in 3 must include the larger ones.

The group $\mathrm{SL}_2(3)$ shows one more thing. Its Sylow 2-subgroup has a single element $-I$ of order 2, and this element is fused to no other. The fusion takes place among the elements of order 4: all six of them are conjugate.
:::

## A shorter list of conditions

Condition 3 speaks about all $p$-subgroups. With @thm:fusn-essential we need fewer.

::: corollary cor:fusn-few-conditions (Frobenius with essential subgroups) {lean="none: not in Mathlib"}
The group $G$ is $p$-nilpotent if and only if $N_G(P) = PC_G(P)$ and no subgroup of $P$ is essential.
:::

::: proof
Let $G$ be $p$-nilpotent. By 3 of the theorem $N_G(P)/PC_G(P)$ is a $p$-group. Its order is prime to $p$, so it is 1. For each $Q \le P$ the quotient $N_G(Q)/QC_G(Q)$ is a $p$-group. By @lem:fusn-embedded it has no strongly $p$-embedded subgroup, since a $p$-group has only one Sylow $p$-subgroup. So $Q$ is not essential.

Conversely let the two conditions hold. By @thm:fusn-essential each map $c_g : A \to P$ is a product of maps from $N_G(P) = PC_G(P)$, and these are maps from $P$. So $P$ controls fusion, and $G$ is $p$-nilpotent.
:::

::: example ex:fusn-order-prime-to-three (Orders that are not divisible by 3)
Let the Sylow 2-subgroup of $G$ be isomorphic to $D_4$, and let 3 not divide $|G|$. By @cor:fusn-dihedral the numbers $|N_G(V)/C_G(V)|$ and $|N_G(U)/C_G(U)|$ are 2 or 6, so they are both 2. Then no subgroup of $P$ is essential, and $N_G(P) = PC_G(P)$ as in the proof there. So $G$ has a normal 2-complement. The groups $S_4$, $\mathrm{GL}_3(2)$ and $A_6$ all have an order divisible by 3, and now we know that this is necessary.
:::

::: check chk:fusn-frobenius
1. Which of the five groups in Section 5.1 are 2-nilpotent?
2. Let $P$ be a normal Sylow $p$-subgroup of $G$. Show that $G$ is $p$-nilpotent if and only if $G = P \times K$ for a subgroup $K$.
3. Which step of the proof of @thm:fusn-frobenius uses that all subgroups $Q$ are allowed in 3?
:::
