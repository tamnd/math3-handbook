---
title: Solutions
---

## Check yourself

::: answer chk:schz-opening
1. We have $168 = 8 \cdot 3 \cdot 7$. So $d$ is a product of some of the numbers 8, 3 and 7: it is 1, 3, 7, 8, 21, 24, 56 or 168.
2. The indices are 5 and 3. By part 2 of @lem:schz-coprime-index $HK = G$, and $H \cap K$ has the index 15, so its order is 4.
3. An element $x \in N$ satisfies $x^{|N|} = 1$. Conversely let $x^{|N|} = 1$. Then the order of $\langle x \rangle$ divides $|N|$, and part 3 of @lem:schz-coprime-index gives $x \in N$.
:::

::: answer chk:schz-abelian
1. The average of $0, 0, 3$ in $\mathbb{Z}/7$ is $3/3 = 1$. The complement is the stabilizer of 1. It consists of $x$, $2x + 6$ and $4x + 4$.
2. Here $m = 2$, and the map $n \mapsto n^m$ sends both elements of $N$ to 0. So it is not a bijection. For $T = \{0, 1\}$ we get $d(1 + T, T) = 2$, and no $n \in N$ corrects this.
3. A complement is a subgroup of order 2 other than $N$. There are two of them. The group is abelian, so each is conjugate only to itself. So they fall into two classes.
:::

::: answer chk:schz-theorem
1. At three places. By @lem:schz-coprime-index a subgroup of order $m$ is a complement, so it is enough to look at orders. The induction needs that $|N \cap M|$ and $|N/Z|$ are prime to $m$, which holds because they divide $|N|$. And @thm:schz-abelian in Case 2 needs that $|Z|$ is prime to $m$.
2. A subgroup of order 4 is a complement of $N$, and all of them are conjugate by elements of $N$. So their number divides 9: it is 1, 3 or 9. All three occur. Examples are $\mathbb{Z}/36$, the group $S_3 \times \mathbb{Z}/3 \times \mathbb{Z}/2$, and $(\mathbb{Z}/3)^2 \rtimes \mathbb{Z}/4$, where a generator of $\mathbb{Z}/4$ acts by $x \mapsto -x$.
3. As $G = NH$, each conjugate of $H$ has the form $nHn^{-1}$ with $n \in N$. So the number is $|N : N_N(H)|$. For $n \in N_N(H)$ and $h \in H$ the commutator $[n, h]$ lies in $N$ and in $H$, so it is 1. Hence $N_N(H) = C_N(H)$.
:::

::: answer chk:schz-coprime
1. By part 1 of @thm:schz-coprime-action there is an $A$-invariant Sylow $p$-subgroup, and $C_G(A) = 1$ permutes all of them transitively. So there is only one.
2. The group $[G, A]$ consists of the multiples of $4 - 1 = 3$, so $[G, A] = \{0, 3, 6, 9, 12\}$. An element $x$ is fixed if $3x = 0$, so $C_G(A) = \{0, 5, 10\}$. The group is the product of the two.
3. The assumption says that $A$ fixes every element of $[G, A]$. It always fixes every element of $G/[G, A]$. So @cor:schz-trivial-series applies to $1 \le [G, A] \le G$.
:::

::: answer chk:schz-hall
1. The numbers are 1, 1 and 4. The Hall subgroup for $\{2, 3\}$ is $A_4$. For $\{2, 5\}$ it is $V_4 \times \mathbb{Z}/5$, and for $\{3, 5\}$ there are the four products of a Sylow 3-subgroup of $A_4$ with $\mathbb{Z}/5$.
2. The group $H$ is a normal Hall $\pi$-subgroup of $N_G(H)$. By part 3 of @lem:schz-coprime-index it contains every subgroup of $N_G(H)$ of the order $|H|$. If $g$ normalizes $N_G(H)$, then $gHg^{-1}$ is such a subgroup, so $gHg^{-1} = H$ and $g \in N_G(H)$.
3. A larger $\{2, 3\}$-subgroup $L$ has an order that divides 12, so $|L| = 12$ and $U$ has the index 2 in $L$. So $U$ is normal in $L$, and its unique subgroup $\langle (1\ 2\ 3) \rangle$ of order 3 is normal in $L$ too. But $A_5$ has ten subgroups of order 3, and they are conjugate. So the normalizer of one of them has the order 6.
:::

::: answer chk:schz-converse
1. The proof takes three complements with pairwise coprime indices for @lem:schz-three-subgroups. For $k = 2$ there are only two. The group $A_5$ with $A_4$ and $D_5$ shows that two are not enough.
2. The indices are 25, 9 and 4. So the group has a 5-complement, a 3-complement and a 2-complement. By @thm:schz-converse it is solvable.
3. The stabilizer $S_4$ of a point has the index 5, so it is a 5-complement. The group $S_5$ is not solvable, so some complement must be missing. A 2-complement would have the order 15, and by @ex:schz-no-fifteen there is none: a group of odd order in $S_5$ lies in $A_5$. A 3-complement would have the order 40. It would meet $A_5$ in a subgroup of order 20 or 40, and $A_5$ has neither. So the primes are 2 and 3.
:::

::: answer chk:schz-systems
1. The 2-complements are the four Sylow 3-subgroups, and the 3-complements are the three Sylow 2-subgroups. So there are $4 \cdot 3 = 12$ systems. For any two such subgroups $P_2P_3 = P_3P_2$, because $|P_2P_3| = 24$.
2. They are the 15 Sylow 2-subgroups. For $P = \langle t \rangle \times \langle s \rangle$ the normalizer is the product of the normalizers of $\langle t \rangle$ in $S_3$ and of $\langle s \rangle$ in $D_5$, so it is $P$. By @thm:schz-carter there are no others.
3. Let $g \in N_G(H)$. Then $C$ and $gCg^{-1}$ lie in $H$, and both are Carter subgroups of $H$. So there is $h \in H$ with $gCg^{-1} = hCh^{-1}$. Hence $h^{-1}g \in N_G(C) = C \le H$, and $g \in H$.
:::

::: answer chk:schz-supersolvable
1. A chief series is $1 < Z < Q_8 < \mathrm{SL}_2(3)$ with $Z = \{1, -1\}$. An element of order 3 permutes the three subgroups of order 4 of $Q_8$ in a cycle, so there is no normal subgroup between $Z$ and $Q_8$. The factor $Q_8/Z$ has order 4, so the group is not supersolvable.
2. The Sylow $q$-subgroup is normal, since its number divides $p < q$ and is 1 modulo $q$. The series $1 < \mathbb{Z}/q < G$ has cyclic factors.
3. By @thm:schz-huppert each maximal subgroup has prime index. By Step 1 of its proof the Sylow $p$-subgroup $P$ is normal in $G$. Let $N \le P$ be a minimal normal subgroup of $G$. Its order is a prime by @prop:schz-chief-prime, so it is $p$.
:::

::: answer chk:schz-computing
1. The quotient is $\langle x \mid x^2 \rangle$. In $\mathbb{Z}/4$ take $g = 1$. Then $g + g = 2$ is the vector 1, and the equation is $2v + 1 = 0$ in $\mathbb{F}_2$, with no solution. In $\mathbb{Z}/2 \times \mathbb{Z}/2$ take $g = (0, 1)$. The equation is $2v = 0$, and both $v$ are solutions.
2. By @eq:schz-linear-rules $(v_1g_1)^2 = v_1 + g_1 \cdot v_1$, since $g_1^2 = 1$. This is 0 if and only if $g_1$ fixes $v_1$. So $v_1$ is 1 or $(1\ 2)(3\ 4)$.
3. A chief series has one factor of order 3, one of order 5 and two of order 2. Only for the factor of order 3 the prime is not in $\pi$. In that step the order of $K$ goes from 60 to 20.
:::

## Exercises

::: solution exr:schz-dihedral-hall
The order 30 is a product of three different primes. So each divisor $d$ is prime to $30/d$, and every subgroup is a Hall subgroup. The group is solvable, so for each $\pi$ the Hall $\pi$-subgroups form one class. Let $r$ be a rotation of order 15 and $s$ a reflection. Without the prime 2 the Hall subgroups are the subgroups $\langle r^{15/e} \rangle$ of order $e \in \{1, 3, 5, 15\}$, one for each. With the prime 2 they are the groups $\langle r^{15/e}, r^is \rangle$ of order $2e$. The group contains the $e$ reflections $r^js$ with $j \equiv i$ modulo $15/e$. So there are $15/e$ of them:

| $\pi$ | $\varnothing$ | 3 | 5 | 3, 5 | 2 | 2, 3 | 2, 5 | 2, 3, 5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| order | 1 | 3 | 5 | 15 | 2 | 6 | 10 | 30 |
| number | 1 | 1 | 1 | 1 | 15 | 5 | 3 | 1 |

Together there are 28 subgroups.
:::

::: solution exr:schz-order-fifteen
The number of Sylow 5-subgroups divides 3 and is 1 modulo 5, so it is 1. The number of Sylow 3-subgroups divides 5 and is 1 modulo 3, so it is 1 too. Two normal subgroups of the orders 3 and 5 meet in 1, so they commute. The product of an element of order 3 and one of order 5 has order 15.

The order of a permutation is the least common multiple of the lengths of its cycles. For the order 15 there is a cycle of length 15, or there are cycles whose lengths are multiples of 3 and of 5. In the second case there are at least $3 + 5 = 8$ points. So $S_7$ and its subgroup $A_5$ have no subgroup of order 15, and $S_8$ has one. The smallest $n$ is 8.
:::

::: solution exr:schz-dihedral-complement
Let $r$ generate the rotations and let $s$ be a reflection. A complement has order 2 and contains no rotation other than 1. So the complements are the $n$ groups $\langle r^is \rangle$. As $srs^{-1} = r^{-1}$, we have $r^k(r^is)r^{-k} = r^{i + 2k}s$. For odd $n$ the number 2 is invertible modulo $n$, so $k = (j - i)/2$ takes $\langle r^is \rangle$ to $\langle r^js \rangle$. For even $n$ the same formula shows that $i$ stays even or stays odd. Conjugation by $s$ gives $r^{-i}s$, with the same parity. So there are two classes of $n/2$ complements each. In that case $n$ is not prime to the index 2.
:::

::: solution exr:schz-chief-factors
The normal subgroups of $S_4$ are $1$, $V_4$, $A_4$ and $S_4$. They form a chain, so there is one chief series, with the factors $V_4$, $\mathbb{Z}/3$ and $\mathbb{Z}/2$. In a composition series the member of index 2 is $A_4$. In $A_4$ the only normal subgroup of prime index is $V_4$. Then one of the three subgroups of order 2 of $V_4$ follows. So there are three composition series.

Let $r$ be a rotation of order 6 in $D_6$. A normal subgroup that contains a reflection contains its class of three reflections and so $r^2$. This gives $\langle r^2, s \rangle$, $\langle r^2, rs \rangle$ and $D_6$. The others are $1$, $\langle r^3 \rangle$, $\langle r^2 \rangle$ and $\langle r \rangle$. So the minimal normal subgroups are $\langle r^3 \rangle$ of order 2 and $\langle r^2 \rangle$ of order 3. Above $\langle r^3 \rangle$ there is only $\langle r \rangle$. Above $\langle r^2 \rangle$ there are three normal subgroups of order 6. So $D_6$ has four chief series. Their factors have the orders 2, 3, 2 for the first one and 3, 2, 2 for the other three.
:::

::: solution exr:schz-normal-hall
Let $\alpha$ be an automorphism of $G$. The group $\alpha(H)$ has the order $|H|$. By part 3 of @lem:schz-coprime-index it lies in $H$, so $\alpha(H) = H$. Now let $H$ be a normal Hall subgroup of $N \trianglelefteq G$. Conjugation with $g \in G$ is an automorphism of $N$. So it maps the characteristic subgroup $H$ to itself.
:::

::: solution exr:schz-hall-normal
1. By @thm:schz-hall $G$ has a Hall $\pi$-subgroup $H$, and by @lem:schz-hall-quotient $HN/N$ is one of $G/N$. The others are conjugates of it, so they are the groups $gHg^{-1}N/N$. Let $L$ be a Hall $\pi$-subgroup of $N$. By @thm:schz-hall $L$ lies in a Hall $\pi$-subgroup $H$ of $G$. So $L \le H \cap N$, and both groups are Hall $\pi$-subgroups of $N$ with the same order. Hence $L = H \cap N$.
2. By part 1 the maps $H \mapsto HN/N$ and $H \mapsto H \cap N$ from the Hall $\pi$-subgroups of $G$ to those of $G/N$ and of $N$ are onto. They respect conjugation by $G$, and $G$ is transitive on the first set. So all fibers of such a map have the same size, and the number of images divides $\nu(G)$.
3. Let $H = \langle (1\ 2) \rangle$ and $U = \langle (1\ 3) \rangle$. Then $H$ is a Hall 2-subgroup of $S_3$, and $H \cap U = 1$ is not a Hall 2-subgroup of $U$.
:::

::: solution exr:schz-s5-hall
We have $120 = 8 \cdot 3 \cdot 5$. The stabilizer $S_4$ of a point has the order 24 and the index 5, so it is a Hall subgroup for $\{2, 3\}$. A Hall subgroup $H$ for $\{2, 5\}$ would have the order 40 and the index 3. The action on its three cosets is a homomorphism $S_5 \to S_3$, and the order of its image is a multiple of 3 and at most 6. So the kernel is a normal subgroup of an index between 3 and 6. But the normal subgroups of $S_5$ are $1$, $A_5$ and $S_5$, with the indices 120, 2 and 1. A Hall subgroup for $\{3, 5\}$ would have the order 15. By @exr:schz-order-fifteen it does not exist.
:::

::: solution exr:schz-minimal-normal-solvable
The subgroup $N$ of the solvable group $G$ is solvable, so its derived subgroup $N'$ is not $N$. It is characteristic in $N$, so it is normal in $G$. As $N$ is minimal, $N' = 1$, and $N$ is abelian. Let $p$ be a prime that divides $|N|$. The elements $x \in N$ with $x^p = 1$ form a subgroup of the abelian group $N$. It is characteristic in $N$ and not 1, by Cauchy's theorem. So it is $N$. Hence $N$ is abelian and $x^p = 1$ for all $x \in N$.
:::

::: solution exr:schz-sylow-tower
We use induction on $k$. By Step 1 of the proof the Sylow $p_1$-subgroup $T_1$ is normal in $G$. The maximal subgroups of $G/T_1$ have the form $M/T_1$ with a maximal subgroup $M$ of $G$, so they have prime index. The primes that divide $|G/T_1|$ are $p_2, \dots, p_k$. So by induction $G/T_1$ has such a series, and its preimages in $G$ continue the series $1 < T_1$.

Let $G$ be supersolvable. By @thm:schz-huppert its maximal subgroups have prime index. If $|G|$ is odd, all elements have odd order. Otherwise $p_k = 2$, and $T_{k-1}$ has odd order, and $G/T_{k-1}$ is a 2-group. An element of odd order has a trivial image in this quotient, so it lies in $T_{k-1}$. So $T_{k-1}$ is the set of the elements of odd order.

For the last question let a generator $g$ of $\mathbb{Z}/3$ act on $V = (\mathbb{Z}/5)^2$ by the matrix $\begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}$, which satisfies $g^2 + g + 1 = 0$ and $g^3 = 1$. The polynomial $X^2 + X + 1$ has no root in $\mathbb{F}_5$: its values at 0, 1, 2, 3, 4 are 1, 3, 2, 3, 1. So there is no invariant line, and $V$ is a minimal normal subgroup of $V \rtimes \mathbb{Z}/3$. The group has order 75 and the series $1 < V < G$. But it has a chief factor of order 25, so it is not supersolvable.
:::

::: solution exr:schz-transitive-automorphisms
All elements other than 1 have the same order $n$. If $p$ is a prime divisor of $n$, then $x^{n/p}$ has the order $p$, so $n = p$. By Cauchy's theorem no other prime divides $|G|$, and $G$ is a $p$-group. Its center is characteristic and contains an element other than 1. The automorphisms move this element to every other one, so $Z(G) = G$. Hence $G$ is abelian, and $x^p = 1$ for all $x$.

Conversely an elementary abelian $p$-group is a vector space over $\mathbb{F}_p$. Two vectors $x, y$ other than 0 can both be extended to bases. The linear map that takes one basis to the other is an automorphism with $x \mapsto y$.
:::

::: solution exr:schz-commutator-group
1. For $x, g \in G$ and $a \in A$ the rule of @lem:pgrp-commutator-rules in $G \rtimes A$ is $[xg, a] = x[g, a]x^{-1}\,[x, a]$. So $x[g, a]x^{-1} = [xg, a]\,[x, a]^{-1} \in [G, A]$, and $[G, A]$ is normal. For $b \in A$ we have $b([g, a]) = [b(g), bab^{-1}]$, so it is $A$-invariant. By $[g, a] = g\,a(g)^{-1}$ the group $A$ fixes every element of $G/N$ if and only if all $[g, a]$ lie in $N$, that is, if and only if $[G, A] \le N$.
2. Here $a(g) = aga^{-1}$, and $g\,a(g)^{-1} = gag^{-1}a^{-1}$ is the usual commutator. So $[G, A] = G'$.
3. Let $A = \mathbb{Z}/2$ act on $\mathbb{Z}/4$ by $x \mapsto -x$. Then $[G, A]$ consists of the elements $x - (-x) = 2x$, so it is $\{0, 2\}$. The group $A$ fixes both elements, so $[[G, A], A] = 1$.
:::

::: solution exr:schz-self-centralizing
Let $g \in G$ and $x \in N$. Both $x$ and $gxg^{-1}$ lie in $N$, so $\alpha$ fixes them. Hence $\alpha(g)\,x\,\alpha(g)^{-1} = \alpha(gxg^{-1}) = gxg^{-1}$. So $g^{-1}\alpha(g)$ commutes with $x$ for all $x \in N$, and it lies in $C_G(N) \le N$. This says that $\alpha(g) \in gN$, so $\alpha$ fixes every element of $G/N$. It also fixes every element of $N$. The group $\langle \alpha \rangle$ acts on $G$ by a coprime action, and @cor:schz-trivial-series with $1 \le N \le G$ gives $\alpha = 1$.

In $D_4$ let $N = \langle r \rangle$ be the rotations. Then $C_G(N) = N$. Conjugation with $r$ fixes all elements of $N$, and it sends $s$ to $rsr^{-1} = r^2s$. So it is not trivial. Its order is 2, which is not prime to 8.
:::

::: solution exr:schz-supersolvable-closure
Let $1 = G_0 \le \dots \le G_n = G$ be a series of normal subgroups of $G$ with cyclic factors.

*Subgroups.* For $H \le G$ the groups $H \cap G_i$ are normal in $H$. The quotient $(H \cap G_i)/(H \cap G_{i-1})$ is isomorphic to a subgroup of $G_i/G_{i-1}$, so it is cyclic.

*Quotients.* For $N \trianglelefteq G$ the groups $G_iN/N$ are normal in $G/N$. The quotient $G_iN/G_{i-1}N$ is an image of $G_i/G_{i-1}$, so it is cyclic.

*Products.* Let $H_0 \le \dots \le H_m = H$ be such a series of $H$. Then the groups $G_i \times 1$, followed by the groups $G \times H_j$, form such a series of $G \times H$.

*Extensions.* Let $N$ be cyclic and normal, and let $G/N$ be supersolvable. Then the preimages in $G$ of a series of $G/N$, together with 1, form a series of $G$ with cyclic factors.

If $N$ is only supersolvable, the statement is false. The group $A_4$ has the normal subgroup $V_4$ with $A_4/V_4 \cong \mathbb{Z}/3$. Both are abelian, but $A_4$ is not supersolvable.
:::

::: solution exr:schz-hall-number
We use induction on $|G|$. Let $\nu(G)$ be the number of the Hall $\pi$-subgroups. Let $M$ be a minimal normal subgroup of $G$. It is an elementary abelian $r$-group for a prime $r$. As in @exr:schz-hall-normal the map $H \mapsto HM/M$ is onto the Hall $\pi$-subgroups of $G/M$, and all its fibers have the same size $f$. So $\nu(G) = f\,\nu(G/M)$. The statement holds for $\nu(G/M)$ by induction, and it remains to look at $f$. The fiber of $HM/M$ consists of the Hall $\pi$-subgroups of $HM$.

If $r \in \pi$, then $HM = H$ and $f = 1$. Let $r \notin \pi$. Then the fiber consists of the complements of $M$ in $HM$. They are conjugate by elements of $M$, and by question 3 of @chk:schz-theorem $f = |M : C_M(H)|$. The group $H$ acts on $M$ by a coprime action. By @cor:schz-abelian-split $M = [M, H] \times C_M(H)$, so $f = |[M, H]|$.

By Maschke's theorem, @thm:msk-maschke, the $\mathbb{F}_r[H]$-module $[M, H]$ is a direct sum of irreducible modules $W$. On each of them some element of $H$ is not the identity, because $C_M(H)$ meets $[M, H]$ only in 1. We show that $|W|$ is 1 modulo a prime in $\pi$. The group $\bar{H} = H/C_H(W)$ is solvable and not 1. So it has a minimal normal subgroup $Q$, and this is a $p$-group with $p \in \pi$. The space $C_W(Q)$ is mapped to itself by $\bar{H}$, because $Q$ is normal. It is not $W$, because $Q \ne 1$ acts faithfully. So it is 0. By @prop:act-fixed-points-mod-p $|W| \equiv |C_W(Q)| = 1$ modulo $p$. The number $f$ is the product of the prime powers $|W|$.
:::

::: solution exr:schz-order-sixty
Let $P$ be the normal Sylow 5-subgroup. The group $\bar{G} = G/P$ has order 12. The number of its Sylow 3-subgroups is 1 or 4. If it is 4, then $\bar{G}$ has $4 \cdot 2 = 8$ elements of order 3. The other four elements must form the only Sylow 2-subgroup. So $\bar{G}$ has a normal Sylow subgroup $S$. Both $S$ and $\bar{G}/S$ have prime power order, so they are solvable. By @thm:solv-closure $\bar{G}$ is solvable, and then $G$ is, because $P$ is cyclic.

A subgroup of order 15 contains the normal subgroup $P$, by @lem:schz-hall-quotient with $\pi = \{3, 5\}$. So these subgroups correspond to the subgroups of order 3 of $\bar{G}$, and there are 1 or 4 of them. Both occur: 1 for $S_3 \times D_5$ and 4 for $A_4 \times \mathbb{Z}/5$.
:::

::: solution exr:schz-permuting
Let $I$ be a set of indices. We show by induction on $|I|$ that the product $P_I$ of the $P_i$ with $i \in I$ is a subgroup whose order is the product of the $|P_i|$. For $|I| = 1$ this is clear. Let $I = J \cup \{j\}$. Each factor $P_i$ of $P_J$ has $P_iP_j = P_jP_i$, so $P_JP_j = P_jP_J$. Hence $P_JP_j$ is a subgroup. By @lem:schz-coprime-index its order is $|P_J|\,|P_j|$. Now take for $I$ all indices but $i$. Then $P_I$ has the order $|G|/|P_i|$. So $G$ has a complement for each prime, and it is solvable by @thm:schz-converse.

In $A_5$ two such subgroups have a product of order 12, 15 or 20. The orders 15 and 20 do not occur. For the primes 2 and 3 the subgroup $A_4$ is the product of $V_4$ with any of its subgroups of order 3. So the only pair is 2 and 3.
:::

::: solution exr:schz-nilpotent-numbers
1. Let the prime $q$ divide $n$ and $p^k - 1$, where $p^k > 1$ divides $n$. Then $q \ne p$, and $p^kq$ divides $n$. The order of $\mathrm{GL}_k(p)$ is $\prod_{i=0}^{k-1}(p^k - p^i)$, and the factor for $i = 0$ is $p^k - 1$. By Cauchy's theorem $\mathrm{GL}_k(p)$ contains an element of order $q$. So $\mathbb{Z}/q$ acts on $(\mathbb{Z}/p)^k$ without being trivial. The group $\bigl((\mathbb{Z}/p)^k \rtimes \mathbb{Z}/q\bigr) \times \mathbb{Z}/m$ with $m = n/(p^kq)$ has the order $n$. It has elements of the coprime orders $p$ and $q$ that do not commute. So it is not nilpotent, by @cor:solv-coprime-commute, and $n$ is not a nilpotent number.
2. There are 386 nilpotent numbers below 1000, if we count 1. The numbers 1 and the prime powers are 194 of them, so 192 are neither. They begin with 15, 33, 35, 45, 51, 65, 69, 77. An even nilpotent number has no odd prime divisor $p$, because 2 divides $p - 1$. So the even ones are the powers of 2. The numbers agree with the list in [@oeisa056867].
3. A nilpotent group is the product of its Sylow subgroups. If $n$ is a nilpotent number and is not a multiple of $p^3$ for any prime $p$, then these have the orders $p$ or $p^2$. So they are abelian, and every group of order $n$ is abelian. If $p^3$ divides $n$, then there is a nonabelian group of order $p^3$, and its product with a cyclic group has order $n$. So we need the nilpotent numbers without the third power of a prime as a divisor. There are 365 of them below 1000. The smallest nilpotent number that is not a prime power and does not belong to them is $135 = 27 \cdot 5$.

The program uses this test for one number. The call `Primes(n)` gives the list `ps` of the primes that divide $n$.

```go file=examples/A15/hall/hall.go region=nilpotent
for _, p := range ps {
    for q := p; n%q == 0; q *= p {
        for _, r := range ps {
            if (q-1)%r == 0 {
                return false
            }
        }
    }
}
return true
```
:::

::: solution exr:schz-lean-complement
The order 4 is prime to the index 3. So the theorem in Mathlib gives a complement $H$. The order of $G$ is $4\,|H|$ and also $4 \cdot 3$, and so $|H| = 3$.

```lean
import Mathlib

theorem exists_subgroup_of_card_three {G : Type*} [Group G]
    (N : Subgroup G) [N.Normal] (h4 : Nat.card N = 4) (h3 : N.index = 3) :
    ∃ H : Subgroup G, Nat.card H = 3 ∧ N ⊓ H = ⊥ ∧ N ⊔ H = ⊤ := by
  have hc : Nat.Coprime (Nat.card N) N.index := by
    rw [h4, h3]
    norm_num
  -- the Schur-Zassenhaus theorem gives a complement H of N
  obtain ⟨H, hH⟩ := Subgroup.exists_right_complement'_of_coprime hc
  refine ⟨H, ?_, hH.disjoint.eq_bot, hH.sup_eq_top⟩
  -- both |N| |H| and |N| |G : N| are the order of G
  have h1 := hH.card_mul_card
  have h2 := N.card_mul_index
  rw [h4] at h1 h2
  rw [h3] at h2
  omega
```
:::
