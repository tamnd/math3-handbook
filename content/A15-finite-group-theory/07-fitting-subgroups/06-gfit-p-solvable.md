---
title: p-solvable groups
---

If we care about one prime $p$ only, a group can behave like a solvable one although it is not solvable. In $A_5$ the prime 7 plays no role at all. In a group such as $A_5 \times S_4$ with $p = 7$, there is nothing to say. More interesting are groups in which the prime $p$ occurs, but never inside a nonabelian simple piece. For them the $p$-core gives a control that is even stronger than the one by $F(G)$.

## Two kinds of steps

A finite group whose order is prime to $p$ is a *$p'$-group*. The product of two normal $p'$-subgroups is a normal $p'$-subgroup, because $|MN|$ divides $|M| \cdot |N|$. So $G$ has a largest normal $p'$-subgroup. We write $O_{p'}(G)$.

::: definition def:gfit-p-solvable (p-solvable group) {lean="none: not in Mathlib"}
Let $p$ be a prime. A finite group $G$ is a **p-solvable group** if it has a series
$$
1 = G_0 \le G_1 \le \dots \le G_n = G
$$ {#eq:gfit-p-series}
of normal subgroups of $G$ such that each quotient $G_i/G_{i-1}$ is a $p$-group or a $p'$-group.
:::

Every solvable group is $p$-solvable for each $p$: take a chief series. The group $A_5 \times \mathbb{Z}/7$ is $7$-solvable and not solvable. The group $S_5$ is not $2$-solvable, since $A_5$ would have to be a step. If we intersect the series with a subgroup, or take its image in a quotient, the steps stay $p$-groups or $p'$-groups. So subgroups and quotients of $p$-solvable groups are $p$-solvable. For subgroups we intersect with $H$, and $H \cap G_i$ is normal in $H$.

Let $N$ be a minimal normal subgroup of a $p$-solvable group $G$. Let $i$ be the smallest index with $N \cap G_i \ne 1$. Then $N \cap G_i = N$ and $N \cap G_{i-1} = 1$, so $N$ embeds in $G_i/G_{i-1}$. Hence
$$
\text{a minimal normal subgroup of a } p\text{-solvable group is a } p\text{-group or a } p'\text{-group.}
$$ {#eq:gfit-p-minimal}
In particular $O_p(G) \ne 1$ or $O_{p'}(G) \ne 1$, if $G \ne 1$.

We can now climb with the largest possible steps. Let $O_{p',p}(G)$ be the preimage in $G$ of $O_p(G/O_{p'}(G))$. Above it we take again the largest normal $p'$-subgroup of the quotient, and so on. In a $p$-solvable group this series reaches $G$.

::: example ex:gfit-order-72 (The group $A_4 \times S_3$)
Let $G = A_4 \times S_3$, a group of order 72, and write $A_3 = \langle (1\ 2\ 3) \rangle$ for the normal subgroup of order 3 in $S_3$.

*The prime 2.* The largest normal subgroup of odd order is $1 \times A_3$. The quotient is $A_4 \times \mathbb{Z}/2$, and its 2-core is $V_4 \times \mathbb{Z}/2$ of order 8. So $O_{2',2}(G) = V_4 \times S_3$ has order 24. The next step has order 3 and reaches $G$.

*The prime 3.* Now $O_{3'}(G) = V_4 \times 1$. The quotient is $\mathbb{Z}/3 \times S_3$, and its 3-core has order 9. So $O_{3',3}(G) = A_4 \times A_3$ has order 36. The last step has order 2. @fig:gfit-p-solvable shows both series.
:::

::: figure fig:gfit-p-solvable {fig=a15-gfit-p-solvable width=0.8}
The two series for $A_4 \times S_3$, for $p = 2$ on the left and $p = 3$ on the right. The numbers beside the lines are the orders of the steps. Steps that are $p$-groups have a thick line.
:::

## The lemma of Hall and Higman

In the quotient $\bar{G} = G/O_{2'}(G) = A_4 \times \mathbb{Z}/2$ of the example, the 2-core $V_4 \times \mathbb{Z}/2$ is its own centralizer. This is a general fact.

::: theorem thm:gfit-hall-higman (Hall and Higman) {lean="none: not in Mathlib"}
Let $G$ be a $p$-solvable group.

1. If $O_{p'}(G) = 1$, then $C_G(O_p(G)) \le O_p(G)$.
2. In general, let $P$ be a Sylow $p$-subgroup of $O_{p',p}(G)$. Then $C_G(P) \le O_{p',p}(G)$.
:::

The proof of part 1 is again the argument of @thm:gfit-solvable. The new case is that $M/Z$ is a $p'$-group. Then $M$ splits, and its $p'$-part would be a normal $p'$-subgroup of $G$.

::: proof
*Part 1.* Let $P = O_p(G)$, $C = C_G(P)$ and $Z = C \cap P$. These are normal subgroups of $G$, and $Z$ is central in $C$. Suppose that $C \ne Z$, and let $M/Z$ be a minimal normal subgroup of $G/Z$ in $C/Z$. The group $G/Z$ is $p$-solvable, so by @eq:gfit-p-minimal there are two cases.

If $M/Z$ is a $p$-group, then $M$ is a normal $p$-subgroup of $G$. So $M \le P$ and $M \le C \cap P = Z$, which is false.

Let $M/Z$ be a $p'$-group. Then $Z$ is an abelian normal subgroup of $M$, and $|Z|$ is prime to $|M/Z|$. By @thm:schz-abelian it has a complement $K$ in $M$. Since $Z$ is central in $M$, we have $M = Z \times K$. So $K$ is the set of all elements of $M$ whose order is prime to $p$. It is characteristic in $M$ and normal in $G$. Hence $K \le O_{p'}(G) = 1$ and $M = Z$, which is false.

*Part 2.* Let $\bar{G} = G/O_{p'}(G)$. This is a $p$-solvable group with $O_{p'}(\bar{G}) = 1$, since the preimage of $O_{p'}(\bar{G})$ is a normal $p'$-subgroup of $G$. The image of $P$ is $O_p(\bar{G})$, because $P$ is a Sylow $p$-subgroup of $O_{p',p}(G)$. If $g$ centralizes $P$, then its image centralizes $O_p(\bar{G})$. By part 1 the image lies in $O_p(\bar{G})$, so $g \in O_{p',p}(G)$.
:::

Without the assumption that $G$ is $p$-solvable the lemma fails. For $G = A_5$ and $p = 2$ both $O_2(G)$ and $O_{2'}(G)$ are $1$, and the centralizer of $1$ is $G$. The condition $O_{p'}(G) = 1$ is needed as well: for $S_3$ and $p = 2$ we have $O_2(S_3) = 1$.

For a solvable group $G$ with $O_{p'}(G) = 1$ the theorem says nothing new, because then $F(G) = O_p(G)$. For $p$-solvable groups it says more than @thm:gfit-bender. If $O_{p'}(G) = 1$, a component would commute with $O_p(G)$ by @eq:gfit-ef, and so it would lie in $O_p(G)$. This is impossible for a perfect group different from $1$. So there are no components, and $F^*(G) = O_p(G)$.

## Two groups that act together

Let a $p'$-group $A$ act on a $p$-group $P$. To see that the action is trivial, it can be enough to look at a small part of $P$. We already know one such result: $A$ acts as the identity on $P$ if it does so on the factors of an $A$-invariant series (@cor:schz-trivial-series). The next lemma uses a second group, a $p$-group $B$ that acts on $P$ and commutes with $A$. If $A$ fixes the points that $B$ fixes, then it fixes everything.

::: lemma lem:gfit-thompson (Thompson's lemma on $A \times B$) {lean="none: not in Mathlib"}
Let $P$ be a finite $p$-group and let the group $A \times B$ act on $P$ by automorphisms, where $A$ is a $p'$-group and $B$ is a $p$-group. If $A$ acts as the identity on $C_P(B)$, then $A$ acts as the identity on $P$.
:::

The proof compares two subgroups of $P$: the commutator $[P, A]$, which measures the action of $A$, and $[P, B]$. If one of them is smaller than $P$, we can use induction in it.

::: proof
We compute in the semidirect product $P \rtimes (A \times B)$ and use induction on $|P|$. For $P = 1$ there is nothing to show. If a subgroup $R$ of $P$ is invariant under $A$ and $B$, then $C_R(B) \le C_P(B)$. So $A$ acts as the identity on $C_R(B)$, and the lemma holds for $R$ by induction if $R < P$.

*The case $[P, A] < P$.* The group $[P, A]$ is normal in $P$ and invariant under $A$. It is also invariant under $B$, because $B$ commutes with $A$ and maps $P$ to itself. By induction $A$ acts as the identity on it, so $[[P, A], A] = 1$. The orders of $P$ and $A$ are coprime and $P$ is solvable, so @thm:schz-coprime-action gives $[[P, A], A] = [P, A]$. Hence $[P, A] = 1$.

*The case $[P, A] = P$.* We show that this case does not occur. The group $PB$ is a $p$-group and so nilpotent, and $P \ne 1$ is normal in it. If $[P, PB] = P$, then $P$ lies in every member of the lower central series of $PB$, which is false. So $[P, B] \le [P, PB] < P$. The group $[P, B]$ is normal in $P$ and invariant under $B$ and $A$. By induction $A$ acts as the identity on it:
$$
[[P, B], A] = 1 \quad \text{and} \quad [[B, A], P] = 1 .
$$ {#eq:gfit-ab}
The second equation is true because $A$ and $B$ commute. By @lem:pgrp-three-subgroups we get $[[A, P], B] = 1$. Since $[A, P] = P$, the group $B$ acts as the identity on $P$. So $C_P(B) = P$, and $A$ acts as the identity on it by assumption. Then $[P, A] = 1 \ne P$, a contradiction.
:::

The assumption that $B$ is a $p$-group is used only for $[P, B] < P$. It is needed. Let $P = \mathbb{F}_4$ with $p = 2$, and let $A = B = \mathbb{F}_4^\times$ act by multiplication. The action of $A \times B$ is well defined, because the two copies commute. Then $C_P(B) = 0$, and $A$ acts as the identity on it, but not on $P$.

## Local subgroups

The normalizer of a $p$-subgroup $R \ne 1$ is a $p$-local subgroup. It is often smaller than $G$ and easier to study. In a $p$-solvable group its largest normal $p'$-subgroup does not bring anything new.

::: theorem thm:gfit-local-core (Local subgroups of $p$-solvable groups) {lean="none: not in Mathlib"}
Let $G$ be a $p$-solvable group and $R$ a $p$-subgroup of $G$. Then $O_{p'}(N_G(R)) \le O_{p'}(G)$.
:::

::: proof
Let $Q = O_{p'}(N_G(R))$. First we prove the theorem for the case $O_{p'}(G) = 1$, and then we reduce the general case to it.

*The case $O_{p'}(G) = 1$.* Both $Q$ and $R$ are normal in $N_G(R)$, and their orders are coprime. So $Q \cap R = 1$, and $Q$ and $R$ commute (@lem:sdp-commute). Let $P = O_p(G)$. The group $Q \times R$ acts on $P$ by conjugation.

The group $C_P(R)$ lies in $N_G(R)$, which normalizes $Q$. So $[C_P(R), Q] \le Q$. Also $[C_P(R), Q] \le P$, because $P$ is normal in $G$. As $P \cap Q = 1$, the group $Q$ centralizes $C_P(R)$. By @lem:gfit-thompson with $A = Q$ and $B = R$ it centralizes $P$. Now @thm:gfit-hall-higman gives $Q \le C_G(P) \le P$. Hence $Q = 1$.

*The general case.* Let $N = O_{p'}(G)$ and $\bar{G} = G/N$. We claim that the image of $N_G(R)$ in $\bar{G}$ is $N_{\bar{G}}(\bar{R})$, where $\bar{R} = RN/N$. Let $H$ be the preimage of $N_{\bar{G}}(\bar{R})$, that is, the normalizer of $RN$ in $G$. The group $R$ is a Sylow $p$-subgroup of $RN$, and $RN$ is normal in $H$. By the Frattini argument (@prop:syl-frattini) we get $H = RN \cdot N_H(R) = N \cdot N_H(R)$. So $H = N \cdot N_G(R)$, which proves the claim.

Hence the image $\bar{Q}$ of $Q$ is a normal $p'$-subgroup of $N_{\bar{G}}(\bar{R})$, and it lies in $O_{p'}(N_{\bar{G}}(\bar{R}))$. The group $\bar{G}$ is $p$-solvable with $O_{p'}(\bar{G}) = 1$. By the first case $\bar{Q} = 1$, so $Q \le N = O_{p'}(G)$.
:::

::: pitfall pit:gfit-local-core (The theorem needs a $p$-solvable group)
Let $G = S_5$, $p = 2$ and $R = \langle (1\ 2) \rangle$. Then $N_G(R) = \langle (1\ 2) \rangle \times \operatorname{Sym}(\{3, 4, 5\})$, and $O_{2'}(N_G(R)) = \langle (3\ 4\ 5) \rangle$ has order 3. But $O_{2'}(S_5) = 1$. So a normal subgroup of odd order in a 2-local subgroup can come from a simple group.
:::

::: check chk:gfit-p-solvable
1. For which primes $p$ is $S_5$ a $p$-solvable group?
2. Find $O_{3'}(S_4)$ and $O_{3',3}(S_4)$, and the order of the next step.
3. In $A_4 \times S_3$ let $R$ be generated by a transposition of $S_3$. Find $O_{2'}(N_G(R))$ and compare it with @thm:gfit-local-core.
:::
