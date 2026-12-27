---
title: Solutions
---

## Check yourself

::: answer chk:pgrp-opening
1. As in @ex:pgrp-look-alike, $(r^is)^2 = r^i\,r^{-i}s^2 = s^2$. So all elements outside $\langle r, s^2 \rangle$ have order 4. The subgroup $\langle r, s^2 \rangle$ is $\mathbb{Z}/4 \times \mathbb{Z}/2$ with three elements of order 2. So $B$ has 1, 3 and 12 elements of order 1, 2 and 4. The group $\mathbb{Z}/4 \times \mathbb{Z}/4$ has the same numbers.
2. By @lem:pgrp-basic there is a normal subgroup of each order $1, p, \dots, p^n$. If there are exactly $n + 1$ subgroups, then there is one maximal subgroup $M$ (for $n \ge 1$). An element outside $M$ generates a subgroup that lies in no maximal subgroup, so it generates $P$, and $P$ is cyclic. Conversely, a cyclic group of order $p^n$ has exactly $n + 1$ subgroups.
3. The center is not 1 and not $P$. If it had order $p^3$, the quotient would be cyclic and $P$ would be abelian. So the order is $p$ or $p^2$. For $p = 2$ both occur: $D_8$ has a center of order 2, and $D_4 \times \mathbb{Z}/2$ has one of order 4.
:::

::: answer chk:pgrp-commutators
1. We have $[x^2, z] = x[x, z]x^{-1} \cdot [x, z]$. If $x$ commutes with $[x, z]$, this is $[x, z]^2$.
2. Since $[H, G] \le Z(G)$, the groups $[G, [G, H]]$ and $[G, [H, G]]$ are trivial. By @lem:pgrp-three-subgroups with $A = B = G$, $C = H$ and $N = 1$ also $[H, [G, G]] = 1$.
3. By @prop:pgrp-class-two $(xy)^4 = x^4y^4[y, x]^6 = 1$, since $[y, x]^2 = 1$. So the order is at most 4, and it is 4 for example if $y = 1$ and $x$ has order 4.
:::

::: answer chk:pgrp-frattini
1. For an abelian 2-group $\Phi(P)$ is the group of the squares, here $\{0, 2\} \times \{0\}$. So $|P/\Phi(P)| = 4$, $d(P) = 2$, and there are $2^2 - 1 = 3$ maximal subgroups.
2. We have $P' \le \Phi(P)$, so $P/\Phi(P)$ is cyclic and $d(P) \le 1$. By @thm:pgrp-burnside-basis one element generates $P$.
3. The maximal subgroups are $A_3$ and the three subgroups of order 2, so $\Phi(S_3) = 1$. A generating set needs at least two elements. A set of three elements that generates always has a superfluous one: if it has a 3-cycle, take this and an element of order 2, and otherwise take two different transpositions. So all these sets have size 2, although $S_3$ is not a $p$-group.
:::

::: answer chk:pgrp-abelian
1. The subgroups $\langle i \rangle$, $\langle j \rangle$ and $\langle k \rangle$ of order 4 are normal and abelian, and $Q_8$ is not abelian. So these three are maximal. The bound holds with $n = 3$ and $a = 2$, where $a(a + 1)/2 = 3$.
2. For $a = 3$ the bound gives $n \le 6$. So $a \ge 4$, and the order is at least $p^4$.
3. Let $A \le P \times Q$ be abelian, with the projections $A_1$ and $A_2$. They are abelian and $A \le A_1 \times A_2$. So the members of $\mathcal{A}(P \times Q)$ are the products $A_1 \times A_2$ with $A_1 \in \mathcal{A}(P)$ and $A_2 \in \mathcal{A}(Q)$. They generate $J(P) \times J(Q)$.
:::

::: answer chk:pgrp-cyclic
1. The element $t$ does not commute with $r$, and it acts by $r \mapsto r^5$. We have $(rt)^2 = r \cdot r^5 \cdot t^2 = r^8 = 1$. So the group is $M_{16}$ with $s = rt$.
2. In the quotient $r^{2^{n-2}} = 1$. All three groups become the group with $r$ of order $2^{n-2}$, $srs^{-1} = r^{-1}$ and $s^2 = 1$. For $n \ge 4$ this is $D_{2^{n-2}}$ of order $2^{n-1}$.
3. For no $n$. The maximal subgroups are $\langle r \rangle$, $\langle r^2, s \rangle$ and $\langle r^2, rs \rangle$. In the last two an element outside $\langle r^2 \rangle$ sends $r^2$ to $r^{2u} = r^{-2} \ne r^2$, so they are not abelian.
:::

::: answer chk:pgrp-extraspecial
1. Let $A$ be abelian. Then $AZ(P)$ is abelian too, and its image $W$ in $V$ satisfies $\beta(W, W) = 0$. So $W$ lies in its orthogonal space, which has the dimension $2n - \dim W$. Hence $\dim W \le n$, and $|A| \le p^{1+n}$.
2. Yes. Both groups are extraspecial of order $3^5$ and have elements of order 9. By @thm:pgrp-extraspecial there is only one such group.
3. There are $2^6 - 2^3 = 56$ solutions of $x^2 = 1$, so 55 elements of order 2.
:::

::: answer chk:pgrp-counting
1. The bound is $p^{(27 - 3)/6} = p^4$. There are three abelian groups and two others, so five groups.
2. For $r = 1$ we have $m = 1$ and $G_1 = \mathbb{Z}/p^2$. For $r = 2$ we have $m = 3$, so $G_2$ has order $2^5 = 32$.
3. In $G_r/U$ the Frattini subgroup is $W/U$, since $U \le \Phi(G_r)$. So $d(G_r/U) = r$, and the number $r$ can be read from the group.
:::

::: answer chk:pgrp-maximal-class
1. A cyclic group has class 1, so its coclass is $n - 1$ for $n \ge 2$. The extraspecial group has class 2 and order $p^{1 + 2n}$, so its coclass is $2n - 1$.
2. By @thm:pgrp-maximal-class it is dihedral, semidihedral or generalized quaternion, or it is abelian. An abelian group with this quotient is $\mathbb{Z}/2 \times \mathbb{Z}/2$, with three elements of order 2. For $D_{2^{n-1}}$ we need $2^{n-1} + 1 = 5$, so $n = 3$. For $SD_{2^n}$ we need $2^{n-2} + 1 = 5$, so $n = 4$. So $P$ is $D_4$ or $SD_{16}$. The order decides between the two.
3. There is one normal subgroup of each order $1, 2, \dots, 2^{n-2}$, then three maximal subgroups, and $P$. Together these are $(n - 1) + 3 + 1 = n + 3$.
:::

::: answer chk:pgrp-symmetric
1. In base 3 we have $15 = 9 + 2 \cdot 3$. So the group is $P_2 \times P_1 \times P_1$ with $P_2 = \mathbb{Z}/3 \wr \mathbb{Z}/3$ of order $3^4$. The order is $3^6$.
2. The group $P_2$ is not abelian, and it occurs in the product as soon as $n \ge p^2$, because then $P_2 \le P_i$ for an $i$ with $a_i > 0$. For $n < p^2$ the group is $(\mathbb{Z}/p)^{a_1}$. So it is abelian exactly for $n < p^2$.
3. The rules are $g_1^2 = g_3$, $g_2^2 = g_3$, $g_3^2 = 1$, $g_2g_1 = g_1g_2g_3$, and $g_3$ commutes with the others. So $g_2g_1$ is collected to $g_1g_2g_3$. This says $ij = -ji$.
:::

## Exercises

::: solution exr:pgrp-frattini-cyclic
The maximal subgroups of $\mathbb{Z}/m$ are the $q\mathbb{Z}/m$ for the primes $q$ that divide $m$. Their intersection is $k\mathbb{Z}/m$, where $k$ is the product of these primes. So $|\Phi(\mathbb{Z}/m)| = m/k$. For $m = 72 = 2^3 \cdot 3^2$ we get $k = 6$, and $\Phi(\mathbb{Z}/72)$ is the subgroup of the multiples of 6, of order 12. It is trivial if and only if $m = k$, that is, if no square of a prime divides $m$.
:::

::: solution exr:pgrp-center-semidihedral
Here $srs^{-1} = r^3$. So the conjugates of $r^i$ are $r^i$ and $r^{3i}$. This gives the classes $\{1\}$, $\{r^4\}$, $\{r, r^3\}$, $\{r^2, r^6\}$ and $\{r^5, r^7\}$. Next, $r(r^is)r^{-1} = r^{i+1}(sr^{-1}s^{-1})s = r^{i+1-3}s = r^{i-2}s$ and $s(r^is)s^{-1} = r^{3i}s$. Both change $i$ by an even number. So the other elements form two classes, $\{s, r^2s, r^4s, r^6s\}$ and $\{rs, r^3s, r^5s, r^7s\}$. There are seven classes. The center consists of the classes with one element, so it is $\{1, r^4\}$.
:::

::: solution exr:pgrp-quaternion-involutions
The cyclic group $\langle r \rangle$ of order 8 has one element of order 1, one of order 2, two of order 4 and four of order 8. All eight elements $r^is$ have the square $z = r^4$, so they have order 4. Together there are 1, 1, 10 and 4 elements of order 1, 2, 4 and 8.

A subgroup $H \ne 1$ has even order, so by Cauchy's theorem it contains an element of order 2. The only one is $z$.
:::

::: solution exr:pgrp-sylow-hundred
By @eq:pgrp-legendre the exponent is $50 + 25 + 12 + 6 + 3 + 1 = 97$. In base 2 we have $100 = 64 + 32 + 4$. So by @thm:pgrp-sylow-symmetric a Sylow 2-subgroup is $P_6 \times P_5 \times P_2$, where $P_k$ is the wreath product of $k$ copies of $\mathbb{Z}/2$. Here $P_2 = D_4$. The exponents are $63 + 31 + 3 = 97$, which agrees.
:::

::: solution exr:pgrp-frattini-product
The group $\Phi(N)$ is characteristic in $N$, so it is normal in $G$ by @lem:prim-characteristic. Suppose that $\Phi(N) \not\le \Phi(G)$. Then there is a maximal subgroup $M$ of $G$ with $\Phi(N) \not\le M$, so $G = \Phi(N)M$. Each $x \in N$ is $x = ym$ with $y \in \Phi(N)$ and $m \in M$. Then $m = y^{-1}x \in N \cap M$. So $N = \Phi(N)(N \cap M)$. By @thm:pgrp-nongenerators $N = N \cap M$, so $\Phi(N) \le N \le M$. This is a contradiction.

For the product we get $\Phi(G) \times \Phi(H) \le \Phi(G \times H)$, because both factors are normal. For the other direction let $M$ be maximal in $G$. Then $M \times H$ is maximal in $G \times H$. So $\Phi(G \times H)$ is contained in all $M \times H$, hence in $\Phi(G) \times H$. In the same way it is contained in $G \times \Phi(H)$. The intersection of the two is $\Phi(G) \times \Phi(H)$. If $G$ or $H$ is trivial, the statement is clear.
:::

::: solution exr:pgrp-frattini-derived
Let $G$ be nilpotent, and let $M$ be a maximal subgroup. By @prop:solv-normalizers-grow $M$ is normal. The group $G/M$ has no subgroups except the two trivial ones, so it is cyclic of prime order. So $G' \le M$. This holds for each $M$, so $G' \le \Phi(G)$. Conversely, if $G' \le \Phi(G)$, then $G/\Phi(G)$ is abelian, so it is nilpotent. By @thm:pgrp-frattini-nilpotent with $N = G$ the group $G$ is nilpotent.
:::

::: solution exr:pgrp-automorphism-order
Let $K$ be the kernel of the homomorphism $\operatorname{Aut}(P) \to \mathrm{GL}_d(p)$. The order of $\operatorname{Aut}(P)$ is $|K|$ times the order of the image, and the latter divides $|\mathrm{GL}_d(p)|$. As in the proof of @thm:pgrp-coprime-automorphism, let $K$ act on the set $X = x_1\Phi(P) \times \dots \times x_d\Phi(P)$, where the $x_i$ generate $P$. Each tuple in $X$ generates $P$, so only the identity fixes a tuple. Hence all orbits have $|K|$ elements, and $|K|$ divides $|X| = |\Phi(P)|^d = p^{(n-d)d}$.

For $D_4$ and $Q_8$ we have $n = 3$ and $d = 2$. The bound is $2^2 \cdot 6 = 24$. For $Q_8$ it is attained, by @exr:pgrp-outer-quaternion. For $D_4$ an automorphism fixes $\langle \rho \rangle$, sends $\rho$ to $\rho^{\pm1}$ and $\sigma$ to one of the four reflections. All eight choices are possible, so $|\operatorname{Aut}(D_4)| = 8$, a divisor of 24.
:::

::: solution exr:pgrp-abelian-index-p
Let $t \in P$ be outside $A$, so $P = A\langle t \rangle$. As $A$ is normal and abelian, $f(a) = [t, a] = (tat^{-1})a^{-1}$ is a homomorphism $A \to A$. Its kernel is $C_A(t)$, and its image $B$ satisfies $tBt^{-1} = B$. So $B$ is normal in $P$. In $P/B$ the class of $t$ commutes with the image of $A$, so $P/B$ is abelian. Hence $P' \le B$. Also $B \le P'$, as $B$ consists of commutators.

If there were a central element $x$ outside $A$, then $P = A\langle x \rangle$ would be abelian. So $Z(P) \le A$, and $Z(P) = C_A(t)$. Now $|P| = p|A| = p\,|B|\,|C_A(t)| = p\,|P'|\,|Z(P)|$.

For $M_{p^n}$ we have $|P'| = p$ and $|Z(P)| = p^{n-2}$. For $D_{2^{n-1}}$ we have $|P'| = 2^{n-2}$ and $|Z(P)| = 2$. Both products are $p^n$.
:::

::: solution exr:pgrp-unitriangular
Let $M_k$ be the set of all matrices with zeros at all places with $j - i < k$. Then $M_kM_l \subseteq M_{k+l}$, and $N_k = 1 + M_k$. If $a \in M_k$ is given, then $(1 + a)^{-1} = 1 - a + a^2 - \dots$ is in $N_k$, and $N_k$ is closed under products. So $N_k$ is a subgroup. For $x = 1 + a$ with $a \in M_1$ and $y = 1 + b$ with $b \in M_k$
$$
[x, y] = 1 + (xy - yx)x^{-1}y^{-1} = 1 + (ab - ba)x^{-1}y^{-1} \in N_{k+1} .
$$
So $[U, N_k] \le N_{k+1}$, and $\gamma_k(U) \le N_k$ follows by induction from $\gamma_1(U) = N_1 = U$.

For the other inclusion let $E_{ij}(a)$ be the matrix with ones on the diagonal, $a$ at the place $(i, j)$ and zeros elsewhere. For $i < j < l$ a direct calculation gives $[E_{ij}(a), E_{jl}(b)] = E_{il}(ab)$. The group $N_{k+1}$ is generated by the $E_{il}(a)$ with $l - i \ge k + 1$, because one can clear the entries of a matrix diagonal by diagonal. For such a pair $E_{il}(a) = [E_{i,i+1}(a), E_{i+1,l}(1)]$, and the second matrix is in $N_k$. If $\gamma_k(U) = N_k$, then $E_{il}(a) \in \gamma_{k+1}(U)$, so $N_{k+1} \le \gamma_{k+1}(U)$.

We get $\gamma_n(U) = N_n = 1$ and $\gamma_{n-1}(U) = N_{n-1} \ne 1$, so the class is $n - 1$.
:::

::: solution exr:pgrp-omega-class-two
Let $x^p = y^p = 1$. By @prop:pgrp-class-two $[y, x]^p = [y^p, x] = 1$. As $p$ is odd, $p(p-1)/2$ is a multiple of $p$. So $(xy)^p = x^py^p[y, x]^{p(p-1)/2} = 1$. The inverse of $x$ also has $(x^{-1})^p = 1$. So these elements form a subgroup.

In $D_4$ the reflections have $x^2 = 1$, but they generate the whole group, and the rotation by 90 degrees has order 4.
:::

::: solution exr:pgrp-order-p-cubed
Let $P$ be nonabelian of order $p^3$. By @lem:pgrp-basic the center is not 1, and $P/Z(P)$ is not cyclic. So $|P/Z(P)| \ge p^2$ and $|Z(P)| = p$. The quotient has order $p^2$ and is not cyclic. It is abelian, as every group of order $p^2$, so it is $\mathbb{Z}/p \times \mathbb{Z}/p$. Hence $P$ is extraspecial. There are two such groups for each $p$ by @thm:pgrp-extraspecial with $n = 1$. For $p = 2$ the group $2_+^{1+2}$ has $4 + 2 = 6$ solutions of $x^2 = 1$, so it is $D_4$. The other one, $2_-^{1+2} = Q_8$, has $4 - 2 = 2$.
:::

::: solution exr:pgrp-outer-quaternion
An automorphism acts on $V = Q_8/\{1, -1\} = \mathbb{F}_2^2$. This gives a homomorphism $f : \operatorname{Aut}(Q_8) \to \mathrm{GL}_2(2)$, and $\mathrm{GL}_2(2) \cong S_3$ permutes the three nonzero vectors, the classes of $i$, $j$ and $k$.

*The kernel.* An automorphism in the kernel sends $i$ to $\pm i$ and $j$ to $\pm j$. So there are at most four. The inner automorphisms act as the identity on the abelian group $V$, and there are $|Q_8/Z(Q_8)| = 4$ of them. So the kernel is the group of the inner automorphisms.

*The image.* By the relations of $Q_8$, $i \mapsto j$, $j \mapsto k$ defines an automorphism, since $j^2 = k^2 = -1$ and $kj k^{-1} = j^{-1}$. It permutes the three classes in a cycle. Also $i \mapsto j$, $j \mapsto i$ defines one, since $iji^{-1} = j^{-1}$. It exchanges two classes. So $f$ is onto.

Hence $|\operatorname{Aut}(Q_8)| = 4 \cdot 6 = 24$, and the quotient by the inner automorphisms is $S_3$.
:::

::: solution exr:pgrp-extraspecial-characters
Let $\chi$ be the character of an irreducible representation. By Schur's lemma, @thm:ssm-schur, the generator $z$ of $Z = Z(P)$ acts by a number $\zeta$ with $\zeta^p = 1$.

If $\zeta = 1$, then $\chi$ is a character of the abelian group $P/Z$, so its degree is 1. There are $p^{2n}$ such characters.

Let $\zeta \ne 1$, and let $x \in P$ be outside $Z$. By @lem:pgrp-commutator-form some $y$ has $[y, x] = z$, so $yxy^{-1} = zx$. Conjugate elements have the same value, so $\chi(x) = \chi(zx) = \zeta\chi(x)$ and $\chi(x) = 0$. On $Z$ we have $|\chi(c)| = \chi(1)$. The orthogonality relations, @thm:chor-orthogonality, give
$$
1 = \langle \chi, \chi \rangle = \frac{1}{|P|}\sum_{c \in Z} |\chi(c)|^2 = \frac{p\,\chi(1)^2}{p^{1+2n}} .
$$
So $\chi(1) = p^n$. The squares of all degrees have the sum $|P|$ by @cor:chor-sum-squares. So the number $N$ of these characters satisfies $p^{2n} + Np^{2n} = p^{1+2n}$, and $N = p - 1$.
:::

::: solution exr:pgrp-abelian-maximal
Let $A \ne B$ be two abelian subgroups of index $p$. Then $P = AB$, and $D = A \cap B$ has index $p^2$. The elements of $D$ commute with $A$ and with $B$, so $D \le Z(P)$. As $P/Z(P)$ is not cyclic, $|P : Z(P)| \ge p^2$. So $Z(P) = D$, and $P/Z(P)$ is a group of order $p^2$ that is not cyclic, hence $\mathbb{Z}/p \times \mathbb{Z}/p$.

Let $C$ be any abelian subgroup of index $p$. If $Z(P) \not\le C$, then $P = CZ(P)$ is abelian, which is false. So $C$ is the preimage of a subgroup of order $p$ of $P/Z(P)$. Conversely, such a preimage is $Z(P)\langle x \rangle$ for some $x$, so it is abelian. The group $\mathbb{Z}/p \times \mathbb{Z}/p$ has $p + 1$ subgroups of order $p$. So if there are two abelian subgroups of index $p$, there are exactly $p + 1$.

For $p = 2$ the group $D_4 \circ D_4$ has none, because an abelian subgroup has at most $2^3$ elements. The group $D_8$ has one, and $D_4$ has three.
:::

::: solution exr:pgrp-baer
1. Write $\{x, y\} = \frac12b(x, y)$. Then $\{y, x\} = -\{x, y\}$, because $b(x + y, x + y) = 0$. Any expression $\{\{x, y\}, w\}$ is 0. So
$$
(xy)w = x + y + \{x, y\} + w + \{x, w\} + \{y, w\} = x(yw) .
$$
The element 0 is neutral, and $-x$ is the inverse of $x$, since $b(x, -x) = 0$. By induction $x^k = kx$, so $x^p = 0$, the neutral element. We have $xy = b(x, y) \cdot (yx)$: the right side is $b(x, y) + y + x + \{y, x\}$, as $b(b(x, y), \cdot) = 0$, and $b(x, y) - \{x, y\} = \{x, y\}$. So the commutator of $x$ and $y$ in this group is $b(x, y)$. It commutes with all elements, so the class is at most 2.

2. Write $c(x, y) = [x, y]^{1/2}$. Commutators are central and bilinear, and $[x, y]^p = [x^p, y] = 1$. So $c$ is bilinear too, and $c(y, x) = c(x, y)^{-1}$. Then $x + y = xy\,c(x, y)^{-1}$, and
$$
y + x = yx\,c(y, x)^{-1} = xy\,[x, y]^{-1}c(x, y) = xy\,c(x, y)^{-1} = x + y .
$$
Both $(x + y) + w$ and $x + (y + w)$ are $xyw\,c(x, y)^{-1}c(x, w)^{-1}c(y, w)^{-1}$. So $+$ is an abelian group operation with the neutral element 1. The $k$-fold sum of $x$ is $x^k$, because $c(x, x) = 1$. So $px = x^p = 1$, and $P$ is a vector space over $\mathbb{F}_p$. The map $b(x, y) = [x, y]$ is additive: $[x + x', y] = [xx', y] = [x, y][x', y]$, and for central elements the product is the sum. It has $b(x, x) = 1$ and $b(b(x, y), w) = 1$, where 1 is the zero vector.

3. Start from a group $P$. For the pair of part 2 the product of part 1 is $x + y + \frac12b(x, y) = (xy\,c(x, y)^{-1}) + c(x, y) = xy$, since $c(x, y)$ is central. Start from a Baer pair. Its group has $[x, y] = b(x, y)$ and $[x, y]^{1/2} = \{x, y\}$. So the sum of part 2 is $xy \cdot (-\{x, y\}) = x + y + \{x, y\} - \{x, y\} = x + y$.
:::

::: solution exr:pgrp-sylow-p-squared
Write $B = (\mathbb{Z}/p)^p$ for the base group and let $t$ generate the upper $\mathbb{Z}/p$. The element $t$ permutes the coordinates in a cycle. So $B$ is the additive group of $R = \mathbb{F}_p[t]/(t^p - 1)$, and $t$ acts by multiplication by $t$. In characteristic $p$ we have $t^p - 1 = (t - 1)^p$. So the ideals $(t - 1)^iR$ for $0 \le i \le p$ form a chain in which each step has index $p$.

For $b \in B$, written additively, $[t, b] = tb - b = (t - 1)b$. The group $(t - 1)R$ is normal in $P$, and $P/(t - 1)R$ is abelian, as $t$ acts as the identity on $R/(t-1)R$. So $\gamma_2(P) = (t - 1)R$. Suppose that $\gamma_i(P) = (t - 1)^{i-1}R$ for some $i \ge 2$. An element of $P$ is $at^k$ with $a \in B$, and $[at^k, b] = (t^k - 1)b$ is a multiple of $(t - 1)b$. So $\gamma_{i+1}(P) = (t - 1)^iR$. This group is 0 for $i = p$ and not 0 for $i = p - 1$. So the class is $p$. As $|P| = p^{p+1}$, the group has maximal class.
:::

::: solution exr:pgrp-higman-numbers
The number of subspaces of codimension $s$ in a space of dimension $m$ over $\mathbb{F}_2$ is $\prod_{i=0}^{s-1} (2^{m-i} - 1)/(2^{i+1} - 1)$. The function `Higman` in `examples/A15/pgroup` adds the integers $\lceil N/|\mathrm{GL}_r(2)| \rceil$.

| $n$ | best $r$ | sum for all $r$ | groups of order $2^n$ |
| --- | --- | --- | --- |
| 1 | 1 | 1 | 1 |
| 2 | 1 and 2 | 2 | 2 |
| 3 | 2 | 3 | 5 |
| 4 | 2 | 4 | 14 |
| 5 | 3 | 7 | 51 |
| 6 | 4 | 20 | 267 |
| 7 | 4 | 339 | 2328 |
| 8 | 5 | 23646 | 56092 |
| 9 | 5 | 8445532 | 10494213 |
| 10 | 6 | 48675385828 | 49487367289 |
| 11 | 7 | 1773495872887972 | not known |
| 12 | 7 | 1057757010876089922270 | not known |

By the proof of @thm:pgrp-higman each sum is a lower bound for the number of groups. For order 1024 it is more than 98 percent of the true number. For order $2^{11}$ the method gives at least 1773495872887972 groups. This is less than one part in a thousand below the bound 1774274800863737 of @sec:pgrp-opening.
:::

::: solution exr:pgrp-lean-frattini
The group is finite, so $H$ lies in a maximal subgroup $M$. The Frattini subgroup lies in $M$ too. So both lie in $M$, and they do not generate $G$.

```lean
import Mathlib

theorem sup_frattini_ne_top {G : Type*} [Group G] [Finite G]
    (H : Subgroup G) (hH : H ≠ ⊤) : H ⊔ frattini G ≠ ⊤ := by
  -- a maximal subgroup M that contains H
  obtain ⟨M, hM, hHM⟩ := (eq_top_or_exists_le_coatom H).resolve_left hH
  intro h
  have hle : H ⊔ frattini G ≤ M := sup_le hHM (frattini_le_coatom hM)
  exact hM.1 (top_le_iff.mp (h ▸ hle))
```
:::
