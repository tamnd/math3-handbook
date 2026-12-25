---
title: Tor
---

## The derived functors of the tensor product

In this chapter $R$ is a ring, and a module is a left module when nothing else is said. For a right module $M$ the functor $M \otimes_R -$ from left modules to abelian groups is right exact (@thm:tnsm-right-exact), and there are enough projective modules.

::: definition def:exto-tor (Tor functor)
Let $M$ be a right $R$-module and $N$ a left $R$-module. The **Tor functor** of degree $i$ is the left derived functor of $M \otimes_R -$:
$$ \operatorname{Tor}_i^R(M, N) = L_i(M \otimes_R -)(N) = H_i(M \otimes_R Q) , $$ {#eq:exto-tor}
where $Q \to N$ is a projective resolution.
:::

::: lean def:exto-tor
:::

So $\operatorname{Tor}_0^R(M, N) \cong M \otimes_R N$. A short exact sequence $0 \to N' \to N \to N'' \to 0$ gives the long exact sequence
$$ \cdots \to \operatorname{Tor}_1^R(M, N) \to \operatorname{Tor}_1^R(M, N'') \xrightarrow{\ \delta\ } M \otimes_R N' \to M \otimes_R N \to M \otimes_R N'' \to 0 , $$ {#eq:exto-tor-long}
by the dual of @thm:drvf-long-exact. A homomorphism $M \to M'$ gives $M \otimes_R Q \to M' \otimes_R Q$, so $\operatorname{Tor}_i^R$ is a functor of both variables.

There is a second long exact sequence. Let $0 \to M' \to M \to M'' \to 0$ be exact. Each $Q_n$ is projective, hence flat (@prop:injf-projective-flat). So $0 \to M' \otimes_R Q \to M \otimes_R Q \to M'' \otimes_R Q \to 0$ is an exact sequence of complexes, and @thm:lexh-long-exact gives
$$ \cdots \to \operatorname{Tor}_1^R(M, N) \to \operatorname{Tor}_1^R(M'', N) \xrightarrow{\ \delta\ } M' \otimes_R N \to M \otimes_R N \to M'' \otimes_R N \to 0 . $$ {#eq:exto-tor-long-first}

## Balance

We could also resolve $M$. The next theorem says that the result is the same, and that flat modules are enough. A *flat resolution* of $N$ is a complex $Q$ of flat modules with $Q_n = 0$ for $n < 0$ and a quasi-isomorphism $Q \to N$. A functor of two variables that can be derived in each variable, with the same result, is a **balanced bifunctor**.

::: theorem thm:exto-tor-balance (Balance of Tor) {lean="none: Mathlib has Tor by a projective resolution of either variable, but not the balance of the two ways in this form"}
Let $P \to M$ be a flat resolution of the right module $M$, and $Q \to N$ a flat resolution of the left module $N$. Then the morphisms
$$ P \otimes_R N \leftarrow P \otimes_R Q \to M \otimes_R Q $$ {#eq:exto-tor-balance}
are quasi-isomorphisms. So $\operatorname{Tor}_i^R(M, N) \cong H_i(P \otimes_R N) \cong H_i(M \otimes_R Q)$ for all $i$. For a fixed $P$ the first isomorphism is natural in $N$, and for a fixed $Q$ the composite is natural in $M$. A lift of a homomorphism to the resolutions gives a commutative square, too.
:::

::: proof
The complex $P \otimes_R Q$ is the total complex of the double complex $P_p \otimes_R Q_q$, and $M \otimes_R Q$ is the total complex of a double complex with one column. Fix $q$. Since $Q_q$ is flat, $- \otimes_R Q_q$ is an exact functor, so $P \otimes_R Q_q \to M \otimes_R Q_q$ is a quasi-isomorphism (@prop:chcx-exact-functors). This holds on every row.

All terms are in degrees $\leq 0$. Read the double complexes in the opposite category of abelian groups. There they lie in degrees $\geq 0$, and the signs of the total complex are the same, since $(-1)^{-p} = (-1)^p$. So @cor:chcx-rows-qis applies, and $P \otimes_R Q \to M \otimes_R Q$ is a quasi-isomorphism. In the same way, with columns, $P \otimes_R Q \to P \otimes_R N$ is one, since each $P_p$ is flat.

If $Q$ is a projective resolution, $H_i(M \otimes_R Q)$ is $\operatorname{Tor}_i^R(M, N)$ by definition. So $H_i(P \otimes_R N) \cong \operatorname{Tor}_i^R(M, N)$ for every flat $P$. With this $P$ fixed, the first statement gives the claim for every flat $Q$. For projective resolutions every homomorphism has a lift (@thm:resl-comparison). The morphisms in @eq:exto-tor-balance commute with lifts of homomorphisms of $M$ and $N$, and this gives the last claims.
:::

In @fig:exto-balance the walk is a staircase. For $i = 1$ take a cycle in $P_1 \otimes N$. Lift it to $P_1 \otimes Q_0$, map it to $P_0 \otimes Q_0$, lift the result to $P_0 \otimes Q_1$, and map it to $M \otimes Q_1$.

::: figure fig:exto-balance {fig=a10-exto-balance width=0.95}
The double complex $P_p \otimes_R Q_q$ with the two edges $P_p \otimes_R N$ and $M \otimes_R Q_q$. The rows and the columns are exact when we add the edges. So a class can walk from one edge to the other along a diagonal.
:::

If $R$ is commutative, all $\operatorname{Tor}_i^R(M, N)$ are $R$-modules, and the swap of the factors gives $\operatorname{Tor}_i^R(M, N) \cong \operatorname{Tor}_i^R(N, M)$.

## The test for flatness

::: theorem thm:exto-flat (Flatness by Tor) {lean="none: this library has not stated the conditions with Tor yet"}
For a left $R$-module $N$ the following are equivalent.

1. $N$ is flat.
2. $\operatorname{Tor}_i^R(M, N) = 0$ for all right modules $M$ and all $i > 0$.
3. $\operatorname{Tor}_1^R(R/I, N) = 0$ for every finitely generated right ideal $I$ of $R$.
4. The map $I \otimes_R N \to N$, $r \otimes n \mapsto rn$, is injective for every finitely generated right ideal $I$.
:::

::: proof
*1 implies 2.* The module $N$ in degree $0$ is a flat resolution of itself. Use @thm:exto-tor-balance.

*2 implies 3*, since 3 is a special case. *3 is equivalent to 4* by @eq:exto-tor-long-first for $0 \to I \to R \to R/I \to 0$, since $\operatorname{Tor}_1^R(R, N) = 0$ and $R \otimes_R N = N$.

*4 implies 1.* First, let $I$ be any right ideal, and let $\sum_j a_j \otimes n_j$ go to $0$ in $N$. Let $I_0$ be the ideal generated by the finitely many $a_j$. In $I_0 \otimes_R N$ the same sum goes to $0$ in $N$, so it is $0$ there, and hence in $I \otimes_R N$. So $I \otimes_R N \to N$ is injective for every right ideal $I$.

Let $N^+ = \operatorname{Hom}_{\mathbb{Z}}(N, \mathbb{Q}/\mathbb{Z})$ be the [[character-module|character module]], a right $R$-module. By the adjunction of @thm:chcx-adjunction, part 1, $\operatorname{Hom}_R(A, N^+) \cong (A \otimes_R N)^+$, naturally in the right module $A$. So the restriction $\operatorname{Hom}_R(R, N^+) \to \operatorname{Hom}_R(I, N^+)$ is the dual of $I \otimes_R N \to N$. This map is injective, so its dual is onto (@prop:injf-character). By Baer's criterion (@thm:injf-baer) $N^+$ is an injective right module.

Now let $A \to B$ be an injective map of right modules. Then $\operatorname{Hom}_R(B, N^+) \to \operatorname{Hom}_R(A, N^+)$ is onto. It is the dual of $A \otimes_R N \to B \otimes_R N$, so this map is injective by @prop:injf-character. Hence $N$ is flat.
:::

A6 has the test by character modules over a commutative ring (@prop:injf-lambek). Here $R$ is any ring.

## Tor over the integers and over Z/4

::: proposition prop:exto-tor-z (Tor of abelian groups) {lean="none: the proof is long and is left to a later pass"}
Let $A$ and $B$ be abelian groups.

1. $\operatorname{Tor}_i^{\mathbb{Z}}(A, B) = 0$ for $i \geq 2$.
2. $\operatorname{Tor}_1^{\mathbb{Z}}(\mathbb{Z}/n, B) \cong {}_nB$ for $n \geq 1$, and $\operatorname{Tor}_1^{\mathbb{Z}}(\mathbb{Q}/\mathbb{Z}, B)$ is isomorphic to the torsion subgroup of $B$.
3. $\operatorname{Tor}_1^{\mathbb{Z}}(A, B)$ is a torsion group, and it is $0$ if $A$ or $B$ is torsion-free.
:::

::: proof
Let $F \to B$ be onto with $F$ free, and let $K$ be its kernel. The group $K$ is torsion-free, so it is flat (@thm:injf-flat-torsion-free). So $K \to F$ is a flat resolution of $B$, which gives part 1, and $\operatorname{Tor}_1(A, B)$ is the kernel of $A \otimes K \to A \otimes F$.

For part 2, tensor the resolution $\mathbb{Z} \xrightarrow{n} \mathbb{Z}$ of $\mathbb{Z}/n$ with $B$. The kernel of $n$ on $B$ is ${}_nB$. The sequence $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ and $\operatorname{Tor}_1(\mathbb{Q}, B) = 0$ show that $\operatorname{Tor}_1(\mathbb{Q}/\mathbb{Z}, B)$ is the kernel of $B \to \mathbb{Q} \otimes B$. By @thm:injf-localization-tensor this is the set of the $b$ with $nb = 0$ for some $n \neq 0$.

For part 3, torsion-free groups are flat, so @thm:exto-flat and balance give the second claim. The functor $\mathbb{Q} \otimes -$ is exact, so $\mathbb{Q} \otimes \operatorname{Tor}_1(A, B)$ is the kernel of $(\mathbb{Q} \otimes A) \otimes K \to (\mathbb{Q} \otimes A) \otimes F$. The group $\mathbb{Q} \otimes A$ is flat, so this kernel is $\operatorname{Tor}_1(\mathbb{Q} \otimes A, B) = 0$. Hence each element of $\operatorname{Tor}_1(A, B)$ is killed by a nonzero integer.
:::

The name Tor stands for torsion. In @sec:exto-opening the kernel of $6$ on $\mathbb{Z}/4$ is $\operatorname{Tor}_1(\mathbb{Z}/6, \mathbb{Z}/4)$, and it has $\gcd(6, 4) = 2$ elements.

::: example ex:exto-tor-z4 (Tor that never ends)
Let $R = \mathbb{Z}/4$. The complex $\cdots \xrightarrow{2} R \xrightarrow{2} R \xrightarrow{2} R$ is a free resolution of $\mathbb{Z}/2$. Tensor it with $\mathbb{Z}/2$. All maps become $0$, so
$$ \operatorname{Tor}_i^{\mathbb{Z}/4}(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2 \qquad \text{for all } i \geq 0 . $$
Over $\mathbb{Z}$ the groups are $\mathbb{Z}/2$ for $i = 0, 1$ and $0$ for $i \geq 2$. So the upper index $R$ matters.
:::

::: check chk:exto-tor
1. Find $\operatorname{Tor}_1^{\mathbb{Z}}(\mathbb{Z}/12, \mathbb{Z}/8 \oplus \mathbb{Z})$.
2. Let $I$ be a right ideal and $J$ a left ideal of $R$. Show that $\operatorname{Tor}_1^R(R/I, R/J) \cong (I \cap J)/IJ$.
3. Why is $\operatorname{Tor}_i^R(M, N) = 0$ for $i > 0$ when $M$ is flat?
:::
