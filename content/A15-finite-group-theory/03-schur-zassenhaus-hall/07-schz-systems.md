---
title: Sylow systems and Carter subgroups
---

A nilpotent group is the direct product of its Sylow subgroups. In a solvable group the Sylow subgroups need not be normal, but they still fit together. One can choose one for each prime such that all products of them are subgroups.

## Sylow systems

::: definition def:schz-sylow-system (Sylow system) {lean="none: not in Mathlib"}
Let $p_1, \dots, p_k$ be the primes that divide $|G|$. A **Sylow system** of $G$ is a family $P_1, \dots, P_k$ of subgroups such that $P_i$ is a Sylow $p_i$-subgroup and $P_iP_j = P_jP_i$ for all $i$ and $j$.
:::

If $H$ and $K$ are subgroups with $HK = KH$, then $HK$ is a subgroup, and conversely. So in a Sylow system the product of any members is a subgroup, and the order of the factors does not matter. By @lem:schz-coprime-index its order is the product of their orders. This gives a Hall subgroup for each set of primes.

::: theorem thm:schz-sylow-system (Sylow systems) {lean="none: not in Mathlib"}
Let $G$ be a finite solvable group. Then $G$ has a Sylow system. If $P_1, \dots, P_k$ and $Q_1, \dots, Q_k$ are two of them, then there is one element $g \in G$ with $Q_i = gP_ig^{-1}$ for all $i$.
:::

::: proof
The plan is to exchange Sylow subgroups for complements. Let $p_i^{a_i}$ be the full power of $p_i$ in $|G|$, and let $\mathcal{X}_i$ be the set of the $p_i$-complements of $G$. By @thm:schz-hall $\mathcal{X}_i \ne \varnothing$, and $G$ permutes its members transitively by conjugation.

*From complements to a system.* Choose $H_i \in \mathcal{X}_i$ for each $i$. For a set $I$ of indices let $H_I$ be the intersection of the $H_i$ with $i \notin I$. The indices $|G : H_i| = p_i^{a_i}$ are pairwise prime to each other. By @lem:schz-coprime-index, used several times, $|G : H_I|$ is the product of the $p_i^{a_i}$ with $i \notin I$. So $H_I$ has the order $\prod_{i \in I} p_i^{a_i}$. In particular $P_i = H_{\{i\}}$ is a Sylow $p_i$-subgroup. For $i \ne j$ the set $P_iP_j$ lies in $H_{\{i, j\}}$ and has $p_i^{a_i}p_j^{a_j}$ elements. So $P_iP_j = H_{\{i, j\}} = P_jP_i$. Hence $P_1, \dots, P_k$ is a Sylow system.

*From a system to complements.* Let $P_1, \dots, P_k$ be a Sylow system. The product $H_i$ of all $P_j$ with $j \ne i$ is a subgroup and a $p_i$-complement. The intersection of the $H_j$ with $j \ne i$ contains $P_i$ and has the same order, so it is $P_i$. Hence each Sylow system comes from a member of $\mathcal{X}_1 \times \dots \times \mathcal{X}_k$.

*Conjugacy.* It remains to show that $G$ is transitive on $\mathcal{X}_1 \times \dots \times \mathcal{X}_k$. The number $|\mathcal{X}_i|$ is the index of the normalizer of $H_i$, and it divides $|G : H_i| = p_i^{a_i}$. So the numbers $|\mathcal{X}_i|$ are pairwise prime to each other. Let $\mathcal{O}$ be the orbit of a tuple. The projection $\mathcal{O} \to \mathcal{X}_i$ respects the action, and $G$ is transitive on $\mathcal{X}_i$, so all its fibers have the same size. Hence $|\mathcal{X}_i|$ divides $|\mathcal{O}|$ for each $i$, and so does the product of all these numbers. So $\mathcal{O}$ is the whole product.
:::

::: example ex:schz-system (A system of three Sylow subgroups)
In $G = S_3 \times D_5$ take $P_2 = \langle t \rangle \times \langle s \rangle$, $P_3 = \mathbb{Z}/3$ and $P_5 = \mathbb{Z}/5$. The products are $P_2P_3 = S_3 \times \langle s \rangle$, $P_2P_5 = \langle t \rangle \times D_5$ and $P_3P_5 = \mathbb{Z}/15$. Together with 1 and $G$ these are eight subgroups, the corners of the cube in @fig:schz-system. There are 15 Sylow systems, one for each $P_2$, because $P_3$ and $P_5$ are normal.
:::

::: figure fig:schz-system {fig=a15-schz-system width=0.8}
The eight products of the members of a Sylow system of $S_3 \times D_5$, with their orders. A line goes up from a product to the product with one more factor. Lines in the same direction have the same index.
:::

## Carter subgroups

A Sylow $p$-subgroup $P$ satisfies $N_G(N_G(P)) = N_G(P)$ by @prop:syl-normalizer-self. So each group has subgroups that are their own normalizers. In a solvable group there is one class of them that are nilpotent.

::: definition def:schz-carter (Carter subgroup) {lean="none: not in Mathlib"}
A **Carter subgroup** of a finite group $G$ is a [[nilpotent-group|nilpotent]] subgroup $C$ with $N_G(C) = C$.
:::

::: theorem thm:schz-carter (Carter) {lean="none: not in Mathlib"}
Every finite solvable group has a Carter subgroup, and all its Carter subgroups are conjugate.
:::

::: proof
We use induction on $|G|$. So assume the theorem for all solvable groups of smaller order. A nilpotent group $G$ is its only Carter subgroup, because a proper subgroup is smaller than its normalizer by @prop:solv-normalizers-grow. The plan is to show first that Carter subgroups go over to quotients, and then to compare $G$ with $G/M$ for a minimal normal subgroup $M$.

*Step 1: images.* Let $C$ be a Carter subgroup of $G$, and let $1 \ne N \trianglelefteq G$. We claim that $CN/N$ is a Carter subgroup of $G/N$. It is nilpotent, and for $CN = G$ this is enough. Let $CN \ne G$, and let $gN$ normalize $CN/N$. Then $C$ and $gCg^{-1}$ lie in $CN$, and both are Carter subgroups of $CN$. By induction $gCg^{-1} = xCx^{-1}$ with $x \in CN$. So $x^{-1}g \in N_G(C) = C$, and $g \in CN$.

Now let $G$ be not nilpotent, and let $M$ be a minimal normal subgroup of $G$. It is an elementary abelian $p$-group.

*Step 2: existence, when $G/M$ is not nilpotent.* By induction $G/M$ has a Carter subgroup $K/M$, and $K \ne G$. By induction $K$ has a Carter subgroup $C$. By Step 1, applied to $K$, the group $CM/M$ is a Carter subgroup of $K/M$. As $K/M$ is nilpotent, $CM = K$. Let $g \in N_G(C)$. Then $g$ normalizes $CM = K$, so $gM \in N_{G/M}(K/M) = K/M$ and $g \in K$. Hence $g \in N_K(C) = C$, and $C$ is a Carter subgroup of $G$.

*Step 3: existence, when $G/M$ is nilpotent.* Let $P$ be a Sylow $p$-subgroup and $H$ a $p$-complement of $G$. Then $M \le P$. In the nilpotent group $G/M$ all Hall subgroups are normal. So $P$ and $HM$ are normal in $G$, and $H \cong HM/M$ is nilpotent. Let $C = N_G(H)$. We show that $C$ is a Carter subgroup.

Since $G = PH$ and $H \le C$, @lem:schz-dedekind gives $C = (P \cap C)H$. Both $P \cap C$ and $H$ are normal in $C$, and they meet in 1. So $C = (P \cap C) \times H$ is a product of nilpotent groups, and it is nilpotent. The group $H$ consists of the elements of $C$ whose order is prime to $p$. So $H$ is characteristic in $C$, and $N_G(C) \le N_G(H) = C$.

*Step 4: conjugacy.* Let $C_1$ and $C_2$ be Carter subgroups of $G$. By Step 1 and by induction $C_1M/M$ and $C_2M/M$ are conjugate in $G/M$. We replace $C_2$ by a conjugate and may assume $C_1M = C_2M = L$. If $L \ne G$, then $C_1$ and $C_2$ are Carter subgroups of $L$, and they are conjugate by induction.

Let $L = G$. Then $G/M$ is nilpotent, and $|G : C_i|$ is a power of $p$. The nilpotent group $C_i$ has a normal $p$-complement $H_i$, and it is a $p$-complement of $G$ too. By @thm:schz-hall we may replace $C_2$ by a conjugate once more and assume $H_1 = H_2 = H$. So $C_1$ and $C_2$ lie in $N_G(H)$. If this is not $G$, then $C_1$ and $C_2$ are conjugate in it by induction. If $N_G(H) = G$, then $H$ is normal in $G$. As in Step 3 the Sylow subgroup $P$ is normal too, so $G = P \times H$. Then $G$ is nilpotent, against our assumption.
:::

::: example ex:schz-carter (Carter subgroups of small groups)
In $S_4$ a Sylow 2-subgroup $D_4$ is nilpotent. It is its own normalizer, since there are three of them and $24/3 = 8$. So the Carter subgroups of $S_4$ are its Sylow 2-subgroups. In $A_4$ the normalizer of a subgroup of order 3 is that subgroup. So the Carter subgroups of $A_4$ are its Sylow 3-subgroups. A Carter subgroup of a subgroup need not lie in a Carter subgroup of the group.

The group $A_5$ has none. Its nilpotent subgroups have the orders 1, 2, 3, 4 and 5. Their normalizers have the orders 60, 4, 6, 12 and 10.
:::

::: check chk:schz-systems
1. How many Sylow systems has $S_4$?
2. Find the Carter subgroups of $S_3 \times D_5$.
3. Let $C$ be a Carter subgroup of a finite solvable group $G$, and let $C \le H \le G$. Show that $N_G(H) = H$.
:::
