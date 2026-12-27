---
title: Burnside's theorem
---

Now let $H$ be a Sylow $p$-subgroup $P$ of a finite group. When is the transfer to $P/P'$ nontrivial? In the formula of @lem:tnsf-evaluation the factors $s_j^{-1}g^{r_j}s_j$ are conjugates of powers of $g$ that lie in $P$. If $g \in P$ and all these factors are equal to $g^{r_j}$, then we get the power $g^{|G : P|}$, as in the last section. So we must know which elements of $P$ are conjugate in $G$.

## Normal complements

::: definition def:tnsf-normal-complement (Normal p-complement) {lean="none: Mathlib has no name for it, its transfer theorem speaks about a complement of the kernel"}
Let $p$ be a prime and $G$ a finite group. A **normal p-complement** of $G$ is a normal subgroup $K$ such that $p$ does not divide $|K|$ and $|G : K|$ is a power of $p$.
:::

If $P$ is a Sylow $p$-subgroup, then the definition says $G = KP$ and $K \cap P = 1$. So $G = K \rtimes P$, and $G/K \cong P$, see @fig:tnsf-complement. The subgroup $K$ consists of all elements of $G$ whose order is prime to $p$: such an element has a trivial image in the $p$-group $G/K$. Hence there is at most one normal $p$-complement. If there is one, two elements of order prime to $p$ have a product of order prime to $p$. If $p$ does not divide $|G|$, then $K = G$.

::: figure fig:tnsf-complement {fig=a15-tnsf-complement width=0.85}
The normal 2-complement $K = \langle r^2 \rangle$ of $G = D_6$. Each column is a coset of $K$ and contains exactly one element of $P = \{1, r^3, s, r^3s\}$, in a filled box. The quotient $G/K$, in the row below, is a copy of $P$.
:::

::: example ex:tnsf-complements (Which groups have one)
The group $S_3$ has the normal 2-complement $A_3$. It has no normal 3-complement, since the elements of order 2 generate the whole group. The group $A_4$ has the normal 3-complement $V_4$ and no normal 2-complement. A nilpotent group has a normal $p$-complement for each $p$, the product of its other Sylow subgroups (@thm:solv-finite-nilpotent). A nonabelian simple group has none for a prime divisor of its order.
:::

## Conjugate elements in the center of a Sylow subgroup

::: lemma lem:tnsf-burnside-fusion (Burnside) {lean="none: a step in the Mathlib proof of the transfer theorem, not stated in this form"}
Let $P$ be a Sylow $p$-subgroup of a finite group $G$. If two elements of $Z(P)$ are conjugate in $G$, then they are conjugate in $N_G(P)$.
:::

::: proof
Let $x, y \in Z(P)$ and $y = gxg^{-1}$. We want to change $g$ such that it normalizes $P$. We may multiply $g$ from the left by an element that commutes with $y$.

Since $y \in Z(P)$, the group $P$ lies in $C_G(y)$. Since $x \in Z(P)$, the group $gPg^{-1}$ centralizes $gxg^{-1} = y$, and it lies in $C_G(y)$ too. Both groups are Sylow $p$-subgroups of $C_G(y)$. By @thm:syl-second there is an element $c \in C_G(y)$ with $cgPg^{-1}c^{-1} = P$. Then $n = cg$ lies in $N_G(P)$, and $nxn^{-1} = cyc^{-1} = y$.
:::

If $P$ is abelian, then $Z(P) = P$, and the lemma speaks about all elements of $P$. For other groups the restriction is necessary. In $S_4$ let $P$ be the Sylow 2-subgroup of @ex:tnsf-s4, with $N_G(P) = P$. The elements $(1\ 2)(3\ 4)$ and $(1\ 3)(2\ 4)$ of $P$ are conjugate in $S_4$. They are not conjugate in $P$, because the second one is central in $P$ and the first one is not. Chapter 5 studies this problem.

## The theorem

::: theorem thm:tnsf-burnside (Burnside's normal p-complement theorem) {lean="none: Mathlib has it as MonoidHom.ker_transferSylow_isComplement' and MonoidHom.not_dvd_card_ker_transferSylow"}
Let $P$ be a Sylow $p$-subgroup of a finite group $G$. If $P$ lies in the center of $N_G(P)$, then $G$ has a normal $p$-complement.
:::

::: proof
The group $P$ is abelian. So the transfer is a homomorphism $V : G \to P$. We show that it is bijective on $P$. Then its kernel is the complement.

Let $x \in P$. By @lem:tnsf-evaluation $V(x)$ is the product of elements $s_j^{-1}x^{r_j}s_j \in P$. The elements $x^{r_j}$ and $s_j^{-1}x^{r_j}s_j$ both lie in $P = Z(P)$, and they are conjugate in $G$. By @lem:tnsf-burnside-fusion they are conjugate by an element of $N_G(P)$. But such an element commutes with all elements of $P$, so $s_j^{-1}x^{r_j}s_j = x^{r_j}$. Hence
$$
V(x) = \prod_j x^{r_j} = x^{|G : P|} .
$$ {#eq:tnsf-burnside-power}
The number $|G : P|$ is prime to $p$, so the power map is bijective on $P$.

Let $K$ be the kernel of $V$. Then $V(G) = P$ and $|G : K| = |P|$. So $|K| = |G : P|$ is prime to $p$, and $K$ is a normal $p$-complement.
:::

The assumption on $P$ is the same as $N_G(P) = C_G(P)$. It contains that $P$ is abelian, because $P \le N_G(P)$. It is not enough that $P$ is its own normalizer, as a Sylow 2-subgroup of $S_4$ shows. It is not enough that $P$ is abelian, as $A_5$ shows for $p = 2$, where $N_G(P) \cong A_4$. Neither group has a normal 2-complement.

## The smallest prime

How can one verify $N_G(P) = C_G(P)$ without knowing $G$? The quotient $N_G(P)/C_G(P)$ is isomorphic to a subgroup of $\operatorname{Aut}(P)$. If $P$ is abelian, then $P \le C_G(P)$, and the order of the quotient is prime to $p$. So it is enough that $|G|$ and $|\operatorname{Aut}(P)|$ have no common prime divisor other than $p$.

::: corollary cor:tnsf-smallest-prime (Cyclic Sylow subgroup for the smallest prime) {lean="none: Mathlib has IsCyclic.isComplement' for the smallest prime divisor"}
Let $p$ be the smallest prime divisor of $|G|$, and let the Sylow $p$-subgroups of $G$ be cyclic. Then $G$ has a normal $p$-complement.
:::

::: proof
Let $P$ be a Sylow $p$-subgroup of order $p^e$. By @prop:hom-aut-cyclic the group $\operatorname{Aut}(P)$ has order $p^{e-1}(p-1)$. The index $|N_G(P) : C_G(P)|$ divides this number and is prime to $p$, so it divides $p - 1$. It also divides $|G|$, and all prime divisors of $|G|$ are at least $p$. So the index is 1, and @thm:tnsf-burnside applies.
:::

For $p = 2$ this gives again the normal subgroup of index 2 from @prop:tnsf-regular-sign, and more: there is a normal subgroup of odd order $|G : P|$. The next corollary uses Sylow subgroups that are not cyclic.

::: corollary cor:tnsf-eight-or-twelve (Eight or twelve) {lean="none: not in Mathlib"}
Let $G$ be a finite nonabelian simple group, and let $p$ be the smallest prime divisor of $|G|$. Then $p^3$ divides $|G|$, or $p = 2$ and 12 divides $|G|$. In particular, if $|G|$ is even, then it is divisible by 8 or by 12.
:::

::: proof
Let $P$ be a Sylow $p$-subgroup. The group $G$ has no normal $p$-complement $K$. Indeed, $K$ would be 1 or $G$. The case $K = G$ is impossible because $p$ divides $|G|$. If $K = 1$, then $G$ is a $p$-group with a center other than 1, and so $G$ would be abelian.

By @cor:tnsf-smallest-prime $P$ is not cyclic, so $|P| \ge p^2$. Suppose that $|P| = p^2$. Then $P \cong \mathbb{Z}/p \times \mathbb{Z}/p$, since $P$ is abelian by @cor:act-order-p-squared. The group $\operatorname{Aut}(P)$ is $\mathrm{GL}_2(\mathbb{F}_p)$, of order $p(p-1)^2(p+1)$ by @prop:syl-gl-order.

By @thm:tnsf-burnside $N_G(P) \ne C_G(P)$. So there is a prime $q$ that divides $|N_G(P) : C_G(P)|$. It is not $p$, so $q > p$, and $q$ divides $(p-1)^2(p+1)$. Then $q$ divides $p + 1$, and $q = p + 1$. Two consecutive numbers are prime only for $p = 2$ and $q = 3$. So 4 and 3 divide $|G|$.
:::

The order of $A_5$ is $60 = 4 \cdot 15$, not divisible by 8. The order of $\mathrm{GL}_3(2)$ is $168 = 8 \cdot 21$. By the odd order theorem the order of a nonabelian simple group is always even [@feitthompson1963], but we do not use this here.

::: example ex:tnsf-order-495 (The order 495)
Let $|G| = 495 = 9 \cdot 5 \cdot 11$. The number of Sylow 11-subgroups divides 45 and is 1 modulo 11, so it is 1 or 45. In the second case a Sylow 11-subgroup $P$ has $|N_G(P)| = 11$, so $N_G(P) = P$ is abelian. By @thm:tnsf-burnside there is a normal subgroup of order 45. In both cases $G$ is not simple. Without Burnside's theorem one has to count: 45 subgroups of order 11 contain 450 elements of order 11, and only 45 elements are left. The count does not show that they form a subgroup. The theorem shows it.
:::

::: check chk:tnsf-burnside
1. Which of the groups $S_3 \times S_3$, $A_4 \times \mathbb{Z}/2$ and $D_5$ have a normal 2-complement?
2. Let $G$ have order $p^am$ with a cyclic Sylow $p$-subgroup $P$, and let $m$ be prime to $p(p-1)$. Has $G$ a normal $p$-complement?
3. Where does the proof of @thm:tnsf-burnside fail for $G = A_5$ and $p = 2$?
:::
