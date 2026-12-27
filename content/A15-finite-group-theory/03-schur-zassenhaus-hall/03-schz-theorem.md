---
title: The Schur-Zassenhaus theorem
---

Now $N$ need not be abelian. We still assume that $|N|$ is prime to $|G : N|$. The way to a complement leads through smaller groups. In a smaller group the problem is solved by induction, and in the end only an abelian $N$ is left, the case of the last section.

## Existence

::: theorem thm:schz-existence (Schur-Zassenhaus, existence) {lean="none: Mathlib has it as Subgroup.exists_right_complement'_of_coprime, and the tie is not made yet"}
Let $N$ be a normal subgroup of a finite group $G$, and let $|N|$ be prime to $|G : N|$. Then $N$ has a complement in $G$.
:::

::: proof
Put $m = |G : N|$. By @lem:schz-coprime-index we must find a subgroup of $G$ of order $m$. We use induction on $|G|$. If $N = 1$, then $G$ is such a subgroup. So let $N \ne 1$. The plan is to look at the Sylow subgroups of $N$. If one of them is not normal in $G$, we pass to its normalizer. If all are normal, we divide by the center of one of them.

*Case 1: some Sylow subgroup $P$ of $N$ is not normal in $G$.* Let $M = N_G(P)$, so $M \ne G$. The Frattini argument, @prop:syl-frattini, gives $G = NM$. The group $N \cap M$ is normal in $M$, and
$$
M/(N \cap M) \cong NM/N = G/N .
$$
So $N \cap M$ has the index $m$ in $M$, and its order divides $|N|$. By induction $M$ has a subgroup of order $m$.

*Case 2: all Sylow subgroups of $N$ are normal in $G$.* Let $P \ne 1$ be one of them, and let $Z = Z(P)$. By @prop:act-p-group-center $Z \ne 1$. The center is characteristic in $P$, so $Z$ is normal in $G$ by @lem:prim-characteristic. The group $G/Z$ has the normal subgroup $N/Z$ of index $m$, whose order divides $|N|$. By induction $G/Z$ has a subgroup $K/Z$ of order $m$. Now $Z$ is an abelian normal subgroup of $K$ of index $m$, and $|Z|$ is prime to $m$. By @thm:schz-abelian $Z$ has a complement in $K$, and its order is $m$.
:::

The proof is short because it uses the Frattini argument to throw away everything that is not normal. @fig:schz-induction shows its two steps.

::: figure fig:schz-induction {fig=a15-schz-induction width=0.95}
The two steps of the proof. A line joins a subgroup to a larger one. Left: $M = N_G(P)$ is smaller than $G$, and the subgroup of order $m$ is found in $M$. Right: first $K/Z$ is found in $G/Z$, then $H$ in $K$. The thick lines have the index $m$.
:::

## Conjugacy

Are two complements always conjugate? For an abelian $N$ they are. The next proof reduces to this case if $N$ is solvable. If $G/N$ is solvable, it uses Sylow's theorem in place of averaging.

::: theorem thm:schz-conjugacy (Schur-Zassenhaus, conjugacy) {lean="none: Mathlib has the existence of a complement and not the conjugacy"}
Let $N$ be a normal subgroup of a finite group $G$, and let $|N|$ be prime to $|G : N|$. Suppose that $N$ or $G/N$ is solvable. If $H$ and $K$ are complements of $N$ in $G$, then $K = nHn^{-1}$ for some $n \in N$.
:::

::: proof
It is enough to find $g \in G$ with $K = gHg^{-1}$. For then $g = nh$ with $n \in N$ and $h \in H$, and $gHg^{-1} = nHn^{-1}$.

*Case 1: $N$ is solvable.* We use induction on $|N|$. If $N$ is abelian, we apply @thm:schz-abelian. If not, let $N'$ be the [[commutator-subgroup|commutator subgroup]] of $N$. It is characteristic in $N$, so it is normal in $G$, and $1 \ne N' \ne N$ because $N$ is solvable. The groups $HN'/N'$ and $KN'/N'$ have the order $|G : N|$. So they are complements of the abelian group $N/N'$ in $G/N'$. By @thm:schz-abelian there is $g \in G$ with $gHg^{-1}N' = KN'$. In the group $KN'$ the normal subgroup $N'$ has the complements $gHg^{-1}$ and $K$. By induction they are conjugate in $KN'$.

*Case 2: $G/N$ is solvable.* We use induction on $|G|$. If $G = N$, then $H = K = 1$. Otherwise let $L/N$ be a [[minimal-normal-subgroup|minimal normal subgroup]] of $G/N$. By @thm:prim-minimal-normal it is a product of isomorphic simple groups. They are solvable, so they have prime order by @lem:solv-simple. So $L/N$ is a $p$-group for a prime $p$, and $p$ does not divide $|N|$.

By @lem:schz-dedekind $L = N(L \cap H)$. So $L \cap H \cong L/N$ is a Sylow $p$-subgroup of $L$. In the same way $L \cap K$ is one. By Sylow's theorem they are conjugate in $L$. We replace $H$ by a conjugate, which is a complement too, and may assume $L \cap H = L \cap K$. Call this group $D$. It is not 1. Since $L$ is normal in $G$, the group $D$ is normal in $H$ and in $K$. So $H$ and $K$ lie in $J = N_G(D)$.

Put $N_1 = N \cap J$. As $H \le J$, @lem:schz-dedekind gives $J = N_1H$ and also $J = N_1K$. In the group $J/D$ consider the normal subgroup $N_1D/D$. Its order is $|N_1|$, since $N \cap D = 1$. The groups $H/D$ and $K/D$ have the order $|G : N|/|D|$, which is the index of $N_1D/D$ in $J/D$. So both are complements of it. The quotient of $J/D$ by $N_1D/D$ is isomorphic to $H/D$, and it is solvable because $H \cong G/N$ is. By induction $H/D$ and $K/D$ are conjugate in $J/D$. Both $H$ and $K$ contain $D$, so $H$ and $K$ are conjugate in $J$.
:::

Together the two theorems are the **Schur-Zassenhaus theorem**.

The solvability assumption in @thm:schz-conjugacy always holds, but the reason is a theorem with a proof of more than 250 pages. The numbers $|N|$ and $|G : N|$ are prime to each other, so one of them is odd. By the odd order theorem of Feit and Thompson each group of odd order is solvable [@feitthompson1963]. A3 states this theorem as @thm:solv-feit-thompson, and we do not prove it in this book. So we keep "$N$ or $G/N$ is solvable" as an assumption in each statement that needs it. Existence does not need it.

The coprime orders are necessary. In $\mathbb{Z}/4$ the subgroup of order 2 has no complement. In $\mathbb{Z}/2 \times \mathbb{Z}/2$ the first factor has two complements, and they are not conjugate.

## Subgroups inside a complement

Sylow's second theorem says more than that Sylow subgroups are conjugate. It also says that each $p$-subgroup lies in one of them. The same holds here.

::: corollary cor:schz-into-complement (Small subgroups lie in complements) {lean="none: not in Mathlib"}
Let $N$ be a normal subgroup of a finite group $G$ with $|N|$ prime to $|G : N|$, and let $H$ be a complement of $N$. Let $U \le G$ be a subgroup with $|U|$ prime to $|N|$, and let $N$ or $U$ be solvable. Then $U \le nHn^{-1}$ for some $n \in N$.
:::

::: proof
Since $NU$ contains $N$, @lem:schz-dedekind gives $NU = N(H \cap NU)$. So $H \cap NU$ and $U$ are both complements of $N$ in $NU$. The quotient $NU/N$ is isomorphic to $U$. By @thm:schz-conjugacy there is $n \in N$ with $U = n(H \cap NU)n^{-1} \le nHn^{-1}$.
:::

::: example ex:schz-order-odd (All groups of order 1001)
Let $|G| = 1001 = 7 \cdot 11 \cdot 13$. The number of Sylow 13-subgroups divides 77 and is 1 modulo 13, so it is 1. So there is a normal subgroup $N$ of order 13. By @thm:schz-existence it has a complement $H$ of order 77. An automorphism of $N$ has an order that divides 12, and this is prime to 77. So $H$ centralizes $N$, and $G = N \times H$. In the same way $H$ is cyclic: the Sylow subgroup of order 11 is normal in $H$, because 7 is not 1 modulo 11, and 7 does not divide 10. So $G \cong \mathbb{Z}/1001$.
:::

::: check chk:schz-theorem
1. Where does the proof of @thm:schz-existence use that $|N|$ is prime to $|G : N|$?
2. Let $N \trianglelefteq G$ with $|N| = 9$ and $|G : N| = 4$. How many subgroups of order 4 can $G$ have?
3. Let $N \trianglelefteq G$ with $|N|$ prime to $|G : N|$, and let $H$ be a complement. Show that the number of complements that are conjugate to $H$ is $|N : C_N(H)|$.
:::
