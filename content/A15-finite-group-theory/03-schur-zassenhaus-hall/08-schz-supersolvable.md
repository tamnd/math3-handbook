---
title: Chief series and supersolvable groups
---

The proofs of this chapter went up through minimal normal subgroups. If we do this until we reach $G$, we get a series in which every member is normal in the whole group. The sizes of its steps sort the solvable groups. If all steps are as small as possible, the maximal subgroups are as large as possible.

## Chief series

::: definition def:schz-chief (Chief series) {lean="none: not in Mathlib"}
A **chief series** of a finite group $G$ is a series $1 = G_0 < G_1 < \dots < G_n = G$ of normal subgroups of $G$ such that no normal subgroup of $G$ lies strictly between $G_{i-1}$ and $G_i$. The quotients $G_i/G_{i-1}$ are its *chief factors*.
:::

So $G_i/G_{i-1}$ is a minimal normal subgroup of $G/G_{i-1}$. By @thm:prim-minimal-normal a chief factor is a product of isomorphic simple groups. In a solvable group it is an elementary abelian $p$-group. Every series of normal subgroups of $G$ can be refined to a chief series, because $G$ is finite. In a composition series $G_{i-1}$ is normal only in $G_i$, so its factors can be smaller. For $S_4$ a chief series is $1 < V_4 < A_4 < S_4$ with the factors $V_4$, $\mathbb{Z}/3$ and $\mathbb{Z}/2$. A composition series has the factors $\mathbb{Z}/2$, $\mathbb{Z}/2$, $\mathbb{Z}/3$ and $\mathbb{Z}/2$. The Jordan-Hölder theorem holds for chief series too, so two chief series of $G$ have the same factors up to order and isomorphism [@huppert1967, Chapter I]. We do not need this.

## Supersolvable groups

::: definition def:schz-supersolvable (Supersolvable group) {lean="none: not in Mathlib"}
A finite group $G$ is a **supersolvable group** if it has a series $1 = G_0 \le G_1 \le \dots \le G_n = G$ of normal subgroups of $G$ such that each quotient $G_i/G_{i-1}$ is cyclic.
:::

The condition that each $G_i$ is normal in $G$ and not only in $G_{i+1}$ makes the difference to solvable groups. Quotients of supersolvable groups are supersolvable, with the images of the series.

::: proposition prop:schz-chief-prime (Small chief factors) {lean="none: not in Mathlib"}
A finite group $G$ is supersolvable if and only if every chief factor in every chief series of $G$ has prime order.
:::

::: proof
If a chief series has factors of prime order, then $G$ is supersolvable by definition. Conversely let $G$ be supersolvable with a series $G_0, \dots, G_n$ as in the definition. Quotients of $G$ are supersolvable, so it is enough to show that a minimal normal subgroup $N$ of $G$ has prime order. Let $i$ be the smallest index with $N \cap G_i \ne 1$. The group $N \cap G_i$ is normal in $G$, so it is $N$, and $N \le G_i$. As $N \cap G_{i-1} = 1$, the group $N$ is isomorphic to a subgroup of $G_i/G_{i-1}$. So $N$ is cyclic. For a prime $p$ that divides $|N|$ the subgroup of order $p$ of $N$ is characteristic in $N$. So it is normal in $G$, and it is $N$.
:::

Every nilpotent group is supersolvable. It has a central series, and each subgroup between two neighbors of a central series is normal in $G$. So one can refine the series to steps of prime order. @fig:schz-supersolvable shows the classes of groups with an example for each gap.

::: figure fig:schz-supersolvable {fig=a15-schz-supersolvable width=0.9}
Six classes of finite groups, each inside the next. The group in each ring lies in this class and not in the smaller ones.
:::

The group $A_4$ is not supersolvable, because $V_4$ is a minimal normal subgroup of order 4. It also has a maximal subgroup of index 4, the stabilizer of a point. The next theorem says that these two facts belong together.

## Huppert's theorem

We need two small observations. Let $N$ be a minimal normal subgroup of $G$, and let $W \trianglelefteq G$ with $N \cap W = 1$. Then $NW/W \cong N$ is a minimal normal subgroup of $G/W$. For if $X$ is normal in $G$ and $W \le X \le NW$, then $X = W(N \cap X)$ by @lem:schz-dedekind, and $N \cap X$ is $1$ or $N$. The second observation is a lemma on linear maps.

::: lemma lem:schz-scalars (Commuting maps of order dividing $p - 1$) {lean="none: not in Mathlib"}
Let $N$ be a minimal normal subgroup of $G$ and an elementary abelian $p$-group. If $G/C_G(N)$ is abelian and $x^{p-1} = 1$ for all its elements $x$, then $|N| = p$.
:::

::: proof
The group $B = G/C_G(N)$ acts on the vector space $N$ over $\mathbb{F}_p$ by commuting linear maps. Let $x \in B$. The polynomial $X^{p-1} - 1$ is the product of the $X - c$ with $c \in \mathbb{F}_p$, $c \ne 0$. So $\prod_c (x - c) = 0$ on $N$, and some $x - c$ is not injective. Hence $x$ has an eigenvalue $c \in \mathbb{F}_p$. Its eigenspace is mapped to itself by all of $B$, since the maps commute. So it is a normal subgroup of $G$ other than 1, and it is $N$. Hence every $x \in B$ acts as a scalar. Then every line in $N$ is normal in $G$, and $N$ is a line.
:::

::: theorem thm:schz-huppert (Huppert) {lean="none: not in Mathlib"}
A finite group is supersolvable if and only if each of its maximal subgroups has prime index.
:::

::: proof
*Supersolvable groups.* Let $G$ be supersolvable and $M$ a maximal subgroup. We use induction on $|G|$. Let $N$ be a minimal normal subgroup of $G$. Its order is a prime by @prop:schz-chief-prime. If $N \le M$, then $M/N$ is a maximal subgroup of the supersolvable group $G/N$, and its index is prime by induction. If not, then $G = NM$, and $|G : M| = |N : N \cap M| = |N|$.

*The converse.* Let each maximal subgroup of $G$ have prime index. We use induction on $|G|$, and let $G \ne 1$. The assumption holds for all quotients of $G$, so $G/N$ is supersolvable for each normal subgroup $N \ne 1$. If $N$ has prime order, then $G$ is supersolvable too. So the plan is to find a minimal normal subgroup of prime order. We look at the largest prime.

*Step 1.* Let $p$ be the largest prime that divides $|G|$, and let $P$ be a Sylow $p$-subgroup. We claim that $P$ is normal in $G$. If not, then $N_G(P)$ lies in a maximal subgroup $M$, and $|G : M| = q$ is a prime. We have $N_M(P) = N_G(P)$. By @thm:syl-third the numbers $|G : N_G(P)|$ and $|M : N_G(P)|$ are both 1 modulo $p$. The first one is $q$ times the second one, so $q$ is 1 modulo $p$. Then $q > p$, against the choice of $p$.

*Step 2.* Let $N \le P$ be a minimal normal subgroup of $G$. By @lem:pgrp-basic $N \cap Z(P) \ne 1$. The group $N \cap Z(P)$ is normal in $G$, so $N \le Z(P)$. We show $|N| = p$. Let $\Phi = \Phi(P)$. It is characteristic in $P$, so it is normal in $G$.

*Case A: $N \le \Phi$.* The group $G/\Phi$ is supersolvable by induction. So there are normal subgroups $\Phi = P_0 < P_1 < \dots < P_r = P$ of $G$ with $|P_i/P_{i-1}| = p$. The group $G$ acts on each $P_i/P_{i-1}$ by conjugation. Let $K$ be the subgroup of the elements that act as the identity on all of them. The automorphism group of a group of order $p$ is cyclic of order $p - 1$. So $G/K$ is abelian, and $x^{p-1} = 1$ for all its elements $x$. We claim that $K$ centralizes $N$. Then @lem:schz-scalars gives $|N| = p$.

Each element of $K$ is a product of two of its powers, one of $p$-power order and one of order prime to $p$. The first one lies in $P$, so it centralizes $N \le Z(P)$. Let $x$ be the second one. On the vector space $P/\Phi$ it acts as a linear map with $(x - 1)^r = 0$. Hence $x^{p^s} - 1 = (x - 1)^{p^s} = 0$ on $P/\Phi$ if $p^s \ge r$. The order of $x$ is prime to $p$, so $x$ acts as the identity on $P/\Phi$. By @thm:pgrp-coprime-automorphism $x$ centralizes $P$, and so $N$.

*Case B: $N \not\le \Phi$.* Then $N \cap \Phi = 1$. In the action on $P/\Phi$ by conjugation, $P$ fixes every element, because $P/\Phi$ is abelian. So $P/\Phi$ is a representation of $G/P$ over $\mathbb{F}_p$. The order of $G/P$ is prime to $p$. By Maschke's theorem, @thm:msk-maschke, the subspace $N\Phi/\Phi$ has an invariant complement $W/\Phi$. So $W$ is normal in $G$ with $NW = P$ and $N\Phi \cap W = \Phi$. Hence $N \cap W \le N \cap \Phi = 1$.

If $W \ne 1$, then $G/W$ is supersolvable by induction, and $N \cong NW/W$ is one of its minimal normal subgroups. So $|N| = p$.

Let $W = 1$, so $P = N$. If $G = N$, then $G$ is abelian and simple, so its order is $p$. Otherwise let $R/N$ be a minimal normal subgroup of the supersolvable group $G/N$. Its order is a prime $r$, and $r \ne p$ because $N$ is a Sylow subgroup of $G$. Let $R_0$ be a Sylow $r$-subgroup of $R$, so $R = NR_0$. If $R_0$ is normal in $G$, then $G/R_0$ is supersolvable with the minimal normal subgroup $NR_0/R_0 \cong N$, and $|N| = p$. If not, then $N_G(R_0)$ lies in a maximal subgroup $M$. The Frattini argument gives $G = R\,N_G(R_0) = N\,N_G(R_0) = NM$. The group $N \cap M$ is normalized by $M$ and by the abelian group $N$. So it is normal in $G$, and it is not $N$. Hence $N \cap M = 1$, and $|N| = |G : M|$ is a prime.
:::

::: example ex:schz-huppert (Maximal subgroups of $S_4$)
The maximal subgroups of $S_4$ are $A_4$ of index 2, the three groups $D_4$ of index 3 and the four groups $S_3$ of index 4. The last ones show that $S_4$ is not supersolvable. In $S_3 \times D_5$ the subgroups $1 < \mathbb{Z}/3 < \mathbb{Z}/15$ are normal, and the quotient $\mathbb{Z}/2 \times \mathbb{Z}/2$ is abelian. So $S_3 \times D_5$ is supersolvable, and its maximal subgroups have the indices 2, 3 and 5.
:::

::: check chk:schz-supersolvable
1. Find a chief series of $\mathrm{SL}_2(3)$. Is this group supersolvable?
2. Show that every group of order $pq$ with primes $p < q$ is supersolvable.
3. Let $G$ be supersolvable, and let $p$ be the largest prime that divides $|G|$. Show that $G$ has a normal subgroup of order $p$.
:::
