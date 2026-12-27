---
title: Frobenius kernels are nilpotent
---

Section 6.5 showed that a kernel is abelian if $|H|$ is even. A kernel can also be a nonabelian $p$-group, by @ex:frbg-heisenberg. Can it be a group such as $S_3$ or $A_4$? Thompson proved in 1959 that it cannot [@thompson1959a]. We follow the same line in this section: a lemma on vector spaces treats the solvable case, and a normal $p$-complement excludes the rest.

## A fixed vector

::: lemma lem:frbg-fixed-vector (A fixed vector of the complement) {lean="none: Frobenius groups are not in Mathlib"}
Let $U$ be a Frobenius group with the kernel $M$ and the complement $K$. Let $V$ be a vector space over a field $F$ whose characteristic does not divide $|M|$, and let $U$ act linearly on $V$. If 0 is the only vector of $V$ that $K$ fixes, then each element of $M$ fixes each vector of $V$.
:::

In other words, if some element of $M$ moves a vector, then $K$ fixes a vector other than 0. The plan of the proof is this. We split off the vectors that $M$ fixes. On the rest, neither $M$ nor a conjugate of $K$ fixes a vector other than 0. Then we use the partition of $U$ in @fig:frbg-fixed-vector.

::: proof
Suppose that 0 is the only vector that $K$ fixes. Since $|M|$ is not 0 in $F$, we can define
$$
\varepsilon : V \to V, \qquad \varepsilon(v) = \frac{1}{|M|} \sum_{m \in M} mv .
$$
The vector $\varepsilon(v)$ is fixed by $M$, and $\varepsilon(v) = v$ if $M$ fixes $v$. So $\varepsilon$ is a projection onto the space $C_V(M)$ of the vectors that $M$ fixes. The subgroup $M$ is normal in $U$. So $u\varepsilon(v) = \varepsilon(uv)$ for all $u \in U$, because $um = (umu^{-1})u$. Hence $V$ is the direct sum of $C_V(M)$ and $W = \{v \in V : \varepsilon(v) = 0\}$, and $U$ maps both subspaces to themselves. A vector $w \in W$ that $M$ fixes satisfies $w = \varepsilon(w) = 0$.

We show that $W = 0$. The group $U$ has a partition into $M$ and the conjugates of $K$. By @prop:frbg-descriptions there are $|U : K| = |M|$ conjugates, so the partition has $|M| + 1$ subgroups. The group $M$ fixes no vector other than 0 in $W$. If $uKu^{-1}$ fixes $w \in W$, then $K$ fixes $u^{-1}w$. By assumption $u^{-1}w = 0$, and so $w = 0$. Now @lem:frbg-partition-sum gives $|M|w = 0$ for all $w \in W$. Since $|M|$ is not 0 in $F$, we get $W = 0$. So $V = C_V(M)$.
:::

::: figure fig:frbg-fixed-vector {fig=a15-frbg-fixed-vector width=0.85}
The partition that the proof uses, for the group $U = A_4$ with $M = V_4$ and $K = \langle (1\ 2\ 3) \rangle$. The five subgroups meet only in 1. If we sum $uv$ over each subgroup, each element $u \ne 1$ occurs once, and the vector $v$ occurs five times. The excess is $4v = |M|v$.
:::

::: example ex:frbg-fixed-vector (The hypothesis on the characteristic)
Let $U = A_4$, $M = V_4$ and $K = \langle (1\ 2\ 3) \rangle$.

1. Let $U$ act on $\mathbb{Q}^4$ by permuting the coordinates, and let $V$ be the subspace of the vectors with the sum of the coordinates equal to 0. The elements of $M$ do not all act as the identity. The lemma promises a vector fixed by $K$, and $(1, 1, 1, -3)$ is one.
2. Over a field of characteristic 2 the conclusion can fail. Let $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$, and take the group of the matrices $\begin{pmatrix} a & b \\ 0 & a^{-1} \end{pmatrix}$ with $a \ne 0$ and $b$ in $\mathbb{F}_4$. It has order 12. The matrices with $a = 1$ form a normal subgroup $M$ of order 4, and the diagonal ones a subgroup $K$ of order 3. It is a Frobenius group. Now $K$ fixes only 0 in $\mathbb{F}_4^2$, since $\omega \ne 1$ and $\omega^{-1} \ne 1$. But the elements of $M$ do not act as the identity.
:::

## Thompson's theorem

::: theorem thm:frbg-thompson (Thompson) {lean="none: not in Mathlib, and neither is the normal p-complement theorem that the proof uses"}
Let $G$ be a finite group with a fixed-point-free automorphism of prime order. Then $G$ is nilpotent.
:::

*Plan of the proof.* Take a counterexample $G$ of the smallest order. All smaller pieces on which $\alpha$ acts are nilpotent. If there is a normal subgroup between 1 and $G$ that $\alpha$ maps to itself, then $G$ is solvable. In this case @lem:frbg-fixed-vector shows that all Sylow subgroups are normal. If there is no such subgroup, we take a Sylow subgroup $P$ for an odd prime. Then Thompson's theorem from Chapter 5 gives a normal subgroup after all. @fig:frbg-thompson shows the steps.

::: figure fig:frbg-thompson {fig=a15-frbg-thompson width=0.95}
The steps of the proof. The word invariant means that $\alpha$ maps the subgroup to itself. In both cases the steps end in a contradiction to the choice of $G$.
:::

::: proof
Let $\alpha$ be the automorphism and $r$ its prime order. We call a subgroup $S$ of $G$ invariant if $\alpha(S) = S$. Suppose that the theorem is false, and let $G$ be a counterexample of the smallest order. In particular $G \ne 1$.

*Step 1: smaller groups.* Let $S \ne G$ be an invariant subgroup. The restriction of $\alpha$ to $S$ is fixed-point-free. Its order is $r$, or it is 1, and then $S = 1$. By the choice of $G$ the group $S$ is nilpotent. Let $M \ne 1$ be an invariant normal subgroup. By part 3 of @prop:frbg-automorphism $\alpha$ induces a fixed-point-free automorphism of $G/M$. So $G/M$ is nilpotent for the same reason. A characteristic subgroup of $G$ is always invariant. More generally, a characteristic subgroup of an invariant subgroup is invariant.

*Step 2: $G$ is not solvable.* Suppose that $G$ is solvable. Let $V$ be a smallest subgroup among the invariant normal subgroups of $G$ other than 1. The derived subgroup $V'$ is characteristic in $V$, so it is an invariant normal subgroup of $G$ (@lem:prim-characteristic). It is not $V$, because $V$ is solvable and $V \ne 1$. Hence $V' = 1$. Let $p$ be a prime divisor of $|V|$. The elements $v \in V$ with $v^p = 1$ form a characteristic subgroup other than 1, so it is $V$. Thus $V$ is an elementary abelian $p$-group, a vector space over $\mathbb{F}_p$. By Step 1 the quotient $G/V$ is nilpotent. We show that each Sylow subgroup of $G$ is normal.

First consider the prime $p$. Let $P$ be a Sylow $p$-subgroup of $G$. It contains the normal $p$-subgroup $V$. The group $P/V$ is a Sylow subgroup of the nilpotent group $G/V$, so it is normal (@thm:solv-finite-nilpotent). Hence $P \trianglelefteq G$.

Now let $q \ne p$ be a prime divisor of $|G|$. By part 2 of @prop:frbg-automorphism there is an invariant Sylow $q$-subgroup $Q$ of $G$. The restriction of $\alpha$ to $Q$ has order $r$ and is fixed-point-free. So $U = Q \rtimes \langle \alpha \rangle$ is a Frobenius group with the kernel $Q$ and the complement $\langle \alpha \rangle$. This uses that $r$ is prime. The group $U$ acts on $V$: the element $x \in Q$ sends $v$ to $xvx^{-1}$, and $\alpha$ sends $v$ to $\alpha(v)$. These maps fit together, because $\alpha(xvx^{-1}) = \alpha(x)\alpha(v)\alpha(x)^{-1}$. They are linear over $\mathbb{F}_p$, and $p$ does not divide $|Q|$. Moreover $\langle \alpha \rangle$ fixes only the element 1 of $V$, the zero vector. By @lem:frbg-fixed-vector $Q$ acts on $V$ as the identity. So each element of $Q$ commutes with each element of $V$.

The group $QV$ is therefore the direct product $Q \times V$, and $Q$ is its only Sylow $q$-subgroup. So $Q$ is characteristic in $QV$. But $QV/V$ is a Sylow $q$-subgroup of the nilpotent group $G/V$. Hence $QV/V$ is normal in $G/V$, and $QV$ is normal in $G$. By @lem:prim-characteristic $Q \trianglelefteq G$.

All Sylow subgroups of $G$ are normal, so $G$ is nilpotent by @thm:solv-finite-nilpotent. This contradicts the choice of $G$.

*Step 3: the only invariant normal subgroups are 1 and $G$.* Let $M$ be an invariant normal subgroup with $1 \ne M \ne G$. By Step 1 both $M$ and $G/M$ are nilpotent, hence solvable. So $G$ is solvable (@thm:solv-closure), against Step 2.

*Step 4: a normal $p$-complement.* A group of prime power order is nilpotent. So $|G|$ has at least two prime divisors, and one of them is odd. Call it $p$. Let $P$ be the invariant Sylow $p$-subgroup of $G$. The subgroups $J(P)$ and $Z(P)$ are characteristic in $P$ (@prop:pgrp-thompson), so they are invariant, and they are not 1. The normalizer or the centralizer of an invariant subgroup is invariant. So $N_G(J(P))$ and $C_G(Z(P))$ are invariant.

Suppose that $N_G(J(P)) = G$. Then $J(P)$ is an invariant normal subgroup other than 1, so $J(P) = G$ by Step 3. But $G$ is not a $p$-group. Suppose that $C_G(Z(P)) = G$. Then $Z(P)$ is normal in $G$, and we get the same contradiction. So both groups are different from $G$, and they are nilpotent by Step 1. A nilpotent group has a normal $p$-complement, the product of its Sylow subgroups for the other primes.

Since $p$ is odd, Thompson's normal $p$-complement theorem (@thm:fusn-thompson) applies: if $N_G(J(P))$ and $C_G(Z(P))$ have normal $p$-complements, then $G$ has one. Let $K$ be the normal $p$-complement of $G$. It consists of all elements of $G$ whose order is prime to $p$. So $K$ is characteristic in $G$, and it is an invariant normal subgroup. We have $K \ne G$ because $p$ divides $|G|$. We have $K \ne 1$ because $G$ is not a $p$-group. This contradicts Step 3.
:::

The prime 2 needs its own treatment in Step 4. Thompson's normal $p$-complement theorem is false for $p = 2$. In $S_4$ the Sylow 2-subgroup $P$ is dihedral of order 8. Here $J(P) = P$, and the normalizer of $J(P)$ and the centralizer of $Z(P)$ are both equal to $P$. They are 2-groups, but $S_4$ has no normal 2-complement. The proof avoids this case. It may choose any prime divisor of $|G|$. If 2 were the only one, $G$ would be a 2-group, and 2-groups are nilpotent for a different reason.

::: corollary cor:frbg-kernel (Frobenius kernels) {lean="none: Frobenius groups are not in Mathlib"}
The kernel of a Frobenius group is nilpotent.
:::

::: proof
Let $h$ be an element of prime order in the complement. It exists because $H \ne 1$. Conjugation by $h$ is a fixed-point-free automorphism of $N$ by @prop:frbg-descriptions. Its order is the order of $h$, because $N \ne 1$. Now use @thm:frbg-thompson.
:::

So a kernel is the direct product of its Sylow subgroups, and $H$ acts without fixed points on each of them. Then $|H|$ divides $|P| - 1$ for each Sylow subgroup $P \ne 1$ of $N$. This restricts the possible orders much more than the condition on $|N| - 1$. For example, let $|N| = 12$. Then $|H|$ divides $4 - 1$ and $3 - 1$, and $H = 1$. So no kernel has order 12.

## Is it necessary that the order is prime?

For automorphisms of composite order the theorem is false.

::: example ex:frbg-order-75 (A fixed-point-free automorphism of order four)
Let $V = \mathbb{F}_5^2$, and take the matrices
$$
c = \begin{pmatrix} 0 & 4 \\ 1 & 4 \end{pmatrix}, \qquad a = \begin{pmatrix} 0 & 2 \\ 2 & 0 \end{pmatrix}
$$
over $\mathbb{F}_5$. Then $c^3 = 1$, $a^2 = -1$ and $aca^{-1} = c^{-1}$. The group $G = V \rtimes \langle c \rangle$ has order 75. It is not nilpotent, because $c$ does not commute with the elements of $V$. The map $\alpha(v, c^k) = (av, c^{-k})$ is an automorphism of $G$ of order 4. Suppose that it fixes $(v, c^k)$. Then $c^{2k} = 1$, so $c^k = 1$. Also $av = v$, and so $v = a^2v = -v$, which gives $v = 0$. Thus $\alpha$ is fixed-point-free. Its square $(v, c^k) \mapsto (-v, c^k)$ fixes the three powers of $c$. In the proof above, Step 2 fails for $q = 3$: the group $\langle c \rangle \rtimes \langle \alpha \rangle$ is not a Frobenius group.
:::

What remains true? A finite group with a fixed-point-free automorphism of any order is solvable. Rowley deduced this from the classification of the finite simple groups [@rowley1995]. For a prime order $r$ there is more. Higman showed that the nilpotency class of $G$ is bounded by a number that depends only on $r$ [@higman1957]. For $r = 2$ the bound is 1, and for $r = 3$ it is 2.

::: check chk:frbg-nilpotent
1. Let $S_3$ act on $\mathbb{Q}^3$ by permuting the coordinates, and let $V$ be the subspace with coordinate sum 0. Find a vector other than 0 in $V$ that the complement $\langle (1\ 2) \rangle$ fixes.
2. Is there a Frobenius group with $|N| = 45$ and $|H| > 1$? What are the possible orders of $H$?
3. Where does the proof of @thm:frbg-thompson use that the order of $\alpha$ is a prime?
:::
